---
spec: 05-flows
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 03-screens/_inventory@X.Y
updated: YYYY-MM-DD
---

# Screen Flow · <Tên app>

## 1. Điểm vào

| Điểm vào | Dẫn tới | Stack được dựng | Nguồn yêu cầu |
|---|---|---|---|
| ENTRY:first-launch | SCR-01 | <…> | F-.. / NFR-.. |
| ENTRY:launch | | | |

## 2. Cấu trúc điều hướng

- Khung tổng: <TabView n tab / một NavigationStack / …> — vì <DD/PER>
- Tab và stack gốc:
- Màn hình toàn cục (sheet/fullScreenCover):

## 3. Luồng

### FL-01 · <tên luồng>
Trace: F-01
Status: active

<mục đích luồng, một câu>

#### FL-01.E01 · <tên bước chuyển>
From: ENTRY:launch
To: SCR-01
Nav: replace
Status: active

- Trigger:
- Điều kiện:
- Dữ liệu:
- Quay về:

## 4. Bản đồ tổng

```mermaid
flowchart LR
  launch((launch)) --> SCR01["SCR-01 …"]
```

## Self-check

- ⬜ Mọi điểm vào PRD/NFR nhắc tới đều có cạnh ENTRY
- ⬜ Cấu trúc điều hướng tổng đã chốt, có lý do
- ⬜ Mọi luồng trace F; mọi cạnh có From, To, Nav, trigger, dữ liệu
- ⬜ Mọi sheet/fullScreenCover có đường ra
- ⬜ Có luồng lỗi/huỷ cho tác vụ có thể thất bại
- ⬜ Sơ đồ Mermaid khớp các cạnh
- ⬜ Scan không báo màn hình không tới được hoặc ngõ cụt

## Changelog

| Version | Ngày | Thay đổi | ID ảnh hưởng |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | Bản đầu | — |
