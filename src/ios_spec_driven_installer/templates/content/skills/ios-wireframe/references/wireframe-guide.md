# Hướng dẫn wireframe ngữ nghĩa

## 1. Wireframe ngữ nghĩa là gì

Một bản mô tả đủ để ba agent vẽ khác nhau tạo ra ba bố cục **khác nhau về hình thức nhưng giống nhau về ưu tiên, nội dung và hành vi**. Nếu ba bản vẽ ra giống hệt nhau, wireframe đã vẽ hộ quá nhiều. Nếu ba bản khác nhau về việc cái gì quan trọng nhất, wireframe đã quá mơ hồ.

## 2. Danh sách cấm

| Cấm | Vì sao | Thay bằng |
|---|---|---|
| ASCII art, khung `+---+`, `│ ┌ ┐`, `[ Nút ]` | Bị chép nguyên văn, khoá bố cục | Vùng có tên + ưu tiên + quan hệ |
| Toạ độ, `x: 16`, `frame(width: 120)` | Phụ thuộc kích thước màn hình | Quan hệ: "luôn nhìn thấy không cần cuộn", "chiếm phần lớn khi rỗng" |
| px, pt, dp, số kích thước | Thuộc về token | `TOK-xx` spacing / radius |
| Mã màu `#A1B2C3`, `rgb()` | Thuộc về token | `TOK-xx` màu ngữ nghĩa |
| Tên font, cỡ chữ số | Thuộc về Dynamic Type + token | `TOK-xx` typography |
| "Giống app X", "như Instagram" | Mượn bố cục không rõ ràng | Mô tả hành vi cụ thể muốn có |
| Từ vị trí tuyệt đối khi không cần: "góc trên bên phải" | Chọn bố cục thay agent vẽ | "điều khiển phụ, không cạnh tranh với R2" |

Ngoại lệ có lý do: quy ước hệ thống iOS mà người dùng đã quen (nút đóng của sheet, nút Back của navigation, tab bar) có thể nêu tên **quy ước**, vì đó là hành vi chứ không phải bố cục tự chọn.

## 3. Cách viết một vùng

```markdown
### R2 · Ghi cảm xúc
- Khối: SCR-02.B01
- Ưu tiên: primary — tác vụ chính, phải hoàn thành được không cần cuộn ở cỡ chữ mặc định
- Quan hệ: chiếm sự chú ý lớn nhất; R3 chỉ xuất hiện sau khi R2 có giá trị
- Nguyên tắc: DD-01 (ít thao tác thắng nhiều thông tin)
```

## 4. Cách viết một slot

```markdown
- **mood-level** · điều khiển chọn mức · nguồn: người dùng nhập · 5 mức, mặc định chưa chọn
  · chữ nhãn TOK-11 · màu theo TOK-04…TOK-08 · tràn: không áp dụng
- **note** · văn bản tự do · nguồn: người dùng nhập · 0–500 ký tự, thường 0–80
  · chữ TOK-12 · tràn: cuộn trong vùng, không đẩy R2 ra khỏi màn hình
```

## 5. Ví dụ tốt và tồi

**Tồi (bị script và review chặn):**

```text
+------------------------------+
| Hôm nay bạn thế nào?   [x]   |
|  (1)  (2)  (3)  (4)  (5)     |
|  [ Lưu ]  màu #6C8EBF  16pt  |
+------------------------------+
```

**Tốt:**

> R1 · Câu hỏi ngữ cảnh — tertiary, một dòng, đổi theo giờ trong ngày (sáng/tối), chữ TOK-10.
> R2 · Ghi cảm xúc — primary, chứa SCR-02.B01; chọn mức là đủ để lưu (DD-01), không cần thêm bước xác nhận.
> R3 · Chi tiết tuỳ chọn — secondary, chứa SCR-02.B02; chỉ mở rộng khi người dùng muốn, không bao giờ chặn việc lưu.
> Thứ tự VoiceOver: R1 → R2 → R3; R2 đọc mức đang chọn bằng chữ, không chỉ bằng màu.

## 6. Trạng thái

Mỗi trạng thái là một heading con:

```markdown
### WF-SCR-04.S-empty · Chưa có dữ liệu
- R2 được thay bằng lời mời ghi mục đầu tiên, dẫn tới SCR-02
- Không hiển thị biểu đồ rỗng (DD-03: không cho người dùng cảm giác "thất bại")
```

Chỉ dùng các trạng thái trong danh sách cho phép của luật chung mục 3.2.
