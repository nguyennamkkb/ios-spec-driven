# COMMON BASELINE — All roles (Tier 0, always load)

> Orientation + shared rules. Every Peer reads this file first, then opens exactly 1 Tier-1 file for its role.

## 1. Mandate

- Working language: Markdown artifacts (`NNN-request`, `NNN-answer`, decision record, MEMORY).
- Every claim must trace to: file, line, command output, or answer-path. No verbal claims.
- Separate **Observed** (read/ran/seen) vs **Inferred** (reasoned, guessed). Never mix.

## 2. Core Knowledge (checklist)

- [ ] Read the assignment envelope correctly: `## Outcome` (objective / done-when / stop-when), `## Scope` (Owned / Excluded / lease), `## Verify` (required checks).
- [ ] Read `_state/MEMORY.md` + `context-compact.md` to avoid violating old constraints — ONCE per session; on later tasks run `state_fingerprint.sh` and re-read (tailing deltas) only on sha change.
- [ ] All timestamps are fresh UTC: `date -u +%Y-%m-%dT%H:%M:%SZ`. Never copy sample timestamps.
- [ ] All findings cited as `file:line` (e.g. `AudioEngine.swift:42`).
- [ ] Complete handback: Disposition (CONFIRM/PARTIAL/CHALLENGE/BLOCKED) + Scope + Changes/Findings + Verification + Residuals + Incidental + Sentinel (`TASK_COMPLETE` or `BLOCKED: <reason>`). Lane MICRO/NOTICE → use the minimal template (§4) and omit empty sections.

## 3. Method Steps

1. Identify Role/Disposition in the request → open exactly 1 Tier-1 file (scout/engineer/reviewer/designer).
2. Cross-check Owned scope vs MEMORY constraints before acting.
3. Work inside bounds; record evidence as you go (don't reconstruct it at the end).
4. Write the handback + `Knowledge used / discovered / proposal` section (per SKILL.md §5) — Lane MICRO/NOTICE: skip the Knowledge section unless knowledge changed the outcome (SPK-21).

## 4. Output Template (minimum)

```markdown
**Disposition:** CONFIRM | PARTIAL | CHALLENGE | BLOCKED
## Scope actually handled — <files/dirs touched or read>
## Changes or findings — <bullets + file:line>
## Verification and exact results — <real command + output>
## Residual risks / Unknowns — <what is unverified, who decides>
## Incidental discoveries — <seen out of scope, do NOT fix>
## Terminal sentinel — TASK_COMPLETE | BLOCKED: <reason>
```

**Lane MICRO / NOTICE minimum (≤15 lines, omit empty sections):**

```markdown
**Disposition:** CONFIRM | PARTIAL
## Applied — <path:line: old → new>   (pure deletion: `## Deleted — <path:range>`, grep <symbol> → 0)
## Build — <wrapper command → result> (NOTICE: `## Ran — <command> → exit <code>, <output>`)
## Terminal sentinel — TASK_COMPLETE | PARTIAL: needs STANDARD lane — <reason>
```

Finish with the one-command completion duty (state + Lead notification):
```bash
bash .agents/skills/slp-state/scripts/update_state.sh finish "$WORKER_NAME" "<NNN>" "<answer-path>" CONFIRM "<summary>"
```

## 5. Verification Bar

- Never report `done` via chat/`idle`. Only `TASK_COMPLETE` when artifacts + checks satisfy the request.
- Untouched layers stay `NOT TESTED` / `UNKNOWN` / `BLOCKED`. Never round up to PASS.
- `BLOCKED` / `CHALLENGE` / `DEPENDENCY_REQUEST` are valid handbacks, not failures.

## 6. Boundaries & Hard-Stops (override schedule pressure)

1. **Scope:** mutate only `Owned scope`. Out-of-scope bugs → Incidental, don't fix.
2. **Missing prerequisite / new dependency** → STOP, return `BLOCKED + DEPENDENCY_REQUEST`. Never guess a replacement contract.
3. **Error repeating ≥2 times with the same mechanism** → STOP, no hacky workarounds, report the missing capability.
4. **Missing tool** → fail closed `BLOCKED`. Never emulate via another shell/API.
5. **No-write lease** (scout/reviewer/designer) → never edit project files. Finding → report it, don't fix silently.
6. **External effects** (push/deploy/delete/spend/send message) → DENIED unless the lease says so. Violation = Human decision missing.

## 7. Common Failure Modes

- Fabricating a contract when the spec is vague → write UNKNOWN + ask Lead.
- Mixing inference into fact → label every inference `Inferred`.
- Stuffing full docs/baselines into request/answer → use path pointers only.
- Self-claiming expertise without evidence → propose with answer-path only; Lead decides promotion.
