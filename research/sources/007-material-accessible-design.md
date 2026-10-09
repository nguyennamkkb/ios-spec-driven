---
source_url: https://m2.material.io/design/usability/accessibility.html
title: Material Design — Accessibility (Material 2 archive) + M3 Usability overview
author: Google Material Design team
org: Google
date_version: M2 archived (khuyến nghị chuyển M3); M3 usability overview hiện hành
cluster: A
label: FACT
---

## Đúc kết

- Touch target tối thiểu 48x48 dp (≈9mm vật lý); phần tử touchscreen khuyến nghị 7–10mm.
- Icon 24dp nằm trong touch target 48dp (padding bù); các touch target cách nhau ≥8dp.
- Pointer target (chuột/stylus) tối thiểu 44x44 dp; iOS: 44x44 pt.
- M3 usability định nghĩa 5 trục: efficiency, errors, learnability, memorability, satisfaction; nhấn mạnh visual hierarchy và size cho CTA.

## Áp dụng cho thiết kế di động

- Android: mọi control chạm đạt 48dp; chỉ thu nhỏ khi có spacing 8dp và chấp nhận rủi ro.
- Dùng size (to nhất = CTA chính) để tạo hierarchy, không dùng quá nhiều màu nổi bật cùng lúc.

## Bằng chứng

- Đọc bằng kimi-webbridge, sessions `m3-usab`, `m2-a11y`, HTTP 200 (handback #004).

## Unknown

- M2 đã archived; số liệu 48dp vẫn được M3 tham chiếu ngầm định — nên đối chiếu thêm Android accessibility docs khi cần (INFERRED, chưa xác minh).
