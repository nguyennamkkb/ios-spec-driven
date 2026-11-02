#!/usr/bin/env python3
"""Orchestrator task board and dashboard for Paseo agent teams.

Board lives in .orchestrator/board.json (append --board to override).
Only this script writes it; it locks, validates transitions and writes atomically.
"""

import argparse
import fcntl
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone

STATUSES = ["todo", "running", "review", "done", "blocked", "failed"]
OPEN_STATUSES = {"todo", "running", "review", "blocked", "failed"}
ROLES = [
    "lead",
    "planner",
    "engineer",
    "tester",
    "fixer",
    "reviewer",
    "translator",
    "doc",
    "council",
]
SIZES = ["s0", "s1", "s2", "s3"]
EXECUTORS = ["lead", "subagent", "agent"]
SHARED_FILES = [
    "project.pbxproj",
    "AppContainer.swift",
    "AppRouter.swift",
    "RootView.swift",
    "Localizable.xcstrings",
]

LEDGER = ".orchestrator/board.json"


def now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def repo_root(start):
    path = os.path.abspath(start)
    while True:
        if os.path.exists(os.path.join(path, ".git")):
            return path
        parent = os.path.dirname(path)
        if parent == path:
            return os.path.abspath(start)
        path = parent


def board_path(args):
    if args.board:
        return os.path.abspath(args.board)
    return os.path.join(repo_root(os.getcwd()), LEDGER)


def empty_board():
    return {"version": 1, "next": 1, "tasks": [], "log": []}


def load(path):
    if not os.path.exists(path):
        return empty_board()
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    data.setdefault("tasks", [])
    data.setdefault("log", [])
    data.setdefault("next", 1)
    return data


HELD = {}


def lock_board(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    handle = open(path + ".lock", "w", encoding="utf-8")
    fcntl.flock(handle, fcntl.LOCK_EX)
    HELD[path] = handle
    return load(path)


def save(path, board):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as out:
        json.dump(board, out, indent=1, ensure_ascii=False)
        out.write("\n")
    os.replace(tmp, path)
    handle = HELD.pop(path, None)
    if handle is not None:
        fcntl.flock(handle, fcntl.LOCK_UN)
        handle.close()


def fail(message):
    sys.stderr.write("error: " + message + "\n")
    raise SystemExit(2)


def task_by_id(board, task_id):
    for task in board["tasks"]:
        if task["id"] == task_id:
            return task
    fail("unknown task " + task_id)


def normalise_files(value):
    if not value:
        return []
    return sorted({item.strip() for item in value.split(",") if item.strip()})


def assert_files_free(board, files, task_id=None):
    for task in board["tasks"]:
        if task["id"] == task_id or task["status"] not in OPEN_STATUSES:
            continue
        clash = sorted(set(files) & set(task.get("files", [])))
        if clash:
            fail(
                "file owned by open task %s (%s): %s"
                % (task["id"], task["title"], ", ".join(clash))
            )
    shared = [path for path in files if os.path.basename(path) in SHARED_FILES]
    if shared:
        fail("lead-owned shared file in a delegated task: " + ", ".join(shared))


def log(board, text):
    board["log"].insert(0, {"at": now(), "text": text})
    del board["log"][40:]


def transition(task, status, note=None, **fields):
    task.update(fields)
    task["status"] = status
    task["note"] = note
    task["updatedAt"] = now()
    task.setdefault("history", []).append({"at": task["updatedAt"], "status": status, "note": note})


def cmd_add(args):
    path = board_path(args)
    board = lock_board(path)
    files = normalise_files(args.files)
    if args.role not in ROLES:
        fail("role must be one of " + ", ".join(ROLES))
    if args.size not in SIZES:
        fail("size must be one of " + ", ".join(SIZES))
    if args.executor not in EXECUTORS:
        fail("executor must be one of " + ", ".join(EXECUTORS))
    for dep in normalise_files(args.deps):
        task_by_id(board, dep)
    if args.executor != "lead":
        assert_files_free(board, files)
    task_id = "T-%03d" % board["next"]
    board["next"] += 1
    board["tasks"].append(
        {
            "id": task_id,
            "title": args.title,
            "role": args.role,
            "executor": args.executor,
            "size": args.size,
            "plan": args.plan,
            "files": files,
            "deps": normalise_files(args.deps),
            "status": "todo",
            "agentId": None,
            "workspaceId": None,
            "branch": None,
            "sha": None,
            "evidence": None,
            "note": None,
            "createdAt": now(),
            "updatedAt": now(),
            "history": [{"at": now(), "status": "todo", "note": None}],
        }
    )
    log(board, "%s added: %s (%s/%s)" % (task_id, args.title, args.role, args.size))
    save(path, board)
    print(task_id)


def require_status(board, task, allowed, action):
    if task["status"] not in allowed:
        fail(
            "%s %s: cannot %s from status %s"
            % (task["id"], task["title"], action, task["status"])
        )


def cmd_start(args):
    path = board_path(args)
    board = lock_board(path)
    task = task_by_id(board, args.task)
    require_status(board, task, {"todo", "blocked", "failed"}, "start")
    open_deps = [
        dep
        for dep in task.get("deps", [])
        if task_by_id(board, dep)["status"] != "done"
    ]
    if open_deps:
        fail("dependency not done: " + ", ".join(open_deps))
    if task["executor"] != "lead" and not args.agent_id:
        fail("a delegated task needs --agent-id from create_agent")
    transition(
        task,
        "running",
        None,
        agentId=args.agent_id,
        workspaceId=args.workspace,
        branch=args.branch,
    )
    log(board, "%s started on %s" % (task["id"], args.agent_id or "lead"))
    save(path, board)
    print(task["id"] + " running")


def cmd_review(args):
    path = board_path(args)
    board = lock_board(path)
    task = task_by_id(board, args.task)
    require_status(board, task, {"running"}, "review")
    transition(task, "review", sha=args.sha)
    log(board, "%s in review at %s" % (task["id"], args.sha))
    save(path, board)
    print(task["id"] + " review")


def cmd_done(args):
    path = board_path(args)
    board = lock_board(path)
    task = task_by_id(board, args.task)
    require_status(board, task, {"running", "review"}, "done")
    if not args.sha or not re.fullmatch(r"[0-9a-f]{7,40}", args.sha or ""):
        fail("done needs --sha from git log -1 (7-40 hex)")
    if not args.evidence:
        fail('done needs --evidence, e.g. "[STATUS] SUCCESS 12 tests"')
    task.update(
        {
            "status": "done",
            "sha": args.sha,
            "evidence": args.evidence,
            "updatedAt": now(),
        }
    )
    task.setdefault("history", []).append(
        {"at": task["updatedAt"], "status": "done", "note": args.evidence}
    )
    log(board, "%s done at %s" % (task["id"], args.sha))
    save(path, board)
    print(task["id"] + " done")


def cmd_block(args):
    path = board_path(args)
    board = lock_board(path)
    task = task_by_id(board, args.task)
    require_status(board, task, {"todo", "running", "review"}, "block")
    transition(task, "blocked", args.note)
    log(board, "%s blocked: %s" % (task["id"], args.note))
    save(path, board)
    print(task["id"] + " blocked")


def cmd_fail(args):
    path = board_path(args)
    board = lock_board(path)
    task = task_by_id(board, args.task)
    require_status(board, task, {"todo", "running", "review"}, "fail")
    transition(task, "failed", args.note)
    log(board, "%s failed: %s" % (task["id"], args.note))
    save(path, board)
    print(task["id"] + " failed")


def cmd_cancel(args):
    path = board_path(args)
    board = lock_board(path)
    task = task_by_id(board, args.task)
    require_status(board, task, {"todo", "running", "review", "blocked", "failed"}, "cancel")
    transition(task, "cancelled", args.note)
    log(board, "%s cancelled: %s" % (task["id"], args.note or "-"))
    save(path, board)
    print(task["id"] + " cancelled")


def cmd_attach(args):
    path = board_path(args)
    board = lock_board(path)
    task = task_by_id(board, args.task)
    if args.agent_id:
        task["agentId"] = args.agent_id
    if args.workspace:
        task["workspaceId"] = args.workspace
    if args.branch:
        task["branch"] = args.branch
    if args.sha:
        task["sha"] = args.sha
    if args.evidence:
        task["evidence"] = args.evidence
    task["updatedAt"] = now()
    save(path, board)
    print(task["id"] + " updated")


def rows(board, plan=None, show_all=False):
    tasks = board["tasks"]
    if plan:
        tasks = [task for task in tasks if task["plan"] == plan]
    if not show_all:
        tasks = [task for task in tasks if task["status"] != "done"]
    return tasks


def cmd_list(args):
    board = load(board_path(args))
    for task in rows(board, args.plan, args.all):
        agent = task["agentId"][:8] if task["agentId"] else "-"
        print(
            "%-6s %-8s %-10s %-9s %-4s %-8s %s"
            % (
                task["id"],
                task["status"],
                task["role"],
                agent,
                task["size"],
                task["plan"] or "-",
                task["title"],
            )
        )


def cmd_next(args):
    board = load(board_path(args))
    ready = []
    for task in board["tasks"]:
        if task["status"] not in {"todo"}:
            continue
        if any(task_by_id(board, dep)["status"] != "done" for dep in task["deps"]):
            continue
        ready.append(task)
    for task in ready:
        print("%s %s (%s)" % (task["id"], task["title"], task["files"] or "-"))
    if not ready:
        print("nothing ready")


def paseo_json(arguments):
    binary = shutil.which("paseo") or "/Applications/Paseo.app/Contents/Resources/bin/paseo"
    if not os.path.exists(binary):
        return None
    try:
        raw = subprocess.run(
            [binary] + arguments + ["--json"],
            capture_output=True,
            text=True,
            timeout=25,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if raw.returncode != 0 or not raw.stdout.strip():
        return None
    try:
        data = json.loads(raw.stdout)
    except json.JSONDecodeError:
        return None
    return data if isinstance(data, list) else None


def live_state():
    return {
        "agents": paseo_json(["ls"]) or [],
        "workspaces": paseo_json(["workspace", "ls"]) or [],
        "permits": paseo_json(["permit", "ls"]) or [],
        "schedules": paseo_json(["schedule", "ls"]) or [],
    }


def lane_owner(board, role):
    for task in board["tasks"]:
        if task["status"] == "running" and task["role"] == role:
            return task
    return None


def dash_strings(board, state):
    agents = {item.get("id"): item for item in state["agents"]}
    plans = {}
    for task in board["tasks"]:
        plans.setdefault(task["plan"] or "-", []).append(task)
    out = []
    out.append("# Orchestrator board")
    out.append("")
    out.append("_%s_" % now())
    out.append("")
    out.append("## Plans")
    out.append("")
    out.append("| plan | tasks | done | state | branch | evidence |")
    out.append("|---|---|---|---|---|---|")
    for name, tasks in sorted(plans.items()):
        done = [task for task in tasks if task["status"] == "done"]
        open_tasks = [task for task in tasks if task["status"] != "done"]
        if any(task["status"] == "blocked" for task in open_tasks):
            state_name = "blocked"
        elif not open_tasks:
            state_name = "merged"
        elif any(task["status"] == "running" for task in open_tasks):
            state_name = "running"
        else:
            state_name = "open"
        branch = next((task["branch"] for task in tasks if task.get("branch")), "-")
        evidence = next(
            (task["evidence"] for task in reversed(tasks) if task.get("evidence")), "-"
        )
        out.append(
            "| %s | %d | %d | %s | %s | %s |"
            % (name, len(tasks), len(done), state_name, branch, evidence)
        )
    out.append("")
    out.append("## Agents")
    out.append("")
    out.append("| task | role | paseo status | provider | cwd | title |")
    out.append("|---|---|---|---|---|---|")
    known = set()
    for task in board["tasks"]:
        if not task["agentId"] or task["status"] == "done":
            continue
        known.add(task["agentId"])
        agent = agents.get(task["agentId"], {})
        out.append(
            "| %s | %s | %s | %s | %s | %s |"
            % (
                task["id"],
                task["role"],
                agent.get("status", "gone"),
                agent.get("provider", "-"),
                agent.get("cwd", "-"),
                task["title"],
            )
        )
    for agent in state["agents"]:
        if agent.get("id") in known or agent.get("status") in {"closed"}:
            continue
        out.append(
            "| - | - | %s | %s | %s | %s |"
            % (
                agent.get("status"),
                agent.get("provider"),
                agent.get("cwd"),
                agent.get("name"),
            )
        )
    out.append("")
    out.append("## Lanes")
    out.append("")
    tester = lane_owner(board, "tester")
    testers = [
        task
        for task in board["tasks"]
        if task["status"] == "running" and task["role"] == "tester"
    ]
    out.append(
        "- test lane: %s"
        % (
            ("%s %s" % (tester["id"], tester["title"]))
            if len(testers) == 1
            else (
                "%d testers running — lane broken" % len(testers)
                if len(testers) > 1
                else "free"
            )
        )
    )
    out.append(
        "- build/integration: %s"
        % (
            "tester holds the simulator; builds may run in parallel"
            if tester
            else "free"
        )
    )
    out.append("")
    out.append("## Board")
    out.append("")
    for status_name in ["todo", "running", "review", "blocked", "failed", "done", "cancelled"]:
        group = [task for task in board["tasks"] if task["status"] == status_name]
        if not group:
            continue
        out.append("**%s**" % status_name)
        for task in group:
            suffix = (" — " + task["note"]) if task.get("note") else ""
            out.append(
                "- %s %s `%s`%s" % (task["id"], task["title"], task["role"], suffix)
            )
        out.append("")
    blocked = [task for task in board["tasks"] if task["status"] in {"blocked", "failed"}]
    if blocked:
        out.append("## Needs a decision")
        out.append("")
        for task in blocked:
            out.append("- %s %s: %s" % (task["id"], task["title"], task["note"] or "-"))
        out.append("")
    if state["permits"]:
        out.append("## Pending approvals")
        out.append("")
        for permit in state["permits"]:
            out.append(
                "- %s %s (%s)"
                % (permit.get("id"), permit.get("name"), permit.get("agentShortId"))
            )
        out.append("")
    if state["schedules"]:
        out.append("## Schedules")
        out.append("")
        for schedule in state["schedules"]:
            out.append(
                "- %s %s %s"
                % (schedule.get("id"), schedule.get("name"), schedule.get("status"))
            )
        out.append("")
    live_workspaces = [
        workspace
        for workspace in state["workspaces"]
        if workspace.get("isolation") == "worktree" and not workspace.get("background")
    ]
    out.append("## Worktrees")
    out.append("")
    if live_workspaces:
        for workspace in live_workspaces:
            out.append(
                "- %s %s (%s)"
                % (
                    workspace.get("workspaceId"),
                    workspace.get("name") or "-",
                    workspace.get("cwd"),
                )
            )
    else:
        out.append("- none")
    out.append("")
    return "\n".join(out)


def cmd_dash(args):
    board = load(board_path(args))
    state = live_state()
    text = dash_strings(board, state)
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text)
    if args.html:
        with open(args.html, "w", encoding="utf-8") as handle:
            handle.write(render_html(board, state, args.template))


def template_path(override=None):
    if override:
        return override
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "..", "references", "dashboard.html")


def render_html(board, state, override=None):
    with open(template_path(override), "r", encoding="utf-8") as handle:
        template = handle.read()
    marker = '/*BOARD*/{"tasks": []}/*END*/'
    if marker not in template:
        fail("dashboard template has no /*BOARD*/ marker")
    payload = json.dumps(html_payload(board, state), ensure_ascii=False)
    return template.replace(marker, "/*BOARD*/" + payload.replace("</", "<\\/") + "/*END*/")


def html_payload(board, state):
    agents = {item.get("id"): item for item in state["agents"]}
    workspaces = {item.get("workspaceId"): item for item in state["workspaces"]}
    home = os.path.expanduser("~")
    root = repo_root(os.getcwd()).replace(home, "~", 1)

    def in_this_repo(item):
        cwd = item.get("cwd") or ""
        return cwd == root or cwd.startswith(root + os.sep)

    live = [
        item
        for item in state["agents"]
        if in_this_repo(item)
        or any(task.get("agentId") == item.get("id") for task in board["tasks"])
    ]
    tasks = []
    for task in board["tasks"]:
        agent = agents.get(task.get("agentId") or "") or {}
        workspace = workspaces.get(task.get("workspaceId") or "") or {}
        tasks.append(
            {
                "id": task["id"],
                "title": task["title"],
                "role": task["role"],
                "executor": task.get("executor") or "agent",
                "agent": agent.get("shortId")
                or (agent.get("provider") or "") 
                or (task.get("executor") or ""),
                "plan": task.get("plan") or "",
                "size": "long" if task.get("size") in {"s2", "s3"} else "small",
                "files": task.get("files") or [],
                "deps": task.get("deps") or [],
                "sha": task.get("sha") or "",
                "evidence": task.get("evidence") or "",
                "agentId": task.get("agentId") or "",
                "dispatch": task.get("agentId") or "",
                "worktree": workspace.get("cwd") or task.get("branch") or "",
                "status": task["status"],
                "note": task.get("note") or "",
                "created": task.get("createdAt"),
                "updated": task.get("updatedAt"),
                "history": task.get("history") or [],
            }
        )
    tester = lane_owner(board, "tester")
    return {
        "updated": now(),
        "tasks": tasks,
        "paseo": {
            "at": now(),
            "agents": [
                {
                    "id": item.get("id"),
                    "shortId": item.get("shortId"),
                    "title": item.get("name"),
                    "status": item.get("status"),
                    "provider": item.get("provider"),
                    "cwd": item.get("cwd"),
                    "task": next(
                        (
                            task["id"]
                            for task in board["tasks"]
                            if task.get("agentId") == item.get("id")
                            and task["status"] != "done"
                        ),
                        "",
                    ),
                }
                for item in live
            ],
            "worktrees": [
                item
                for item in state["workspaces"]
                if item.get("isolation") == "worktree" and not item.get("background")
            ],
            "permits": state["permits"],
            "lanes": {
                "test": ("%s %s" % (tester["id"], tester["title"])) if tester else "free",
                "integration": "free",
            },
        },
    }


def cmd_selftest(args):
    with tempfile.TemporaryDirectory() as tmp:
        board_file = os.path.join(tmp, "board.json")

        def run(*argv, expect=0):
            namespace = build_parser().parse_args(["--board", board_file] + list(argv))
            try:
                namespace.func(namespace)
            except SystemExit as error:
                got = error.code or 0
                assert got == expect, "expected %s got %s for %s" % (
                    expect,
                    got,
                    argv,
                )
                return
            assert expect == 0, "expected failure for " + " ".join(argv)

        run("add", "--title", "engineer: engine", "--role", "engineer", "--executor", "agent",
            "--plan", "p1", "--size", "s2", "--files", "Engine/A.swift,Engine/B.swift")
        run("add", "--title", "tester: verify", "--role", "tester", "--executor", "agent",
            "--plan", "p1", "--size", "s2", "--files", "Tests/C.swift", "--deps", "T-001")
        run("add", "--title", "clash", "--role", "engineer", "--executor", "agent",
            "--plan", "p1", "--size", "s1", "--files", "Engine/A.swift", expect=2)
        run("add", "--title", "shared", "--role", "engineer", "--executor", "agent",
            "--plan", "p1", "--size", "s1", "--files", "App.xcodeproj/project.pbxproj",
            expect=2)
        run("start", "T-002", "--agent-id", "a-2", expect=2)
        run("start", "T-001", "--agent-id", "a-1")
        run("done", "T-001", "--sha", "abc1234", expect=2)
        run("done", "T-001", "--sha", "abc1234", "--evidence", "[STATUS] SUCCESS 3 tests")
        run("start", "T-002", "--agent-id", "a-2")
        run("cancel", "T-002", "--note", "dropped")
        board = load(board_file)
        assert board["tasks"][1]["status"] == "cancelled", board["tasks"][1]
        run("start", "T-999", "--agent-id", "nope", expect=2)
        board = load(board_file)
        assert board["tasks"][0]["status"] == "done", board["tasks"][0]
        assert len(board["tasks"][0]["history"]) == 3, board["tasks"][0]["history"]
        empty_state = {"agents": [], "workspaces": [], "permits": [], "schedules": []}
        assert "Orchestrator board" in dash_strings(board, empty_state)
        page = render_html(board, empty_state)
        assert "T-001" in page and "renderPaseo" in page, "html dashboard missing task"
        assert "/*BOARD*/" in page and "/**/" not in page
    print("selftest ok")


def build_parser():
    parser = argparse.ArgumentParser(prog="board.py", description=__doc__)
    parser.add_argument("--board", help="board file (default .orchestrator/board.json)")
    subs = parser.add_subparsers(dest="command", required=True)

    add = subs.add_parser("add", help="add a task")
    add.add_argument("--title", required=True)
    add.add_argument("--role", required=True)
    add.add_argument("--executor", default="agent")
    add.add_argument("--size", default="s1")
    add.add_argument("--plan", default=None)
    add.add_argument("--files", default="")
    add.add_argument("--deps", default="")
    add.set_defaults(func=cmd_add)

    for name, func, help_text in [
        ("start", cmd_start, "mark running with the paseo agent id"),
        ("review", cmd_review, "worker reported done, not verified yet"),
        ("done", cmd_done, "verified: needs sha and evidence"),
        ("block", cmd_block, "waiting on a decision or another task"),
        ("fail", cmd_fail, "dispatch failed or dropped"),
        ("cancel", cmd_cancel, "drop the task, keep the record"),
    ]:
        sub = subs.add_parser(name, help=help_text)
        sub.add_argument("task")
        sub.add_argument("--note", default=None)
        sub.add_argument("--sha", default=None)
        sub.add_argument("--evidence", default=None)
        sub.add_argument("--agent-id", default=None)
        sub.add_argument("--workspace", default=None)
        sub.add_argument("--branch", default=None)
        sub.set_defaults(func=func)

    attach = subs.add_parser("attach", help="change agent/workspace/branch on a task")
    attach.add_argument("task")
    attach.add_argument("--agent-id", default=None)
    attach.add_argument("--workspace", default=None)
    attach.add_argument("--branch", default=None)
    attach.add_argument("--sha", default=None)
    attach.add_argument("--evidence", default=None)
    attach.set_defaults(func=cmd_attach)

    listing = subs.add_parser("list", help="tasks")
    listing.add_argument("--plan", default=None)
    listing.add_argument("--all", action="store_true")
    listing.set_defaults(func=cmd_list)

    nxt = subs.add_parser("next", help="todo tasks whose deps are done")
    nxt.set_defaults(func=cmd_next)

    dash = subs.add_parser("dash", help="markdown (terminal) + HTML dashboard")
    dash.add_argument("--out", default=None)
    dash.add_argument("--html", default=None)
    dash.add_argument("--template", default=None)
    dash.set_defaults(func=cmd_dash)

    selftest = subs.add_parser("selftest", help="assert the state machine")
    selftest.set_defaults(func=cmd_selftest)
    return parser


def main():
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
