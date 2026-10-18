# Khung phase và cách định cỡ

## 1. Khung 16 phase gợi ý

Điều chỉnh theo spec thật; gộp hoặc tách nhưng giữ nguyên tắc lát cắt dọc và có demo.

| # | Phase | Demo khi xong | Phủ chủ yếu |
|---|---|---|---|
| 01 | Khởi tạo dự án, cấu trúc thư mục, CI build | App trống chạy được, build tự động xanh | NFR (iOS tối thiểu) |
| 02 | Design system: token và thành phần dùng chung | Màn hình mẫu hiển thị đủ token, light/dark | TOK |
| 03 | Data model và lưu trữ | Test tạo/đọc/xoá bản ghi chạy qua | DM, NFR lưu trữ |
| 04 | Khung điều hướng | Chuyển qua lại giữa các tab/màn gốc rỗng | cấu trúc ở 05-flows |
| 05 | Onboarding và lần đầu mở | Người mới đi hết onboarding vào app chính | SCR onboarding, FL first-launch |
| 06 | Luồng cốt lõi #1 (tính năng Must quan trọng nhất) | Làm trọn tác vụ chính, dữ liệu được lưu | FR + SCR của F Must #1 |
| 07 | Luồng cốt lõi #2 | | |
| 08 | Luồng cốt lõi #3 | | |
| 09 | Tính năng Should | | |
| 10 | Trạng thái rỗng, lỗi, offline | Mọi màn hình hiển thị đúng các trạng thái | WF.S |
| 11 | Thông báo / widget / điểm vào ngoài app | Mở app từ thông báo vào đúng màn hình | FL ENTRY |
| 12 | Quyền riêng tư và bảo mật | Khoá app, quyền được xin đúng lúc | NFR bảo mật |
| 13 | Accessibility | Dùng được hoàn toàn bằng VoiceOver, cỡ chữ lớn nhất | thích ứng ở WF |
| 14 | Chuyển động, phản hồi, điểm hấp dẫn | Các khoảnh khắc hấp dẫn hoạt động, tôn trọng Reduce Motion | TOK motion/haptic, SCR điểm hấp dẫn |
| 15 | Hiệu năng và độ ổn định | Đạt các con số trong AC hiệu năng | FR/NFR hiệu năng |
| 16 | Kiểm thử tổng, chuẩn bị phát hành | Build TestFlight, checklist App Store | toàn bộ |

## 2. Định cỡ phase

- 3–8 task, phủ tối đa ~10 FR.
- Một dev làm trong khoảng vài ngày tới một tuần.
- Lớn hơn → tách theo luồng con; nhỏ hơn 2 task → gộp vào phase kề.

## 3. Gợi ý cấp /q-plan

| QPlan | Khi nào |
|---|---|
| L1 | Thay đổi nhỏ, 1–2 file, rủi ro thấp |
| L2 | Một tính năng gọn trong một màn hình |
| L3 | Nhiều màn hình hoặc có dữ liệu/điều hướng mới |
| L4 | Kiến trúc nền, API hệ thống mới, migrate dữ liệu, rủi ro cao |

## 4. Mẫu phase

```markdown
### PH-06 · Check-in cảm xúc
Depends: PH-03, PH-04
QPlan: L3
Status: active

- Mục tiêu: người dùng ghi được cảm xúc và thấy nó được lưu.
- Demo: mở app → check-in → đóng app → mở lại, mục vẫn còn và chuỗi ngày tăng.
- Đọc trước khi code: SCR-02, WF-SCR-02, FL-01, FR-001…FR-006, DM-01

#### PH-06.T01 · Lưu mục cảm xúc một chạm
Trace: FR-004
Status: active
```
