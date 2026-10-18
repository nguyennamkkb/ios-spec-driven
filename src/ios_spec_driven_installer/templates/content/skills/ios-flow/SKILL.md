---
name: ios-flow
description: Bước 5/7 của bộ spec iOS SwiftUI — nối các màn hình thành luồng người dùng (spec/05-flows.md) gồm điểm vào, cấu trúc điều hướng SwiftUI (TabView/NavigationStack/sheet), luồng FL và cạnh FL.E có From/To/Nav, sơ đồ Mermaid, và kiểm tra đồ thị (tới được, không ngõ cụt). Dùng khi người dùng muốn screen flow, user flow, navigation map, "nối các màn hình thế nào", hoặc gọi /ios-flow.
---

# ios-flow — Luồng và điều hướng

Vị trí trong chuỗi: **bước 5/7** · Đọc `01-prd.md` (F), `03-screens/`, `04-wireframes/` (điều khiển gây chuyển màn hình) · Ghi ra `spec/05-flows.md` · Bước sau: `ios-logic`.

Mỗi cạnh `FL.E` là một lần chuyển màn hình có thật mà code sẽ phải làm: bắt đầu từ đâu, do điều gì kích hoạt, trong điều kiện nào, bằng kiểu điều hướng nào, mang theo dữ liệu gì. Bước logic sẽ viết `FR` cho chính các cạnh này, nên cạnh nào mơ hồ thì logic sẽ đoán.

## Trước khi bắt đầu

1. `SKILL_DIR` = thư mục chứa file này. Đọc `SKILL_DIR/references/spec-conventions.md` (luật chung) và `SKILL_DIR/references/navigation-guide.md`.
2. Gate: `python3 SKILL_DIR/scripts/trace.py gate 03-screens 04-wireframes`. Chưa `approved` → dừng, báo file chặn.
3. Đọc `00-registry.md` để có danh sách SCR, F. Trong wireframe chỉ cần mục **Tương tác** và **Trạng thái** (nơi sinh ra chuyển màn hình).

## Quy trình

1. **Điểm vào**: liệt kê mọi cách người dùng vào app (`first-launch`, `launch`, `notification`, `widget`, `deeplink`, `shortcut`, `live-activity`) mà PRD/NFR có nhắc tới, và màn hình mỗi điểm vào dẫn tới.
2. **Cấu trúc điều hướng**: chốt khung tổng — có TabView không, mấy tab, mỗi tab một NavigationStack gốc nào, màn hình nào là sheet/fullScreenCover toàn cục. Giải thích lựa chọn bằng DD/PER. Nên khớp với kiến trúc dự án (nếu dự án dùng skill kiến trúc riêng, tuân theo nó).
3. **Luồng** `FL-NN` (ID bằng `trace.py next-id FL`): mỗi luồng phục vụ một F hoặc một hành trình (onboarding, check-in hằng ngày…), `Trace:` tới F. Trong luồng, mỗi bước chuyển là một cạnh `FL-NN.ENN` (ID bằng `next-id FL-NN.E`) với:
   - `From:` `SCR-xx` hoặc `ENTRY:<tên>` · `To:` `SCR-yy` · `Nav:` một trong `push`, `sheet`, `fullScreenCover`, `tab`, `replace`, `pop`, `dismiss`.
   - Nội dung: trigger (điều khiển/slot nào trong wireframe), điều kiện, dữ liệu truyền theo, và **đường quay về**.
   - Luồng lỗi và luồng huỷ cũng là cạnh — đừng chỉ vẽ đường hạnh phúc.
4. **Bản đồ tổng**: một sơ đồ Mermaid cho toàn app, và một sơ đồ nhỏ cho mỗi luồng phức tạp. Node đặt tên không có dấu gạch (`SCR02["SCR-02 Check-in"]`) để Mermaid không hiểu nhầm.
5. Chạy `trace.py scan`: script tự kiểm tra mọi SCR có trong cạnh nào đó, tới được từ một ENTRY, và màn hình vào bằng `fullScreenCover`/`replace` có đường ra.

## Self-check

- Mọi điểm vào PRD/NFR nhắc tới đều có cạnh `ENTRY:`.
- Cấu trúc điều hướng tổng được chốt và có lý do.
- Mọi luồng trace tới F; mọi cạnh có From, To, Nav, trigger, dữ liệu.
- Mọi sheet/fullScreenCover có cạnh `dismiss` hoặc đường ra.
- Có luồng lỗi/huỷ cho các tác vụ có thể thất bại.
- Sơ đồ Mermaid khớp với các cạnh đã định nghĩa.
- Scan không báo màn hình không tới được hoặc ngõ cụt.

## Đầu ra

Copy `SKILL_DIR/assets/05-flows.template.md` thành `spec/05-flows.md`.

## Kết thúc bước (gate)

1. `status: review`, chạy `trace.py scan`, sửa lỗi `[flow]`.
2. Trình bày: cấu trúc điều hướng, danh sách luồng (ID, F, số cạnh), sơ đồ tổng, câu hỏi mở.
3. Dừng chờ duyệt. Bước sau: `ios-logic`.

## Bẫy thường gặp

- **Chỉ có đường hạnh phúc**: quên huỷ, lỗi, mất quyền, đăng nhập lại.
- **Lạm dụng sheet**: tác vụ nhiều bước trong sheet lồng sheet. Xem `navigation-guide.md`.
- **Màn hình mồ côi**: có trong danh mục nhưng không cạnh nào dẫn tới — thường là màn hình cài đặt hoặc quyền.
- **Thêm màn hình mới** để luồng "khép kín" → ghi CR cho bước 3, không tự tạo SCR.
