#!/usr/bin/env python3
"""Task board for every Orca worker and Agent-tool subagent the lead hands work to: one JSON file, one writer at a time.

  tasks.py add  --title T --role R --plan SLUG [--executor orca|subagent|lead] [--files a,b] [--deps T-001,T-002]
                [--size small|long] [--tier T0..T4] [--level L1..L4] [--agent claude] [--model claude-sonnet-5-5]
                [--parent T-001] [--lead NAME] [--note N] [--force]
  tasks.py dispatch <id> --spec-file F [--worktree SEL] [--role ROLE] [--prefer agent:model@effort] [--fails N] [--terminal H] [--keep-open]
                  [--run RUN] [--dry-run] [--force]      route.py -> worker-start -> start, in one step (the only way
                                                         to launch an Orca worker). Appends the worker.py reporting
                                                         commands to the spec (<spec>.sent.md), records the base sha,
                                                         and tries the next model if a launch fails.
  tasks.py worktrees                      = plan-wt.sh status: every plan worktree/branch as ACTIVE / WAITING / READY /
                                          EMPTY / DIRTY / PARKED / MERGED with the next command — run at each wake-up
  tasks.py inbox [--run RUN ...]          one non-blocking check; applies worker_done/question/escalation/status to the
                                          board and prints the next action. Never waits: end your turn, Orca wakes you.
  tasks.py reply <id> "<answer>"          answer the task's open question (from inbox)
  tasks.py send  <id> --subject PAUSE|RESUME|REBASE …|ABORT|<topic> --body TEXT   message the task's worker
  tasks.py start  <id> [--dispatch ID] [--terminal H] [--worktree P] [--agent-id ID] [--agent A] [--model M] [--note N]
  tasks.py review <id> [--sha SHA] [--evidence "[STATUS] ..."] [--actual-files N] [--note N]   worker reported done, not verified
  tasks.py done   <id> (--sha SHA | --evidence E | --note N) [--actual-files N]                 lead verified the result
  tasks.py lease  acquire|release|show [RESOURCE] [--holder T-003] [--ttl-min 90]   one holder per exclusive resource
                                          (default: the profile's test.exclusive)
  tasks.py block  <id> --note WHY        tasks.py fail <id> --note WHY        tasks.py cancel <id> [--note N]
  tasks.py reopen <id> [--note N]        back to todo for a retry or a fixer round
  tasks.py edit   <id> [--title] [--files] [--deps] [--plan] [--role] [--size] [--tier] [--level] [--agent] [--model]
                  [--parent] [--lead] [--note] [--dispatch] [--terminal] [--worktree] [--agent-id] [--force]
                  fix an owner recorded wrong; "" clears a field; a file clash is refused without --force
  tasks.py note   <id> <text>
  tasks.py list   [--all] [--plan SLUG] [--status S[,S]] [--json]            default: open tasks only
  tasks.py show   <id> [--json]
  tasks.py next                           todo tasks whose deps are done and whose files are free
  tasks.py sync   [--run RUN ...] [--apply]   compare running orca tasks with worker-list (one or more Runs); --apply moves them
  tasks.py archive [--plan SLUG]          move done/cancelled tasks to tasks-archive.json
  tasks.py html [--open]                  rebuild the dashboard <board>.html (also rebuilt on every write)

Board: <main checkout>/<plansDir>/tasks.json (plansDir from .claude/orca-project.json, default .plans; found through
git's common dir, so it is the same board from any worktree). Every task belongs to a plan; an Orca task's plan must
exist as <plansDir>/<slug>.md or <plansDir>/<yyyyMMdd>-<slug>.md.
The board keeps the 10 most recent done/cancelled tasks; older ones move to tasks-archive.json on the next write.
Statuses: todo -> running -> review -> done; any open status -> blocked | failed | cancelled; reopen -> todo.
"""
import argparse
import contextlib
import fcntl
import json
import re
import os
import shlex
import subprocess
import sys
import tempfile
from datetime import datetime

import project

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
ROLES = {"lead", "engineer", "designer", "reviewer", "tester", "fixer", "writer", "researcher"}
LEGACY_ROLES = {"logic": "engineer", "asset": "engineer", "ui": "designer", "translator": "writer", "docs": "writer",
                "research": "researcher"}
TIERS = ["T0", "T1", "T2", "T3", "T4"]
LEVELS = ["L1", "L2", "L3", "L4"]
PROFILE = project.load()
LEAD_FILES = tuple(PROFILE["leadFiles"])
ROUTE_FOR_ROLE = {"lead": "engineer"}  # a T4 plan lead runs as a worker on the engineer models; other roles route as named
ROUTE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "route.py")
ORCA_SETTLED_OK = {"completed", "succeeded"}
ORCA_SETTLED_BAD = {"failed", "cancelled", "canceled", "abandoned", "stopped"}


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


BOARD = os.environ.get("TASKS_BOARD") or os.path.join(project.plans_dir(PROFILE), "tasks.json")
ARCHIVE = os.path.join(os.path.dirname(BOARD), "tasks-archive.json")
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


def ordered(a, b):
    return a["id"] in (b.get("deps") or []) or b["id"] in (a.get("deps") or [])


def conflicts(data, task):
    out = []
    mine = set(task.get("files") or [])
    for t in data["tasks"]:
        if t["id"] == task["id"] or t["status"] not in {"todo", "running", "review", "blocked"}:
            continue
        if t["status"] == "todo" and ordered(t, task):
            continue
        shared = mine & set(t.get("files") or [])
        if shared:
            out.append(f"{t['id']} ({t['status']}) also owns {', '.join(sorted(shared))}")
    if task.get("role") != "lead" and LEAD_FILES:
        for f in mine:
            if f.endswith(LEAD_FILES):
                out.append(f"{f} is lead-owned (profile leadFiles)")
    return out


def archived_done():
    return {t["id"] for t in read(ARCHIVE)["tasks"] if t["status"] == "done"}


def deps_open(data, task):
    by_id = {t["id"]: t for t in data["tasks"]}
    deps = [d for d in task.get("deps") or [] if by_id.get(d, {}).get("status") != "done"]
    return [d for d in deps if d in by_id or d not in archived_done()]


def line(t):
    owner = t.get("dispatch") or t.get("agentId") or "-"
    extra = f"  sha={t['sha'][:9]}" if t.get("sha") else ""
    extra += "".join(f"  {t[k]}" for k in ("tier", "level") if t.get(k))
    extra += f"  model={t['model']}" if t.get("model") else ""
    note = (t.get("history") or [{}])[-1].get("note")
    return (f"{ICON[t['status']]} {t['id']}  {t['status']:<9} {t.get('role','-'):<10} {t.get('executor','-'):<8} "
            f"{(t.get('plan') or '-'):<22} {t['title']}  [{owner}]{extra}" + (f"\n      ↳ {note}" if note else ""))


def cmd_add(a):
    a.role = LEGACY_ROLES.get(a.role, a.role)
    if a.role not in ROLES:
        die(f"role must be one of {', '.join(sorted(ROLES))}")
    if not os.environ.get("TASKS_BOARD") and not project.plan_file(a.plan, PROFILE):
        where = f"{PROFILE['plansDir']}/<yyyyMMdd>-{a.plan}.md"
        if a.executor == "orca" and not a.force:
            die(f"plan {a.plan!r} has no file ({where}); plan it first with the profile's planSkill (q-plan, level L3+ saves the file) — workers are briefed from it")
        print(f"[WARN] plan {a.plan!r} has no file yet ({where})")
    with locked() as data:
        tid = f"T-{data['next']:03d}"
        known = {t["id"] for t in data["tasks"]} | archived_done()
        deps = [d if d.startswith("T-") else f"T-{int(d):03d}" for d in csv(a.deps)]
        missing = [d for d in deps if d not in known]
        if missing:
            die(f"unknown deps {missing}")
        task = {"id": tid, "status": "todo", "title": a.title, "role": a.role, "executor": a.executor, "plan": a.plan,
                "size": a.size, "tier": a.tier, "level": a.level, "agent": a.agent, "model": a.model,
                "parent": a.parent, "lead": a.lead, "files": csv(a.files), "deps": deps, "created": now()}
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
            for k in ("dispatch", "terminal", "worktree", "agentId", "agent", "model"):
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
            if getattr(a, "actual_files", None) is not None:
                t["actualFiles"] = a.actual_files
        if verb == "done" and not (t.get("sha") or t.get("evidence") or a.note):
            die("done needs proof: --sha, --evidence or --note (what was verified)")
        if verb in ("block", "fail") and not a.note:
            die(f"{verb} needs --note with the reason")
        log(t, target, a.note)
        freed = []
        if target in ("done", "failed", "cancelled"):
            leases = data.get("leases", {})
            freed = [name for name, l in leases.items() if l["holder"] == t["id"]]
            for name in freed:
                del leases[name]
    print(line(t))
    for name in freed:
        print(f"[LEASE] {name} released with {t['id']}")


def run_json(args, cwd=None):
    out = subprocess.run(args, capture_output=True, text=True, cwd=cwd)
    body = "\n".join(l for l in out.stdout.splitlines() if not l.startswith('{"_keepalive"'))
    try:
        return out.returncode, json.loads(body)
    except json.JSONDecodeError:
        return out.returncode, {"ok": False, "error": {"message": (out.stdout + out.stderr).strip()[-600:]}}


WORKER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "worker.py")
LAUNCH_RETRIES = 3


def worktree_dir(selector):
    if selector.startswith("path:"):
        return selector[5:]
    out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    return out or os.getcwd()


def reporting_footer(t):
    w = f"python3 .claude/skills/orca-orchestrator/scripts/worker.py {t['id']}"
    return f"""

REPORT (script only; never call `orca orchestration`; never wait or poll) — from your worktree:
  {w} status "<line>"
  {w} ask "<question>"      then end turn
  {w} inbox
  {w} done --outcome succeeded|failed --summary "<what, sha, files>" [--no-commit if read-only]
"""


def cmd_dispatch(a):
    data = read(BOARD)
    t = find(data, a.id)
    if t.get("executor") != "orca":
        die(f"{t['id']} is executor={t.get('executor')}; dispatch launches Orca workers only (subagent: Agent tool + start --agent-id)")
    if t["status"] not in ("todo", "blocked"):
        die(f"{t['id']} is {t['status']}; dispatch needs todo or blocked (reopen it for a retry)")
    if not os.environ.get("TASKS_BOARD") and not project.plan_file(t.get("plan") or "", PROFILE):
        die(f"plan {t.get('plan')!r} has no file in {PROFILE['plansDir']}/")
    spec = os.path.abspath(a.spec_file)
    if not os.path.isfile(spec):
        die(f"spec file {a.spec_file} not found (write it from references/worker-specs.md)")
    blocked_by = deps_open(data, t)
    issues = conflicts(data, t)
    if (blocked_by or issues) and not a.force:
        die("; ".join([f"deps not done: {blocked_by}"] * bool(blocked_by) + issues) + " (--force to dispatch anyway)")
    busy = [x for x in data["tasks"] if x["status"] == "running" and x.get("executor") == "orca"]
    if len(busy) >= int(PROFILE["maxWorkers"]) and not a.terminal and not a.force:
        die(f"{len(busy)} Orca workers already running (maxWorkers {PROFILE['maxWorkers']}); reuse one with --terminal or wait")
    if not a.worktree:
        a.worktree = plan_worktree(t.get("plan") or "")
        if not a.worktree:
            parked = subprocess.run(["git", "-C", project.main_root(), "rev-parse", "--verify", "--quiet",
                                     f"refs/heads/plan/{t.get('plan')}"], capture_output=True).returncode == 0
            if parked:
                die(f"plan {t.get('plan')} is parked (branch, no worktree): plan-wt.sh open {t.get('plan')} first")
            a.worktree = f"path:{project.main_root()}"
            print(f"[WORKTREE] plan {t.get('plan')} has no worktree; using the main checkout")
    elif a.worktree.startswith("path:") and not os.path.isdir(a.worktree[5:]):
        die(f"worktree {a.worktree[5:]} does not exist (plan-wt.sh status)")
    wt = worktree_dir(a.worktree)
    base = subprocess.run(["git", "-C", wt, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if not base:
        die(f"cannot read HEAD of worktree {wt}")
    sent = os.path.splitext(spec)[0] + ".sent.md"
    with open(spec, encoding="utf-8") as f, open(sent, "w", encoding="utf-8") as g:
        g.write(f.read().rstrip() + reporting_footer(t))
    role = LEGACY_ROLES.get(t.get("role"), t.get("role"))
    rtype = a.role or ROUTE_FOR_ROLE.get(role, role)
    excluded = []
    for attempt in range(LAUNCH_RETRIES):
        rargs = [sys.executable, ROUTE, rtype, "--json", "--worktree", a.worktree, "--spec-file", sent,
                 "--task-title", f"{t['id']} {t['title']}", "--fails", str(a.fails)]
        rargs += ["--level", t["level"]] if t.get("level") else []
        rargs += ["--terminal", a.terminal] if a.terminal else []
        rargs += ["--prefer", a.prefer] if a.prefer else []
        rargs += ["--exclude", ",".join(excluded)] if excluded else []
        out = subprocess.run(rargs, capture_output=True, text=True)
        try:
            r = json.loads(out.stdout)
        except json.JSONDecodeError:
            die(f"route.py: {out.stdout.strip() or out.stderr.strip()}")
        for s in r.get("skipped", []):
            print(s)
        if r["kind"] not in ("WORKER", "REUSE"):
            die(f"route {rtype} → {r['kind']}: {r.get('detail')} — not an Orca dispatch; change the task's executor/tier")
        cmd = shlex.split(r["command"]) + (["--keep-open"] if a.keep_open else []) + (["--run", a.run] if a.run else [])
        if r.get("warning"):
            print(f"[WARN] {r['warning']}")
        print(f"[ROUTE] {rtype} → {r['candidate']} ({r.get('agent')}/{r.get('model')}" + (f", effort {r['effort']}" if r.get("effort") else "") + ")"
              + ("  [auto fallback]" if r.get("fallback") else ""))
        if a.dry_run:
            print("[DRY-RUN] " + " ".join(shlex.quote(c) for c in cmd))
            print(f"[SPEC] {sent} (your spec + the reporting footer)")
            return
        code, res = run_json(cmd)
        if res.get("ok") is not False and not code:
            break
        err = res.get("error") or {}
        print(f"[LAUNCH-FAILED] {r.get('agent')}/{r.get('model')}: {err.get('code')} {err.get('message') or res}")
        if err.get("code") == "selector_not_found" or a.terminal:
            die(f"worker-start failed ({err.get('code')}); task left {t['status']} — check --worktree/--terminal")
        excluded.append(r["model"])
    else:
        die(f"worker-start failed for {', '.join(excluded)}; task left {t['status']}")
    w = res.get("result", res)
    with locked() as data:
        t = find(data, a.id)
        for k, v in (("dispatch", w.get("dispatchId")), ("terminal", w.get("terminal")), ("orcaTask", w.get("taskId")),
                     ("agent", r.get("agent")), ("model", r.get("model")), ("route", f"{rtype}:{r['candidate']}"),
                     ("spec", sent), ("worktree", a.worktree), ("baseSha", base), ("run", a.run)):
            if v:
                t[k] = v
        t.pop("question", None)
        log(t, "running", f"dispatched {w.get('dispatchId')} via route {rtype}:{r['candidate']}"
            + (f" (fails={a.fails})" if a.fails else "") + (f" after launch failures: {', '.join(excluded)}" if excluded else ""))
    print(line(t))
    print(f"[DISPATCH] {w.get('dispatchId')}  terminal={w.get('terminal')}  orca task={w.get('taskId')}")
    print("Now end your turn: Orca wakes you when a worker reports; then run tasks.py inbox.")


def orca_check(run=None):
    args = ["orca", "orchestration", "check", "--full", "--json"] + (["--run", run] if run else [])
    code, res = run_json(args)
    if res.get("ok") is False or code:
        die(f"check {run or '(bound Run)'}: {(res.get('error') or {}).get('message') or res}")
    return (res.get("result") or res).get("messages", [])


def payload_of(m):
    raw = m.get("payload") or {}
    try:
        return raw if isinstance(raw, dict) else json.loads(raw)
    except json.JSONDecodeError:
        return {}


def cmd_inbox(a):
    """One non-blocking, consuming check per Run; every message is applied to the board."""
    data = read(BOARD)
    runs = a.run or sorted({t["run"] for t in data["tasks"] if t.get("run") and t["status"] in OPEN}) or [None]
    msgs = [m for run in runs for m in orca_check(run)]
    if not msgs:
        print("[INBOX] empty — end your turn; Orca wakes you when a worker reports")
        return
    actions = []
    with locked() as data:
        by_dispatch = {t.get("dispatch"): t for t in data["tasks"] if t.get("dispatch")}
        for m in sorted(msgs, key=lambda m: m.get("created_at") or ""):
            p = payload_of(m)
            by_task = {x.get("orcaTask"): x for x in data["tasks"] if x.get("orcaTask")}
            text = f"{m.get('subject') or ''} {m.get('body') or ''}"
            t = by_dispatch.get(p.get("dispatchId") or m.get("dispatch_id")) or by_task.get(p.get("taskId") or m.get("task_id")) \
                or next((x for x in data["tasks"] if x["id"] == p.get("board")), None) \
                or next((by_dispatch[d] for d in re.findall(r"ctx_[0-9a-f]{12}", text) if d in by_dispatch), None) \
                or next((by_task[k] for k in re.findall(r"task_[0-9a-f]{12}", text) if k in by_task), None)
            if not t:
                tid = next((x["id"] for x in data["tasks"] if x.get("terminal") and x["terminal"] == (m.get("from_handle") or m.get("from"))), None)
                t = find(data, tid) if tid else None
            kind, subj, body = m.get("type"), m.get("subject") or "", (m.get("body") or "").strip()
            tag = t["id"] if t else "?"
            print(f"- {m.get('created_at', '')} {kind:<12} {tag:<6} {subj}")
            if body:
                print("  " + body[:600].replace("\n", "\n  "))
            if not t:
                actions.append(f"unmatched {kind} {m.get('id')}: read it with orca orchestration inbox --terminal run:<run>")
                continue
            if kind == "worker_done":
                ok = (p.get("outcome") or m.get("outcome")) == "succeeded"
                sha = p.get("sha") or (re.search(r"@ ([0-9a-f]{7,40})", subj) or [None, None])[1] \
                    or (re.search(r"\b([0-9a-f]{40})\b", body) or [None, None])[1]
                if sha:
                    t["sha"] = sha[:9]
                if t["status"] == "running":
                    log(t, "review" if ok else "failed", f"worker_done {p.get('outcome')}: {subj}")
                else:
                    t.setdefault("history", []).append({"at": now(), "status": t["status"], "note": f"worker_done {p.get('outcome')}: {subj}"})
                actions.append(f"{t['id']}: verify {t.get('sha') or 'the result'} (git -C <wt> log -1), then tasks.py done {t['id']} --sha … --evidence …"
                               if ok else f"{t['id']}: failed — triage (references/triage.md), reopen + dispatch a fixer or --fails 2")
            elif kind == "question":
                t["question"] = {"id": m.get("id"), "text": body or subj, "at": m.get("created_at")}
                t.setdefault("history", []).append({"at": now(), "status": t["status"], "note": f"QUESTION: {(body or subj)[:200]}"})
                actions.append(f"{t['id']}: answer with tasks.py reply {t['id']} \"<answer>\"")
            elif kind == "escalation":
                if t["status"] in ("running", "review"):
                    log(t, "blocked", f"ESCALATION: {subj} — {body[:200]}")
                actions.append(f"{t['id']}: blocked by escalation — act, then tasks.py reply/send {t['id']} …")
            else:
                t.setdefault("history", []).append({"at": now(), "status": t["status"], "note": f"{kind}: {subj}"[:300]})
            t["updated"] = now()
    for x in actions:
        print(f"[NEXT] {x}")


def cmd_reply(a):
    data = read(BOARD)
    t = find(data, a.id)
    q = t.get("question")
    if not q:
        die(f"{t['id']} has no open question (tasks.py send {t['id']} … to message it instead)")
    code, res = run_json(["orca", "orchestration", "reply", "--id", q["id"], "--body", a.body, "--json"])
    if res.get("ok") is False or code:
        die(f"reply failed: {(res.get('error') or {}).get('message') or res}")
    with locked() as data:
        t = find(data, a.id)
        t.pop("question", None)
        if t["status"] == "blocked":
            log(t, "running", f"answered: {a.body[:200]}")
        else:
            t.setdefault("history", []).append({"at": now(), "status": t["status"], "note": f"answered: {a.body[:200]}"})
            t["updated"] = now()
    print(f"[REPLIED] {t['id']}: {a.body[:120]}")


def cmd_send(a):
    data = read(BOARD)
    t = find(data, a.id)
    if not t.get("dispatch"):
        die(f"{t['id']} has no dispatch")
    code, res = run_json(["orca", "orchestration", "send", "--to", f"dispatch:{t['dispatch']}", "--subject", a.subject,
                          "--body", a.body, "--json"])
    if res.get("ok") is False or code:
        die(f"send failed: {(res.get('error') or {}).get('message') or res}")
    with locked() as data:
        t = find(data, a.id)
        if t["status"] == "blocked" and a.subject.upper().startswith("RESUME"):
            log(t, "running", f"sent {a.subject}: {a.body[:160]}")
        else:
            t.setdefault("history", []).append({"at": now(), "status": t["status"], "note": f"sent {a.subject}: {a.body[:160]}"})
            t["updated"] = now()
    print(f"[SENT] {a.subject} → {t['id']} ({t['dispatch']})")


def cmd_worktrees(_a):
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "worktrees.py"), "status"])


def plan_worktree(slug):
    """'path:<abs>' of the plan's open worktree, or None."""
    out = subprocess.run(["git", "-C", project.main_root(), "worktree", "list", "--porcelain"], capture_output=True, text=True).stdout
    path = None
    for l in out.splitlines():
        if l.startswith("worktree "):
            path = l[9:]
        elif l == f"branch refs/heads/plan/{slug}":
            return f"path:{path}"
    return None


def cmd_edit(a):
    with locked() as data:
        t = find(data, a.id)
        for k in ("title", "plan", "role", "size", "tier", "level", "agent", "model", "parent", "lead",
                  "dispatch", "terminal", "worktree", "agentId"):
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
        issues = conflicts(data, t) if t["status"] in OPEN else []
        if issues and not a.force:
            die("file ownership: " + "; ".join(issues) + " (nothing written; split the files or --force)")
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
    for k in ("tier", "level", "agent", "model", "route", "size", "parent", "lead", "worktree", "baseSha", "run", "dispatch",
              "orcaTask", "terminal", "agentId", "spec", "sha", "evidence", "actualFiles", "question"):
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


def orca_workers(runs):
    workers = {}
    for run in runs or [None]:
        args = ["orca", "orchestration", "worker-list", "--full", "--json"] + (["--run", run] if run else [])
        out = subprocess.run(args, capture_output=True, text=True).stdout
        body = "\n".join(l for l in out.splitlines() if not l.startswith('{"_keepalive"'))
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            die(f"worker-list {run or '(bound Run)'}: {out.strip()[-300:] or 'no output'}")
        if data.get("ok") is False:
            die(f"worker-list {run or '(bound Run)'}: {(data.get('error') or {}).get('message')}")
        workers.update({w.get("dispatchId"): w for w in (data.get("result") or data).get("workers", [])})
    return workers


def cmd_lease(a):
    if a.action == "show":
        leases = read(BOARD).get("leases", {})
        for name, l in leases.items():
            print(f"[LEASE] {name}  holder={l['holder']}  since={l['at']}  expires={l['expires']}"
                  + ("  (expired)" if l["expires"] < now() else ""))
        if not leases:
            print("- no lease held")
        return
    if not a.holder:
        die(f"lease {a.action} needs --holder <task id>")
    holder = find(read(BOARD), a.holder)["id"]
    with locked() as data:
        leases = data.setdefault("leases", {})
        cur = leases.get(a.resource)
        if a.action == "acquire":
            if cur and cur["holder"] != holder and cur["expires"] >= now():
                die(f"{a.resource} held by {cur['holder']} until {cur['expires']}; wait, or release it if that task is settled")
            until = datetime.fromtimestamp(datetime.now().timestamp() + a.ttl_min * 60).astimezone()
            leases[a.resource] = {"holder": holder, "at": now(), "expires": until.isoformat(timespec="seconds")}
            if cur and cur["holder"] != holder:
                print(f"[TAKEOVER] expired lease of {cur['holder']}")
            log_note = f"lease {a.resource} acquired until {leases[a.resource]['expires']}"
        else:
            if not cur:
                die(f"{a.resource} is not leased")
            if cur["holder"] != holder and not a.force:
                die(f"{a.resource} is held by {cur['holder']}, not {holder} (--force to release anyway)")
            del leases[a.resource]
            log_note = f"lease {a.resource} released"
        t = find(data, holder)
        t.setdefault("history", []).append({"at": now(), "status": t["status"], "note": log_note})
    print(f"[LEASE] {log_note} ({holder})")


def cmd_sync(a):
    runs = a.run or sorted({t["run"] for t in read(BOARD)["tasks"] if t.get("run") and t["status"] in {"running", "review"}}) or None
    workers = orca_workers(runs)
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
    s.add_argument("--plan", required=True)
    s.add_argument("--executor", choices=["orca", "subagent", "lead"], default="orca")
    for k in ("files", "deps", "agent", "model", "parent", "lead", "note"):
        s.add_argument(f"--{k}")
    s.add_argument("--size", choices=["small", "long"])
    s.add_argument("--tier", choices=TIERS)
    s.add_argument("--level", choices=LEVELS)
    s.add_argument("--force", action="store_true")
    for verb in MOVES:
        s = sub.add_parser(verb)
        s.add_argument("id")
        s.add_argument("--note")
        if verb == "start":
            for k in ("dispatch", "terminal", "worktree", "agent-id", "agent", "model"):
                s.add_argument(f"--{k}")
            s.add_argument("--force", action="store_true")
        if verb in ("review", "done"):
            s.add_argument("--sha")
            s.add_argument("--evidence")
            s.add_argument("--actual-files", type=int)
    s = sub.add_parser("dispatch")
    s.add_argument("id")
    s.add_argument("--spec-file", required=True)
    s.add_argument("--worktree", help="default: the plan's worktree (plan-wt.sh open), else the main checkout; "
                   "or path:<abs>, new-child")
    s.add_argument("--role", help="routing role override (default: the task's role)")
    s.add_argument("--fails", type=int, default=0)
    s.add_argument("--terminal")
    s.add_argument("--prefer", help="agent:model@effort or model id from routing.json to try first (only when the user names it)")
    s.add_argument("--run")
    s.add_argument("--keep-open", action="store_true")
    s.add_argument("--dry-run", action="store_true")
    s.add_argument("--force", action="store_true")
    sub.add_parser("worktrees")
    s = sub.add_parser("inbox")
    s.add_argument("--run", action="append")
    s = sub.add_parser("reply")
    s.add_argument("id")
    s.add_argument("body")
    s = sub.add_parser("send")
    s.add_argument("id")
    s.add_argument("--subject", required=True)
    s.add_argument("--body", required=True)
    s = sub.add_parser("edit")
    s.add_argument("id")
    for k in ("title", "plan", "role", "size", "agent", "model", "parent", "lead", "files", "deps", "note",
              "dispatch", "terminal", "worktree", "agent-id"):
        s.add_argument(f"--{k}")
    s.add_argument("--tier", choices=TIERS + [""])
    s.add_argument("--level", choices=LEVELS + [""])
    s.add_argument("--force", action="store_true")
    s = sub.add_parser("lease")
    s.add_argument("action", choices=["acquire", "release", "show"])
    s.add_argument("resource", nargs="?", default=project.get(PROFILE, "test.exclusive") or "test")
    s.add_argument("--holder")
    s.add_argument("--ttl-min", type=int, default=90)
    s.add_argument("--force", action="store_true")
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
    s.add_argument("--run", action="append")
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
