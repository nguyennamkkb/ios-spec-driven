# Hướng dẫn tách và đặc tả màn hình

## 1. Gom tính năng thành màn hình

Hỏi theo thứ tự:

1. **Người dùng đang cố đạt điều gì ngay lúc này?** Mỗi câu trả lời khác nhau là một ứng viên màn hình.
2. **Các F nào được dùng cùng lúc, trong cùng một tâm trạng?** Gom chúng lại.
3. **F nào cần toàn bộ sự chú ý** (nhập liệu dài, quyết định quan trọng)? Tách riêng, thường là sheet hoặc màn hình đẩy.
4. **Có màn hình hệ thống nào bắt buộc?** Onboarding, xin quyền, cài đặt, khoá bằng sinh trắc học, màn hình lỗi toàn cục.

Kích thước hợp lý: app nhỏ 8–15 màn hình. Dưới 6 thường là đang nhồi; trên 20 thường là đang tách theo tính năng.

## 2. Thứ tự giá trị của khối

Xếp khối theo câu hỏi: "Nếu người dùng chỉ kịp làm một việc trên màn hình này, đó là việc gì?" Khối đó là `B01`. Thứ tự này là đầu vào cho thứ bậc thị giác ở wireframe, nên phải có lý do.

## 3. So sánh phương án

Mẫu:

| Tiêu chí | Phương án A: <tên> | Phương án B: <tên> |
|---|---|---|
| Số thao tác cho tác vụ chính | | |
| Phù hợp DD-xx | | |
| Rủi ro / chi phí làm | | |
| Accessibility | | |

**Chọn:** <A/B> — vì <lý do trace DD, MKT hoặc PER>.

Ví dụ khối "ghi cảm xúc" trong mood tracker: A = chọn mức trên thang 5 bậc rồi thêm thẻ; B = một thao tác kéo liên tục chọn mức, thẻ là bước tuỳ chọn. Hai phương án đều khả thi, khác nhau về tốc độ và độ chi tiết dữ liệu.

## 4. Điểm hấp dẫn

Mô tả bằng **hành vi + cảm giác**, không bằng hình:

- Tốt: "Sau khi lưu, chuỗi ngày liên tiếp tăng thêm một với phản hồi chạm nhẹ; không có pháo hoa vì DD-02 (điềm tĩnh)."
- Tồi: "Hiệu ứng confetti màu cam bay từ góc trên."

## 5. Từ cấm trong file màn hình

Vị trí: trên, dưới, trái, phải, góc, giữa, header, footer, sidebar.
Hình khối: card, grid, list cell, bubble, pill, banner, tab bar (trừ khi nói về điều hướng ở bước flow).
Thông số: mọi con số kích thước, mã màu, tên font.

Những thứ này thuộc về wireframe và design direction. Viết chúng ở đây sẽ khoá agent wireframe vào một bố cục chưa được cân nhắc.
