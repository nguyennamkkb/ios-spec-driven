# EARS và tiêu chí chấp nhận

EARS (Easy Approach to Requirements Syntax) buộc mỗi yêu cầu có cấu trúc cố định, nên ít mơ hồ và dễ viết test. Từ khoá viết tiếng Anh, nội dung tiếng Việt.

## 5 mẫu

| Mẫu | Cú pháp | Dùng khi |
|---|---|---|
| Ubiquitous | `THE SYSTEM SHALL <hành vi>` | Luôn đúng |
| Event-driven | `WHEN <sự kiện> THE SYSTEM SHALL <hành vi>` | Phản hồi một sự kiện |
| State-driven | `WHILE <trạng thái> THE SYSTEM SHALL <hành vi>` | Đúng trong suốt một trạng thái |
| Optional feature | `WHERE <tính năng/cấu hình được bật> THE SYSTEM SHALL <hành vi>` | Phụ thuộc cài đặt |
| Unwanted behaviour | `IF <điều kiện xấu> THEN THE SYSTEM SHALL <hành vi>` | Lỗi, ngoại lệ |

Có thể ghép: `WHILE <trạng thái>, WHEN <sự kiện> THE SYSTEM SHALL …`.

## Mẫu một FR

```markdown
### FR-004 · Lưu mục cảm xúc bằng một thao tác
Trace: SCR-02.B01
Status: active

WHEN người dùng chọn một mức cảm xúc THE SYSTEM SHALL lưu một mục mới với mức đó và thời điểm hiện tại, không cần bước xác nhận.

#### FR-004.AC1 · Lưu ngay
Status: active

- Given chưa có mục nào hôm nay
- When người dùng chọn mức 4
- Then có đúng 1 mục mới với mức 4, thời điểm lệch ≤ 1 giây so với đồng hồ máy, và phản hồi chạm phát ra trong ≤ 100 ms

#### FR-004.AC2 · Không mất dữ liệu khi thoát app ngay
Status: active

- Given người dùng vừa chọn mức
- When app bị đưa xuống nền trong vòng 1 giây
- Then mục vẫn còn khi mở lại app
```

## Quy tắc cho AC

- Given/When/Then, mỗi phần một dòng.
- Then phải **quan sát được** và có **giá trị**: số lượng, thời gian, nội dung, trạng thái.
- Mỗi FR: ít nhất một AC đường chính; FR có thể thất bại thì thêm một AC cho đường lỗi.

## Bảng state machine

```markdown
| Trạng thái | Sự kiện | Điều kiện | Trạng thái mới | FR |
|---|---|---|---|---|
| streak.active(n) | lưu mục ngày mới | ngày liền kề | streak.active(n+1) | FR-010 |
| streak.active(n) | sang ngày mới | hôm qua không có mục | streak.broken | FR-011 |
```
