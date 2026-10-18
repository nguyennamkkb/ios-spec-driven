---
name: ios-design-direction
description: Bước 2/7 của bộ spec iOS SwiftUI — định hướng phong cách UI cho cả dự án (spec/02-design-direction.md) gồm tinh thần thương hiệu, nguyên tắc thiết kế DD và design token TOK có ID, dựa trên persona và NFR của PRD. Dùng khi người dùng muốn chốt phong cách, mood, ngôn ngữ thiết kế, màu, typography, motion cho app iOS, viết "design direction"/"design director", hoặc gọi /ios-design-direction — kể cả khi họ chỉ hỏi "app nên trông thế nào".
---

# ios-design-direction — Định hướng thiết kế

Vị trí trong chuỗi: **bước 2/7** · Đọc `spec/01-prd.md` · Ghi ra `spec/02-design-direction.md` · Bước sau: `ios-screens`.

File này là "la bàn" cho mọi agent vẽ giao diện về sau. Nó cần đủ **cụ thể để ra quyết định** (khi phân vân giữa hai cách làm, nguyên tắc nào thắng) nhưng **không vẽ hộ** — không mô tả màn hình nào cả. Wireframe ở bước 4 chỉ gọi tên `DD` và `TOK`, nên mọi thứ ở đây phải có ID và tên rõ nghĩa.

## Trước khi bắt đầu

1. Gọi `SKILL_DIR` là thư mục chứa file SKILL.md này. Đọc `SKILL_DIR/references/spec-conventions.md` (luật chung, thắng khi mâu thuẫn).
2. Gate: chạy `python3 SKILL_DIR/scripts/trace.py gate 01-prd`. Nếu chưa `approved`: dừng, báo người dùng file nào đang chặn, không viết tiếp.
3. Đọc `SKILL_DIR/references/token-guide.md` — các nhóm token và cách đặt tên.
4. Đọc trong `01-prd.md`: phần Persona, NFR, và cột "điểm yếu" của bảng đối thủ. Không cần đọc chi tiết từng F.
5. Nếu file đã tồn tại: sửa tại chỗ, giữ ID, tăng version, ghi Changelog.

## Quy trình

### 1. Tinh thần thương hiệu
Từ `PER` (khoảnh khắc dùng app, tâm trạng) và `NFR`, rút ra 3–5 tính chất cảm xúc app phải truyền tải, mỗi tính chất kèm **cái nó không phải** (ví dụ: "điềm tĩnh — không phải buồn tẻ"). Cặp đối lập giúp agent vẽ biết dừng ở đâu.

### 2. Định vị thị giác so với đối thủ
Mô tả ngắn ngôn ngữ thị giác của 3–4 đối thủ chính (từ MKT), chỉ ra khoảng trống và chọn vị trí của mình.

### 3. Đề xuất hướng — gate nội bộ
Đưa ra **2–3 hướng** phong cách khác nhau thật sự (không phải ba sắc độ của cùng một ý). Mỗi hướng: tên, 3 câu mô tả, persona nào hợp nhất, rủi ro. **Dừng chờ người dùng chọn** (hoặc trộn). Đây là quyết định tốn kém nhất nếu đi sai, nên không tự chọn thay.

### 4. Nguyên tắc thiết kế → `DD`
5–8 nguyên tắc cho hướng đã chọn. Mỗi `DD`:
- `Trace:` tới `PER` hoặc `NFR` mà nó phục vụ.
- Một câu nguyên tắc có thể dùng để **phân xử** ("Khi phải chọn giữa thêm thông tin và giảm thao tác, giảm thao tác thắng").
- **Làm** và **Không làm**, mỗi bên ít nhất một ví dụ cụ thể.

### 5. Design tokens → `TOK`
Định nghĩa token theo `token-guide.md`: màu ngữ nghĩa, typography (theo Dynamic Type text styles), spacing, bo góc, material, elevation, motion, haptic, icon. Mỗi `TOK` có `Trace:` tới `DD`, tên ngữ nghĩa (`color.surface.calm`, không phải `blue-500`), vai trò, và giá trị **chỉ khi người dùng đã chốt**; nếu chưa, ghi "giá trị: để agent vẽ đề xuất theo DD-xx".

### 6. Chuyển động, phản hồi và accessibility
Nguyên tắc motion (khi nào chuyển động, khi nào đứng yên), haptic cho từng loại hành động, hành vi khi bật Reduce Motion, mức tương phản tối thiểu, hỗ trợ cỡ chữ lớn nhất, dark mode.

## Đầu ra

Copy `SKILL_DIR/assets/02-design-direction.template.md` thành `spec/02-design-direction.md` rồi điền. Frontmatter `built_from: [01-prd@<version hiện tại>]`.

## Self-check

- Người dùng đã chọn một trong các hướng đề xuất (ghi rõ trong mục 2).
- Mọi `DD` có `Trace:`, câu phân xử, Làm và Không làm.
- Mọi `TOK` có `Trace:` tới DD và tên ngữ nghĩa, không đặt tên theo giá trị.
- Không có giá trị cụ thể nào người dùng chưa chốt.
- Có quy định cho Dynamic Type, dark mode, Reduce Motion, tương phản.
- Không mô tả bất kỳ màn hình cụ thể nào.
- Không có từ chung chung thiếu bằng chứng.

## Kết thúc bước (gate)

1. Đặt `status: review`. Chạy `python3 SKILL_DIR/scripts/trace.py scan`, sửa lỗi thuộc file này.
2. Trình bày: hướng đã chọn, danh sách DD (một dòng mỗi cái), số TOK theo nhóm, câu hỏi mở.
3. Dừng chờ duyệt. Chỉ khi người dùng đồng ý mới đặt `approved`. Bước sau: `ios-screens`.
4. Thiếu thông tin ở PRD (ví dụ chưa có NFR accessibility)? Không tự thêm vào PRD — ghi một `CR` vào `spec/00-change-requests.md` (luật chung 10.2).

## Bẫy thường gặp

- **Tính từ rỗng** ("tối giản, tinh tế, hiện đại") → mỗi tính chất phải có cặp đối lập và ví dụ Làm/Không làm.
- **Nhảy thẳng vào mã màu** khi người dùng chưa chọn hướng.
- **Bắt chước nguyên văn một app nổi tiếng** → định vị phải nêu khác biệt.
- **Bỏ qua quy ước iOS**: nút Back, tab bar, sheet, cử chỉ hệ thống có hành vi người dùng đã quen; DD chỉ nên phá quy ước khi có lý do trace được.
