#!/usr/bin/env python3
"""Project profile: everything project-specific the orchestrator needs, in <main checkout>/.claude/orca-project.json.

  project.py init [--name N] [--force]   write a starter profile (detects the main branch), then edit it
  project.py check                       validate the profile, the plans dir and .gitignore; exit 1 on a hard error
  project.py show                        print the profile with defaults filled in
  project.py get <key>                   print one value (dotted keys: test.exclusive) for shell scripts

The skill stays generic; build/test commands, shared files, exclusive resources, the plans dir and the rules file
come from here. One profile per repository, committed with the repo.
"""
import json
import os
import subprocess
import sys

DEFAULTS = {
    "name": "",
    "mainBranch": "main",
    "plansDir": ".plans",
    "rulesFile": "CLAUDE.md",
    "planSkill": "q-plan",
    "roadmap": "",
    "changeRequests": "",
    "build": "",
    "test": {"command": "", "exclusive": "", "scope": ""},
    "leadFiles": [],
    "maxWorkers": 3,
    "maxPlanWorktrees": 3,
}
HELP = {
    "build": "command a worker runs from the worktree root to build (empty: no build step)",
    "test.command": "command the tester runs from the worktree root",
    "test.exclusive": "name of a resource only one test run may hold (simulator, device, db); empty = tests run in parallel",
    "test.scope": "optional command '<base> <head> --repo <wt>' printing the tests a diff reaches",
    "leadFiles": "path suffixes only the supervisor edits (wiring, routers, lockfiles, translations)",
}


def main_root():
    common = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                            capture_output=True, text=True).stdout.strip()
    return os.path.dirname(common) if common else os.getcwd()


def profile_path(root=None):
    return os.environ.get("ORCA_PROJECT") or os.path.join(root or main_root(), ".claude", "orca-project.json")


def merged(raw):
    out = json.loads(json.dumps(DEFAULTS))
    for k, v in raw.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k].update(v)
        else:
            out[k] = v
    return out


def load(required=False):
    path = profile_path()
    if not os.path.exists(path):
        if required:
            print(f"[NO-PROFILE] {path} missing; run project.py init and fill it in")
            sys.exit(1)
        return merged({})
    with open(path, encoding="utf-8") as f:
        return merged(json.load(f))


def plans_dir(profile=None):
    path = os.path.join(main_root(), (profile or load())["plansDir"])
    os.makedirs(path, exist_ok=True)
    return path


def plan_file(slug, profile=None):
    """The plan file for a slug: <plansDir>/<slug>.md or <plansDir>/<yyyyMMdd>-<slug>.md."""
    d = plans_dir(profile)
    hits = sorted(f for f in os.listdir(d) if f.endswith(".md") and (f == f"{slug}.md" or f.endswith(f"-{slug}.md")))
    return os.path.join(d, hits[-1]) if hits else None


def get(profile, key):
    v = profile
    for part in key.split("."):
        v = v.get(part, "") if isinstance(v, dict) else ""
    return v


def detect_main(root):
    out = subprocess.run(["git", "-C", root, "symbolic-ref", "--short", "refs/remotes/origin/HEAD"],
                         capture_output=True, text=True).stdout.strip()
    if out:
        return out.split("/", 1)[1]
    for b in ("main", "master"):
        if subprocess.run(["git", "-C", root, "rev-parse", "--verify", "--quiet", b], capture_output=True).returncode == 0:
            return b
    return "main"


def cmd_init(args):
    root = main_root()
    path = profile_path(root)
    if os.path.exists(path) and "--force" not in args:
        print(f"[EXISTS] {path} (--force to overwrite)")
        return
    prof = merged({"name": args[args.index("--name") + 1] if "--name" in args else os.path.basename(root),
                   "mainBranch": detect_main(root)})
    prof["_help"] = HELP
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(prof, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"[INIT] {path}\nFill in build, test.command, test.exclusive and leadFiles, then run project.py check.")


def cmd_check():
    root, errors, warns = main_root(), [], []
    path = profile_path(root)
    if not os.path.exists(path):
        print(f"[ERROR] no profile at {path}; run project.py init")
        sys.exit(1)
    p = load()
    if subprocess.run(["git", "-C", root, "rev-parse", "--verify", "--quiet", p["mainBranch"]],
                      capture_output=True).returncode != 0:
        errors.append(f"mainBranch {p['mainBranch']!r} does not exist")
    for key in ("build", "test.command"):
        if not get(p, key):
            warns.append(f"{key} is empty: workers get no {key.split('.')[0]} command")
    rules = os.path.join(root, p["rulesFile"]) if p["rulesFile"] else ""
    if rules and not os.path.exists(rules):
        warns.append(f"rulesFile {p['rulesFile']} not found")
    plans = os.path.join(root, p["plansDir"])
    ignored = subprocess.run(["git", "-C", root, "check-ignore", "-q", os.path.join(p["plansDir"], "tasks.json")]).returncode == 0
    if not ignored:
        print(f"[INFO] the board ({p['plansDir']}/tasks*.json, tasks*.html) is tracked by git; ignore its *.lock and .tasks-* temp files")
    print(f"[PROFILE] {path}")
    print(f"[PROJECT] {p['name'] or '-'}  main={p['mainBranch']}  plans={plans}  rules={p['rulesFile'] or '-'}")
    print(f"[BUILD] {p['build'] or '-'}")
    print(f"[TEST] {get(p, 'test.command') or '-'}  exclusive={get(p, 'test.exclusive') or 'none'}  scope={get(p, 'test.scope') or '-'}")
    print(f"[LEAD-FILES] {', '.join(p['leadFiles']) or '-'}")
    for w in warns:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[ERROR] {e}")
    sys.exit(1 if errors else 0)


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("init", "check", "show", "get"):
        print(__doc__)
        sys.exit(1)
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == "init":
        cmd_init(rest)
    elif cmd == "check":
        cmd_check()
    elif cmd == "show":
        print(json.dumps(load(), indent=2, ensure_ascii=False))
    else:
        v = get(load(), rest[0]) if rest else ""
        print(" ".join(v) if isinstance(v, list) else v)


if __name__ == "__main__":
    main()
