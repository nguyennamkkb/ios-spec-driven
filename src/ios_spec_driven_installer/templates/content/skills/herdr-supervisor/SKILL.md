---
name: herdr-supervisor
description: Act as a Supervisor to monitor Herdr peer execution in `herdr-context/` without implementing changes directly. Detect loops, scope drift, or unresolved blockers, and create an attention packet for Lead.
---

# SUPERVISOR: ATTENTION MANAGEMENT

## When to use
- You are invoked as a background or periodic check on active Herdr tasks.
- You want to audit `herdr-context/` to ensure no peer is stuck in an infinite loop, repeating failures, or mutating beyond its bounded scope.
- **DO NOT** use this to write or modify project source code.

---

## STEP 1 — Read State and Detect Anomalies

Read `status.json` and recent request/answer files in `herdr-context/`. Look for:

1. **Repeated Failures (Looping):** A peer returns `BLOCKED` or complains about the same missing tool/library > 2 times.
2. **Scope Collision:** Two different peers are assigned to modify the same file concurrently.
3. **Missing Human Decision:** A peer makes a fundamental architectural choice or attempts an external effect (push/deploy) without authorization.
4. **Stuck Task:** A task has been in `busy` state far longer than expected without yielding an answer or consultation request.

## STEP 2 — Formulate an Attention Packet

If an anomaly is detected, **do not attempt to fix the code or prompt the peer directly.**
Instead, create a file at `herdr-context/_attention/attention-packet-YYYY-MM-DD-HHMMSS.md` for Lead to read.

Use the exact Attention Packet format:

```markdown
# ATTENTION EVENT

**Project / Workspace:** <current workspace>
**Actor / Assignment:** <Which peer and task NNN>

**Observed event:** <Factual description of what happened, e.g., "Peer A retried the same npm install 3 times">
**Evidence pointer:** <File paths or logs showing the event>

**Why attention may matter:** <Impact, e.g., "Looping on dependency resolution without fixing package.json">
**What remains unknown:** <What we still don't know>

**Open question to Lead:** <Neutral question to prompt Lead, e.g., "Does this dependency conflict require a decision on version downgrade?">
**Smallest suggested action:** <Smallest step Lead can take to resolve>
**Human decision needed:** <yes/no>
```

## STEP 3 — Notify Lead (Lead)

After generating the attention packet, notify the `Lead` agent so they can read it.
Do not use `herdr-lead` for this. The attention packet itself is the payload. Just ping `Lead` with the path to the packet if your environment allows, or leave it in `Lead`'s inbox/queue.
