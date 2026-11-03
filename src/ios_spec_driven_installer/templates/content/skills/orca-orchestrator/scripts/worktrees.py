#!/usr/bin/env python3
"""One git worktree per plan: worktree plan-<slug> on branch plan/<slug>, managed through Orca and tracked on the board.

  worktrees.py status                 every plan worktree and parked plan branch with its board state and next command
  worktrees.py open  <slug> [--base REF]
                                      new worktree; if plan/<slug> already exists (parked), reopen it on that branch
  worktrees.py park  <slug>           remove the worktree, keep the unmerged branch (work paused, nothing lost)
  worktrees.py close <slug>           remove the worktree and delete the branch; only when merged into main
  worktrees.py drop  <slug> --yes     remove the worktree and delete the branch even if unmerged (work discarded)
  worktrees.py tidy  [--dry-run]      safe clean-up only: idle terminals where no worker runs, EMPTY worktrees,
                                      merged plan branches without a worktree. Never merges, parks or drops work.
plan-wt.sh is a wrapper for this script.

States (status):
  ACTIVE   a worker is running on the plan            → wait for its report
  WAITING  open tasks, none running                   → dispatch, answer or review them
  READY    all tasks closed, commits ahead of main     → merge gate; merge if the user agreed, then close (or park)
  EMPTY    nothing ahead of main, clean, no open task  → tidy closes it
  DIRTY    uncommitted files and no open task          → inspect, commit or drop
  PARKED   branch without a worktree                   → open <slug> before dispatching its tasks
  MERGED   branch merged, no worktree                  → tidy deletes the branch
park/close/drop refuse while a task of the plan is running; park/close refuse a dirty worktree.
"""
import argparse
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import project  # noqa: E402
import tasks  # noqa: E402

PROFILE = tasks.PROFILE
MAIN = PROFILE["mainBranch"]
REPO = project.main_root()


def die(msg, code=1):
    print(f"[ERROR] {msg}")
    sys.exit(code)


def git(*args, cwd=None, check=False):
    out = subprocess.run(["git", "-C", cwd or REPO, *args], capture_output=True, text=True)
    if check and out.returncode:
        die(f"git {' '.join(args)}: {out.stderr.strip()}")
    return out.stdout.strip() if not out.returncode else ""


def orca(*args):
    return tasks.run_json(["orca", *args, "--json"])


def plan_worktrees():
    """{slug: path} for every worktree on a plan/<slug> branch."""
    out, path = {}, None
    for l in git("worktree", "list", "--porcelain").splitlines():
        if l.startswith("worktree "):
            path = l[9:]
        elif l.startswith("branch refs/heads/plan/"):
            out[l[len("branch refs/heads/plan/"):]] = path
    return out


def plan_branches():
    return [b[len("plan/"):] for b in git("for-each-ref", "--format=%(refname:short)", "refs/heads/plan/").split()]


def merged(slug):
    return subprocess.run(["git", "-C", REPO, "merge-base", "--is-ancestor", f"plan/{slug}", MAIN]).returncode == 0


def ahead_behind(slug):
    behind, ahead = (git("rev-list", "--left-right", "--count", f"{MAIN}...plan/{slug}").split() + ["?", "?"])[:2]
    return ahead, behind


def terminals():
    code, res = orca("terminal", "list")
    return (res.get("result") or {}).get("terminals", []) if not code else []


def plan_tasks(data, slug):
    ts = [t for t in data["tasks"] if t.get("plan") == slug]
    return ts, [t for t in ts if t["status"] in tasks.OPEN], [t for t in ts if t["status"] == "running"]


def close_terminals(path, only=None):
    if only is None:
        orca("terminal", "close", "--worktree", f"path:{path}", "--all")
        return
    for h in only:
        orca("terminal", "close", "--terminal", h)


def remove_worktree(path):
    close_terminals(path)
    code, res = orca("worktree", "rm", "--worktree", f"path:{path}", "--force")
    if code or res.get("ok") is False:
        die(f"orca worktree rm {path}: {(res.get('error') or {}).get('message') or res}")
    for _ in range(60):
        if not os.path.isdir(path):
            break
        time.sleep(3)
    if os.path.isdir(path):
        die(f"{path} is still being deleted; rerun the command later", 4)
    git("worktree", "prune")


def guard(slug, path, dirty_ok=False):
    data = tasks.read(tasks.BOARD)
    _, _, running = plan_tasks(data, slug)
    if running:
        die(f"plan {slug} has running tasks: {', '.join(t['id'] for t in running)} — wait for their reports")
    if path and not dirty_ok and git("status", "--porcelain", cwd=path):
        die(f"uncommitted changes in {path}; commit them, or drop the plan")


def state(slug, path, data, terms):
    ts, open_, running = plan_tasks(data, slug)
    ahead, behind = ahead_behind(slug)
    if not path:
        if merged(slug):
            return "MERGED", f"tidy deletes plan/{slug}", ahead, behind, ts, open_, []
        todo = (f"plan-wt.sh open {slug} before dispatching " + ", ".join(t["id"] for t in open_)) if open_ \
            else f"all tasks closed — merge gate (merge if the user agreed), or plan-wt.sh drop {slug} --yes"
        return "PARKED", todo, ahead, behind, ts, open_, []
    workers = {t.get("terminal") for t in open_ if t.get("terminal")}
    mine = [t for t in terms if t.get("worktreePath") == path]
    idle = [t["handle"] for t in mine if t["handle"] not in workers] if not running else []
    dirty = len(git("status", "--porcelain", cwd=path).splitlines())
    if running:
        return "ACTIVE", f"{len(running)} worker(s) running — wait for their reports", ahead, behind, ts, open_, idle
    if open_:
        return "WAITING", "open: " + ", ".join(f"{t['id']} {t['status']}" for t in open_), ahead, behind, ts, open_, idle
    if dirty:
        return "DIRTY", f"{dirty} uncommitted file(s), no open task — inspect, commit or drop", ahead, behind, ts, open_, idle
    if ahead == "0":
        return "EMPTY", f"nothing to merge — tidy closes it", ahead, behind, ts, open_, idle
    return "READY", f"merge gate; merge if the user agreed, then plan-wt.sh close {slug} (or park {slug})", ahead, behind, ts, open_, idle


def cmd_status(_a):
    data = tasks.read(tasks.BOARD)
    terms, wts = terminals(), plan_worktrees()
    slugs = sorted(set(wts) | set(plan_branches()))
    if not slugs:
        print("[WORKTREES] none")
        return
    print(f"[WORKTREES] {len(wts)} open / max {PROFILE['maxPlanWorktrees']}")
    for slug in slugs:
        st, todo, ahead, behind, ts, open_, idle = state(slug, wts.get(slug), data, terms)
        where = wts.get(slug) or "(no worktree)"
        print(f"[{st}] plan/{slug}  ahead {ahead} behind {behind}  tasks {len(ts) - len(open_)}/{len(ts)} closed"
              + (f"  idle terminals {len(idle)}" if idle else "") + f"  {where}")
        print(f"   → {todo}")
        if idle:
            print("   → idle: tidy closes " + " ".join(idle))


def cmd_open(a):
    wts = plan_worktrees()
    if a.slug in wts:
        print(f"[EXISTS] {wts[a.slug]}")
        return
    if len(wts) >= int(PROFILE["maxPlanWorktrees"]):
        die(f"{len(wts)} plan worktrees open (max {PROFILE['maxPlanWorktrees']}); park or close one first (plan-wt.sh status)", 5)
    branch = f"plan/{a.slug}"
    reopen = bool(git("rev-parse", "--verify", "--quiet", f"refs/heads/{branch}"))
    base = branch if reopen else (a.base or MAIN)
    want = git("rev-parse", base)
    if not want:
        die(f"unknown base {base}")
    code, res = orca("worktree", "create", "--name", f"plan-{a.slug}", "--branch", branch, "--base-branch", base,
                     "--repo", f"path:{REPO}", "--setup", "skip")
    if code or res.get("ok") is False:
        die(f"orca worktree create: {(res.get('error') or {}).get('message') or res}")
    path = plan_worktrees().get(a.slug)
    if not path:
        die(f"Orca created no worktree on {branch} (it may have named the branch differently); check orca worktree list")
    close_terminals(path)  # Orca opens an empty shell in every new worktree; workers get their own terminals
    head = git("rev-parse", "HEAD", cwd=path)
    if head != want:
        die(f"{path} is at {head[:9]}, expected {base} @ {want[:9]}")
    print(f"[{'REOPENED' if reopen else 'OPEN'}] {path}")
    print(f"[BRANCH] {branch} @ {head[:9]}" + ("" if reopen else f" from {base}"))


def cmd_park(a):
    path = plan_worktrees().get(a.slug) or die(f"no worktree on plan/{a.slug}")
    guard(a.slug, path)
    sha = git("rev-parse", f"plan/{a.slug}")
    remove_worktree(path)
    if not git("rev-parse", "--verify", "--quiet", f"refs/heads/plan/{a.slug}"):
        git("branch", f"plan/{a.slug}", sha, check=True)  # Orca removed the branch with the worktree: restore it
    print(f"[PARKED] plan/{a.slug} @ {sha[:9]} kept; reopen with plan-wt.sh open {a.slug}")


def cmd_close(a):
    path = plan_worktrees().get(a.slug)
    if not merged(a.slug):
        die(f"plan/{a.slug} is not merged into {MAIN}; merge it first, park it to keep it, or drop it --yes", 3)
    if path:
        guard(a.slug, path)
        remove_worktree(path)
    git("branch", "-D", f"plan/{a.slug}")
    print(f"[CLOSED] plan/{a.slug} (merged; worktree and branch removed)")


def cmd_drop(a):
    if not a.yes:
        die(f"drop discards plan/{a.slug}'s unmerged work; pass --yes when the user agreed")
    path = plan_worktrees().get(a.slug)
    guard(a.slug, path, dirty_ok=True)
    sha = git("rev-parse", f"plan/{a.slug}")
    if path:
        remove_worktree(path)
    git("branch", "-D", f"plan/{a.slug}")
    print(f"[DROPPED] plan/{a.slug} (was {sha[:9]}; git branch plan/{a.slug} {sha[:9]} restores it while the commit exists)")


def cmd_tidy(a):
    data = tasks.read(tasks.BOARD)
    terms, wts = terminals(), plan_worktrees()
    acted = 0
    for slug in sorted(set(wts) | set(plan_branches())):
        st, _, _, _, _, _, idle = state(slug, wts.get(slug), data, terms)
        if idle:
            print(f"[TIDY] plan/{slug}: close {len(idle)} idle terminal(s)")
            acted += 1
            if not a.dry_run:
                close_terminals(wts[slug], idle)
        if st == "EMPTY":
            print(f"[TIDY] plan/{slug}: EMPTY → remove worktree and branch")
            acted += 1
            if not a.dry_run:
                remove_worktree(wts[slug])
                git("branch", "-D", f"plan/{slug}")
        elif st == "MERGED":
            print(f"[TIDY] plan/{slug}: merged → delete branch")
            acted += 1
            if not a.dry_run:
                git("branch", "-D", f"plan/{slug}")
    print("[TIDY] nothing to do" if not acted else ("[DRY-RUN] nothing changed" if a.dry_run else "[TIDY] done"))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("status")
    s = sub.add_parser("open")
    s.add_argument("slug")
    s.add_argument("--base")
    for name in ("park", "close"):
        sub.add_parser(name).add_argument("slug")
    s = sub.add_parser("drop")
    s.add_argument("slug")
    s.add_argument("--yes", action="store_true")
    s = sub.add_parser("tidy")
    s.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    globals()[f"cmd_{a.cmd or 'status'}"](a)


if __name__ == "__main__":
    main()
