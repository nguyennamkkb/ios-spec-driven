---
name: herdr-state
description: Manage the per-worker state and long-term memory at `herdr-context/<worker>/_state/` (`status.json`, `MEMORY.md`). Atomic read/write/update with schema-versioned JSON and curated Markdown memory. Use when worker starts (load prior constraints/risks/memory), worker completes task (update state and memory), coordinator polls (read), or `herdr-compact` needs current state.
---

# MANAGE WORKER STATE & LONG-TERM MEMORY

## When to use

- Worker needs to **load prior state and memory** at task start (constraints, risks, questions, curated long-term knowledge).
- Worker needs to **atomically update state** on task completion (`state: busy → idle`, `last_task`, `last_answer_path`, etc.).
- Worker needs to **curate and preserve long-term knowledge** in `MEMORY.md` across sessions and tasks.
- Coordinator needs to **poll** worker status via `jq` against `status.json`.
- `herdr-compact` needs current state to build the compact file.

## File location

```
<workspace>/herdr-context/<worker>/_state/
  ├── status.json          (Machine-readable runtime state & atomic polling)
  ├── context-compact.md   (Auto-generated cached summary)
  └── MEMORY.md            (Curated persistent long-term knowledge base)
```

`_state/` subdirectory separates **per-task artifacts** (`NNN-request-*.md`, `NNN-answer-*.md`) from **state & memory** (`status.json`, `context-compact.md`, `MEMORY.md`). Convention — create the directory if missing.

## Schema (v1)

```json
{
  "schema_version": 1,
  "worker": "<name>",
  "tier": 1,
  "state": "idle",
  "current_task": null,
  "current_task_started_at": null,
  "last_task": "001",
  "last_completed_at": "<generated-at-write UTC timestamp>",
  "last_answer_path": "herdr-context/<worker>/001-answer-<current-date>-<topic>.md",
  "last_answer_summary": "Validated architecture; 7 risks identified (IAP HIGH, fake-stream HIGH, ...)",
  "queue_depth": 0,
  "pending": [],
  "known_risks": [
    "[HIGH] IAPManager.swift:33-41 init overwrites premiumEnabled, breaking real purchasers",
    "[HIGH] LumiAPIService.sendMessageStream is fake (buffers full then re-yields words)",
    "[MEDIUM] Double-fallback: notice + mock reply after API failure",
    "[MEDIUM] ConversationMode.reflect typo 'Suý ngẩm' → should be 'Suy ngẫm'"
  ],
  "known_constraints": {
    "do": [
      "Single writer for JournalEntry: CheckInPipeline.runCheckIn (or runCheckInEditing)",
      "App Group entitlements required for iOS/Widget/Watch SQLite sharing",
      "OpenRouter API key path: Secrets.xcconfig → OPENROUTER_API_KEY env → scheme env var (never hardcode)",
      "Single AI prompt surface: LumiAPIService, WeeklyReportService, MonthlyReportService, StreakStoryService, AcknowledgmentService"
    ],
    "do_not": [
      "Persist Chat conversation — memory-only by design; never wire ChatViewModel to Core Data storage for messages",
      "Leave dead code — defined-but-unused classes/functions must be deleted, not scaffolded",
      "Run `inMemory: true` in production Core Data paths",
      "Bypass the single AI prompt surface with a third-party HTTP client"
    ]
  },
  "open_questions": [
    {"question": "Apply minimal IAP fix as next task?", "raised_in": "001", "raised_at": "<generated-at-write UTC timestamp>"}
  ]
}
```

## Operations

### Read

```bash
cat herdr-context/<worker>/_state/status.json 2>/dev/null \
  || echo '{"schema_version":1,"state":"unknown","worker":"<worker>"}'
```

If file missing → worker is uninitialized; treat as fresh, then init before any write.

### Initialize (first time per worker)

```bash
mkdir -p herdr-context/<worker>/_state

# 1. Initialize machine-readable runtime state
cat > herdr-context/<worker>/_state/status.json <<'EOF'
{
  "schema_version": 1,
  "worker": "<worker>",
  "tier": 1,
  "state": "idle",
  "current_task": null,
  "current_task_started_at": null,
  "last_task": null,
  "last_completed_at": null,
  "last_answer_path": null,
  "last_answer_summary": null,
  "queue_depth": 0,
  "pending": [],
  "known_risks": [],
  "known_constraints": {"do": [], "do_not": []},
  "open_questions": []
}
EOF

# 2. Initialize curated long-term memory (if not exists)
[ -f herdr-context/<worker>/_state/MEMORY.md ] || cat > herdr-context/<worker>/_state/MEMORY.md <<'EOF'
# Worker Memory — <worker>

> Persistent long-term knowledge curated across tasks. Worker reads on start and updates when high-value domain knowledge, codebase quirks, or patterns are learned.

## 1. Domain & Architecture Knowledge
- [Core Architecture]: ...

## 2. Codebase Quirks & Gotchas
- [Gotcha]: ...

## 3. High-Value Learned Patterns
- [Pattern]: ...

## 4. Key File Pointers & References
- ...

## 5. Task Learnings History
- ...
EOF
```

### Atomic update (REQUIRED — concurrent readers exist)

Always write to `.tmp` then `mv` to final path. Coordinator polling and `herdr-compact` read concurrently; partial writes would corrupt their view.

```bash
WORKER=tiki
STATE=herdr-context/$WORKER/_state/status.json

jq --arg ts "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
   '.state = "busy" | .current_task = "002" | .current_task_started_at = $ts' \
   $STATE > $STATE.tmp && mv $STATE.tmp $STATE
```

### Task lifecycle (typical)

```bash
# 1. Coordinator queues task
jq --arg nnn "002" --arg topic "audit-iap" --arg ts "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  '.queue_depth += 1 | .pending += [{"nnn":$nnn,"topic":$topic,"arrived_at":$ts}]' \
  $STATE > $STATE.tmp && mv $STATE.tmp $STATE

# 2. Worker starts (state: idle → busy, current_task set)
jq '.state = "busy" | .current_task = "002" | .current_task_started_at = "..."' \
  $STATE > $STATE.tmp && mv $STATE.tmp $STATE

# 3. Worker finishes — write final answer FIRST, then update state
# Do not do this while a blocking consultation is pending.
# (a) Write answer file (durable work)
# (b) Update state atomically: state=idle, current_task=null, last_*, queue_depth -= 1, remove from pending
jq --arg nnn "002" --arg ans "herdr-context/tiki/002-answer-...md" \
   --arg sum "IAP HIGH confirmed: init overwrites premiumEnabled" \
   --arg ts "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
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
```

### Append (risk / constraint / question)

```bash
# Append a new risk
jq --arg r "[HIGH] LumiAPIService fake stream" \
  '.known_risks += [$r]' \
  $STATE > $STATE.tmp && mv $STATE.tmp $STATE

# Append a new DO constraint
jq --arg c "Use CheckInPipeline as single writer" \
  '.known_constraints.do += [$c]' \
  $STATE > $STATE.tmp && mv $STATE.tmp $STATE

# Append an open question
jq --arg q "Apply minimal IAP fix as next task?" --arg ri "002" --arg ts "..." \
  '.open_questions += [{"question":$q,"raised_in":$ri,"raised_at":$ts}]' \
  $STATE > $STATE.tmp && mv $STATE.tmp $STATE
```

### Resolve (mark risk resolved / question answered)

```bash
# Remove from known_risks (when risk is fixed)
jq '.known_risks |= map(select(. != "[HIGH] IAPManager init overwrites premiumEnabled"))' \
  $STATE > $STATE.tmp && mv $STATE.tmp $STATE

# Remove from open_questions
jq --arg ri "002" \
  '.open_questions |= map(select(.raised_in != $ri))' \
  $STATE > $STATE.tmp && mv $STATE.tmp $STATE
```

### Coordinator poll

```bash
STATE=herdr-context/<worker>/_state/status.json
state=$(jq -r '.state' $STATE 2>/dev/null)
last=$(jq -r '.last_task' $STATE 2>/dev/null)
[ "$state" = "idle" ] && [ "$last" = "002" ] && echo "002 done"
```

## Pitfalls

- **Don't read-then-write without atomic rename** — concurrent updates lose data. Always `tmp` + `mv`.
- **Don't grow `known_risks` unbounded** — when a risk is resolved, remove it (or move to a separate `resolved_risks[]` with timestamp if audit trail needed).
- **Don't store large objects** — `last_answer_summary` is ONE LINE (≤ 120 chars). Full answer is in the answer file.
- **Don't bump `schema_version` without migration** — keep v1 stable; introduce v2 only when schema must break.
- **Don't trust timestamps from other tools** — generate ISO-8601 with `date -u +%Y-%m-%dT%H:%M:%SZ` at the moment of write.
- **Don't treat an answer file as completion** — poll `state == "idle"` and matching `last_task`; answer → state → compact → notification is the required order.
- **Don't forget `_state/` subdirectory** — `status.json` and `MEMORY.md` live in `_state/`, NOT in worker root (keeps per-task artifacts separate).
- **Don't initialize mid-task** — `init` is first-time-only. Repeated init loses carried constraints/risks and long-term memory.
- **Don't wipe `MEMORY.md`** — unlike `context-compact.md` (which auto-overwrites), `MEMORY.md` is cumulative and curated. Only append or selectively edit sections.
