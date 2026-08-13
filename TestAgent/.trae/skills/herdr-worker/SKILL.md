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

The subdirectory IS your identity for this protocol. If you were told to read `herdr-context/mimi/004-request-...md`, **you are mimi**.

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

### 0.3 Declare capabilities

Mental state to carry forward:

```
WORKER_NAME: <extracted from path>
TIER: <1|2|3>
REQUEST_DIR: herdr-context/<WORKER_NAME>/
ANSWER_PATH: herdr-context/<WORKER_NAME>/NNN-answer-YYYY-MM-DD-<topic>.md
READY_PATH: herdr-context/<WORKER_NAME>/NNN-request-YYYY-MM-DD-<topic>.ready
```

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

---

## STEP 2 — Plan before writing

Before touching code or files:

1. Identify the question being asked (not the surface request, the underlying intent).
2. Map inputs → approach → outputs.
3. If the task is non-trivial (>2 files or unclear scope), quickly survey relevant code (`codegraph_explore` if available, otherwise `Grep`/`Read`).
4. If `## Scope — DO and DO NOT` exists, **respect it literally**.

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

### Tier 1 (herdr)

```bash
touch <READY_PATH>
herdr agent send opencode "done: <WORKER_NAME>/NNN-answer-YYYY-MM-DD-<topic>.md"
```

Both required (belt + suspenders). The `.ready` file is the durable signal; the herdr ping is the fast notification.

### Tier 2 (shell-only, no herdr)

```bash
touch <READY_PATH>
# No herdr ping — coordinator will poll for .ready
```

Coordinator polls. If the work is time-sensitive, optionally print to stdout that you're done so the calling process can react.

### Tier 3 (no shell — file API only)

```bash
# Write a status JSON the coordinator watches
cat > <REQUEST_DIR>/NNN-status.json <<EOF
{
  "status": "done",
  "answer_file": "<ANSWER_PATH>",
  "ready_flag": "<READY_PATH>",
  "timestamp": "<ISO-8601>"
}
EOF
```

Coordinator checks `status.json` for `"status": "done"`.

---

## Pitfalls

- **Don't expand scope.** If the request says "only fix X", don't also fix Y, even if you notice it.
- **Don't skip Self-critique.** Even one line. Coordinator depends on this for known unknowns.
- **Don't make the coordinator scroll the pane.** Answer file must be self-contained.
- **Don't invent evidence.** If you didn't read the file, don't claim you did. Cite what you actually saw.
- **Don't ignore `DO NOT`** in the request scope section.
- **Don't skip STEP 0.** If you can't determine your own name or tier, ask the coordinator — don't guess.

---

## Example

Coordinator ping: `"Read herdr-context/mimi/005-request-2026-08-13-review-pricing.md, follow it..."`

Worker (mimi) executes:

```bash
# STEP 0
WORKER_NAME="mimi"  # from path
TIER=1              # herdr agent list works
REQUEST_DIR="herdr-context/mimi"
ANSWER_PATH="herdr-context/mimi/005-answer-2026-08-13-review-pricing.md"
READY_PATH="herdr-context/mimi/005-request-2026-08-13-review-pricing.ready"

# STEP 1
cat herdr-context/mimi/005-request-2026-08-13-review-pricing.md

# STEP 2-3: read code, analyze pricing logic

# STEP 4: write answer (~60 lines, tables, file:line evidence)

# STEP 5
touch herdr-context/mimi/005-request-2026-08-13-review-pricing.ready
herdr agent send opencode "done: mimi/005-answer-2026-08-13-review-pricing.md"
```

Total time: ~3 minutes. Coordinator polls `.ready` or gets the herdr ping, then reads the answer.
