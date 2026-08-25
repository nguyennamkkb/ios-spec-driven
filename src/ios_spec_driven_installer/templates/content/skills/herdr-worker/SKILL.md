---
name: herdr-worker
description: Process a delegated task from `herdr-context/<my-name>/NNN-request-*.md` as a worker agent. Auto-detects own name (from subdirectory) and capability tier (herdr vs shell-only vs no-shell) to pick the right done signal. Produces a concise, evidence-rich answer file. Use when this agent is pinged to process a request file.
---

# PROCESS TASK FROM herdr-context REQUEST FILE

## When to use

- You receive a herdr ping / shell command / status change pointing to a request file in `herdr-context/<X>/NNN-request-*.md`.
- The instruction looks like: `"Read herdr-context/<X>/NNN-request-YYYY-MM-DD-<topic>.md, follow it..."`

---

## STEP 0 — Self-detect (BẮT BUỘC, làm đầu tiên)

### 0.1 Extract own name from the request path

The subdirectory IS your identity for this protocol. If you were told to read `herdr-context/<worker-id>/004-request-...md`, **you are `<worker-id>`**.

```bash
# Worker's name = the subdirectory in the request path
# Extract: sed or bash regex
WORKER_NAME=$(echo "<request-path>" | sed -E 's|herdr-context/([^/]+)/.*|\1|')
```

### 0.2 Detect capability tier

Run these probes:

```bash
command -v herdr 2>&1        # tier 1 requires herdr
herdr agent list 2>&1        # confirm we can list agents
which codex 2>&1             # tier 2 might use codex CLI
which pi 2>&1                # tier 2 might use pi
which claude 2>&1            # tier 2 might use claude
```

Determine tier:

| Conditions | Tier |
|---|---|
| `herdr` available + `herdr agent list` succeeds | 1 (herdr ping available) |
| `herdr` not available, but `touch`/`cat` work | 2 (file-based only) |
| No shell access at all | 3 (file API only) |

### 0.3 Read prior state and long-term memory (carried context)

If the worker has done tasks before, its `_state/` directory contains carry-forward knowledge (constraints, risks, questions, curated memory) that you should load BEFORE starting work:

```bash
STATE=herdr-context/$WORKER_NAME/_state/status.json
COMPACT=herdr-context/$WORKER_NAME/_state/context-compact.md
MEMORY=herdr-context/$WORKER_NAME/_state/MEMORY.md

# Load current state + constraints + risks + questions
[ -f "$STATE" ] && cat "$STATE"

# Read compact context for human-readable summary
[ -f "$COMPACT" ] && cat "$COMPACT"

# Read persistent long-term memory for domain knowledge, quirks & patterns
[ -f "$MEMORY" ] && cat "$MEMORY"
```

**Why:** past audits may have identified **constraints** (DO/DO NOT), **risks** that carry forward, **open questions** awaiting user, and **domain knowledge / codebase quirks** stored in `MEMORY.md`. Skipping this loses institutional knowledge.

If the files don't exist, treat as fresh worker — proceed without carry-over.

### 0.4 Read role and collaboration protocol

Read the shared role registry before work. The worker ID is dynamic; role is assigned by main and never inferred from the name, model, pane, or tier.

```bash
REGISTRY=herdr-context/_registry/workers.json
[ -f "$REGISTRY" ] && jq --arg w "$WORKER_NAME" '.workers[$w] // null' "$REGISTRY"
```

- If no registry entry exists, continue only with the current request; do not invent a role or route work yourself.
- Read `herdr-collaborate` when another worker's input may be needed.
- Direct-message a peer only for a low-impact factual clarification. For evidence, a decision, scope change, or child work, write a consultation request and notify main.
- When receiving a valid `[QUESTION]`, reply directly through its `Reply-to-name`, with `Reply-to-pane` fallback, before continuing work. Never leave a direct question unanswered while silently writing an answer artifact.
- Never assign work, change priority, change another worker's state, or edit overlapping files without main's explicit scope.
- For a blocking consultation, remain `busy` until main returns its answer path and you integrate or document a main-authorized cancellation.

### 0.5 Declare capabilities

Mental state to carry forward:

```
WORKER_NAME: <extracted from path>
TIER: <1|2|3>
REQUEST_DIR: herdr-context/<WORKER_NAME>/
ANSWER_PATH: herdr-context/<WORKER_NAME>/NNN-answer-YYYY-MM-DD-<topic>.md
STATE_PATH: herdr-context/<WORKER_NAME>/_state/status.json
COMPACT_PATH: herdr-context/<WORKER_NAME>/_state/context-compact.md
MEMORY_PATH: herdr-context/<WORKER_NAME>/_state/MEMORY.md
```

(Removed `READY_PATH` — superseded by `STATE_PATH`. See `herdr-state` skill.)

---

## STEP 1 — Read the request file fully

```bash
cat <REQUEST_DIR>/NNN-request-YYYY-MM-DD-<topic>.md
```

Do **not** skim. Note:
- `## Task` — the actual goal
- `## Input` — files to read, references to follow
- `## Expected output` — required sections in the answer
- `## Scope — DO and DO NOT` — guardrails
- `## Collaboration` — parent task, owner, task kind, role requested, and routing rationale when present

---

## STEP 2 — Plan before writing

Before touching code or files:

1. Identify the question being asked (not the surface request, the underlying intent).
2. Map inputs → approach → outputs.
3. Consult loaded prior state and `MEMORY.md` for known domain architecture, codebase quirks, or past pitfalls relevant to the task.
4. If the task is non-trivial (>2 files or unclear scope), quickly survey relevant code (`codegraph_explore` if available, otherwise `Grep`/`Read`).
5. If `## Scope — DO and DO NOT` exists, **respect it literally**.
6. If external input is needed, triage it with `herdr-collaborate`; do not turn a direct message into an undocumented dependency.
7. Do not draft a final answer while a blocking consultation is pending; wait for main to return its answer path.
8. If a direct reply is required, wait no more than 60 seconds; on timeout or target-resolution failure, escalate to consultation and do not present the fact as confirmed.

---

## STEP 3 — Execute the task

- Read files referenced in `## Input`.
- Make changes if the task requires code edits.
- Run any verification the request asks for (e.g. `lsp_diagnostics`, `git diff`).

---

## STEP 4 — Write the answer file — concise, high-value

Write `<ANSWER_PATH>` with this shape:

```markdown
# Answer NNN — <short title>

**Understood:** <One sentence. Confirm what you read + what you'll do.>

## <Required section per request>

<table or bullet list with file:line evidence>

## Discrepancies (if any)

- **D1:** <description with file:line>

## Self-critique

- <What you could not verify>
- <Assumptions made>
- <What the coordinator should double-check manually>
```

### Answer style — tight, evidence-rich

**Tight over verbose:**
- Tables for comparisons, statuses, mappings
- `file:line` references for every claim
- Bullet lists over paragraphs
- One-line verdicts where possible

**Avoid:**
- Restating the request back to the coordinator (they wrote it)
- Hedging language ("I think maybe possibly...")
- Repeating the same point in multiple sections
- Scrolling-pane echoes ("Here's what I did step by step...")
- Empty sections just to fill structure

**Aim for:** ≤ 1 line per claim, ≤ 50 lines total for simple tasks, ≤ 100 lines for complex reviews.

---

## STEP 5 — Signal done (tier-specific — BẮT BUỘC)

Update `STATE_PATH` atomically to mark the task done. See `herdr-state` skill for the full schema and `jq` patterns.

### Completion invariant

Use the current UTC timestamp at each artifact write; never copy a sample, request, or prior-state timestamp. Complete in this exact order:

```text
write final answer (after every blocking consultation is resolved)
→ capture NOW and atomically set state=idle + last_task + last_answer_path
→ update MEMORY.md if new persistent domain knowledge or quirks were discovered
→ regenerate context-compact with its own current timestamp
→ notify main through the target resolved by herdr-roster
```

Main treats only `state=idle` plus matching `last_task` as completion. The answer file alone is not completion.

### Tier 1 (herdr)

```bash
STATE=herdr-context/<WORKER_NAME>/_state/status.json
NNN=<NNN>
ANSWER_PATH=herdr-context/<WORKER_NAME>/<NNN>-answer-YYYY-MM-DD-<topic>.md
MEMORY_PATH=herdr-context/<WORKER_NAME>/_state/MEMORY.md
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
SUMMARY="<one-line from 'Understood:' section>"

# 1. Atomic update: state → idle, last_task, last_answer_*, queue_depth -= 1, remove from pending
jq --arg nnn "$NNN" --arg ans "$ANSWER_PATH" --arg sum "$SUMMARY" --arg ts "$NOW" \
  '.state = "idle"
   | .current_task = null
   | .current_task_started_at = null
   | .last_task = $nnn
   | .last_completed_at = $ts
   | .last_answer_path = $ans
   | .last_answer_summary = $sum
   | .queue_depth -= 1
   | .pending |= map(select(.nnn != $nnn))' \
  $STATE > $STATE.tmp && mv $STATE.tmp $STATE

# 2. Append any newly discovered risks / constraints / questions via herdr-state
# (See herdr-state SKILL.md: append-risk, append-constraint, append-question)

# 3. Update long-term memory (MEMORY.md) if high-value domain facts/quirks were learned
# (Append or curate sections in $MEMORY_PATH; never wipe existing knowledge)

# 4. Trigger herdr-compact to refresh context-compact.md
# (See herdr-compact SKILL.md — overwrites fixed file)

# 5. Notify coordinator via pane run (fast signal — atomic state update is the durable signal)
# Resolve pane_id through herdr-roster. Never assume "main" or "codex".
COORD_PANE=$(jq -r '.coordinator.pane_id // empty' herdr-context/_registry/workers.json)
herdr pane run "$COORD_PANE" "done: <WORKER_NAME>/<NNN>-answer-YYYY-MM-DD-<topic>.md"
```

### Tier 2 (shell-only, no herdr)

```bash
# Same steps 1-4 as Tier 1 (atomic state update + memory update + compact refresh)
# No herdr ping (step 5) — coordinator polls STATE_PATH
```

### Tier 3 (no shell — file API only)

```bash
# Same as Tier 2 — coordinator watches STATE_PATH
# If shell unavailable for jq, do read-modify-write in your language's JSON lib,
# writing to STATE_PATH.ttmp then renaming to STATE_PATH for atomicity.
```

---

## Pitfalls

- **Don't expand scope.** If the request says "only fix X", don't also fix Y, even if you notice it.
- **Don't skip Self-critique.** Even one line. Coordinator depends on this for known unknowns.
- **Don't make the coordinator scroll the pane.** Answer file must be self-contained.
- **Don't invent evidence.** If you didn't read the file, don't claim you did. Cite what you actually saw.
- **Don't ignore `DO NOT`** in the request scope section.
- **Don't skip STEP 0.** If you can't determine your own name or tier, ask the coordinator — don't guess.
- **Don't infer roles from worker names.** Main assigns roles in the shared roster; the name is only an identity key.
- **Don't self-delegate.** Escalate consultations and child tasks to main; only main schedules another worker.
- **Don't ignore direct questions.** Return the required `[REPLY]` to the sender's explicit reply target before continuing work.
- **Don't assume a worker name or pane.** Resolve both from the registry for every direct message and use pane only as fallback.
- **Don't close through a blocking consultation.** Keep the task busy until its answer is integrated or main cancels it.
- **Don't reuse timestamps.** Capture UTC time when writing each artifact, including compact context.
- **Don't skip the atomic `status.json` update** — it is the durable done signal. A `herdr pane run` alone is not durable.
- **Don't wipe `MEMORY.md`** — keep long-term domain knowledge and codebase quirks cumulative across tasks.
- **Don't skip `herdr-compact` after task done.** The compact file is the next session's load path — without it, institutional knowledge (constraints/risks/questions) is lost.

---

## Example

Coordinator ping: `"Read herdr-context/worker-a/005-request-2026-08-14-review-pricing.md, follow it..."`

Worker (`worker-a`) executes:

```bash
# STEP 0
WORKER_NAME="worker-a"  # from path
TIER=1              # herdr agent list works
REQUEST_DIR="herdr-context/worker-a"
ANSWER_PATH="herdr-context/worker-a/005-answer-2026-08-14-review-pricing.md"
STATE_PATH="herdr-context/worker-a/_state/status.json"
COMPACT_PATH="herdr-context/worker-a/_state/context-compact.md"

# STEP 0.3: load prior state
[ -f "$STATE_PATH" ] && cat "$STATE_PATH"
[ -f "$COMPACT_PATH" ] && cat "$COMPACT_PATH"

# STEP 1
cat herdr-context/worker-a/005-request-2026-08-14-review-pricing.md

# STEP 2-3: read code, analyze pricing logic

# STEP 4: write answer (~60 lines, tables, file:line evidence)

# STEP 5: atomic state update + compact refresh + ping
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
SUMMARY="Pricing audit done; 3 risks found"
jq --arg nnn "005" --arg ans "$ANSWER_PATH" --arg sum "$SUMMARY" --arg ts "$NOW" \
  '.state = "idle" | .current_task = null | .last_task = "005"
   | .last_completed_at = $ts | .last_answer_path = $ans | .last_answer_summary = $sum
   | .queue_depth -= 1 | .pending |= map(select(.nnn != "005"))' \
  $STATE_PATH > $STATE_PATH.tmp && mv $STATE_PATH.tmp $STATE_PATH

# (append any new risks/constraints/questions via herdr-state, then trigger herdr-compact)

herdr pane run "$COORD_PANE" "done: worker-a/005-answer-2026-08-14-review-pricing.md"
```

Total time: ~3 minutes. Coordinator polls `STATE_PATH.state == "idle" && .last_task == "005"`, or gets the herdr ping, then reads the answer.
