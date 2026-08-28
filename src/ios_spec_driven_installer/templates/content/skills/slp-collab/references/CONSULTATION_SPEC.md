# SLP CONSULTATION SPECIFICATION & TEMPLATES
> Tài liệu tham chiếu chi tiết về Consultation Protocols (Blocking vs Non-Blocking)

---

## 1. Phân biệt Blocking vs Non-Blocking

| Tiêu chí | `Blocking: true` | `Blocking: false` |
| :--- | :--- | :--- |
| **Bản chất** | Kết quả tư vấn quyết định trực tiếp việc triển khai tiếp theo. | Chỉ xin ý kiến tham khảo thứ yếu, không làm dừng tiến độ chính. |
| **Trạng thái Peer cha** | Bắt buộc giữ `state: "busy"`. | Có thể tiếp tục các phần việc độc lập khác. |
| **Điều kiện Handback** | Cấm xuất xưởng Handback trước khi nhận và tích hợp kết quả tư vấn. | Có thể hoàn tất trước; trích dẫn kết quả tư vấn sau nếu dùng. |
| **Hủy bỏ (Cancel)** | Chỉ Lead mới có thẩm quyền hủy blocking consultation. | Peer cha có thể tự hủy nếu không còn cần thiết. |

---

## 2. Mẫu Consultation Request Hoàn chỉnh
Lưu tại `herdr-context/<owner>/<NNN>-consultation-YYYY-MM-DD-<topic>.md`:

```markdown
# Consultation — Audio Session Category Selection

**Parent Task:** peer-a/002
**Requested Role:** Architect / Audio Specialist
**Impact:** high
**Blocking:** true

## Question
Cần xác định cấu hình `AVAudioSession` nào vừa hỗ trợ phát nhạc nền, vừa cho phép âm thanh chỉ đường (turn-by-turn ducking) không bị gián đoạn trên CarPlay?

## Context & References
- `AudioService.swift:45-60`
- `spec/PDR-carplay-ios.md` mục 4.2

## Required Output
- Khuyến nghị cấu hình category và options cụ thể kèm code snippet.
- Bằng chứng trích dẫn từ Apple AVFoundation documentation.
- Các rủi ro tiềm ẩn khi chuyển đổi giữa Bluetooth và CarPlay có dây.
```
