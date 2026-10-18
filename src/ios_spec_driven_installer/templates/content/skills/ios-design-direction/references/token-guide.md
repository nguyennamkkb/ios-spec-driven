# Hướng dẫn design token

Token là **tên có ý nghĩa** cho một quyết định thiết kế. Các bước sau gọi token bằng ID (`TOK-07`) và tên, không bao giờ bằng giá trị, để khi đổi giá trị chỉ cần sửa một chỗ.

## Nhóm token và cách đặt tên

| Nhóm | Mẫu tên | Ví dụ tên | Ghi chú cho SwiftUI |
|---|---|---|---|
| Màu ngữ nghĩa | `color.<vai trò>.<biến thể>` | `color.surface.primary`, `color.text.secondary`, `color.accent.positive`, `color.mood.low` | Mỗi màu cần bản light + dark; ưu tiên dựa trên màu hệ thống khi hợp |
| Typography | `type.<vai trò>` | `type.display`, `type.title`, `type.body`, `type.caption` | Map vào text style của Dynamic Type (`.largeTitle`, `.body`…), không cố định cỡ |
| Spacing | `space.<bậc>` | `space.xs`, `space.s`, `space.m`, `space.l`, `space.xl` | Thang đều, dùng cho padding và khoảng cách |
| Bo góc | `radius.<bậc>` | `radius.card`, `radius.control`, `radius.pill` | |
| Material | `material.<vai trò>` | `material.overlay`, `material.bar` | Theo material của hệ thống |
| Elevation | `elevation.<bậc>` | `elevation.flat`, `elevation.raised` | |
| Motion | `motion.<loại>` | `motion.feedback`, `motion.transition`, `motion.celebrate` | Ghi kiểu (spring/ease) và cảm giác; giá trị sau |
| Haptic | `haptic.<sự kiện>` | `haptic.select`, `haptic.success`, `haptic.warning` | Map vào feedback chuẩn của hệ thống |
| Icon | `icon.<khái niệm>` | `icon.add`, `icon.history` | Ưu tiên SF Symbols, ghi tên symbol khi đã chốt |

## Mẫu một token

```markdown
### TOK-04 · color.mood.low
Trace: DD-02
Status: active

- Vai trò: biểu thị mức cảm xúc thấp trên mọi biểu đồ và nhãn.
- Không dùng cho: trạng thái lỗi (dùng `color.status.error`), vì cảm xúc thấp không phải là "sai".
- Giá trị: để agent vẽ đề xuất theo DD-02 (chưa chốt).
```

## Quy tắc

- Tên nói **vai trò**, không nói **giá trị**: `color.accent.positive` thay vì `green`.
- Mỗi token có dòng "Không dùng cho" khi có khả năng bị dùng nhầm — đây là chỗ agent vẽ hay sai nhất.
- Không tạo token cho từng màn hình. Token là của cả hệ thống.
- Số lượng hợp lý cho một app nhỏ: 20–40 token. Hơn 60 là dấu hiệu đang mô tả màn hình thay vì hệ thống.
