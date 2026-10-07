# Bằng chứng xác minh UI thực tế (kimi-webbridge, 2026-09-18)

Session `notebooklm-task`, tab group "NotebookLM", tài khoản Google thật (UI tiếng Việt).
Cách tái hiện: `navigate` → `snapshot` → `click` → `snapshot` → `screenshot` (xem SKILL.md §4).
Evidence lưu TRONG DỰ ÁN (không dùng temp):
- `evidence/notebook-studio-20260918.jpg` — screenshot 3 panel (đã Read xác minh).
- `evidence/notebook-snapshot-20260918.json` — snapshot đầy đủ 187 refs (@e1–@e190).

## Trang chủ (https://notebook.google.com/)
- Title: **"Gemini Notebook"** (sản phẩm đã đổi tên, URL giữ nguyên).
- Radio filter: `Tất cả` / `Sổ ghi chú của tôi` / `Khám phá` / `Tuyển tập` (@e5–@e8).
- Nút: `Tạo sổ ghi chú mới` / `Tạo mới` (@e13–@e14), `Gần đây nhất` (lọc), `Mở thanh tìm kiếm`.
- Card notebook: link tiêu đề + nút `Trình đơn thao tác trong dự án`, dòng `ngày · N nguồn`.
- Notebook thật quan sát được:
  - "Sổ ghi chú không có tiêu đề" — 18 thg 9, 2026 · 0 nguồn
  - "Android and Apple Human Interface Design Guidelines" — 17 thg 9, 2026 · 33 nguồn
  - "Unowned Decisions: The Doctrine of AI Agent Orchestration" — 6 thg 9, 2026 · 1 nguồn
  - "Apple CarPlay Developer Guide 2026" — 22 thg 8, 2026 · 24 nguồn

## Trong notebook (URL dạng https://notebook.google.com/notebook/<uuid>)
Ví dụ notebook 33 nguồn, snapshot 61KB / 187 refs (@e1–@e190):

- Top bar: `Tạo sổ ghi chú` (@e5), `Sao chép` (@e6), `Số liệu phân tích` (@e7),
  `Chia sẻ` (@e8), `Cài đặt` (@e9).
- Panel Nguồn: heading `Nguồn`, `Thêm nguồn` (@e11), textbox
  `Khám phá nguồn dựa trên truy vấn đã nhập` (@e12), `Web` (@e13) /
  `Nghiên cứu nhanh` (@e14) / `Gửi` (@e15), `Tự động gắn nhãn...` (@e16),
  `Sắp xếp nguồn` (@e17), checkbox `Chọn tất cả các nguồn` (@e18).
  Mỗi source = button tên + `Tuỳ chọn khác` + checkbox `Chọn <tên>`.
  Source lỗi (`https://canvas.workday.com/...`) hiện nút `Thông tin về lỗi`
  "Không thể nhập trang web này do các hạn chế về nguồn." (@e72).
- Panel Cuộc trò chuyện: heading `Cuộc trò chuyện`, `Định cấu hình sổ ghi chú` (@e121),
  `Lựa chọn trò chuyện` (@e122), `Tuỳ chỉnh sổ ghi chú` (@e123).
  Citation = button `N: <tên source>` (ví dụ @e125–@e186).
  Mỗi answer có: `Thoughts`, `Lưu tin nhắn vào ghi chú`, `Sao chép câu trả lời...`,
  `Đánh giá câu trả lời là tốt/không tốt`.
  Ô input đáy: `Đặt câu hỏi hoặc tạo nội dung` + nhãn `33 nguồn` + nút gửi.
- Panel Studio: **vắng mặt trong accessibility tree** (không có từ khóa
  Studio/Âm thanh/Video/Mind trong snapshot) nhưng **hiện đầy đủ trên screenshot**:
  9 tiles `Tổng quan bằng âm thanh`, `Bản trình bày`, `Tổng quan bằng video`,
  `Bản đồ tư duy`, `Báo cáo`, `Thẻ ghi nhớ`, `Bài kiểm tra`,
  `Bản đồ họa thông tin`, `Bảng dữ liệu`; vùng trống
  "Đầu ra của Studio sẽ được lưu ở đây..."; nút `Thêm ghi chú`.
  → Hệ quả: thao tác Studio phải qua screenshot + `evaluate`/CSS, không dùng @e ref.
  NGOẠI LỆ ĐÃ GẶP (UC-4, notebook 1 nguồn): khi panel Studio chỉ hiện 9 tiles
  (chưa có artifact nào), tiles CÓ @e ref (`Tổng quan bằng âm thanh` @e43 ...
  `Bảng dữ liệu` @e53). Khi đã có artifact/output, tiles có thể biến khỏi tree.

## Lưu ý cho agent
- @e refs đổi mỗi lần snapshot — chỉ dùng ref vừa lấy, không cache.
- Lần đầu `navigate` trong task này daemon báo `no extension connected`;
  sau khi user mở Chrome có extension thì retry thành công.
  Đừng troubleshoot sâu — chỉ `start` daemon rồi retry 1 lần.
