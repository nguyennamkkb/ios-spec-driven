---
name: ios-logic
description: Bước 6/7 của bộ spec iOS SwiftUI — viết phần logic đáp ứng toàn bộ mô tả trước đó (spec/06-logic/) gồm yêu cầu chức năng FR theo cú pháp EARS với tiêu chí chấp nhận AC kiểm thử được, data model DM, state machine và edge case, mỗi FR trace tới khối màn hình SCR.B hoặc cạnh luồng FL.E. Dùng khi người dùng muốn functional requirements, business logic, data model, acceptance criteria, "phần logic", hoặc gọi /ios-logic.
---

# ios-logic — Yêu cầu chức năng và dữ liệu

Vị trí trong chuỗi: **bước 6/7** · Đọc `01-prd.md` (NFR), `03-screens/`, `04-wireframes/`, `05-flows.md` · Ghi ra `spec/06-logic/` · Bước sau: `ios-roadmap`.

Bước này biến "màn hình có gì" và "đi từ đâu tới đâu" thành **hành vi kiểm thử được**. Mục tiêu là đủ (mọi khối không tĩnh và mọi cạnh có logic đều có FR) nhưng không viết code — code là việc của roadmap và các phase.

## Trước khi bắt đầu

1. `SKILL_DIR` = thư mục chứa file này. Đọc `SKILL_DIR/references/spec-conventions.md` và `SKILL_DIR/references/ears-guide.md`.
2. Gate: `python3 SKILL_DIR/scripts/trace.py gate 01-prd 03-screens 04-wireframes 05-flows`. Chưa `approved` → dừng, báo file chặn.
3. Chạy `trace.py scan --layer 6` để lấy danh sách lỗi `[coverage] SCR-xx.Byy chưa có FR` — đó chính là danh sách việc cần làm.

## Quy trình

1. **Lập danh sách cần logic**: mọi `SCR.B` không `Static: true`, và mọi `FL.E` có điều kiện, dữ liệu truyền theo, hoặc tác động lên dữ liệu.
2. **Chia nhóm file** theo miền: `FR-<nhóm>.md` (ví dụ `FR-checkin.md`, `FR-history.md`, `FR-reminder.md`, `FR-privacy.md`). Copy `SKILL_DIR/assets/FR.template.md` cho từng nhóm.
3. **Viết FR** (ID bằng `trace.py next-id FR`): mỗi FR một hành vi, theo một trong 5 mẫu EARS, `Trace:` tới `SCR.B` hoặc `FL.E` mà nó phục vụ. Mỗi FR có ≥ 1 `FR-NNN.ACn` (ID bằng `next-id FR-NNN.AC`) dạng Given/When/Then với giá trị đo được.
4. **Cụ thể hoá NFR**: mỗi NFR liên quan (lưu trữ cục bộ, khoá app, hiệu năng, quyền riêng tư) thành FR có AC đo được, trace tới khối/cạnh nơi nó xảy ra.
5. **Data model** (`spec/06-logic/data-model.md` từ `SKILL_DIR/assets/data-model.template.md`): mỗi thực thể `DM-NN` trace tới FR cần nó; trường, kiểu, ràng buộc, quan hệ; cách lưu (phù hợp NFR — ví dụ SwiftData cục bộ) và chiến lược migrate.
6. **State machine**: cho mọi thứ có nhiều trạng thái theo thời gian (chuỗi ngày liên tiếp, lịch nhắc, đồng bộ), viết bảng trạng thái → sự kiện → trạng thái mới trong file FR của nhóm đó.
7. **Edge case**: với mỗi nhóm, liệt kê ca biên (đổi múi giờ, nửa đêm, dữ liệu rỗng, xoá rồi hoàn tác, quyền bị thu hồi) và FR nào xử lý.
8. Chạy `trace.py scan` tới khi không còn lỗi coverage của tầng 06.

## Self-check (mỗi file)

- Mọi FR đúng một mẫu EARS và chỉ mô tả một hành vi.
- Mọi FR có `Trace:` tới SCR.B hoặc FL.E, và ≥ 1 AC có giá trị đo được.
- Không có code Swift, tên class hay chi tiết hiện thực (trừ lựa chọn lưu trữ ở data model).
- NFR liên quan đã được cụ thể hoá thành FR.
- Có state machine cho hành vi nhiều trạng thái, và mục edge case.
- Không có hành vi mâu thuẫn với NFR (ví dụ gửi dữ liệu lên server khi NFR là chỉ lưu cục bộ).

## Kết thúc bước (gate)

1. Mọi file `status: review`. `trace.py scan` không còn lỗi tầng 06.
2. Trình bày: số FR theo nhóm, số DM, các state machine, edge case quan trọng, mọi chỗ phải chọn giữa nhiều cách hiểu.
3. Dừng chờ duyệt. Bước sau: `ios-roadmap`.

## Bẫy thường gặp

- **Viết code thay yêu cầu**: "dùng `@Observable` class MoodStore…" → đó là quyết định của phase, không phải FR.
- **AC không đo được**: "tải nhanh" → "hiển thị trong ≤ 300 ms với 365 mục".
- **FR gộp nhiều hành vi** bằng "và" → tách ra, mỗi FR một hành vi để roadmap gán task được.
- **Thiết kế thừa**: thêm đồng bộ, tài khoản, analytics không có trong PRD → ghi CR.
- **Bỏ quên cạnh luồng**: chuyển màn hình có điều kiện (đã ghi hôm nay chưa?) cũng cần FR.
