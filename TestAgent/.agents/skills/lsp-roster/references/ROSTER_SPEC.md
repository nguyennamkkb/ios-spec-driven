# SLP ROSTER SPECIFICATION & ROLE CALIBRATION
> Tài liệu tham chiếu chi tiết về quản lý danh bạ năng lực và nâng cấp độ tin cậy role

---

## 1. Thang đo Độ tin cậy Role (Confidence Progression)

| Mức độ tin cậy | Ý nghĩa | Quyền hạn & Phân việc |
| :--- | :--- | :--- |
| **`provisional`** | Mới khởi tạo, chưa có bằng chứng thực chứng trong repo này. | Chỉ giao task nhỏ, khảo sát (`no-write`) hoặc task có review độc lập. |
| **`calibrated`** | Đã hoàn thành $\ge 1$ task delivery thành công với evidence rõ ràng. | Có thể giao các task bounded scope độc lập trong sở trường đã chứng minh. |
| **`established`** | Đã hoàn thành $\ge 3$ task phức tạp, pass toàn bộ verification và không gây regression. | Có thể giao các module trọng yếu hoặc chỉ định làm Reviewer/Architect seat trong Council. |

---

## 2. Quy tắc Điều chỉnh Danh bạ (Lead Only)

- Sau mỗi Handback thành công $\rightarrow$ Lead cập nhật trường `evidence` trong `peers.json` với link file answer.
- Nếu một peer liên tục vi phạm boundary hoặc tạo lỗi $\rightarrow$ Lead hạ confidence về `provisional` hoặc thêm mục vào `avoid_without_review`.
