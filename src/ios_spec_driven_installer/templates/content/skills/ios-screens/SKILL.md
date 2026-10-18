---
name: ios-screens
description: Bước 3/7 của bộ spec iOS SwiftUI — biến danh sách tính năng F thành danh mục màn hình và một file đặc tả cho mỗi màn hình (spec/03-screens/), nêu mục tiêu, các khối chức năng SCR.B, phương án triển khai tốt nhất và điểm hấp dẫn, mọi mục có ID trace về PRD và design direction; luôn lên danh mục và viết splash + onboarding trước tiên. Dùng khi người dùng muốn liệt kê màn hình, phân tích "feature screen", quyết định mỗi màn hình có gì, màn hình onboarding hay splash, hoặc gọi /ios-screens.
---

# ios-screens — Danh mục và đặc tả màn hình

Vị trí trong chuỗi: **bước 3/7** · Đọc `01-prd.md`, `02-design-direction.md` · Ghi ra `spec/03-screens/` · Bước sau: `ios-wireframe`.

Mỗi file màn hình trả lời: người dùng đến đây **để làm gì**, màn hình đưa ra **những khối chức năng nào theo thứ tự giá trị**, và **cách triển khai nào tốt nhất** cho khối quan trọng nhất. File màn hình **không mô tả bố cục** (trên/dưới/trái/phải, card, kích thước) — đó là việc của wireframe. Tách như vậy để agent wireframe có không gian bố cục thay vì chép lại một bố cục thô đã bị định sẵn.

## Trước khi bắt đầu

1. `SKILL_DIR` = thư mục chứa file này. Đọc `SKILL_DIR/references/spec-conventions.md` (luật chung, thắng khi mâu thuẫn), `SKILL_DIR/references/screen-guide.md` và **`SKILL_DIR/references/onboarding-screens.md`** (launch screen, splash, onboarding).
2. Gate: `python3 SKILL_DIR/scripts/trace.py gate 01-prd 02-design-direction`. Chưa `approved` → dừng và báo file chặn.
3. Đọc `spec/00-registry.md` (chạy `scan` trước nếu chưa có) để biết toàn bộ F, PER, DD hiện có. Chỉ mở chi tiết mục cần dùng (`trace.py context F-03`).

## Quy trình

### Giai đoạn A — Danh mục màn hình (gate nội bộ)

**Splash và onboarding luôn đi trước.** Trải nghiệm lần mở đầu tiên quyết định thời điểm xin quyền và dữ liệu cá nhân hoá mà màn hình chính dùng, nên chốt nó trước rồi mới tới phần còn lại.

1. **Splash + onboarding** theo `onboarding-screens.md`: quyết định có splash không, chọn kiểu onboarding (ít bước nhất có thể, bỏ qua được), xác định launch screen giống màn hình nào và cách xử lý người dùng quay lại. Các màn hình này nhận số nhỏ nhất (`SCR-01` = splash nếu có, tiếp theo là các bước onboarding) và có field `Kind: splash` / `Kind: onboarding`.
2. Gom các `F` còn lại thành màn hình chính theo **mục tiêu người dùng**, không theo tính năng: một màn hình phục vụ một mục tiêu chính, có thể gồm nhiều F (cách gom trong `screen-guide.md`).
3. Lấy ID bằng `trace.py next-id SCR` cho từng màn hình, theo đúng thứ tự trên.
4. Ghi `spec/03-screens/_inventory.md` từ `SKILL_DIR/assets/_inventory.template.md`: mục **Splash và onboarding** (gồm dòng Launch screen và Người dùng quay lại) đứng đầu, rồi danh mục màn hình chính, ma trận F → SCR, và các F cố ý chưa có màn hình (chỉ được là Could/Won't, kèm lý do).
5. Chạy `trace.py scan` — mọi F Must/Should phải có màn hình trong ma trận.
6. Đặt inventory `status: review` và **dừng chờ người dùng duyệt danh mục**. Thêm/bớt một màn hình lúc này rẻ; sau khi đã viết 12 file và wireframe thì rất đắt.

### Giai đoạn B — Một file cho mỗi màn hình

Chỉ bắt đầu khi `_inventory.md` đã `approved`. Viết **splash và các bước onboarding trước**, theo thứ tự ID, áp dụng thêm mục 6 của `onboarding-screens.md`; sau đó mới tới màn hình chính. Làm **từng màn hình một**; trước mỗi màn hình, đọc lại mục này và danh sách bẫy cuối file (chất lượng thường giảm dần ở các màn hình sau).

Với mỗi `SCR-NN`, copy `SKILL_DIR/assets/SCR.template.md` thành `spec/03-screens/SCR-NN-<slug>.md`:

1. **Mục tiêu**: một câu, kèm chỉ số thành công đo được (ví dụ "ghi xong một mục trong ≤ 3 chạm").
2. **Bối cảnh sử dụng**: persona nào, lúc nào, đến từ đâu, tâm trạng gì (trace PER).
3. **Khối chức năng** `SCR-NN.BNN` (ID bằng `next-id SCR-NN.B`), xếp theo thứ tự giá trị. Mỗi khối: trace F (hoặc NFR với splash/onboarding, quyền, bảo mật), chức năng, dữ liệu hiển thị/nhập, hành động người dùng làm được. Khối chỉ hiển thị nội dung tĩnh thì thêm `Static: true`.
4. **Phương án triển khai**: với khối quan trọng nhất (và khối nào có lựa chọn khó), so sánh **ít nhất 2 phương án**, đánh giá theo DD liên quan, chọn một và nêu lý do. Đây là nơi trả lời "triển khai thế nào là tốt nhất, giá trị nhất".
5. **Điểm hấp dẫn**: 1–2 khoảnh khắc tạo cảm xúc tích cực, trace DD, mô tả bằng hành vi và cảm giác, không bằng hình.
6. **Trường hợp biên**: lần đầu mở, chưa có dữ liệu, dữ liệu rất nhiều, mất quyền truy cập, lỗi.

## Self-check (mỗi file màn hình)

- Mục tiêu một câu, có chỉ số đo được.
- (Splash/onboarding) Có `Kind:`, số ID nhỏ hơn mọi màn hình chính, bỏ qua được, không chứa điều khoản/xin đánh giá/hướng dẫn dùng iOS.
- Mọi khối có `Trace:` tới F (hoặc NFR); F chính của màn hình khớp với `_inventory.md`.
- Khối xếp theo thứ tự giá trị, có dữ liệu và hành động.
- Có ít nhất một so sánh 2 phương án kèm lựa chọn và lý do theo DD.
- Có điểm hấp dẫn trace DD.
- Có trường hợp biên cho: lần đầu, rỗng, lỗi.
- Không có từ chỉ vị trí, kích thước, màu, hay tên component bố cục (card, grid, top bar…).
- Không thêm tính năng không có trong PRD (nếu thấy thiếu → ghi CR).

## Kết thúc bước (gate)

1. Mọi file màn hình `status: review`. Chạy `trace.py scan` và sửa lỗi thuộc `03-screens/`.
2. Trình bày: phần splash + onboarding trước (kiểu đã chọn, số bước, quyền xin ở đâu), rồi bảng màn hình chính (ID, tên, mục tiêu, số khối), các lựa chọn phương án quan trọng, CR đã ghi (nếu có), câu hỏi mở.
3. Dừng chờ duyệt. Người dùng đồng ý thì đặt `approved` cho các file được duyệt. Bước sau: `ios-wireframe`.

## Bẫy thường gặp

- **Màn hình = tính năng** (mỗi F một màn hình) → app bị phân mảnh. Gom theo mục tiêu.
- **Lấn sang wireframe**: "nút lớn ở cuối màn hình, card bo góc" → chỉ nói chức năng và thứ tự giá trị.
- **Phương án giả**: hai phương án mà một cái rõ ràng tồi chỉ để có cái so sánh. Hai phương án phải đều khả thi.
- **Quên màn hình phụ**: cấp quyền, cài đặt, trạng thái khoá app — nếu PRD có NFR liên quan thì cần màn hình.
- **Onboarding dài như sách hướng dẫn**: 6 slide giới thiệu tính năng. Người dùng nhớ được việc họ đã làm, không nhớ slide họ đã lướt — ưu tiên cho làm thử.
- **Nhầm launch screen với splash**: launch screen không có chữ, không logo trừ khi màn hình đầu có, và không phải SCR.
- **Xin mọi quyền ngay lần mở đầu**: chỉ xin trong onboarding quyền mà app không chạy được nếu thiếu; còn lại xin khi người dùng chạm tới tính năng.
- **Tự thêm tính năng** vì "app nào cũng có" → ghi CR, không tự thêm.
