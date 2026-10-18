# Chọn kiểu điều hướng trong SwiftUI

| Nav | Dùng khi | Không dùng khi | Ghi chú SwiftUI |
|---|---|---|---|
| `push` | Đi sâu vào chi tiết trong cùng ngữ cảnh; người dùng có thể quay lại | Tác vụ độc lập, cần hoàn tất hoặc huỷ rõ ràng | `NavigationStack` + `navigationDestination` |
| `sheet` | Tác vụ ngắn, tự chứa (tạo mới, chỉnh sửa, chọn) | Tác vụ nhiều bước dài, hoặc nội dung chính của app | `.sheet`; cân nhắc detents cho tác vụ rất ngắn |
| `fullScreenCover` | Trải nghiệm chiếm trọn (onboarding, camera, khoá app) | Chỉ vì muốn "rộng hơn" | Bắt buộc có cạnh `dismiss` hoặc `replace` đi ra |
| `tab` | Chuyển giữa các khu vực ngang hàng | Đi tới màn hình chi tiết | `TabView`; mỗi tab giữ stack riêng |
| `replace` | Thay gốc giao diện (onboarding xong → app chính) | Điều hướng thông thường | Đổi root view theo state |
| `pop` | Quay về màn hình trước trong stack | | Mặc định của nút Back |
| `dismiss` | Đóng sheet / fullScreenCover | | `@Environment(\.dismiss)` |

## Quy tắc

- Không lồng quá 1 cấp sheet. Cần nhiều hơn thì dùng push bên trong sheet.
- Deeplink và notification phải đặt người dùng vào **đúng stack**, có đường Back hợp lý — ghi rõ stack được dựng thế nào trong cạnh `ENTRY:`.
- Mỗi cạnh ghi **dữ liệu truyền theo** (ID bản ghi, ngày, chế độ tạo/sửa) — đây là đầu vào cho FR và DM ở bước logic.

## Mẫu cạnh

```markdown
#### FL-01.E02 · Mở chi tiết một ngày
From: SCR-04
To: SCR-05
Nav: push
Status: active

- Trigger: chạm một ngày trong slot lịch (WF-SCR-04, R2)
- Điều kiện: ngày có ít nhất một mục
- Dữ liệu: ngày được chọn
- Quay về: pop về SCR-04, giữ vị trí cuộn
```

## Mẫu Mermaid

```mermaid
flowchart LR
  launch((launch)) --> SCR01["SCR-01 Hôm nay"]
  SCR01 -- sheet --> SCR02["SCR-02 Check-in"]
  SCR02 -- dismiss --> SCR01
```
