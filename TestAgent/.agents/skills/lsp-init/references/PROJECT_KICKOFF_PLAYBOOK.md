# SLP PROJECT KICKOFF PLAYBOOK
> Cẩm nang thực chiến khởi động dự án mới theo triết lý Supervisor – Lead – Peer (SLP) trong môi trường Herdr

---

## 1. TỔNG QUAN & NGUYÊN TẮC BẤT BIẾN

> ⛔ **ĐIỀU CẤM KỴ SỐ 1 (ANTI-SOLO INVARIANT):**
> **Lead TUYỆT ĐỐI KHÔNG ĐƯỢC tự mình đóng vai Peer để viết code, viết tài liệu deliverable, hay tự sinh file `NNN-answer-*.md` trong cùng 1 phiên.**
> Mọi Assignment Envelope bắt buộc phải được dispatch sang một **tiến trình/pane agent độc lập** (qua `herdr pane run`).
> Lead không dùng vòng lặp sleep/timeout để chờ. Gửi lệnh kèm hướng dẫn callback và chờ Peer tự báo tin về!

```mermaid
flowchart TD
    P1["Giai đoạn 1: Intake & Engine Selection\n(Hỏi Human engine: omp, codex, pi... -> Đặt tên <role>-<agent>)"] --> P2["Giai đoạn 2: Bootstrap & Pane Setup\n(Chạy bootstrap.sh -> Tự mở tab Herdr, gán mandatory skills)"]
    P2 --> P3["Giai đoạn 3: Dispatch Scout Lane (no-write)\n(Dispatch sang pane scout kèm nhắc tên skill + callback)"]
    P3 --> P4["Giai đoạn 4: Lập Kế hoạch & Dispatch Delivery\n(Dispatch sang pane engineer kèm nhắc tên skill + callback)"]
```

---

## 2. GIAI ĐOẠN 1: INTAKE & ENGINE SELECTION (LỰA CHỌN AGENT ENGINE)

### 2.1 Tiếp nhận Tài liệu Đặc tả (PDR / Spec)
- Đặt tài liệu yêu cầu sản phẩm vào thư mục `spec/` (ví dụ: `spec/PDR-carplay-ios.md`).

### 2.2 Soạn Problem Statement 1 Câu (Bắt buộc)
Lead và Human thống nhất một câu duy nhất định nghĩa dự án:
```text
Đối với [Đối tượng người dùng/Hệ thống], 
cần đạt [Kết quả quan sát được] 
trong [Ranh giới kỹ thuật/Phạm vi], 
vì [Tác động/Giá trị cốt lõi], 
không thực hiện [Các hành vi/Tính năng bị loại trừ].
```

### 2.3 Hỏi Human về Lựa chọn Agent Engine & Đặt tên `<role>-<agent>`
Lead chủ động hỏi Human: *"Dự án này bạn muốn dùng engine nào cho từng vai trò? (ví dụ: omp, codex, pi, opencode2, claude, agy...)"*.

Quy tắc đặt tên chuẩn: `<role>-<agent>`:
- `scout-omp` hoặc `scout-codex`: Chuyên nghiên cứu, khảo sát (`no-write`).
- `engineer-codex` hoặc `engineer-pi`: Chuyên viết code, unit test (`write-bounded`).
- `reviewer-pi` hoặc `reviewer-claude`: Chuyên audit bảo mật và hợp đồng (`no-write`).
- `designer-omp`: Chuyên thiết kế wireframe, flow (`no-write`).

---

## 3. GIAI ĐOẠN 2: BOOTSTRAP HẠ TẦNG & TỰ ĐỘNG MỞ TAB HERDR

### 3.1 Khởi tạo Hạ tầng & Mở Tab
```bash
# Khởi tạo mới: tự tạo cây thư mục herdr-context/, mở tab Herdr, gán 3 mandatory skills:
bash .agents/skills/lsp-init/scripts/bootstrap.sh scout-omp engineer-codex reviewer-pi

# Hoặc nếu mở lại dự án cũ, chỉ cần chạy không tham số để tự khôi phục:
bash .agents/skills/lsp-init/scripts/bootstrap.sh
```

---

## 4. GIAI ĐOẠN 3: KHẢO SÁT KIẾN TRÚC (SCOUT LANE: NO-WRITE)

### 4.1 Soạn Assignment Envelope 001
Lead soạn `herdr-context/scout-<agent>/001-request-YYYY-MM-DD-architecture-baseline.md`.
**Bắt buộc có mục:**
```markdown
## Mandatory Skills
`lsp-peer`, `lsp-state`, `lsp-collab`
```

### 4.2 Dispatch Bằng `herdr pane run` (Kèm Tên Skill & Callback)
Lead gửi task sang pane của Scout và chuyển quyền điều khiển (không polling):
```bash
LEAD_PANE=$(jq -r '.Lead.pane_id // "w1:p1"' herdr-context/_registry/peers.json)
SCOUT_PANE=$(jq -r '.peers["scout-omp"].pane_id' herdr-context/_registry/peers.json)

herdr pane run "$SCOUT_PANE" "Skills: [lsp-peer, lsp-state, lsp-collab]. Read herdr-context/scout-omp/001-request-*.md, follow it. Once done, update _state/MEMORY.md, update status.json, refresh context-compact.md, and reply: herdr pane run \"$LEAD_PANE\" \"[DONE] scout-omp: herdr-context/scout-omp/001-answer-2026-08-28-architecture-baseline.md — CONFIRM\""
```

### 4.3 Reconcile & Tạo Decision Record 001
Khi `scout-omp` chạy lệnh callback báo `[DONE]` về Lead pane, Lead đọc file `001-answer-*.md`, thẩm định và lưu quyết định tại `herdr-context/_decisions/001-architecture-baseline.md`.

---

## 5. GIAI ĐOẠN 4: LẬP KẾ HOẠCH & DISPATCH DELIVERY LANE

### 5.1 Dispatch Task 002 Sang Pane `engineer-<agent>`
```bash
ENG_PANE=$(jq -r '.peers["engineer-codex"].pane_id' herdr-context/_registry/peers.json)

herdr pane run "$ENG_PANE" "Skills: [lsp-peer, lsp-state, lsp-collab]. Read herdr-context/engineer-codex/002-request-*.md, follow it. Once done, update _state/MEMORY.md, update status.json, refresh context-compact.md, and reply: herdr pane run \"$LEAD_PANE\" \"[DONE] engineer-codex: herdr-context/engineer-codex/002-answer-2026-08-28-deliverables.md — CONFIRM\""
```

### 5.2 Kích hoạt Supervisor Giám sát
Supervisor theo dõi `_attention/`, phát hiện nếu có hiện tượng một agent tự biên tự diễn, bỏ qua skill bắt buộc hoặc bị lặp lỗi.
