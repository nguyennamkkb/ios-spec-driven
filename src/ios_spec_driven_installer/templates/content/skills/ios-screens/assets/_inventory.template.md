---
spec: 03-screens/_inventory
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 02-design-direction@X.Y
updated: YYYY-MM-DD
---

# Danh mục màn hình · <Tên app>

## Splash và onboarding

- Kiểu onboarding: <A không có + tip / B làm thử / C cá nhân hoá / D giải thích quyền / E tài khoản> — vì <F/NFR/DD>
- Launch screen: giống <SCR-xx> với người mới; giống <màn hình khôi phục> với người quay lại
- Người dùng quay lại: <bỏ qua splash/onboarding, khôi phục trạng thái thế nào>
- Mở lại onboarding/tutorial ở: <Cài đặt / Trợ giúp / không có>

| SCR | Kind | Bước | Mục tiêu | Bỏ qua được | Trace |
|---|---|---|---|---|---|
| SCR-01 | splash | — | <một câu> | — | NFR-.. |
| SCR-02 | onboarding | 1/n | <một câu> | có | F-.. |

## Danh mục màn hình

| SCR | Tên | Mục tiêu người dùng | Loại |
|---|---|---|---|
| SCR-0x | <tên> | <một câu> | chính / phụ / hệ thống |

## Ma trận F → SCR

| F | Priority | SCR |
|---|---|---|
| F-01 | Must | SCR-01, SCR-03 |

## Tính năng chưa có màn hình

| F | Priority | Lý do |
|---|---|---|
| | Could / Won't | |

## Self-check

- ⬜ Splash/onboarding đã chốt, đánh số trước mọi màn hình chính, tổng ≤ 5 bước và bỏ qua được
- ⬜ Có dòng Launch screen và Người dùng quay lại
- ⬜ Mọi F Must/Should có ít nhất một SCR
- ⬜ Màn hình gom theo mục tiêu người dùng, không theo từng F
- ⬜ Có các màn hình hệ thống cần thiết (onboarding, quyền, cài đặt…) theo NFR
- ⬜ Số màn hình hợp lý (8–15 cho app nhỏ) hoặc đã giải thích

## Changelog

| Version | Ngày | Thay đổi | ID ảnh hưởng |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | Bản đầu | — |
