#!/usr/bin/env python3
"""Fleet check before every worker-start: who is live, idle or busy, which terminals to reuse or close.

  orca-fleet.py [--run <run_id>] [--include-remote] [--worktree <path>] [--json]

Workers come from the bound Run (or --run); terminals from --worktree (default: git toplevel of cwd),
minus the coordinator's own terminal. Terminal classes:
  BUSY           a dispatch on it has not settled
  IDLE-REUSABLE  every dispatch settled, an agent still runs -> worker-start --terminal <handle> --worktree current
  EXITED         dispatches settled, no agent left in it   -> orca terminal close --terminal <handle>
  ORPHAN         no dispatch of this Run                    -> orca terminal close --terminal <handle>
Read-only: it never starts, stops, releases or closes anything.
"""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SETTLED = {"completed", "failed", "cancelled", "canceled", "abandoned", "stopped"}


def orca(args):
    out = subprocess.run(["orca", *args, "--json"], capture_output=True, text=True).stdout
    body = "\n".join(line for line in out.splitlines() if not line.startswith('{"_keepalive"'))
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        return {"_error": out.strip()[-500:] or "no output"}
    if data.get("ok") is False:
        err = data.get("error") or {}
        return {"_error": f"{err.get('code')}: {err.get('message')}"}
    return data.get("result", data)


def git_toplevel():
    out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    return out or os.getcwd()


def parse_args(argv):
    opts = {"run": None, "remote": False, "worktree": None, "json": False}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--run":
            opts["run"], i = argv[i + 1], i + 1
        elif a == "--worktree":
            opts["worktree"], i = argv[i + 1], i + 1
        elif a == "--include-remote":
            opts["remote"] = True
        elif a == "--json":
            opts["json"] = True
        else:
            print(__doc__)
            sys.exit(1)
        i += 1
    return opts


def settled(w):
    stage = (w.get("projection") or {}).get("stage") or {}
    return w.get("dispatchStatus") in SETTLED or stage.get("detail") == "settled"


def worker_row(w, titles):
    p = w.get("projection") or {}
    provider = p.get("provider") or {}
    res = w.get("resource") or {}
    workspace = res.get("worktreeId") or (p.get("workspace") or {}).get("id") or ""
    return {
        "dispatch": w.get("dispatchId"),
        "title": titles.get(w.get("taskId"), w.get("taskId")),
        "agent": provider.get("id"),
        "model": provider.get("model"),
        "liveness": (p.get("liveness") or {}).get("verdict"),
        "worker": w.get("workerState"),
        "dispatchStatus": w.get("dispatchStatus"),
        "terminalState": w.get("terminalState"),
        "settled": settled(w),
        "terminal": w.get("agentTerminalHandle"),
        "worktree": workspace.split("::", 1)[-1],
    }


def classify(term, rows):
    mine = [r for r in rows if r["terminal"] == term["handle"]]
    if not mine:
        return "ORPHAN", None
    busy = [r for r in mine if not r["settled"]]
    if busy:
        return "BUSY", busy[0]["dispatch"]
    if term.get("agentIdentity"):
        return "IDLE-REUSABLE", mine[0]["dispatch"]
    return "EXITED", mine[0]["dispatch"]


def main():
    opts = parse_args(sys.argv[1:])
    wt = os.path.realpath(opts["worktree"] or git_toplevel())
    run_flag = ["--run", opts["run"]] if opts["run"] else []
    wl_args = ["orchestration", "worker-list", "--full", *run_flag] + (["--include-remote"] if opts["remote"] else [])
    with ThreadPoolExecutor(4) as pool:
        wl = pool.submit(orca, wl_args)
        tk = pool.submit(orca, ["orchestration", "task-list", *run_flag])
        tm = pool.submit(orca, ["terminal", "list", "--worktree", f"path:{wt}"])
        coordinator = os.environ.get("ORCA_TERMINAL_HANDLE")
        rc = None
        if not coordinator:
            rc = pool.submit(orca, ["orchestration", "run-show", "--id", opts["run"]] if opts["run"]
                             else ["orchestration", "run-current"])
        wl, tk, tm = wl.result(), tk.result(), tm.result()
        if rc:
            coordinator = ((rc.result().get("run") or {}).get("coordinator_handle"))

    errors = [f"{name}: {r['_error']}" for name, r in (("worker-list", wl), ("task-list", tk), ("terminal list", tm))
              if "_error" in r]
    titles = {t.get("id"): t.get("task_title") or t.get("display_name") for t in tk.get("tasks", [])}
    rows = [worker_row(w, titles) for w in wl.get("workers", [])]
    terms = []
    for t in tm.get("terminals", []):
        if t.get("handle") == coordinator or os.path.realpath(t.get("worktreePath") or "") != wt:
            continue
        cls, dispatch = classify(t, rows)
        terms.append({"handle": t["handle"], "class": cls, "dispatch": dispatch, "agent": t.get("agentIdentity"),
                      "title": t.get("title")})

    reuse = [f"orca orchestration worker-start --terminal {t['handle']} --worktree current --task-title … --spec … --json"
             for t in terms if t["class"] == "IDLE-REUSABLE"]
    close = [f"orca terminal close --terminal {t['handle']}" for t in terms if t["class"] in ("ORPHAN", "EXITED")]
    counts = {c: sum(t["class"] == c for t in terms) for c in ("BUSY", "IDLE-REUSABLE", "EXITED", "ORPHAN")}
    scope = (wl.get("scope") or {})

    if opts["json"]:
        print(json.dumps({"run": scope.get("run"), "worktree": wt, "coordinator": coordinator, "workers": rows,
                          "terminals": terms, "counts": counts, "reuse": reuse, "close": close, "errors": errors},
                         indent=2, ensure_ascii=False))
        return

    for e in errors:
        print(f"[ERROR] {e}")
    print(f"[RUN] {scope.get('run')} ({scope.get('source')})  coordinator={coordinator}")
    print(f"[WORKERS] {len(rows)}")
    for r in rows:
        agent = "/".join(x for x in (r["agent"], r["model"]) if x) or "-"
        state = f"{'settled' if r['settled'] else 'running'}:{r['dispatchStatus']}/{r['terminalState']}"
        print(f"- {r['dispatch']}  {r['liveness'] or '-':<12} {state:<30} {agent}  "
              f"\"{r['title']}\"  {r['terminal']}  {r['worktree']}")
    print(f"[TERMINALS] {wt} (coordinator excluded)")
    for t in terms:
        print(f"- {t['class']:<13} {t['handle']}  dispatch={t['dispatch'] or '-'}  agent={t['agent'] or '-'}  "
              f"\"{t['title']}\"")
    if not terms:
        print("- none")
    print("[SUMMARY] " + "  ".join(f"{k}={v}" for k, v in counts.items()))
    for c in reuse:
        print(f"  reuse: {c}")
    for c in close:
        print(f"  close: {c}")


if __name__ == "__main__":
    main()
