---
source_url: https://learn.microsoft.com/en-us/windows/apps/develop/input/guidelines-for-targeting
title: Guidelines for touch targets (Targeting)
author: Microsoft
org: Microsoft Learn (Windows App Development)
date_version: Updated 27 September 2026 (redirect từ .../design/input/...)
cluster: C
label: FACT
---

## Đúc kết

- Touch target 7.5mm (40x40 px ở màn hình 135 PPI, scale 1.0x); WinUI controls mặc định theo 7.5mm.
- Điều chỉnh theo kịch bản: tần suất chạm (dùng nhiều → to hơn); hậu quả lỗi (nghiêm trọng → padding lớn, xa cạnh); vị trí trong content area; form factor/kích thước màn hình; tư thế ngón tay; touch visualization.
- Mọi control WinUI đã thiết kế sẵn target/layout chuẩn — custom control phải tự tuân thủ.

## Áp dụng cho thiết kế di động

- 7.5mm là sàn cho Windows/touch laptop; control nguy hiểm (xóa, thanh toán) tăng padding và tách xa vùng thao tác thường xuyên.

## Bằng chứng

- Đọc bằng kimi-webbridge, session `ms-touch`, HTTP 200 (handback #004).

## Unknown

- Không.
