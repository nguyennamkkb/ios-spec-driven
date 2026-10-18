---
spec: 06-logic/FR-group
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 05-flows@X.Y
updated: YYYY-MM-DD
---

# FR · <Tên nhóm>

Phạm vi nhóm: <khối và cạnh nào thuộc nhóm này>

## Yêu cầu

### FR-NNN · <hành vi, một câu ngắn>
Trace: SCR-NN.B01
Status: active

WHEN <sự kiện> THE SYSTEM SHALL <hành vi>.

#### FR-NNN.AC1 · <tên>
Status: active

- Given
- When
- Then

## State machine

| Trạng thái | Sự kiện | Điều kiện | Trạng thái mới | FR |
|---|---|---|---|---|

## Edge case

| Tình huống | Hành vi mong muốn | FR |
|---|---|---|

## Self-check

- ⬜ Mọi FR đúng một mẫu EARS, một hành vi
- ⬜ Mọi FR có Trace tới SCR.B hoặc FL.E và ≥ 1 AC đo được
- ⬜ Không có code Swift hay chi tiết hiện thực
- ⬜ NFR liên quan đã thành FR
- ⬜ Có state machine (nếu có hành vi nhiều trạng thái) và edge case
- ⬜ Không mâu thuẫn NFR

## Changelog

| Version | Ngày | Thay đổi | ID ảnh hưởng |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | Bản đầu | — |
