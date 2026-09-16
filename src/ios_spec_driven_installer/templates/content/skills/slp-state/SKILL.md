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

### 3.2 Update Lifecycle State (Canonical Tool: `update_state.sh`)
Standardized, atomic lifecycle transitions and state updates on `herdr-context/<peer>/_state/status.json`:

```bash
# 1. Start a task (busy, current_task, started_at)
bash .agents/skills/slp-state/scripts/update_state.sh start <peer> <task_id>

# 2. Complete a task (idle, last_task, last_completed_at, last_answer_path, last_answer_summary)
#    *Auto-compiles context-compact.md*
bash .agents/skills/slp-state/scripts/update_state.sh done <peer> <task_id> <answer_path> "<summary>"

# 3. Safely reset to idle (clear current_task)
bash .agents/skills/slp-state/scripts/update_state.sh idle <peer>

# 4. Add a norm to known_constraints (auto deduplicate)
bash .agents/skills/slp-state/scripts/update_state.sh constraint <peer> <do|do_not> "<text>"

# 5. Record a risk in known_risks (auto deduplicate)
bash .agents/skills/slp-state/scripts/update_state.sh risk <peer> "<text>"

# 6. Add an open question to open_questions ({question, raised_in, raised_at})
bash .agents/skills/slp-state/scripts/update_state.sh question <peer> <task_id> "<text>"
```

#### Safe Guarantees & Edge Case Resilience:
- **Atomic File Write:** Writes to `$STATE.tmp.$$` and atomically renames (`mv`).
- **Trap Cleanup:** If any failure occurs, temporary files are immediately removed (`trap 'rm -f ...' EXIT INT TERM`). Original `status.json` is preserved untouched.
- **Empty Value Guard:** Empty arguments (`""`) are rejected with non-zero exit code.
- **Null-Safety Coalescing:** Safely handles missing/null arrays (`known_constraints`, `known_risks`, `open_questions`) without jq errors.
- **Special Characters Safe:** Arguments are passed via `jq --arg`, safely handling multiline summaries, single/double quotes, `$VAR`, backticks, emojis, and unicode/Vietnamese diacritics.

### 3.3 Compile Compact Context Cache
Regenerates `_state/context-compact.md` after a completed task:
```bash
bash .agents/skills/slp-state/scripts/compile_compact.sh <peer-name> [workspace-root]
```

---

## 4. State Operation Rules (update_state.sh is Required)

> **Rule:** Never modify `status.json` manually with text editors or raw scripts. Always use `update_state.sh` to ensure schema integrity and automatic cache synchronization.

> **MICRO lane:** `update_state.sh start` + `update_state.sh done` only. Do NOT append to `_state/MEMORY.md` unless a genuinely reusable lesson exists (routine execution is not a lesson). `compile_compact.sh` runs automatically inside `done` — never invoke it manually.

If writing custom extensions or debugging, follow the exact atomic patterns implemented in `update_state.sh`:

### 4.1 Task Start
```bash
bash .agents/skills/slp-state/scripts/update_state.sh start "$PEER" "$NNN"
```

### 4.2 Task Completion
```bash
# Sets idle, updates last_task, last_completed_at, last_answer_path, last_answer_summary,
# and automatically invokes compile_compact.sh
bash .agents/skills/slp-state/scripts/update_state.sh done "$PEER" "$NNN" "$ANSWER_PATH" "$SUMMARY"
```

### 4.3 Safe Null-Coalescing JQ Expressions (Under the Hood)
```bash
# Atomic update with process-isolated temp file and signal traps
local tmp="$STATE.tmp.$$"
trap 'rm -f "$tmp"' EXIT INT TERM
jq "$jq_expr" "$@" "$STATE" > "$tmp" && mv "$tmp" "$STATE"
trap - EXIT INT TERM

# Constraint (with deduplication and null safe coalescing)
'(.known_constraints // {}) as $c | .known_constraints = $c | .known_constraints[$type] = (((.known_constraints[$type] // []) + [$text]) | unique)'

# Risk (with deduplication)
'.known_risks = (((.known_risks // []) + [$text]) | unique)'

# Question (object append)
'.open_questions = ((.open_questions // []) + [{"question": $text, "raised_in": $task_id, "raised_at": $now}])'
```
