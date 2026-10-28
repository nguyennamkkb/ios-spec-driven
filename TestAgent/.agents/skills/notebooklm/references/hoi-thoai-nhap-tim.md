# Hội thoại, Nhập sources, Tìm tài liệu — 3 luồng cốt lõi

> Đã xác minh thực tế ngày 2026-09-18 qua kimi-webbridge (session `notebooklm-task`,
> notebook 33 nguồn, snapshot 187 refs + screenshot trong `../evidence/`).
> Tên điều khiển là tiếng Việt — dùng để nhận diện, KHÔNG hardcode @e ref.

## 1. Hội thoại (panel giữa — "Cuộc trò chuyện")

### Cấu trúc panel
- Heading `Cuộc trò chuyện`. Thanh công cụ: `Định cấu hình sổ ghi chú`,
  `Lựa chọn trò chuyện`, `Tuỳ chỉnh sổ ghi chú`.
- Mỗi câu trả lời gồm: nút `Thoughts` (xem lập luận), nội dung, citation là các
  button `N: <tên source>` (ví dụ `1: Báo Cáo Chuyên Sâu...`, `3: Master Digital...`),
  click citation → mở đúng đoạn quote trong source viewer.
- Dưới mỗi answer: `Lưu tin nhắn vào ghi chú`, `Sao chép câu trả lời...`,
  `Đánh giá câu trả lời là tốt` / `không tốt`.
- Ô input đáy: `Đặt câu hỏi hoặc tạo nội dung` + nhãn `N nguồn` (số source đang chọn)
  + nút gửi. Nhãn này cho biết phạm vi grounding hiện tại.

### Cách hỏi hiệu quả
1. Hỏi cụ thể + nêu tên source:
   "Theo tài liệu 'X', các phát hiện chính về ... là gì?"
   thay vì "Summarize this".
2. Muốn hẹp phạm vi: ra panel Nguồn, tick checkbox chỉ các source cần
   (hoặc `Chọn tất cả các nguồn` để mở rộng). Nhãn `N nguồn` ở ô chat xác nhận.
3. Source quá ngắn → model tham chiếu toàn văn, có thể không có citation chi tiết.
4. Muốn giữ kết quả: `Lưu tin nhắn vào ghi chú` → note mới trong panel Notes,
   dùng lại được cho Studio.
5. Mind Map node → click node để hỏi tiếp về đúng khái niệm đó trong chat.

### Tự động hóa (kimi-webbridge)
- Đọc answer: `snapshot` → tìm heading câu hỏi + các button `N: ...` làm citation.
- Gửi câu hỏi: `fill` ô `Đặt câu hỏi hoặc tạo nội dung` rồi `click` nút gửi
  (KHÔNG gửi Enter qua tool riêng — không có; click nút submit).
- `fill` là clear-and-insert: muốn hỏi tiếp câu mới thì fill thẳng câu mới, không cần xóa tay.

## 2. Nhập sources (panel trái — "Nguồn")

### Thêm nguồn mới
1. Click `Thêm nguồn` → dialog chọn loại source.
2. Các loại đã xác nhận còn hỗ trợ: PDF, DOCX, TXT, MD, CSV, PPTX, EPUB,
   paste text, Google Docs/Slides (≤100 slides)/Sheets (~100k tokens),
   Drive files, Web URL, YouTube public có caption, audio (mp3/wav/m4a/...),
   ảnh (png/jpg/webp/...), Play Books đủ điều kiện, Gemini Chats.
3. Giới hạn Free: mỗi source ≤500.000 từ hoặc ≤200MB; mỗi notebook ≤50 sources.
4. Drive import: auto-sync mỗi vài phút (cần quyền view trở lên), sync tay bằng
   "Click to sync with Google Drive". File upload thường là snapshot tĩnh —
   muốn mới phải xóa + upload lại. Không import footnote/comment.
5. Trường hợp lỗi quan sát thực tế: source `https://canvas.workday.com/...`
   hiện nút `Thông tin về lỗi` — "Không thể nhập trang web này do các hạn chế
   về nguồn." → báo user bỏ qua hoặc thay link khác, đừng retry vô hạn.

### Quản lý sources đã có
- Mỗi source = 1 group: button tên source (click để mở viewer) + `Tuỳ chọn khác`
  (đổi tên/xóa) + checkbox `Chọn <tên source>`.
- `Chọn tất cả các nguồn` / bỏ tick từng cái để chọn tập con cho chat và Studio.
- `Sắp xếp nguồn` đổi thứ tự hiển thị. Từ 5+ sources có auto-label theo chủ đề:
  add/rename/delete label, kéo source sang label khác.
- Source Drive mất quyền/bị xóa → inaccessible: chat và Studio bỏ qua nhưng
  vẫn tính vào limit 50 → xin lại quyền hoặc remove.

### Tự động hóa
- Mở viewer 1 source: `click` button tên source trong group của nó.
- Tick/bỏ tick: `click` checkbox `Chọn ...` (dùng snapshot, KHÔNG đoán thứ tự).

## 3. Tìm tài liệu (ô "Khám phá nguồn dựa trên truy vấn đã nhập")

Ô search nằm ngay dưới nút `Thêm nguồn`, gồm textbox + 3 nút:
`Web` (chọn Web/Drive) / `Nghiên cứu nhanh` (chế độ: nhanh vs Deep Research) / `Gửi`.

### Fast Research (Nghiên cứu nhanh)
1. `fill` textbox truy vấn (ví dụ "Butterfly Anatomy", "Docs about Q4 planning").
2. Chọn phạm vi `Web` hoặc Drive → `Gửi`.
3. Kết quả: list title + mô tả liên quan + link mở trang gốc tab mới.
4. `View` để xem trước, tick chọn 1 hoặc nhiều → import vào notebook.

### Deep Research (Nghiên cứu chuyên sâu)
1. Bật toggle Web + Deep Research → `Gửi` câu hỏi nghiên cứu.
2. Agent duyệt hàng trăm web, vài phút mới xong — cứ làm việc khác rồi quay lại.
3. Kết quả: 1 báo cáo nhiều trang + list toàn bộ sources (được trích dẫn và không).
4. Tick chọn toàn bộ hoặc lọc → import. Chỉ user 18+. Tính vào limit 50 sources;
   quá limit thì import một phần.
5. Notebook quan sát thực tế có 1 source `Báo cáo Deep Research: ...` — tức báo cáo
   Deep Research cũng trở thành 1 source bình thường trong list.

### Tự động hóa
- `fill` textbox truy vấn → `click` `Gửi` → `snapshot` lại sau vài giây để đọc kết quả.
- Deep Research: sau khi gửi, KHÔNG poll liên tục — snapshot lại sau vài phút.
- Kết quả import xong → kiểm tra nhãn `N nguồn` ở ô chat tăng lên.
