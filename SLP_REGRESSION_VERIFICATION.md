# Verification Brief — SLP skills regression (commit `38a93bb`)

**Repo:** `ios-spec-driven` · **Branch:** `main` · **HEAD khi viết:** `38a93bb`

**Claim cần xác minh:** commit `38a93bb` ("restore base SLP skill state") vô tình revert các fix của commit `7527143`, và tạo ra 1 lỗi nhất quán mới trong `taskctl.sh`.

**Nguồn đối chiếu (bắt buộc chạy):**

```bash
git show 7527143 --stat
git diff 7527143 HEAD -- src/ios_spec_driven_installer/templates/content/skills/
```

> Lưu ý: các fix dưới đây do `7527143` tạo, **không phải** `a02d424`. Commit `a02d424` chỉ sửa `slp-init/scripts/bootstrap.sh`.

---

## V1 — `slp-open.sh`: in warning sai mỗi lần inject thành công (BUG logic)

**File:** `src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/slp-open.sh:286-299`

Hiện tại (HEAD):

```sh
286:  if [ "$READY" = "yes" ]; then
287:    if herdr pane run "$PANE_ID" "$RESUME_PROMPT" >/dev/null 2>&1; then
292:      case "$ENGINE" in
293:        pi|omp|cline)
294:          herdr pane send-keys "$PANE_ID" ENTER >/dev/null 2>&1 || true
295:          printf 'slp-open: sent Enter to %s pane %s\n' "$ENGINE" "$PANE_ID" >&2
296:          ;;
297:      esac
298:      printf 'slp-open: WARNING — failed to inject auto-resume prompt into %s\n' "$PANE_ID" >&2   # <-- thiếu `else`
299:    fi
```

- **Kỳ vọng:** dòng 298 chỉ in khi `herdr pane run` **thất bại**.
- **Thực tế:** nằm trong nhánh `then` → in **mọi lần inject thành công**.
- **Bằng chứng fix gốc:** `7527143` thêm đúng 1 dòng `else` trước dòng `printf` đó.

  ```bash
  git show 7527143 -- src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/slp-open.sh | sed -n '/pi|omp|cline/,+8p'
  git diff 7527143 HEAD -- src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/slp-open.sh   # phải thấy "-    else"
  ```

- **Cách verify độc lập (runtime):** mở 1 peer bằng `bash .agents/skills/slp-collab/scripts/slp-open.sh <peer> --restored` với pane đang `idle`; quan sát stderr → luôn có `WARNING — failed to inject` dù inject OK. Hoặc đọc tĩnh: không tồn tại `else` giữa dòng 297 và 298.
- **Tác động:** false alarm; Lead mất khả năng phân biệt inject thành công/thất bại.

---

## V2 — `slp-send.sh`: mất auto-detect Herdr env

**File:** `src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/slp-send.sh:12-13`

```sh
12: [ "${HERDR_ENV:-}" = 1 ] || fail 'Run inside a Herdr-managed pane.'
13: [ -n "${HERDR_WORKSPACE_ID:-}" ] || fail 'Missing HERDR_WORKSPACE_ID.'
```

- **Kỳ vọng (`7527143`):** nếu thiếu `HERDR_ENV` → dò bằng `herdr workspace list`; nếu thiếu `HERDR_WORKSPACE_ID` → lấy từ `herdr workspace list` hoặc prefix `.Lead.pane_id` trong `peers.json`.
- **Thực tế:** hard-fail ngay.
- **Bằng chứng:**

  ```bash
  git diff 7527143 HEAD -- src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/slp-send.sh
  ```

- **Verify:** `env -u HERDR_ENV -u HERDR_WORKSPACE_ID bash src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/slp-send.sh Lead "x"` → phải thoát 1 với `Run inside a Herdr-managed pane.`

---

## V3 — `slp-send.sh`: ENTER nudge chỉ còn `cline|claude`, không fallback engine

**File:** `src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/slp-send.sh:48-56`

```sh
51: if [ "$TARGET" != Lead ]; then
52:   target_engine=$(jq -r --arg target "$TARGET" '.peers[$target].engine // empty' "$REGISTRY" 2>/dev/null || true)
53:   case "$target_engine" in
54:     cline|claude) herdr pane send-keys "$PANE" ENTER >/dev/null 2>&1 || true ;;
55:   esac
56: fi
```

- **Kỳ vọng (`7527143`):** cover `pi|omp|cline`, và `TARGET_ENGINE` có 3 tầng fallback: `.engine` trong registry → `.agent` trong live `MATCH` → parse từ tên peer dạng `<role>-<engine>`.
- **Thực tế:** chỉ đọc registry; peer `pi`/`omp` hoặc registry thiếu `engine` → không nudge ENTER → prompt nằm trong input buffer, không submit.
- **Bằng chứng:** `git diff 7527143 HEAD -- src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/slp-send.sh` (khối `case "$TARGET_ENGINE"`).

---

## V4 — `taskctl.sh`: mất subcommand `sync` + callback parsing kém chịu lỗi

**File:** `src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/taskctl.sh`

- `sync` không còn: usage tại dòng 192-193 chỉ còn `show <id> | dashboard [--html] | import-existing`; `grep -n sync taskctl.sh` → không kết quả. (`7527143` thêm `sync_tasks()` auto đối chiếu `NNN-answer-*.md` → đánh dấu task `done`.)
- `callback` (dòng 559-587) so với `7527143` đã mất:
  - strip quotes/backticks và normalize verdict uppercase + whitelist (`CONFIRM|CONFIRM_WITH_FIXES|PARTIAL|CHALLENGE|REJECT`);
  - resolve path tương đối (`$CONTEXT_DIR/$path`, `$CONTEXT_DIR/$peer/$path`) và normalize về canonical path;
  - fallback match theo `basename` (hiện chỉ so exact `.answer_path==$a`, dòng 575).
- **Bằng chứng:** `git diff 7527143 HEAD -- src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/taskctl.sh`
- **Tác động:** callback từ peer truyền path tương đối hoặc verdict chữ thường → `fail 'callback answer does not exist'` / không match task → dashboard (`DASHBOARD.md`, `tasks.json`) stale.

---

## V5 — `taskctl.sh`: mismatch `TASK: ` prefix (BUG mới, xuất hiện ở HEAD)

- `new` in ra có prefix, dòng **511**: `printf 'TASK: %s\n' "$ID";;`
- Nhưng **không nơi nào strip prefix**: `require_task` dòng **164** `jq -e --arg id "$1" '.tasks | has($id)'`; `promote/dispatch/status/verify/decision/show` (dòng 556-557, 580) dùng `$1` thô.
- **Bằng chứng duy nhất chứa `TASK:` trong toàn bộ scripts:**

  ```bash
  grep -rn 'TASK:' src/ios_spec_driven_installer/templates/content/skills/
  # → src/.../slp-collab/scripts/taskctl.sh:511
  ```

- **Kỳ vọng:** hoặc `new` in ID thô, hoặc mọi consumer strip `${1#TASK: }` (như `4926477` và `7527143` đều làm).
- **Tác động khớp doc:** `src/ios_spec_driven_installer/templates/content/skills/slp-lead/SKILL.md:139-140` hướng dẫn

  ```bash
  ID=$(bash .agents/skills/slp-collab/scripts/taskctl.sh new "<peer>" "<title>" --request="$REQ_PATH")
  bash .agents/skills/slp-collab/scripts/taskctl.sh dispatch "$ID"
  ```

  → `ID` = `TASK: 001` → `dispatch` fail `unknown task: TASK: 001`.
- **Verify (static):** `sed -n '164p;511p' src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/taskctl.sh`
- **Verify (runtime):** trong workspace có `herdr-context/_registry/peers.json`, chạy `new` rồi `dispatch "$ID"` với ID vừa in → tái hiện fail.

---

## Ngoài phạm vi (decision của bạn, KHÔNG coi là bug)

`statectl.sh` (thêm bởi `7527143`) ↔ `update_state.sh` (bản hiện tại). Bạn đã chốt "bản này là gốc", nên **không** đưa vào tiêu chí fix. Chỉ cần xác nhận mọi reference trong docs (`slp-lead`, `slp-peer`, `slp-peer-knowledge`, `slp-state`) trỏ đúng `update_state.sh` và không còn `statectl`.

---

## Tiêu chí nghiệm thu

1. `git diff 7527143 HEAD -- src/ios_spec_driven_installer/templates/content/skills/slp-collab/scripts/slp-open.sh` không còn hunk `-    else`.
2. **V1:** chạy `slp-open.sh --restored` trên pane idle → stderr **không** có `WARNING — failed to inject` khi inject thành công.
3. **V2:** `env -u HERDR_ENV -u HERDR_WORKSPACE_ID bash slp-send.sh Lead "x"` thành công khi Herdr context suy ra được.
4. **V3:** registry peer `engine=pi`/`omp` nhận được ENTER nudge; peer không có `engine` vẫn suy ra từ tên/live agent.
5. **V4:** `taskctl.sh sync` tồn tại; callback nhận path tương đối/backtick và verdict thường.
6. **V5:** `ID=$(taskctl.sh new ...)` rồi `taskctl.sh dispatch "$ID"` thành công (một trong hai: in thô, hoặc strip `TASK: ` ở mọi consumer).
7. `bash -n` pass cho toàn bộ file `.sh` thay đổi.
