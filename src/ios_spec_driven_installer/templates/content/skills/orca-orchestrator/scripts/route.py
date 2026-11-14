#!/usr/bin/env python3
"""Pick the agent, model and effort for a role from references/routing.json (v3) and print the dispatch.

  route.py <role> [--worktree <selector>] [--fails N] [--level L1..L4] [--spec-file <path>] [--task-title <text>]
                  [--terminal <handle>] [--prefer <agent:model@effort | model id>] [--exclude <model id,…>] [--json]
  route.py --list                 roles and their candidates
  route.py --check [--live]       validate routing.json; --live refreshes the omp/opencode catalogs first

routing.json v3: {"version": 3, "deny": [globs], "roles": {<role>: {"runs"?: "lead"|"subagent",
  "use": [cand…], "fallback": [cand…], "escalate"?: [cand… | "orchestrator"]}}}
A candidate is "agent:model@effort". The agent rules are fixed facts of Orca 1.4.246 (probed 2026-11-02):
  claude    effort low|medium|high → --effort; model ids claude-<family>-<n>-<n> (no catalog)
  omp       effort = one of the model's thinking levels in `omp models --json` → sent as --model <id>:<level>
            (Orca rejects --effort for omp); a model with no thinking levels takes no @effort
  opencode  no @effort: Orca rejects --effort and ignores #variant; --model only in an existing worktree (not new-child)

Validation runs before every routing; any error refuses every dispatch until routing.json is fixed:
unknown agent; model missing from its agent's catalog (cached 6 h in <plansDir>/.routing-cache.json); an effort the
agent or model cannot take; one model with two efforts; a model matching "deny"; a role without "use" or "fallback";
a subagent role with a non-claude candidate.

Choice order: --prefer → use → fallback; with --fails >= 2: escalate → use → fallback. "orchestrator" in a list means
stop delegating (the lead takes over). A candidate is skipped with its reason when it is in --exclude (tasks.py
dispatch excludes a model whose launch failed), its CLI catalog cannot be read, or a rule forbids it (opencode in
new-child). --terminal reuses a live worker: it keeps its model, so no --model/--effort is passed.
Read-only: prints a command, never runs it. Exit 1 on config error or no candidate, 2 on an unsliced L4.
"""
import argparse
import fnmatch
import json
import os
import re
import shlex
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import project  # noqa: E402

ROUTING = os.environ.get("ROUTING_FILE") or os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "references", "routing.json")
CACHE_TTL = 6 * 3600
LEAD = "orchestrator"

AGENTS = {
    "claude":   {"effort": "flag",   "catalog": None,                "newChild": True},
    "omp":      {"effort": "suffix", "catalog": "omp models --json", "newChild": True},
    "opencode": {"effort": None,     "catalog": "opencode models",   "newChild": False},
    "codex":    {"effort": None,     "catalog": None,                "newChild": True},
}
CLAUDE_EFFORTS = ("low", "medium", "high")
CLAUDE_ID = re.compile(r"^claude-(opus|sonnet|haiku|fable)-\d+-\d+$")


def load():
    with open(ROUTING, encoding="utf-8") as f:
        return json.load(f)


def parse(c):
    """'agent:model@effort' → dict; 'orchestrator' → {'lead': True}; else {'bad': reason}."""
    if c == LEAD:
        return {"lead": True, "text": c}
    if not isinstance(c, str) or ":" not in c:
        return {"bad": f"{c!r} is not agent:model@effort", "text": str(c)}
    agent, rest = c.split(":", 1)
    model, _, effort = rest.partition("@")
    return {"agent": agent, "model": model, "effort": effort or None, "text": c}


def candidates(role):
    for key in ("use", "fallback", "escalate"):
        for c in role.get(key, []):
            yield key, parse(c)


def cache_path():
    return os.path.join(project.plans_dir(), ".routing-cache.json")


def fetch_catalog(agent, cmd):
    """Return ({model id: [thinking levels]}, None) or (None, reason)."""
    try:
        out = subprocess.run(shlex.split(cmd), capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, f"{cmd}: {e}"
    if out.returncode:
        return None, f"{cmd}: exit {out.returncode}"
    if agent == "omp":
        try:
            items = json.loads(out.stdout).get("models", [])
        except json.JSONDecodeError:
            return None, f"{cmd}: not JSON"
        return {f"{m.get('provider')}/{m.get('id')}": list(m.get("thinking") or []) for m in items}, None
    return {l.strip(): [] for l in out.stdout.splitlines() if "/" in l and " " not in l.strip()}, None


def catalogs(refresh=False):
    try:
        with open(cache_path(), encoding="utf-8") as f:
            cache = json.load(f)
    except (OSError, json.JSONDecodeError):
        cache = {}
    out, changed = {}, False
    for name, rule in AGENTS.items():
        cmd = rule["catalog"]
        if not cmd:
            continue
        hit = cache.get(name)
        if hit and not refresh and time.time() - hit["at"] < CACHE_TTL and hit.get("cmd") == cmd \
                and isinstance(hit.get("models"), dict):
            out[name] = (hit["models"], hit.get("error"))
            continue
        models, err = fetch_catalog(name, cmd)
        out[name] = (models, err)
        cache[name] = {"at": time.time(), "cmd": cmd, "models": models or {}, "error": err}
        changed = True
    if changed:
        with open(cache_path(), "w", encoding="utf-8") as f:
            json.dump(cache, f, indent=1)
    return out


def errors(cfg, cats):
    errs = []
    if cfg.get("version") != 3:
        errs.append("version must be 3")
    deny = cfg.get("deny", [])
    roles = cfg.get("roles") or {}
    if not roles:
        errs.append("no roles")
    effort_of = {}
    for rname, r in roles.items():
        where = f"role {rname}"
        if r.get("runs") not in (None, "lead", "subagent"):
            errs.append(f"{where}: runs must be lead or subagent, not {r.get('runs')!r}")
        for key in ("use", "fallback"):
            if not r.get(key):
                errs.append(f"{where}: {key} must list at least one candidate")
        for key, c in candidates(r):
            at = f"{where}.{key} {c['text']!r}"
            if c.get("bad"):
                errs.append(f"{at}: {c['bad']}")
                continue
            if c.get("lead"):
                if key == "use":
                    errs.append(f"{at}: 'orchestrator' only in fallback or escalate")
                continue
            agent, model, effort = c["agent"], c["model"], c["effort"]
            if agent not in AGENTS:
                errs.append(f"{at}: unknown agent {agent!r} (one of {', '.join(AGENTS)})")
                continue
            if any(fnmatch.fnmatch(model, g) for g in deny):
                errs.append(f"{at}: model matches deny {deny}")
            if r.get("runs") == "subagent" and agent != "claude":
                errs.append(f"{at}: a subagent role takes claude models only")
            prev = effort_of.setdefault((agent, model), effort)
            if prev != effort:
                errs.append(f"{at}: {agent}:{model} already used with @{prev}; one model keeps one effort")
            rule = AGENTS[agent]
            if agent == "claude":
                if not CLAUDE_ID.match(model):
                    errs.append(f"{at}: {model!r} is not a claude model id (claude-opus|sonnet|haiku|fable-<n>-<n>)")
                if effort and effort not in CLAUDE_EFFORTS:
                    errs.append(f"{at}: claude effort must be one of {CLAUDE_EFFORTS}")
                continue
            if effort and not rule["effort"]:
                errs.append(f"{at}: {agent} takes no @effort (Orca rejects --effort and ignores #variant)")
            models, _ = cats.get(agent, (None, None))
            if models is None:
                continue  # unreadable catalog: reported per candidate at routing time
            if model not in models:
                errs.append(f"{at}: {model!r} is not in {agent}'s catalog ({rule['catalog']})")
            elif effort and rule["effort"] and not models[model]:
                errs.append(f"{at}: {model} has no thinking levels; drop @{effort}")
            elif effort and rule["effort"] and effort not in models[model]:
                errs.append(f"{at}: {model} takes thinking levels {models[model]}, not {effort!r}")
    return errs


def chain(role, a):
    out = list(role["use"]) + list(role.get("fallback", []))
    if a.fails >= 2:
        out = list(role.get("escalate", [])) + out
    if a.prefer:
        out = [a.prefer] + out
    seen, uniq = set(), []
    for c in out:
        if c not in seen:
            seen.add(c)
            uniq.append(c)
    return [parse(c) for c in uniq]


def resolve(cats, c, role, a):
    if c.get("lead"):
        return "LEAD", "stop delegating: read the failure and the diff yourself, or ask the user"
    agent, model = c["agent"], c["model"]
    if model in a.exclude or c["text"] in a.exclude:
        return None, f"[EXCLUDED] {c['text']} (launch failed earlier)"
    models, err = cats.get(agent, (None, None))
    if models is None and err:
        return None, f"[UNAVAILABLE] {agent} catalog could not be read ({err})"
    if role.get("runs") == "subagent":
        return "SUBAGENT", c
    if a.terminal:
        return "REUSE", c
    if a.worktree == "new-child" and not AGENTS[agent]["newChild"]:
        return None, f"[RULE] {agent} takes --model only in an existing worktree, not new-child ({c['text']})"
    return "WORKER", c


def launch_args(c):
    """Orca flags for agent/model/effort, per agent rule."""
    rule = AGENTS[c["agent"]]["effort"]
    if c["effort"] and rule == "suffix":
        return ["--agent", c["agent"], "--model", f"{c['model']}:{c['effort']}"]
    out = ["--agent", c["agent"], "--model", c["model"]]
    return out + (["--effort", c["effort"]] if c["effort"] and rule == "flag" else [])


def command(kind, c, a):
    parts = ["orca", "orchestration", "worker-start"]
    parts += ["--terminal", a.terminal] if kind == "REUSE" else launch_args(c)
    parts += ["--worktree", a.worktree] + (["--task-title", a.task_title] if a.task_title else [])
    parts += ["--spec-file", a.spec_file or "<spec.md>", "--json"]
    return " ".join(p_ if p_.startswith("<") else shlex.quote(p_) for p_ in parts)


def find_prefer(cfg, text):
    """Accept a full candidate string or a bare model id that some role lists."""
    allc = {c["text"]: c for r in cfg["roles"].values() for _, c in candidates(r) if not c.get("lead")}
    if text in allc:
        return text
    hits = sorted({t for t, c in allc.items() if c.get("model") == text})
    return hits[0] if len(hits) == 1 else None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("role", nargs="?")
    p.add_argument("--list", action="store_true")
    p.add_argument("--check", action="store_true")
    p.add_argument("--live", action="store_true")
    p.add_argument("--worktree", default="current")
    p.add_argument("--fails", type=int, default=0)
    p.add_argument("--level", choices=["L1", "L2", "L3", "L4"])
    p.add_argument("--spec-file")
    p.add_argument("--task-title")
    p.add_argument("--terminal")
    p.add_argument("--prefer")
    p.add_argument("--exclude", default="")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    a.exclude = {x.strip() for x in a.exclude.split(",") if x.strip()}
    cfg = load()
    cats = catalogs(refresh=a.check and a.live)
    errs = errors(cfg, cats)

    if a.check:
        for name, (models, err) in cats.items():
            print(f"[CATALOG] {name}: " + (f"{len(models)} models" if models is not None else f"unreadable ({err})"))
        for e in errs:
            print(f"[ERROR] {e}")
        print("[OK] routing.json is valid" if not errs else f"[INVALID] {len(errs)} error(s): nothing will be routed")
        sys.exit(1 if errs else 0)
    if errs:
        msg = f"routing.json is invalid ({len(errs)} error(s)): " + "; ".join(errs) + " — fix it, then route.py --check --live"
        print(json.dumps({"kind": "ERROR", "detail": msg}) if a.json else f"[ERROR] {msg}")
        sys.exit(1)
    if a.list or not a.role:
        for name, r in cfg["roles"].items():
            head = f"[{r['runs']}] " if r.get("runs") else ""
            print(f"{name:<13} {head}{' → '.join(r['use'])}  | fallback: {', '.join(r['fallback'])}"
                  f"  | escalate: {', '.join(r.get('escalate', [])) or '-'}")
        return
    role = cfg["roles"].get(a.role)
    if not role:
        print(f"[ERROR] unknown role {a.role!r}; one of: {', '.join(cfg['roles'])}")
        sys.exit(1)
    if role.get("runs") == "lead":
        print(f"[ERROR] {a.role} runs as the lead session; it is never dispatched")
        sys.exit(1)
    if a.prefer:
        full = find_prefer(cfg, a.prefer)
        if not full:
            print(f"[ERROR] --prefer {a.prefer!r} matches no single candidate in routing.json")
            sys.exit(1)
        a.prefer = full
    if a.level == "L4":
        print("[L4] unsliced L4 work: run q-plan L4 (plan file + skeleton), then dispatch its slices as L3 tasks; ambiguous → ask first. No dispatch")
        sys.exit(2)

    primary = set(role["use"]) | ({a.prefer} if a.prefer else set()) | (set(role.get("escalate", [])) if a.fails >= 2 else set())
    out = {"role": a.role, "escalated": a.fails >= 2, "skipped": []}
    for c in chain(role, a):
        kind, payload = resolve(cats, c, role, a)
        if kind is None:
            out["skipped"].append(payload)
            continue
        out.update(kind=kind, candidate=c["text"], fallback=c["text"] not in primary)
        if kind in ("WORKER", "REUSE"):
            out.update(agent=c["agent"], model=c["model"], effort=c["effort"], command=command(kind, c, a))
            if kind == "REUSE":
                out["warning"] = f"--terminal keeps the worker's current model; {c['text']} is not applied"
        elif kind == "SUBAGENT":
            out.update(agent="claude", model=c["model"], effort=c["effort"], detail=f"Agent tool with model {c['model']}")
        else:
            out["detail"] = payload
        break
    else:
        out.update(kind="ERROR", detail=f"no usable candidate for {a.role!r}: " + "; ".join(out["skipped"]))
    if a.json:
        print(json.dumps(out, ensure_ascii=False))
    else:
        for s in out["skipped"]:
            print(s)
        if out["escalated"]:
            print(f"[ESCALATE] {a.fails} failed rounds: escalate list first")
        print(f"[{out['kind']}] {a.role} → {out.get('candidate', '-')}" + ("  [fallback]" if out.get("fallback") else ""))
        if out.get("warning"):
            print(f"[WARN] {out['warning']}")
        print(out.get("command") or out.get("detail"))
    sys.exit(1 if out["kind"] == "ERROR" else 0)


if __name__ == "__main__":
    main()
