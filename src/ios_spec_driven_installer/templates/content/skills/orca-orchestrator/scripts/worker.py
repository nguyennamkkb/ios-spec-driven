#!/usr/bin/env python3
"""Worker-side reporting: the only way a dispatched worker talks to its lead. Every call also updates the task board,
so the dashboard shows the whole lifecycle. Run it from your worktree; <T-id> is your board task (given in your spec).

  worker.py <T-id> status "<one line>"                 progress note (start, milestones; not right before done)
  worker.py <T-id> ask "<question>"                    question to the lead; then END YOUR TURN — Orca wakes you with the
                                                       answer as mail; read it with `worker.py <T-id> inbox`
  worker.py <T-id> escalate "<reason>" [--body TEXT]   blocked: the lead must act before you can continue
  worker.py <T-id> inbox                               read your mail (answers, PAUSE / RESUME / REBASE / ABORT); never waits
  worker.py <T-id> done --outcome succeeded|failed --summary "<what you did, snags>" [--no-commit] [--force]
                                                       exactly once, last. succeeded: checks that you committed since dispatch,
                                                       that the commit touches only your task's files and that none of them
                                                       is left uncommitted; then sends worker_done with the sha and moves
                                                       the task to review. --no-commit for read-only tasks.

Never call `orca orchestration` yourself; never wait or poll for mail — end your turn and Orca wakes you.
"""
import argparse
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tasks  # noqa: E402


def die(msg):
    print(f"[ERROR] {msg}")
    sys.exit(1)


def git(*args):
    out = subprocess.run(["git", *args], capture_output=True, text=True)
    if out.returncode:
        die(f"git {' '.join(args)}: {out.stderr.strip()}")
    return out.stdout.strip()


def orca(args):
    code, res = tasks.run_json(["orca", "orchestration", *args, "--json"])
    if res.get("ok") is False or code:
        die(f"orca {args[0]}: {(res.get('error') or {}).get('message') or res}")
    return res.get("result", res)


def load_task(tid):
    t = tasks.find(tasks.read(tasks.BOARD), tid)
    if t.get("executor") != "orca" or not t.get("dispatch"):
        die(f"{t['id']} is not a dispatched Orca task")
    return t


def ids(t):
    sender = os.environ.get("ORCA_TERMINAL_HANDLE") or t.get("terminal")
    if not sender:
        die("no terminal handle (ORCA_TERMINAL_HANDLE unset and none on the task)")
    out = ["--from", sender, "--dispatch-id", t["dispatch"]]
    return out + (["--task-id", t["orcaTask"]] if t.get("orcaTask") else [])


def note(tid, text):
    with tasks.locked() as data:
        t = tasks.find(data, tid)
        t.setdefault("history", []).append({"at": tasks.now(), "status": t["status"], "note": text})
        t["updated"] = tasks.now()


def send(t, kind, subject, body, extra=None):
    return orca(["send", *ids(t), "--type", kind, "--subject", f"{t['id']} {subject}", "--body", body, *(extra or [])])


def cmd_status(t, a):
    send(t, "status", a.text[:80], a.text)
    note(t["id"], f"status: {a.text}")
    print(f"[STATUS] sent for {t['id']}")


def cmd_ask(t, a):
    res = orca(["ask", "--from", ids(t)[1], "--question", f"[{t['id']}] {a.text}"])
    note(t["id"], f"asked: {a.text}")
    print(f"[ASKED] {res.get('messageId') or res.get('id') or ''}")
    print("Now END YOUR TURN. Orca wakes you with the answer as mail; then run: worker.py " + t["id"] + " inbox")


def cmd_escalate(t, a):
    send(t, "escalation", f"Blocked: {a.text[:70]}", a.body or a.text)
    note(t["id"], f"escalated: {a.text}")
    print(f"[ESCALATED] {t['id']}: end your turn; the lead answers by mail")


def cmd_inbox(t, _):
    res = orca(["check", "--full"])
    msgs = res.get("messages", [])
    for m in msgs:
        print(f"- {m.get('type')} from {m.get('from_handle') or m.get('from')}: {m.get('subject')}\n  {m.get('body')}")
        subj = (m.get("subject") or "").upper()
        for word, todo in (("PAUSE", "commit WIP as 'wip: <slug> <what is half done>', then worker.py " + t["id"] + " ask \"Paused at <step>, waiting\" and end your turn"),
                           ("REBASE", "git rebase <ref> named in the message, check, continue"),
                           ("ABORT", "worker.py " + t["id"] + " done --outcome failed --summary \"aborted: <reason>\"")):
            if subj.startswith(word):
                print(f"  → {todo}")
    if msgs:
        note(t["id"], "inbox: " + "; ".join(f"{m.get('type')} {m.get('subject')}" for m in msgs)[:300])
    print(f"[INBOX] {len(msgs)} message(s)")


def cmd_done(t, a):
    if t["status"] != "running":
        die(f"{t['id']} is {t['status']}; done is sent once, while the task is running")
    sha, files = None, []
    if a.outcome == "succeeded" and not a.no_commit:
        head = git("rev-parse", "HEAD")
        base = t.get("baseSha")
        if base and head == base:
            die(f"no commit since dispatch (HEAD is still {base[:9]}); commit your files first")
        owned = set(t.get("files") or [])
        commits = git("rev-list", "--reverse", f"{base}..{head}").split() if base else [head]
        mine, touched, outside = [], set(), set()
        for c in commits:
            cf = set(git("show", "--name-only", "--format=", c).split())
            if not owned or cf & owned:
                mine.append(c)
                touched |= cf
                outside |= cf - owned if owned else set()
        if not mine:
            die(f"no commit touching your files since dispatch (HEAD {head[:9]}); commit your files first")
        sha = mine[-1]
        files = sorted(touched)
        outside = sorted(outside)
        if outside and not a.force:
            die(f"commit touches files outside {t['id']}: {', '.join(outside)} (revert them, or ask the lead)")
        dirty = [l[3:] for l in git("status", "--porcelain").splitlines() if l[3:] in owned]
        if dirty and not a.force:
            die(f"uncommitted changes in your files: {', '.join(dirty)}; commit them first")
    # Orca refuses --payload together with the structured flags; the sha travels in the subject ("@ <sha>")
    send(t, "worker_done", f"{a.outcome}" + (f" @ {sha}" if sha else ""), a.summary,
         ["--outcome", a.outcome, "--files-modified", ",".join(files) or "none"])
    with tasks.locked() as data:
        task = tasks.find(data, t["id"])
        if a.outcome == "succeeded":
            if sha:
                task["sha"] = sha[:9]
            task["actualFiles"] = len(files)
            task["evidence"] = a.summary[:500]
            tasks.log(task, "review", f"worker_done succeeded{' @ ' + sha[:9] if sha else ''}: {a.summary[:200]}")
        else:
            tasks.log(task, "failed", f"worker_done failed: {a.summary[:200]}")
    print(f"[DONE] {t['id']} {a.outcome}" + (f" @ {sha[:9]}, {len(files)} file(s)" if sha else "") + " — end your turn")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("task")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("status", "ask"):
        sub.add_parser(name).add_argument("text")
    s = sub.add_parser("escalate")
    s.add_argument("text")
    s.add_argument("--body")
    sub.add_parser("inbox")
    s = sub.add_parser("done")
    s.add_argument("--outcome", choices=["succeeded", "failed"], required=True)
    s.add_argument("--summary", required=True)
    s.add_argument("--no-commit", action="store_true")
    s.add_argument("--force", action="store_true")
    a = p.parse_args()
    t = load_task(a.task)
    globals()[f"cmd_{a.cmd}"](t, a)


if __name__ == "__main__":
    main()
