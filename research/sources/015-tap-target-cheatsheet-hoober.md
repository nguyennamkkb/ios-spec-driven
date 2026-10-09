---
source_url: https://www.smashingmagazine.com/2023/04/accessible-tap-target-sizes-rage-taps-clicks/
title: Accessible Target Sizes Cheatsheet
author: Vitaly Friedman
org: Smashing Magazine
date_version: 27 April 2023
cluster: C
label: FACT
---

## Đúc kết

- Số liệu Steven Hoober (sách Touch Design for Mobile Interfaces): đỉnh màn hình 11mm (31pt/42px), đáy màn hình 12mm (34pt/46px), giữa màn hình tối thiểu 7mm (20pt/27px) — gồm cả width lẫn padding.
- Người dùng chính xác nhất ở giữa màn hình, kém chính xác nhất ở cạnh trên/dưới.
- Sticky menu top/bottom: hộp 44–46px trở lên; tối đa 5 bottom tabs, nhiều hơn thì dùng bottom sheet overlay.
- WCAG AAA 44x44px trừ inline; nhưng 44px gây hiểu lầm vì pixel ≠ dip — phải nói bằng dip/mm.

## Áp dụng cho thiết kế di động

- Áp dụng ngưỡng theo vị trí: header/footer to hơn vùng giữa; bottom tab 44–46px.
- Rage taps là metric để phát hiện target quá nhỏ trong production analytics.

## Bằng chứng

- Đọc bằng kimi-webbridge, session `scout4`, HTTP 200 (handback #004).
- Baymard button-design (Christian Holst) chỉ định tính, không có số đo — không dùng làm bằng chứng số.

## Unknown

- Số liệu Hoober dẫn lại qua Smashing (chưa đọc sách gốc) — nhãn C cho phần số theo vị trí.
