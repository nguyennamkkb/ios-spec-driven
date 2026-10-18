---
name: ios-roadmap
description: Bước 7/7 của bộ spec iOS SwiftUI — dựng ma trận truy vết toàn chuỗi (F → SCR → WF → FL → FR → PH) và roadmap triển khai tối thiểu 15 phase (spec/07-roadmap.md), mỗi phase có mục tiêu, ID được phủ, phụ thuộc, tiêu chí hoàn thành demo được và cấp /q-plan gợi ý, mỗi task trace về FR/SCR/DM/TOK/NFR. Dùng khi người dùng muốn roadmap, implementation plan, chia phase, ma trận ID, hoặc gọi /ios-roadmap.
---

# ios-roadmap — Ma trận và lộ trình triển khai

Vị trí trong chuỗi: **bước 7/7** · Đọc toàn bộ `spec/` qua registry · Ghi ra `spec/07-roadmap.md` (ma trận `00-matrix.md` do script sinh).

Roadmap là cầu nối từ spec sang code: mỗi phase sau này sẽ được đưa vào `/q-plan` để lập kế hoạch chi tiết rồi code. Vì vậy mỗi phase phải **nhỏ đủ để làm trọn**, **có thứ demo được khi xong**, và **mang theo danh sách ID** để người code biết phải đọc mục spec nào.

## Trước khi bắt đầu

1. `SKILL_DIR` = thư mục chứa file này. Đọc `SKILL_DIR/references/spec-conventions.md` và `SKILL_DIR/references/phase-guide.md`.
2. Gate: `python3 SKILL_DIR/scripts/trace.py gate 01-prd 02-design-direction 03-screens 04-wireframes 05-flows 06-logic`. Chưa `approved` → dừng, báo file chặn.
3. Chạy `trace.py scan --layer 6`. **Phải 0 lỗi** trước khi viết roadmap — roadmap xây trên spec có lỗ hổng sẽ mang lỗ hổng đó vào code. Còn lỗi thì dừng, báo người dùng và skill nào cần chạy lại.

## Quy trình

1. **Đồ thị phụ thuộc**: từ registry, xác định cái gì phải có trước cái gì: DM trước FR dùng nó; FR trước màn hình hiển thị nó; TOK/thành phần UI dùng chung trước màn hình; cấu trúc điều hướng trước luồng. Viết dạng Mermaid hoặc danh sách.
2. **Chia phase** theo khung trong `phase-guide.md` (≥ 15 phase, ID bằng `trace.py next-id PH`). Mỗi phase:
   - Mục tiêu một câu, và **tiêu chí hoàn thành demo được** ("chạy app, ghi một mục, tắt mở lại vẫn còn").
   - `Depends:` chỉ trỏ tới phase số nhỏ hơn.
   - `QPlan:` cấp gợi ý L1–L4 cho `/q-plan` (theo bảng trong `phase-guide.md`).
   - Danh sách ID được phủ (SCR, FR, DM, TOK) — đây là "đọc trước khi code".
3. **Task** `PH-NN.TNN` (ID bằng `next-id PH-NN.T`): mỗi task một đơn vị việc, `Trace:` tới FR, SCR, DM, TOK hoặc NFR. Mỗi FR phải xuất hiện ở ít nhất một task.
4. **Rủi ro**: phase nào rủi ro cao (API hệ thống mới, quyền, hiệu năng), cách giảm rủi ro (spike sớm, làm trước).
5. Chạy `trace.py scan` (đầy đủ 7 tầng): mọi FR có task, ≥ 15 phase, phụ thuộc đúng chiều. Ma trận `00-matrix.md` được sinh tự động.

## Self-check

- ≥ 15 phase, mỗi phase có mục tiêu, tiêu chí demo được, Depends, QPlan, danh sách ID.
- Không phase nào là "độn": mỗi phase tạo ra thay đổi người dùng hoặc dev thấy được.
- Không phase nào quá lớn (quá ~8 task hoặc quá ~10 FR thì tách).
- Mọi FR xuất hiện trong ít nhất một task; mọi task có Trace.
- Thứ tự tôn trọng đồ thị phụ thuộc (không làm UI trước dữ liệu nó cần).
- Có phase cho accessibility, test và chuẩn bị phát hành.
- Có mục rủi ro.

## Đầu ra

Copy `SKILL_DIR/assets/07-roadmap.template.md` thành `spec/07-roadmap.md`.

## Kết thúc bước (gate)

1. `status: review`, `trace.py scan` 0 lỗi.
2. Trình bày: bảng phase (ID, tên, QPlan, số task, demo), tỷ lệ coverage từ `00-matrix.md`, rủi ro lớn nhất.
3. Dừng chờ duyệt. Sau khi approved, gợi ý người dùng bắt đầu bằng `/q-plan` cho `PH-01`, đưa kèm danh sách ID của phase làm ngữ cảnh.

## Bẫy thường gặp

- **Độn cho đủ 15**: tách "viết code" thành "viết code phần 1, phần 2". Mỗi phase phải có demo khác nhau.
- **Phase theo tầng kỹ thuật** (làm hết model, rồi hết view, rồi hết test) → không demo được gì tới cuối. Ưu tiên lát cắt dọc: mỗi phase xong một tính năng chạy được.
- **Quên phần không phải màn hình**: thông báo, widget, quyền, migrate dữ liệu, accessibility, App Store.
- **Test dồn cuối**: mỗi phase có AC của FR làm tiêu chí; phase test cuối chỉ là kiểm thử tổng.
