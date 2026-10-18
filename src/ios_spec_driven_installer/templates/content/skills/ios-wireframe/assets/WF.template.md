---
spec: 04-wireframes/WF-SCR-NN
version: 0.1
status: draft
built_from:
  - 02-design-direction@X.Y
  - 03-screens/SCR-NN-slug@X.Y
updated: YYYY-MM-DD
---

# WF-SCR-NN · Wireframe <tên màn hình>
Trace: SCR-NN, DD-01
Status: active

## Tham chiếu

- Màn hình: SCR-NN — <mục tiêu, một dòng>
- Nguyên tắc chi phối: DD-01 <vì sao>
- Phương án đã chọn ở bước 3: <tên phương án, một dòng>

## Vùng bố cục

<!-- Chỉ màn hình mà launch screen phải giống mới có R0. Xem references/onboarding-wireframes.md mục 1. -->
### R0 · Launch screen
- Giữ lại: <nền TOK-.., thanh điều hướng/tab nếu có>
- Bỏ đi: mọi chữ và nội dung động
- Khớp: light/dark, hướng màn hình

### R1 · <tên vùng>
- Khối: SCR-NN.B01
- Ưu tiên: primary | secondary | tertiary — <lý do>
- Quan hệ: <với vùng khác, điều kiện nhìn thấy>
- Nguyên tắc: DD-01

## Slot nội dung

- **<tên slot>** · <loại> · nguồn: <dữ liệu> · <độ dài / khoảng giá trị thực tế> · chữ TOK-.. · màu TOK-.. · tràn: <hành vi>

## Tương tác

| Điều khiển | Cử chỉ | Kết quả | Phản hồi | Ý đồ |
|---|---|---|---|---|
| <slot> | chạm | <…> | TOK-.. | <vì sao, DD-..> |

## Trạng thái

### WF-SCR-NN.S-default · Mặc định
- <mô tả ngắn>

### WF-SCR-NN.S-empty · Chưa có dữ liệu
- Vùng thay đổi:
- Nội dung thay thế:
- Người dùng làm gì tiếp:

## Thích ứng

- Dynamic Type lớn nhất: <vùng nào xếp lại, slot nào rút gọn, cái gì không bao giờ bị cắt>
- Màn hình nhỏ nhất hỗ trợ: <ưu tiên giữ vùng nào>
- Dark mode: <lưu ý ngoài token>
- VoiceOver: thứ tự đọc <R1 → R2 …>; nhãn cho điều khiển không có chữ
- Reduce Motion: <thay chuyển động nào bằng gì>

## Self-check

- ⬜ Trace tới đúng SCR-NN và ít nhất một DD
- ⬜ (Splash/onboarding/màn hình đầu) Đạt mục 6 của onboarding-wireframes.md; R0 chỉ có ở màn hình launch screen phải giống
- ⬜ Mọi khối SCR-NN.Bxx nằm trong đúng một vùng; không có phần tử ngoài khối
- ⬜ Mọi vùng có mức ưu tiên thị giác và lý do
- ⬜ Màu, chữ, spacing, motion, haptic chỉ gọi bằng ID TOK
- ⬜ Có trạng thái default và mọi trạng thái trường hợp biên yêu cầu
- ⬜ Thích ứng đủ: Dynamic Type, màn hình nhỏ, dark mode, VoiceOver, Reduce Motion
- ⬜ Không có ASCII, toạ độ, px/pt, mã màu, "giống app X"

## Changelog

| Version | Ngày | Thay đổi | ID ảnh hưởng |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | Bản đầu | — |
