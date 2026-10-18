---
spec: 01-prd
version: 0.1
status: draft
built_from: []
updated: YYYY-MM-DD
---

# PRD · <Tên app>

## 1. Tổng quan

- Ý tưởng: <1–2 câu>
- Vấn đề cần giải: <vấn đề của ai, xảy ra khi nào>
- Người dùng chính: <tham chiếu PER-01>
- Điểm khác biệt cốt lõi: <1 câu, tham chiếu MKT>
- Ràng buộc: <thời gian, kiếm tiền, backend, iOS tối thiểu>

## 2. Thị trường

### Đối thủ đã khảo sát

| Đối thủ | Loại | Điểm mạnh | Điểm yếu (theo review) |
|---|---|---|---|
| <tên> | trực tiếp | | |

### MKT-01 · <phát hiện, viết thành một câu>
Source: <link> (truy cập YYYY-MM-DD)
Status: active

<hiện tượng → hệ quả cho sản phẩm>

## 3. Persona

### PER-01 · <tên persona>
Trace: MKT-01
Status: active

- Bối cảnh:
- Mục tiêu:
- Nỗi đau:
- Khoảnh khắc dùng app: <lúc nào, ở đâu, tâm trạng gì>

## 4. Tính năng

| ID | Tính năng | Priority | RICE |
|---|---|---|---|
| F-01 | | Must | |

### F-01 · <tên tính năng>
Trace: MKT-01, PER-01
Priority: Must
Status: active

- Giá trị cho người dùng:
- Khác biệt so với đối thủ: <đối thủ cụ thể làm gì, mình làm khác gì>
- RICE: Reach … · Impact … · Confidence … · Effort … → điểm …

## 5. Yêu cầu phi chức năng

### NFR-01 · Phiên bản iOS tối thiểu
Trace: PER-01
Status: active

<giá trị và lý do>

## 6. Ngoài phạm vi

- <thứ không làm> — lý do: <…>

## Câu hỏi mở

- <câu hỏi cần người dùng trả lời>

## Self-check

- ⬜ Mọi `MKT` có `Source:` là link đã mở được
- ⬜ Mọi `PER` và `F` có `Trace:` hợp lệ
- ⬜ Mọi `F` có `Priority:` và nêu điểm khác biệt cụ thể
- ⬜ Số `Must` ≤ 8, hoặc người dùng đã đồng ý vượt
- ⬜ Có NFR cho: iOS tối thiểu, lưu trữ, quyền riêng tư, accessibility
- ⬜ Mọi giả định ghi bằng `Assumption:` (không quá 3)
- ⬜ Không có từ chung chung thiếu bằng chứng

## Changelog

| Version | Ngày | Thay đổi | ID ảnh hưởng |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | Bản đầu | — |
