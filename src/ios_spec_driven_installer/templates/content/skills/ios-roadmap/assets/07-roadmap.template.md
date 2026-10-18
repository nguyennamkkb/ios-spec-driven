---
spec: 07-roadmap
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 05-flows@X.Y
  - 06-logic/data-model@X.Y
updated: YYYY-MM-DD
---

# Roadmap · <Tên app>

## 1. Tổng quan

- Số phase: <n> · Số task: <n>
- Coverage: xem `00-matrix.md` (FR có task: <x>/<y>)
- Cách dùng: mỗi phase đưa vào `/q-plan` với cấp ở dòng `QPlan:`, kèm danh sách "Đọc trước khi code".

| PH | Tên | QPlan | Task | Demo khi xong |
|---|---|---|---|---|
| PH-01 | | L2 | | |

## 2. Đồ thị phụ thuộc

```mermaid
flowchart LR
  PH01["PH-01"] --> PH02["PH-02"]
```

## 3. Các phase

### PH-01 · <tên phase>
QPlan: L2
Status: active

- Mục tiêu:
- Demo:
- Đọc trước khi code: <các ID>

#### PH-01.T01 · <tên task>
Trace: NFR-01
Status: active

### PH-02 · <tên phase>
Depends: PH-01
QPlan: L2
Status: active

- Mục tiêu:
- Demo:
- Đọc trước khi code:

#### PH-02.T01 · <tên task>
Trace: TOK-01
Status: active

## 4. Rủi ro

| Rủi ro | Phase | Cách giảm |
|---|---|---|

## Self-check

- ⬜ ≥ 15 phase, mỗi phase có mục tiêu, demo, Depends, QPlan, danh sách ID
- ⬜ Không phase nào là "độn"
- ⬜ Không phase nào quá lớn (≤ ~8 task, ≤ ~10 FR)
- ⬜ Mọi FR có trong ít nhất một task; mọi task có Trace
- ⬜ Thứ tự tôn trọng đồ thị phụ thuộc
- ⬜ Có phase accessibility, test, chuẩn bị phát hành
- ⬜ Có mục rủi ro

## Changelog

| Version | Ngày | Thay đổi | ID ảnh hưởng |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | Bản đầu | — |
