---
spec: 06-logic/data-model
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
updated: YYYY-MM-DD
---

# Data Model · <Tên app>

## Thực thể

### DM-01 · <TênThựcThể>
Trace: FR-001
Status: active

| Trường | Kiểu | Bắt buộc | Ràng buộc | Ghi chú |
|---|---|---|---|---|
| id | UUID | có | duy nhất | |

Quan hệ: <với DM nào, một-nhiều / nhiều-nhiều, xoá dây chuyền hay không>

## Lưu trữ

- Công nghệ: <ví dụ SwiftData cục bộ> — vì NFR-..
- Mã hoá / bảo vệ: <…> — vì NFR-..
- Migrate khi đổi schema: <chiến lược>
- Sao lưu / xuất dữ liệu: <nếu PRD yêu cầu>

## Self-check

- ⬜ Mọi DM trace tới FR cần nó
- ⬜ Mọi trường có kiểu và ràng buộc
- ⬜ Lựa chọn lưu trữ khớp NFR
- ⬜ Có chiến lược migrate

## Changelog

| Version | Ngày | Thay đổi | ID ảnh hưởng |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | Bản đầu | — |
