#!/usr/bin/env python3
"""Task board for every Orca worker and Agent-tool subagent the lead hands work to: one JSON file, one writer at a time.

  tasks.py add  --title T --role R [--executor orca|subagent|lead] [--plan SLUG] [--files a,b] [--deps T-001,T-002]
                [--size small|long] [--agent claude/opus-5-5] [--note N] [--force]
  tasks.py start  <id> [--dispatch ID] [--terminal H] [--worktree P] [--agent-id ID] [--agent A] [--note N]
  tasks.py review <id> [--sha SHA] [--evidence "[STATUS] ..."] [--note N]     worker reported done, lead not yet verified
  tasks.py done   <id> (--sha SHA | --evidence E | --note N)                  lead verified the result
  tasks.py block  <id> --note WHY        tasks.py fail <id> --note WHY        tasks.py cancel <id> [--note N]
  tasks.py reopen <id> [--note N]        back to todo for a retry or a fixer round
  tasks.py edit   <id> [--title] [--files] [--deps] [--plan] [--role] [--size] [--agent] [--note]
                  [--dispatch] [--terminal] [--worktree] [--agent-id]   fix an owner recorded wrong; "" clears a field
  tasks.py note   <id> <text>
  tasks.py list   [--all] [--plan SLUG] [--status S[,S]] [--json]            default: open tasks only
  tasks.py show   <id> [--json]
  tasks.py next                           todo tasks whose deps are done and whose files are free
  tasks.py sync   [--run RUN] [--apply]   compare running orca tasks with worker-list; --apply moves them
  tasks.py archive [--plan SLUG]          move done/cancelled tasks to tasks-archive.json
  tasks.py html [--open]                  rebuild the dashboard <board>.html (also rebuilt on every write)

Board: <main checkout>/.plans/tasks.json (found through git's common dir, so it is the same board from any worktree).
Lead-owned files: AppContainer/AppRouter/RootView.swift, .strings, .xcstrings, project.pbxproj, plus one path suffix
per line in .plans/lead-files.txt (e.g. MainTabView.swift).
The board keeps the 10 most recent done/cancelled tasks; older ones move to tasks-archive.json on the next write.
Statuses: todo -> running -> review -> done; any open status -> blocked | failed | cancelled; reopen -> todo.
"""
import argparse
import contextlib
import fcntl
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime

STATUSES = ["todo", "running", "review", "blocked", "done", "failed", "cancelled"]
OPEN = {"todo", "running", "review", "blocked"}
CLOSED = {"done", "cancelled"}
KEEP_CLOSED = 10
ICON = {"todo": "⬜", "running": "🔵", "review": "🟡", "blocked": "⛔", "done": "✅", "failed": "❌", "cancelled": "⏹"}
MOVES = {
    "start": ({"todo", "blocked"}, "running"),
    "review": ({"running"}, "review"),
    "done": ({"running", "review"}, "done"),
    "block": (OPEN, "blocked"),
    "fail": ({"todo", "running", "review", "blocked"}, "failed"),
    "cancel": (OPEN | {"failed"}, "cancelled"),
    "reopen": ({"failed", "blocked", "review", "cancelled", "done"}, "todo"),
}
ROLES = {"lead", "logic", "ui", "engineer", "tester", "fixer", "translator", "reviewer", "asset", "research"}
LEAD_FILES = ("AppContainer.swift", "AppRouter.swift", "RootView.swift", ".strings", ".xcstrings", "project.pbxproj")
ORCA_SETTLED_OK = {"completed"}
ORCA_SETTLED_BAD = {"failed", "cancelled", "canceled", "abandoned", "stopped"}


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def board_dir():
    common = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                            capture_output=True, text=True).stdout.strip()
    root = os.path.dirname(common) if common else os.getcwd()
    path = os.path.join(root, ".plans")
    os.makedirs(path, exist_ok=True)
    return path


BOARD = os.environ.get("TASKS_BOARD") or os.path.join(board_dir(), "tasks.json")
ARCHIVE = os.path.join(os.path.dirname(BOARD), "tasks-archive.json")
LEAD_FILES_EXTRA = os.path.join(os.path.dirname(BOARD), "lead-files.txt")
DASHBOARD = os.path.splitext(BOARD)[0] + ".html"
TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dashboard.html")


def read(path):
    if not os.path.exists(path):
        return {"version": 1, "next": 1, "tasks": []}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write(path, data):
    data["updated"] = now()
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".tasks-", suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, path)


@contextlib.contextmanager
def locked():
    with open(BOARD + ".lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        data = read(BOARD)
        yield data
        trim_closed(data)
        write(BOARD, data)
        render_html(data)


def trim_closed(data):
    closed = sorted((t for t in data["tasks"] if t["status"] in CLOSED), key=lambda t: t.get("updated", ""))
    extra = closed[:max(0, len(closed) - KEEP_CLOSED)]
    if not extra:
        return
    ids = {t["id"] for t in extra}
    arch = read(ARCHIVE)
    arch["tasks"].extend(extra)
    write(ARCHIVE, arch)
    data["tasks"] = [t for t in data["tasks"] if t["id"] not in ids]
    print(f"[TRIM] {len(extra)} oldest done/cancelled -> tasks-archive.json ({', '.join(sorted(ids))}); board keeps {KEEP_CLOSED}")


def render_html(data):
    if not os.path.exists(TEMPLATE):
        return
    with open(TEMPLATE, encoding="utf-8") as f:
        page = f.read()
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    start, end = page.index("/*BOARD*/"), page.index("/*END*/") + len("/*END*/")
    page = page[:start] + payload + page[end:]
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(DASHBOARD), prefix=".tasks-", suffix=".html")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(page)
    os.replace(tmp, DASHBOARD)


def die(msg):
    print(f"[ERROR] {msg}")
    sys.exit(1)


def csv(value):
    return [x.strip() for x in value.split(",") if x.strip()] if value else []


def find(data, tid):
    tid = tid.upper()
    if tid.isdigit():
        tid = f"T-{int(tid):03d}"
    for t in data["tasks"]:
        if t["id"] == tid:
            return t
    die(f"no task {tid}")


def log(task, status, note=None):
    entry = {"at": now(), "status": status}
    if note:
        entry["note"] = note
    task.setdefault("history", []).append(entry)
    task["status"], task["updated"] = status, entry["at"]


def conflicts(data, task):
    out = []
    mine = set(task.get("files") or [])
    for t in data["tasks"]:
        if t["id"] == task["id"] or t["status"] not in {"running", "review", "blocked"}:
            continue
        shared = mine & set(t.get("files") or [])
        if shared:
            out.append(f"{t['id']} ({t['status']}) also owns {', '.join(sorted(shared))}")
    if task.get("role") != "lead":
        for f in mine:
            if f.endswith(lead_files()):
                out.append(f"{f} is lead-owned (CLAUDE.md shared files)")
    return out


def archived_done():
    return {t["id"] for t in read(ARCHIVE)["tasks"] if t["status"] == "done"}


def lead_files():
    extra = []
    if os.path.exists(LEAD_FILES_EXTRA):
        with open(LEAD_FILES_EXTRA, encoding="utf-8") as f:
            extra = [l.strip() for l in f if l.strip() and not l.startswith("#")]
    return LEAD_FILES + tuple(extra)


def deps_open(data, task):
    by_id = {t["id"]: t for t in data["tasks"]}
    deps = [d for d in task.get("deps") or [] if by_id.get(d, {}).get("status") != "done"]
    return [d for d in deps if d in by_id or d not in archived_done()]


def line(t):
    owner = t.get("dispatch") or t.get("agentId") or "-"
    extra = f"  sha={t['sha'][:9]}" if t.get("sha") else ""
    note = (t.get("history") or [{}])[-1].get("note")
    return (f"{ICON[t['status']]} {t['id']}  {t['status']:<9} {t.get('role','-'):<10} {t.get('executor','-'):<8} "
            f"{(t.get('plan') or '-'):<22} {t['title']}  [{owner}]{extra}" + (f"\n      ↳ {note}" if note else ""))


def cmd_add(a):
    if a.role not in ROLES:
        die(f"role must be one of {', '.join(sorted(ROLES))}")
    with locked() as data:
        tid = f"T-{data['next']:03d}"
        known = {t["id"] for t in data["tasks"]} | archived_done()
        deps = [d if d.startswith("T-") else f"T-{int(d):03d}" for d in csv(a.deps)]
        missing = [d for d in deps if d not in known]
        if missing:
            die(f"unknown deps {missing}")
        task = {"id": tid, "status": "todo", "title": a.title, "role": a.role, "executor": a.executor, "plan": a.plan,
                "size": a.size, "agent": a.agent, "files": csv(a.files), "deps": deps, "created": now()}
        task = {k: v for k, v in task.items() if v not in (None, [])}
        issues = conflicts(data, task)
        if issues and not a.force:
            die("file ownership: " + "; ".join(issues) + " (split the files, wait, or --force)")
        log(task, "todo", a.note)
        data["tasks"].append(task)
        data["next"] += 1
    print(line(task))
    for i in issues:
        print(f"[WARN] {i}")


def move(a, verb):
    allowed, target = MOVES[verb]
    with locked() as data:
        t = find(data, a.id)
        if t["status"] not in allowed:
            die(f"{t['id']} is {t['status']}; {verb} needs one of {sorted(allowed)}")
        if verb == "start":
            blocked_by = deps_open(data, t)
            if blocked_by and not a.force:
                die(f"deps not done: {blocked_by} (--force to start anyway)")
            issues = conflicts(data, t)
            if issues and not a.force:
                die("file ownership: " + "; ".join(issues))
            for k in ("dispatch", "terminal", "worktree", "agentId", "agent"):
                v = getattr(a, k.lower() if k != "agentId" else "agent_id", None)
                if v:
                    t[k] = v
            if t.get("executor") == "orca" and not t.get("dispatch"):
                print("[WARN] orca task started without --dispatch; sync cannot follow it")
        if verb in ("review", "done"):
            if getattr(a, "sha", None):
                t["sha"] = a.sha
            if getattr(a, "evidence", None):
                t["evidence"] = a.evidence
        if verb == "done" and not (t.get("sha") or t.get("evidence") or a.note):
            die("done needs proof: --sha, --evidence or --note (what was verified)")
        if verb in ("block", "fail") and not a.note:
            die(f"{verb} needs --note with the reason")
        log(t, target, a.note)
    print(line(t))


def cmd_edit(a):
    with locked() as data:
        t = find(data, a.id)
        for k in ("title", "plan", "role", "size", "agent", "dispatch", "terminal", "worktree", "agentId"):
            v = getattr(a, "agent_id" if k == "agentId" else k)
            if v:
                t[k] = v
            elif v == "" and k not in ("title", "role"):
                t.pop(k, None)
        if a.files is not None:
            t["files"] = csv(a.files)
        if a.deps is not None:
            t["deps"] = csv(a.deps)
        if a.note:
            t.setdefault("history", []).append({"at": now(), "status": t["status"], "note": a.note})
        t["updated"] = now()
        issues = conflicts(data, t)
    print(line(t))
    for i in issues:
        print(f"[WARN] {i}")


def cmd_note(a):
    with locked() as data:
        t = find(data, a.id)
        t.setdefault("history", []).append({"at": now(), "status": t["status"], "note": " ".join(a.text)})
        t["updated"] = now()
    print(line(t))


def selected(data, a):
    want = set(csv(a.status)) if a.status else (None if a.all else OPEN | {"failed"})
    return [t for t in data["tasks"]
            if (want is None or t["status"] in want) and (not a.plan or t.get("plan") == a.plan)]


def cmd_list(a):
    data = read(BOARD)
    rows = selected(data, a)
    if a.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return
    counts = {s: sum(t["status"] == s for t in data["tasks"]) for s in STATUSES}
    print(f"[BOARD] {BOARD}  updated={data.get('updated', '-')}")
    print("[COUNTS] " + "  ".join(f"{ICON[s]}{s}={n}" for s, n in counts.items() if n))
    for t in rows:
        print(line(t))
    if not rows:
        print("- none")


def cmd_show(a):
    t = find(read(BOARD), a.id)
    if a.json:
        print(json.dumps(t, indent=2, ensure_ascii=False))
        return
    print(line(t))
    for k in ("agent", "size", "worktree", "dispatch", "terminal", "agentId", "sha", "evidence"):
        if t.get(k):
            print(f"  {k}: {t[k]}")
    for k in ("files", "deps"):
        if t.get(k):
            print(f"  {k}: {', '.join(t[k])}")
    for h in t.get("history", []):
        print(f"  {h['at']}  {ICON[h['status']]} {h['status']}" + (f"  {h['note']}" if h.get("note") else ""))


def cmd_next(_):
    data = read(BOARD)
    ready = [t for t in data["tasks"] if t["status"] == "todo" and not deps_open(data, t)]
    for t in ready:
        issues = conflicts(data, t)
        print(line(t) + ("" if not issues else "\n      [WAIT] " + "; ".join(issues)))
    if not ready:
        print("- nothing ready")


def orca_workers(run):
    args = ["orca", "orchestration", "worker-list", "--json"] + (["--run", run] if run else [])
    out = subprocess.run(args, capture_output=True, text=True).stdout
    body = "\n".join(l for l in out.splitlines() if not l.startswith('{"_keepalive"'))
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        die(f"worker-list: {out.strip()[-300:] or 'no output'}")
    if data.get("ok") is False:
        die(f"worker-list: {(data.get('error') or {}).get('message')}")
    return {w.get("dispatchId"): w for w in (data.get("result") or data).get("workers", [])}


def cmd_sync(a):
    workers = orca_workers(a.run)
    changes = []
    data = read(BOARD)
    for t in data["tasks"]:
        if t.get("executor") != "orca" or t["status"] not in {"running", "review"} or not t.get("dispatch"):
            continue
        w = workers.get(t["dispatch"])
        if not w:
            print(f"[MISS] {t['id']} dispatch {t['dispatch']} not in this Run's worker-list (try --run)")
            continue
        status = w.get("dispatchStatus")
        if status in ORCA_SETTLED_OK and t["status"] == "running":
            changes.append((t["id"], "review", f"orca dispatch {status}; verify sha before done"))
        elif status in ORCA_SETTLED_BAD:
            changes.append((t["id"], "failed", f"orca dispatch {status} ({w.get('workerState')})"))
        else:
            print(f"[OK]   {t['id']} {t['status']} ↔ orca {status}/{w.get('terminalState')}")
    for tid, target, note in changes:
        print(f"[{'MOVE' if a.apply else 'WOULD'}] {tid} -> {target}: {note}")
    if a.apply and changes:
        with locked() as data:
            for tid, target, note in changes:
                log(find(data, tid), target, note)
    if not a.apply and changes:
        print("rerun with --apply to write these moves")


def cmd_html(a):
    render_html(read(BOARD))
    print(f"[DASHBOARD] {DASHBOARD}  (rebuilt on every board write, reloads itself every 10 s)")
    if a.open:
        subprocess.run(["open", DASHBOARD])


def cmd_archive(a):
    with locked() as data:
        keep, gone = [], []
        for t in data["tasks"]:
            (gone if t["status"] in CLOSED and (not a.plan or t.get("plan") == a.plan) else keep).append(t)
        if gone:
            arch = read(ARCHIVE)
            arch["tasks"].extend(gone)
            write(ARCHIVE, arch)
        data["tasks"] = keep
    print(f"[ARCHIVE] moved {len(gone)} to {ARCHIVE}; {len(keep)} left")


def parser():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("add")
    s.add_argument("--title", required=True)
    s.add_argument("--role", required=True)
    s.add_argument("--executor", choices=["orca", "subagent", "lead"], default="orca")
    for k in ("plan", "files", "deps", "agent", "note"):
        s.add_argument(f"--{k}")
    s.add_argument("--size", choices=["small", "long"])
    s.add_argument("--force", action="store_true")
    for verb in MOVES:
        s = sub.add_parser(verb)
        s.add_argument("id")
        s.add_argument("--note")
        if verb == "start":
            for k in ("dispatch", "terminal", "worktree", "agent-id", "agent"):
                s.add_argument(f"--{k}")
            s.add_argument("--force", action="store_true")
        if verb in ("review", "done"):
            s.add_argument("--sha")
            s.add_argument("--evidence")
    s = sub.add_parser("edit")
    s.add_argument("id")
    for k in ("title", "plan", "role", "size", "agent", "files", "deps", "note", "dispatch", "terminal", "worktree", "agent-id"):
        s.add_argument(f"--{k}")
    s = sub.add_parser("note")
    s.add_argument("id")
    s.add_argument("text", nargs="+")
    s = sub.add_parser("list")
    s.add_argument("--all", action="store_true")
    s.add_argument("--plan")
    s.add_argument("--status")
    s.add_argument("--json", action="store_true")
    s = sub.add_parser("show")
    s.add_argument("id")
    s.add_argument("--json", action="store_true")
    sub.add_parser("next")
    s = sub.add_parser("sync")
    s.add_argument("--run")
    s.add_argument("--apply", action="store_true")
    s = sub.add_parser("html")
    s.add_argument("--open", action="store_true")
    s = sub.add_parser("archive")
    s.add_argument("--plan")
    return p


def main():
    a = parser().parse_args()
    if a.cmd in MOVES:
        move(a, a.cmd)
    else:
        globals()[f"cmd_{a.cmd}"](a)


if __name__ == "__main__":
    main()
