---
source_url: https://developer.apple.com/design/human-interface-guidelines/buttons
title: Buttons | Apple Developer Documentation
author: Apple
org: Apple Developer
date_version: 2026 (changelog Liquid Glass Dec 2025)
cluster: C
label: FACT
---

## Đúc kết

- Hit region tối thiểu 44x44 pt cho mọi button (visionOS: 60x60 pt), bất kể phương thức input: đầu ngón tay, pointer, mắt, remote.
- visionOS: tâm các button cách nhau ít nhất 60pt; button ≥60pt thêm padding 4pt chống overlap hover.
- watchOS: ưu tiên button full-width cho hành động chính; cùng chiều cao cho stack dọc.
- Dùng style (prominent vs standard) chứ không phải size để phân biệt lựa chọn ưu tiên — tránh quá 1–2 prominent button mỗi view (tăng cognitive load).

## Áp dụng cho thiết kế di động

- iOS: vùng chạm 44pt là luật cứng, kể cả icon nhỏ (bù bằng padding vô hình).
- Không đặt hai button khác size cạnh nhau gây rối; làm nổi bật bằng màu/style.

## Bằng chứng

- Đọc bằng kimi-webbridge snapshot (nội dung render async, innerText chỉ trả nav chrome), session `apple-btn`, HTTP 200 (handback #004).

## Unknown

- Không.
