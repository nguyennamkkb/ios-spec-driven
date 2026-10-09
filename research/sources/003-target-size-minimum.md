---
source_url: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
title: Understanding SC 2.5.8 Target Size (Minimum) (Level AA)
author: W3C
org: W3C
date_version: WCAG 2.2
cluster: A
label: FACT
---
# 003 — Understanding SC 2.5.8 Target Size (Minimum) (Level AA)

## Đúc kết
- Vùng chạm (target) >= 24x24 CSS px.
- Target nhỏ hơn được chấp nhận nếu vòng tròn đường kính 24px đặt tâm tại bounding box không giao nhau với target khác (spacing exception).
- 5 ngoại lệ: Spacing, Equivalent, Inline, User Agent Control, Essential.
- Slider / color-picker tính là 1 target.
- Best practice: vẫn nên đạt 24px kể cả khi đủ spacing; control quan trọng hướng tới SC 2.5.5 (Enhanced).

## Áp dụng cho thiết kế di động
- Ngưỡng tối thiểu tuyệt đối cho mọi nút/link mobile: 24x24 CSS px; nếu không đạt kích thước thì phải bảo đảm spacing tương đương vòng tròn 24px.

## Bằng chứng
- Phiên kimi-webbridge: navigate URL -> HTTP 200.

## Unknown
- Không có (nguồn đã đọc đầy đủ trong #004).
