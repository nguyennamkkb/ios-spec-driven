---
name: herdr-lead
description: Delegate a task to a peer agent via file-based handoff in `herdr-context/`. Auto-detects available peers via `herdr agent list`, picks the right one, and uses tier-appropriate done signal. Use when the user asks to delegate, dispatch, offload, or send a task to a peer/agent, or when long outputs would overflow the terminal scroll buffer.
---

# DELEGATE TASK TO PEER VIA herdr-context

## When to use

- The user says: "ask X to do Y", "delegate Y to X", "offload Y to peer", names a peer explicitly.
- The expected output is long enough that `herdr pane run/read` would lose context.
- The user wants parallel work — Lead continues while peer processes.
- **NOT** for trivial 1-shot pings that fit in a single terminal scroll.

---

## STEP 0 — Detect available peers (BẮT BUỘC, làm đầu tiên)

### 0.1 Probe herdr

```bash
command -v herdr && herdr agent list 2>&1 || echo "NO_HERDR"
```

Two outcomes:

- **`herdr` available + returns JSON** → herdr mode. Parse `result.agents[]`.
- **`NO_HERDR`** → non-herdr mode. Skip herdr-specific steps; use pure file-based polling.

### 0.2 Classify each peer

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

### 0.3 Build the peer roster (mental model)

```
PEERS:
  peer-a  → type=opencode, tier=1, status=idle, pane=w3:p3
  peer-b  → type=opencode, tier=1, status=working, pane=w3:p5
  codex → type=codex-cli, tier=2 (only if NOT also in herdr)
```

### 0.4 Persist roster snapshot (optional but helpful)

```bash
herdr agent list > herdr-context/.peers.json 2>/dev/null || true
```

Lets the next invocation diff against the previous roster.

### 0.5 Read capability registry and assign roles (Lead only)

Read `herdr-context/_registry/peers.json` through `herdr-roster`. Lead is the only role authority and registry writer. The live Herdr roster says which peers are available; the capability registry says which work they may receive. Do not infer a role from a peer name, model, pane label, or tier.

---

## STEP 1 — Pick target peer (or Check Saved Session / Ask User)

**Priority:**

1. **User named a peer explicitly** ("ask scout-pi") → use that peer. Verify it exists in the roster.
2. **No name specified, compatible peer exists** → use `herdr-roster` to select an idle compatible role (`<role>-<agent>`), ranked by confidence. Record routing rationale in the request.
3. **No active peers in session:**
   * **Kiểm tra Snapshot đã lưu trước (`saved_sessions.json`):** 
     Nếu file `herdr-context/_registry/saved_sessions.json` tồn tại, Lead **tự động khôi phục** danh sách tab và agent từ phiên làm việc trước:
     1. Đọc từng mục trong `saved_sessions.json` (bao gồm `name`, `kind`, `tab_label`, `cwd`, `resume_command` / `session_id`).
     2. Tạo lại tab: `herdr tab create --workspace <ws> --cwd <cwd> --label "<tab_label>"`
     3. Khởi động lại agent với đúng session cũ:
        * Với `pi`: Khởi chạy bằng `pi --session <UUID>` (hoặc `herdr agent start <name> --kind pi --pane <pane_id>`)
        * Với `opencode`: Khởi chạy bằng `opencode --session <ses_id>` (hoặc `herdr agent start <name> --kind opencode --pane <pane_id>`)
        * Với `agy`: `agy --conversation=<UUID>`
     4. Cập nhật `herdr-context/_registry/peers.json` với các pane ID mới.
     * **KHÔNG CẦN HỎI LẠI NGƯỜI DÙNG** nếu đã có session snapshot.
   * **Nếu chưa có Snapshot hoặc cần tạo mới hoàn toàn:**
     * **BẮT BUỘC HỎI NGƯỜI DÙNG (Ask Human First):** Hỏi người dùng muốn sử dụng agent/CLI nào (`opencode`, `pi`, `codex`, `agy`, `claude`...).
     * Sau khi người dùng xác nhận:
       1. **Tạo Tab/Pane:** `herdr tab create --workspace <ws> --cwd . --label "<role>-<agent>"`
       2. **Khởi động Agent:** `herdr agent start <role>-<agent> --kind <kind> --pane <pane_id>`
       3. **Đăng ký vào Roster:** Thêm vào `herdr-context/_registry/peers.json`.

---

## STEP 1.1 — End of Session Teardown & Session ID Capture

Khi kết thúc phiên làm việc / người dùng muốn đóng agent để ra về:
1. **Thu thập Session ID của từng Agent:**
   * **Với `opencode`:** Chạy `opencode session list` để lấy session ID (`ses_<hash>`) mới nhất tương ứng với agent đó.
   * **Với `pi`:** Gửi phím thoát (`Ctrl+D` vào pane) và đọc dòng xuất `To resume this session: pi --session <UUID>`.
   * **Với `agy`:** Lấy session ID từ `herdr agent list` (mục `agent_session.value`).
2. **Ghi nhận vào Snapshot (`saved_sessions.json`):**
   Lưu vào `herdr-context/_registry/saved_sessions.json` theo định dạng:
   ```json
   {
     "saved_at": "<ISO-8601>",
     "workspace_id": "<ws>",
     "peers": [
       {
         "name": "<role>-<agent>",
         "kind": "<pi|opencode|claude|agy>",
         "session_id": "<id>",
         "resume_command": "<cli> --session <id>",
         "tab_label": "peer-<role>-<agent>",
         "role": "<scout|engineer|supervisor>",
         "cwd": "<path>"
       }
     ]
   }
   ```
3. **Đóng Tab an toàn:** Chạy `herdr tab close <tab_id>` cho tất cả các tab của peer để giải phóng tài nguyên.

---

## STEP 2 — Determine subdirectory and done-signal tier

Subdirectory is **always** `herdr-context/<peer-name>/`, regardless of tier. Naming is unified.

Tier-specific behavior:

| Tier | Directory | Done signal |
|---|---|---|
| 1 (herdr) | `herdr-context/<peer>/` | atomic `status.json` update + `herdr agent prompt Lead "done: ..."` |
| 2 (shell-only) | `herdr-context/<peer>/` | atomic `status.json` update only (Lead polls) |
| 3 (no shell) | `herdr-context/<peer>/` | Write `.status.json` with `{"status": "done"}` |

---

## STEP 3 — Determine next NNN (per-peer)

```bash
ls herdr-context/<peer>/ 2>/dev/null | grep -E '^[0-9]{3}-request' | sort -r | head -1
```

- If empty / dir doesn't exist → start at `001`.
- Otherwise → next integer.

---

## STEP 4 — Write the request file

Create `herdr-context/<peer>/NNN-request-YYYY-MM-DD-<topic>.md` using the exact Assignment Envelope format:

```markdown
# ASSIGNMENT NNN — <short title>

## Identity
- **Assignment ID:** NNN-<topic>
- **Project/Workspace:** <current workspace>
- **Role/Disposition:** <Engineer | Reviewer | Scout | generalist>
- **Parent/Authority source:** <Lead or parent task NNN>
- **Peer:** <peer-name> (Tier: <1|2|3>)

## Outcome
- **Objective:** <One clear sentence of what to achieve>
- **Success condition:** <How do we know it is done?>
- **Stop condition:** <When should the peer stop early?>

## Scope & Constraints
- **Owned scope:** <Exact files or modules permitted to be changed>
- **Excluded scope:** <Files or systems explicitly forbidden>
- **Mutation Policy:** <no-write | write-bounded | explicit list>
- **External effects:** <denied | explicit list>

## Knowledge
- **Stable facts:** <Established facts>
- **Unverified assumptions:** <What needs to be tested>
- **Required inputs/references:** <Paths to files or previous answers>

## Evidence & Verification
- **Required checks:** <e.g., git diff, specific tests>
- **Required artifacts:** `herdr-context/<peer>/NNN-answer-YYYY-MM-DD-<topic>.md`
- **Acceptance owner:** Lead

## Control
- **Escalate when:** <Conditions that require immediate consultation>
- **Handback format:** Use the exact Peer Handback format in the answer file.
```

## Collaboration
- Use direct message only for low-impact factual clarification.
- Resolve peer logical name first and pane ID second from `herdr-roster`; include `Reply-to-name` and `Reply-to-pane` in every direct-question envelope.
- A recipient must return `[REPLY]` directly within 60 seconds. On timeout or transport failure, create a consultation for Lead; do not treat an answer artifact as a direct reply.
- For evidence, decisions, scope change, or new work, follow `herdr-collaborate` and notify Lead.
- Do not assign work, change another peer's state, or edit overlapping files without Lead's scope.
- A blocking consultation keeps its parent owner busy until Lead returns the consultation answer path or authorizes cancellation.

## Done signal
<Tier-specific instructions — see STEP 5 below>
```

---

## STEP 5 — Ping peer (tier-specific)

### Tier 1 (herdr)

```bash
# 1. Mark peer busy in status.json BEFORE pinging (atomic)
STATE=herdr-context/<peer>/_state/status.json
NNN=<NNN>
NOW=$(date -u +%Y-%m-%dT%H:%M:%SZ)
jq --arg nnn "$NNN" --arg ts "$NOW" \
  '.state = "busy" | .current_task = $nnn | .current_task_started_at = $ts' \
  $STATE > $STATE.tmp && mv $STATE.tmp $STATE

# 2. Ping peer via herdr pane (see STEP 0 for pane_id from roster)
herdr pane run <pane_id> "Read herdr-context/<peer>/NNN-request-YYYY-MM-DD-<topic>.md, follow it. Do not close a parent task with a blocking consultation pending. Write final answer first, then generate NOW with date -u, atomically update herdr-context/<peer>/_state/status.json to idle, refresh herdr-compact, and notify the Lead via herdr-roster logical-name lookup with pane fallback."
```

Return immediately. Do not wait.

### Tier 2 (shell-only)

Peer is a subprocess or CLI without herdr. Two options:

- **Spawn inline (blocks but simple):** `<agent-binary> "Read herdr-context/<peer>/NNN-request-...md, follow it. When done: atomically update herdr-context/<peer>/_state/status.json, then exit."` — runs to completion before returning.
- **Spawn in background:** `nohup <agent-binary> "..." > /tmp/<agent>-NNN.log 2>&1 &` — returns immediately, log for debugging.

Default: background spawn. Tell the user "running in background, PID <n>, log /tmp/<agent>-NNN.log".

### Tier 3 (no shell — pure API / web)

No shell command to spawn. The state lives in the **same** `_state/status.json` as Tier 1/2 — only the transport differs.

1. **Lead** updates `herdr-context/<peer>/_state/status.json` via file API (write-temp + atomic rename per `herdr-state`):
   - `state: "busy"`, `current_task: <NNN>`, `current_task_started_at: <ISO>`
   - `queue_depth += 1`, append `{nnn, topic, arrived_at}` to `pending[]`

2. **Peer** watches the directory (or is notified out-of-band). When it sees the new request file, it:
   - Reads `_state/status.json` to load carry-forward (constraints/risks/questions)
   - Processes the task
   - Writes the answer file
   - Atomically updates `_state/status.json`: `state: "idle"`, `last_task: <NNN>`, `last_answer_*`, decrement `queue_depth`, remove from `pending[]`
   - Triggers `herdr-compact` to overwrite `_state/context-compact.md`
   - Notifies the Lead via the platform's file-watch or push mechanism (e.g. write a `done.json` in a watched location, or call back via web API)

3. **Lead** polls `_state/status.json` for completion — **same code as Tier 1 + 2** (`jq -r '.state'` + `jq -r '.last_task'`).

**Pitfall for Tier 3:** the peer MUST write a `schema_version: 1` `status.json` — partial schemas or missing keys will break polling.

---

## STEP 6 — Do other work in parallel

Don't wait. Run `lsp_diagnostics`, code review, planning, etc. while the peer processes.

---

## STEP 7 — Poll (tier-specific)

### Tier 1 + 2

```bash
STATE=herdr-context/<peer>/_state/status.json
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
herdr agent wait <peer> --until idle --timeout 600000
```

Only use this if the next user message logically depends on the result.

---

## STEP 8 — Read answer

```bash
cat herdr-context/<peer>/NNN-answer-YYYY-MM-DD-<topic>.md
```

---

## Example: multi-peer delegation

```bash
# Detect
$ herdr agent list
{"agents":[
  {"name":"peer-a","agent_status":"idle","pane_id":"w3:p3","manifest":"...opencode.toml"},
  {"name":"peer-b","agent_status":"idle","pane_id":"w3:p5","manifest":"...opencode.toml"}
]}

# Roster: 2 herdr peers, both idle
# User says "audit the IAP flow" → pick peer-a (first compatible role)
# Write: herdr-context/peer-a/004-request-<current-date>-audit-iap.md
# Ping: herdr pane run w3:p3 "..."
# Parallel: ask peer-b to do something else → herdr-context/peer-b/004-request-...md (independent NNN counter)

# Both finish at different times. Poll each independently.
```

## Pitfalls

- **Don't skip STEP 0** — assuming a peer exists wastes a write.
- **Don't pick a working peer** without asking the user; they may want a specific one even if busy.
- **Don't bundle tasks.** One request = one task = one answer.
- **Don't block on Tier 1 wait** unless the next user action depends on the result.
- **Don't mix tier conventions** in the same request — pick the peer's tier and stick to it.
- **Don't poll with stale shell patterns** — use `jq -r '.state'` against `_state/status.json` to detect task completion.
- **Don't forget to update `status.json` before pinging** — Lead must set `state = busy` + `current_task = NNN` so the peer's own state update can atomically transition back to `idle` without conflict.
- **Don't use a hard-coded Lead name.** Populate the registry Lead target and use its pane fallback if the logical name is unavailable.
- **Don't assume a direct reply happened.** Lead may verify sender and recipient transcripts during smoke tests; no `[REPLY]` means escalate.
