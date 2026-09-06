---
name: slp-state
description: Manage per-peer durable lifecycle state (`_state/status.json`), compact context cache (`_state/context-compact.md`), and long-term memory (`_state/MEMORY.md`). Ensures atomic updates, carries forward constraints/risks/open questions, and synchronizes handback summaries.
---

# SLP STATE: DURABLE LIFECYCLE, COMPACT CACHE & LONG-TERM MEMORY

## 1. Philosophy & 3 Pillars of State (`_state/`)
Institutional memory is durably recorded in `herdr-context/<peer>/_state/` across 3 distinct pillars:

```
herdr-context/<peer>/_state/
├── status.json          # [Pillar 1] Machine-readable canonical lifecycle state (Single Source of Truth)
├── context-compact.md   # [Pillar 2] Short-term cache (<= 5 KB) summarizing last 5 handbacks
└── MEMORY.md            # [Pillar 3] Long-term personal institutional memory (lessons, patterns, quirks)
```

- **Atomic Operations Only:** Never perform direct in-place writes to `status.json`. ALWAYS write to `.tmp` first, then atomically rename (`mv`).
- **Cache vs Canonical State:**
  - `status.json`: Machine-readable canonical state.
  - `context-compact.md`: Model/Human-readable cache ($\le 5$ KB). Never write primary state directly to the compact file.
- **Zero Secrets:** Never write credentials, API keys, or raw authentication tokens into state, compact, or memory files.

---

## 2. Canonical Schema (v1)

`herdr-context/<peer>/_state/status.json`:
```json
{
  "schema_version": 1,
  "peer": "<name>",
  "tier": 1,
  "state": "idle",
  "current_task": null,
  "current_task_started_at": null,
  "last_task": "001",
  "last_completed_at": "2026-08-28T08:00:00Z",
  "last_answer_path": "herdr-context/<peer>/001-answer-YYYY-MM-DD-<topic>.md",
  "last_answer_summary": "CONFIRM: Refactored audio pipeline without latency regression",
  "queue_depth": 0,
  "pending": [],
  "known_risks": [
    "[HIGH] AudioEngine.swift:42 buffer underrun when switching output devices"
  ],
  "known_constraints": {
    "do": [
      "Use CheckInPipeline as single writer for journal mutations",
      "Validate entitlement keys before keychain read"
    ],
    "do_not": [
      "Persist raw chat tokens to SQLite",
      "Emulate missing tool calls with shell fallbacks"
    ]
  },
  "open_questions": [
    {
      "question": "Migrate core storage to App Group container in next sprint?",
      "raised_in": "001",
      "raised_at": "2026-08-28T08:00:00Z"
    }
  ]
}
```

---

## 3. Automation Scripts (`scripts/`)

### 3.1 Initialize Fresh Peer State & Memory
Sets up a new peer's state directory with `status.json`, `context-compact.md`, and `_state/MEMORY.md`:
```bash
bash .agents/skills/slp-state/scripts/init_peer.sh <peer-name> [workspace-root]
```

### 3.2 Compile Compact Context Cache
Regenerates `_state/context-compact.md` after a completed task:
```bash
bash .agents/skills/slp-state/scripts/compile_compact.sh <peer-name> [workspace-root]
```

---

## 4. Atomic In-Line State Operations (jq Patterns)

### 4.1 Task Start Transition
```bash
STATE="herdr-context/$PEER/_state/status.json"
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
jq --arg nnn "$NNN" --arg ts "$NOW" \
  '.state = "busy" | .current_task = $nnn | .current_task_started_at = $ts' \
  "$STATE" > "$STATE.tmp" && mv "$STATE.tmp" "$STATE"
```

### 4.2 Task Completion Transition
```bash
STATE="herdr-context/$PEER/_state/status.json"
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
jq --arg nnn "$NNN" --arg ans "$ANSWER_PATH" --arg sum "$SUMMARY" --arg ts "$NOW" \
  '.state = "idle" 
   | .current_task = null 
   | .current_task_started_at = null 
   | .last_task = $nnn 
   | .last_completed_at = $ts 
   | .last_answer_path = $ans 
   | .last_answer_summary = ($sum | .[0:120]) 
   | .queue_depth -= 1 
   | .pending |= map(select(.nnn != $nnn))' \
  "$STATE" > "$STATE.tmp" && mv "$STATE.tmp" "$STATE"
```

### 4.3 Append Risk / Constraint / Question
```bash
# Append a new Risk
jq --arg r "[HIGH] Security lease missing for push endpoint" \
  '.known_risks += [$r]' "$STATE" > "$STATE.tmp" && mv "$STATE.tmp" "$STATE"

# Append a DO Constraint
jq --arg c "Run git diff before every handback" \
  '.known_constraints.do += [$c]' "$STATE" > "$STATE.tmp" && mv "$STATE.tmp" "$STATE"

# Append an Open Question
jq --arg q "Confirm migration window with Human?" --arg nnn "$NNN" --arg ts "$NOW" \
  '.open_questions += [{"question":$q,"raised_in":$nnn,"raised_at":$ts}]' \
  "$STATE" > "$STATE.tmp" && mv "$STATE.tmp" "$STATE"
```
