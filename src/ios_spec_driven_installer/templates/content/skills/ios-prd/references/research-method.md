# Phương pháp nghiên cứu và chấm điểm

## 1. Chọn đối thủ

| Nhóm | Số lượng | Cách tìm |
|---|---|---|
| Trực tiếp (cùng bài toán, cùng nền tảng) | 3–5 | Từ khoá chính trên App Store, bảng xếp hạng danh mục |
| Gián tiếp (giải bài toán bằng cách khác) | 1–2 | Ứng dụng ghi chú, nhật ký, tính năng sẵn của iOS |
| Nền tảng | 1 | Tính năng Apple tự làm có thể thay thế app (ví dụ: ứng dụng có sẵn, API hệ thống) |

Không chọn đối thủ chỉ vì nổi tiếng. Đối thủ đáng xem là đối thủ mà persona của bạn **đang thực sự dùng**.

## 2. Đọc review để tìm điểm đau

- Ưu tiên review 2–3 sao: người dùng vẫn dùng nhưng có lý do bực mình cụ thể.
- Gom review theo chủ đề; một chủ đề lặp lại ở ≥ 2 đối thủ là một `MKT` mạnh.
- Ghi lại theo dạng: *hiện tượng* → *hệ quả cho sản phẩm*.

Ví dụ một MKT tốt:

```markdown
### MKT-03 · Người dùng bỏ app vì ghi nhận mất quá nhiều bước
Source: <link trang review> (truy cập 2026-10-17)
Status: active

Review 2–3 sao của hai đối thủ lặp lại phàn nàn phải qua nhiều màn hình mới ghi được một mục.
Hệ quả: tốc độ ghi nhận là tiêu chí cạnh tranh; đo bằng số chạm từ lúc mở app.
```

Ví dụ một MKT tồi (bị cấm): "Thị trường app sức khoẻ tinh thần đang tăng trưởng mạnh." — không có nguồn, không có hệ quả cho sản phẩm.

## 3. Chấm RICE cho mỗi F

| Thành phần | Thang | Hỏi |
|---|---|---|
| Reach | 1–10 | Bao nhiêu % persona chạm tới tính năng này mỗi tuần? (10 = gần như tất cả) |
| Impact | 0.25 / 0.5 / 1 / 2 / 3 | Giải đau lớn tới đâu? Trace về MKT nào? |
| Confidence | 50% / 80% / 100% | Có bao nhiêu bằng chứng (MKT có nguồn) so với giả định? |
| Effort | tuần-người | Ước lượng thô cho một dev iOS |

Điểm = Reach × Impact × Confidence ÷ Effort. Dùng điểm để **sắp xếp và tranh luận**, không dùng thay quyết định của người dùng.

## 4. Gán Priority

- **Must**: thiếu thì sản phẩm không giải được vấn đề cốt lõi của persona chính.
- **Should**: tăng giá trị rõ rệt, có thể ra mắt mà chưa có.
- **Could**: tốt nếu còn thời gian.
- **Won't**: đã cân nhắc và quyết định không làm ở phiên bản này (ghi lý do; đây là thông tin quan trọng cho các bước sau).
