---
name: herdr-delegate
description: Delegate a task to a worker agent via file-based handoff in `herdr-context/`. Auto-detects available workers via `herdr agent list`, picks the right one, and uses tier-appropriate done signal. Use when the user asks to delegate, dispatch, offload, or send a task to a worker/agent, or when long outputs would overflow the terminal scroll buffer.
---

# DELEGATE TASK TO WORKER VIA herdr-context

## When to use

- The user says: "ask X to do Y", "delegate Y to X", "offload Y to worker", names a worker explicitly.
- The expected output is long enough that `herdr pane run/read` would lose context.
- The user wants parallel work — coordinator continues while worker processes.
- **NOT** for trivial 1-shot pings that fit in a single terminal scroll.

---

## STEP 0 — Detect available workers (BẮT BUỘC, làm đầu tiên)

### 0.1 Probe herdr

```bash
command -v herdr && herdr agent list 2>&1 || echo "NO_HERDR"
```

Two outcomes:

- **`herdr` available + returns JSON** → herdr mode. Parse `result.agents[]`.
- **`NO_HERDR`** → non-herdr mode. Skip herdr-specific steps; use pure file-based polling.

### 0.2 Classify each worker

For each agent in the list, run:

```bash
herdr agent explain <name> 2>&1
```

Read the `manifest:` field. The manifest path encodes the agent type:

| Manifest pattern | Type | Tier |
|---|---|---|
| `*/agent-detection/remote/opencode.toml` | opencode-in-herdr | 1 (herdr ping) |
| `*/agent-detection/remote/codex.toml` | codex-in-herdr | 1 (herdr ping) |
| (any in herdr with a `.toml`) | generic herdr agent | 1 |
| (no herdr entry, but `which codex` works) | codex CLI shell-only | 2 (touch only) |
| (no herdr, only `pi` or `claude` binary) | generic shell-only agent | 2 |

### 0.3 Build the worker roster (mental model)

```
WORKERS:
  mimi  → type=opencode, tier=1, status=idle, pane=w3:p3
  tiki  → type=opencode, tier=1, status=working, pane=w3:p5
  codex → type=codex-cli, tier=2 (only if NOT also in herdr)
```

### 0.4 Persist roster snapshot (optional but helpful)

```bash
herdr agent list > herdr-context/.workers.json 2>/dev/null || true
```

Lets the next invocation diff against the previous roster.

---

## STEP 1 — Pick target worker

**Priority:**

1. **User named a worker explicitly** ("ask mimi") → use that worker. Verify it exists in the roster.
2. **No name specified** → pick the first **idle** worker in tier 1 (herdr agents with status `idle` or `done`).
3. **All busy** → pick the worker with the lowest NNN in `herdr-context/<worker>/` (least recently active).
4. **No workers at all** → tell the user "no workers detected, run `herdr agent start <name>` first or specify a shell-only agent".

---

## STEP 2 — Determine subdirectory and done-signal tier

Subdirectory is **always** `herdr-context/<worker-name>/`, regardless of tier. Naming is unified.

Tier-specific behavior:

| Tier | Directory | Done signal |
|---|---|---|
| 1 (herdr) | `herdr-context/<worker>/` | `touch .ready` + `herdr agent send opencode "done: ..."` |
| 2 (shell-only) | `herdr-context/<worker>/` | `touch .ready` only (coordinator polls) |
| 3 (no shell) | `herdr-context/<worker>/` | Write `.status.json` with `{"status": "done"}` |

---

## STEP 3 — Determine next NNN (per-worker)

```bash
ls herdr-context/<worker>/ 2>/dev/null | grep -E '^[0-9]{3}-request' | sort -r | head -1
```

- If empty / dir doesn't exist → start at `001`.
- Otherwise → next integer.

---

## STEP 4 — Write the request file

Create `herdr-context/<worker>/NNN-request-YYYY-MM-DD-<topic>.md`:

```markdown
# Request NNN — <short title>
**Worker:** <worker-name>
**Tier:** <1|2|3>

## Task
<One paragraph. Specific.>

## Input
- File: `<path>`
- Reference: <previous request/answer>

## Expected output
Write `herdr-context/<worker>/NNN-answer-YYYY-MM-DD-<topic>.md` containing:

1. **Understood** (1 line).
2. **<Required section 1>**: ...
3. **<Required section 2>**: ...
4. **Self-critique** (1-3 lines).

## Scope — DO and DO NOT
**DO:** ...
**DO NOT:** ...

## Done signal
<Tier-specific instructions — see STEP 5 below>
```

---

## STEP 5 — Ping worker (tier-specific)

### Tier 1 (herdr)

```bash
# 1. Mark worker busy in status.json BEFORE pinging (atomic)
STATE=herdr-context/<worker>/_state/status.json
NNN=<NNN>
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
jq --arg nnn "$NNN" --arg ts "$NOW" \
  '.state = "busy" | .current_task = $nnn | .current_task_started_at = $ts' \
  $STATE > $STATE.tmp && mv $STATE.tmp $STATE

# 2. Ping worker via herdr pane (see STEP 0 for pane_id from roster)
herdr pane run <pane_id> "Read herdr-context/<worker>/NNN-request-YYYY-MM-DD-<topic>.md, follow it. Write answer to herdr-context/<worker>/NNN-answer-YYYY-MM-DD-<topic>.md. When done: update herdr-context/<worker>/_state/status.json atomically (state=idle, last_task=$NNN, last_answer_path, last_answer_summary, queue_depth -= 1, remove from pending); append any new known_risks/known_constraints/open_questions via herdr-state; trigger herdr-compact to refresh herdr-context/<worker>/_state/context-compact.md; then herdr agent send opencode 'done: <worker>/NNN-answer-YYYY-MM-DD-<topic>.md'."
```

Return immediately. Do not wait.

### Tier 2 (shell-only)

Worker is a subprocess or CLI without herdr. Two options:

- **Spawn inline (blocks but simple):** `<agent-binary> "Read herdr-context/<worker>/NNN-request-...md, follow it. When done: touch herdr-context/<worker>/NNN-request-...ready, then exit."` — runs to completion before returning.
- **Spawn in background:** `nohup <agent-binary> "..." > /tmp/<agent>-NNN.log 2>&1 &` — returns immediately, log for debugging.

Default: background spawn. Tell the user "running in background, PID <n>, log /tmp/<agent>-NNN.log".

### Tier 3 (no shell — pure API / web)

No command to run. Instead:

```bash
cat > herdr-context/<worker>/NNN-status.json <<EOF
{"status": "pending", "answer_file": "herdr-context/<worker>/NNN-answer-...md"}
EOF
```

The worker (if it watches the directory) picks up the new request, processes, updates the status file to `{"status": "done", ...}`.

---

## STEP 6 — Do other work in parallel

Don't wait. Run `lsp_diagnostics`, code review, planning, etc. while the worker processes.

---

## STEP 7 — Poll (tier-specific)

### Tier 1 + 2

```bash
STATE=herdr-context/<worker>/_state/status.json
state=$(jq -r '.state' $STATE 2>/dev/null)
last=$(jq -r '.last_task' $STATE 2>/dev/null)
[ "$state" = "idle" ] && [ "$last" = "<NNN>" ] && echo "DONE"
```

### Tier 3

```bash
# Same: read state from status.json, check state + last_task
# (Tier 3 watches status.json instead of writing it directly)
```

### Optional fast-path for Tier 1

If you didn't return immediately and want to block:

```bash
herdr agent wait <worker> --status idle --timeout 600000
```

Only use this if the next user message logically depends on the result.

---

## STEP 8 — Read answer

```bash
cat herdr-context/<worker>/NNN-answer-YYYY-MM-DD-<topic>.md
```

---

## Example: multi-worker delegation

```bash
# Detect
$ herdr agent list
{"agents":[
  {"name":"mimi","agent_status":"idle","pane_id":"w3:p3","manifest":"...opencode.toml"},
  {"name":"tiki","agent_status":"idle","pane_id":"w3:p5","manifest":"...opencode.toml"}
]}

# Roster: 2 herdr workers, both idle
# User says "audit the IAP flow" → pick mimi (first idle)
# Write: herdr-context/mimi/004-request-2026-08-13-audit-iap.md
# Ping: herdr pane run w3:p3 "..."
# Parallel: ask tiki to do something else → herdr-context/tiki/004-request-...md (independent NNN counter)

# Both finish at different times. Poll each independently.
```

## Pitfalls

- **Don't skip STEP 0** — assuming a worker exists wastes a write.
- **Don't pick a working worker** without asking the user; they may want a specific one even if busy.
- **Don't bundle tasks.** One request = one task = one answer.
- **Don't block on Tier 1 wait** unless the next user action depends on the result.
- **Don't mix tier conventions** in the same request — pick the worker's tier and stick to it.
- **Don't poll for `.ready` files** — superseded by `status.json.state`. Use `jq` against `_state/status.json` instead.
- **Don't forget to update `status.json` before pinging** — coordinator must set `state = busy` + `current_task = NNN` so the worker's own state update can atomically transition back to `idle` without conflict.
