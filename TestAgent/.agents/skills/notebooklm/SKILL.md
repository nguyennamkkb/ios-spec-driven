---
name: notebooklm
description: |
  Skill làm việc với NotebookLM (Gemini Notebook) tại https://notebook.google.com — đặc biệt là 3 luồng: HỘI THOẠI (chat có citation trong panel Cuộc trò chuyện), NHẬP sources (Thêm nguồn: PDF, Docs, URL, YouTube, audio, Drive), TÌM tài liệu (Fast/Deep Research, tìm trên Web/Drive). Kèm Studio (Audio/Video Overview, Mind Map, Reports...) và share. Dùng khi user hỏi về NotebookLM, notebook.google.com, hoặc muốn thao tác trình duyệt với NotebookLM.
---

# NotebookLM — Cách sử dụng

NotebookLM (từ 07/2026 đổi tên thành **Gemini Notebook**, tính năng giữ nguyên) là trợ lý nghiên cứu của Google: grounding câu trả lời **chỉ trên sources bạn upload**, kèm citation.

- URL chính: https://notebook.google.com (redirect về https://notebooklm.google.com)
- Help center: https://support.google.com/notebooklm (nay là /gemininotebook)
- Yêu cầu: tài khoản Google, đăng nhập. Tuổi 18+ cho một số tính năng (Deep Research).
- Mỗi notebook độc lập — sources của notebook A không dùng cho notebook B.

## 1. Khái niệm cốt lõi

| Khái niệm | Mô tả |
|---|---|
| **Notebook** | 1 project = 1 tập sources cho 1 chủ đề. Free: tối đa 100 notebooks. |
| **Sources** (panel trái) | Bản copy/tự-sync của tài liệu import. Chat và Studio chỉ dùng sources được chọn. |
| **Chat** (panel giữa) | Hỏi đáp, luôn trả citation trỏ đúng đoạn trong source. |
| **Notes** | Ghi chú thủ công hoặc "Save to note" từ chat để giữ lại. |
| **Studio** (panel phải) | Sinh artifact: Audio/Video Overview, Mind Map, Reports, Flashcards, Quiz, Infographic, Slide Deck, Data Table. |

## 2. Sources — loại hỗ trợ & giới hạn

Hỗ trợ: PDF, DOCX, TXT, MD, CSV, PPTX, EPUB, copy-paste text, Google Docs/Slides/Sheets, Drive files, Web URL, YouTube URL public có caption, audio (mp3/wav/m4a/...), ảnh (png/jpg/webp/...), Play Books đủ điều kiện, Gemini Chats.

Giới hạn (Free):
- Mỗi source: tối đa **500.000 từ** hoặc **200MB** (file upload).
- Mỗi notebook: tối đa **50 sources**.
- Chat: ~50 query/ngày. Audio/Video Overview: ~3/ngày. Reports/Flashcards/Quiz: ~10/ngày.
- Google Slides: tối đa 100 slides. Sheets: ~100k tokens.
- Web URL: chỉ lấy text HTML, không lấy ảnh/video nhúng, không paywall.
- YouTube: chỉ video public có caption, có lời nói; video <72h có thể chưa import được; video bị xóa/private → source tự xóa trong 30 ngày.
- Drive import: auto-sync mỗi vài phút (cần quyền view trở lên). File upload thường: snapshot tĩnh, muốn mới phải xóa + upload lại. Không import footnote/comment của Google files.

Xem chi tiết: [Add sources](https://support.google.com/notebooklm/answer/16215270?hl=en)

## 3. Workflow chuẩn

### 3.1 Tạo notebook
1. Mở https://notebook.google.com → **Create new notebook**.
2. Popup **Upload a source** → chọn file / dán link / paste text / tìm bằng Fast Research.
3. Đặt tên + emoji cho notebook (chat panel → emoji hiện tại → đổi).

Chi tiết: [Create a notebook](https://support.google.com/notebooklm/answer/16206563?hl=en)

### 3.2 Thêm / tìm sources
- Panel trái → **Add sources** → chọn loại.
- **Fast Research**: gõ câu hỏi vào ô search → chọn Web hoặc Drive → tick sources → import.
- **Deep Research** (agentic, duyệt hàng trăm web): bật toggle Web + Deep Research → chờ vài phút → chọn kết quả import.
- Có 5+ sources → NotebookLM tự gắn label phân loại; có thể add/rename/delete label, kéo source sang label khác.
- Để chat với tập con: tick chọn sources cụ thể trong panel Source.

### 3.3 Chat có citation
- Hỏi cụ thể + nêu tên source: "Theo tài liệu 'X', các phát hiện chính về ... là gì?" thay vì "Summarize this".
- Mỗi câu trả lời có citation → click để mở đúng đoạn quote trong source viewer.
- Source quá ngắn → model tham chiếu toàn văn, có thể không có citation chi tiết.

### 3.4 Notes
- Từ chat: **Save to note**. Thủ công: tạo note trong panel Notes.
- Note có thể làm source cho Studio (ví dụ Mind Map sinh ra nằm trong note).

### 3.5 Studio — sinh artifact
Mở panel **Studio**, chọn 1 trong 4 tiles: Audio Overview, Video Overview, Mind Map, Reports. Các loại khác (Flashcards, Quiz, Infographic, Slide Deck, Data Table) trong list bên dưới. Cần quyền **edit** notebook mới generate/xóa được. Gen chạy background — vừa chờ vừa làm việc khác được.

| Artifact | Cách dùng | Lưu ý |
|---|---|---|
| **Audio Overview** | Studio → Audio Overview → Generate. Format: Deep Dive (2 hosts), The Brief (<2 phút, 1 giọng), The Critique, The Debate. Có thể nhập custom prompt + Interactive mode (Join để hỏi giữa chừng, chỉ EN). | Nghe background được. Đổi tốc độ: More → Change playback speed. Tải/Share: Download/Share. 80+ ngôn ngữ, mặc định theo Google Account. AI-generated, có thể sai/glitch. |
| **Video Overview** | Studio → Video Overview → tùy chọn format/ngôn ngữ/visual style → Generate. | Gen lâu, có thể >30 phút. Style: Classic, Whiteboard, Kawaii, Anime, Watercolor... AI-generated. Share: link / cả notebook / download MP4. |
| **Mind Map** | Chat → chip **Mind Map** → artifact nằm trong Studio/Notes. | Interactive: zoom, expand/collapse nhánh, click node để hỏi tiếp trong chat. Share: share cả notebook hoặc Download file. Xóa note để regenerate. |
| **Reports** | Studio → Reports → tự viết prompt hoặc chọn mẫu: FAQ, Study guide, Briefing doc, AI-suggested. | Mở 3-dot menu để xem custom prompt. Data Table có thể Export to Sheets (nội dung sang tab 1, citations sang tab 2). |
| **Flashcards / Quiz** | Studio → Flashcards hoặc Quizzes (biểu tượng bút chì để customize trước khi gen). | Có "Show prompt" cạnh tiêu đề viewer. |
| **Slide Deck** | Studio → Slide Deck → Detailed deck hoặc Presenter slides. | Revise bằng prompt. Download PDF hoặc PPTX. |
| **Infographic** | Studio → Infographic. | Chọn landscape/portrait/square. Download PNG. |
| **Data Table** | Sinh từ chat/Studio. | Export to Sheets như Reports. |

Lần đầu add sources, NotebookLM đôi khi tự gen sẵn 1 bộ artifact (không tính vào limit).

Xem custom prompt của artifact đã gen: 3-dot menu → **View custom prompt**.

### 3.6 Share
- **Private**: Share icon → nhập email → Viewer (read-only sources + notes) hoặc Editor (thêm/xóa sources, notes, share tiếp). Gmail cá nhân share tối đa 50 users, không share Google Groups.
- **Public link**: mở Anyone with a link (consumer account; Workspace Enterprise/Education có thể bị tắt).
- Audio/Video: Share link riêng (cần notebook cũng được share full notebook), hoặc share cả notebook, hoặc Download file rồi gửi.
- Export Docs/Sheets: nội dung export không sync ngược; permission NotebookLM không mang sang file export.
- Warning: viewer có thể tìm cách lần ra tài liệu ẩn ngoài default chat — đừng để secret vào notebook share.

### 3.7 Mobile app
Có app mobile nhưng một số tính năng Studio/sources bị giới hạn. Check: [mobile app](https://support.google.com/notebooklm/answer/16296687).

## 4. Thao tác bằng browser automation (kimi-webbridge)

> Đã xác minh thực tế ngày 2026-09-18 trên tài khoản thật qua kimi-webbridge
> (session `notebooklm-task`, tab group "NotebookLM"). Chi tiết bằng chứng:
> `references/verified-ui.md`. UC-4 (nhập → chat → generate) đã chạy thật, xem
> `references/usecases.md` (UC-1→UC-13, in/out thật + bẫy đã trả giá).
> Script thao tác nhanh (trong `scripts/` của skill này, gọi từ gốc dự án):
> `kb.sh` (`navigate|snapshot|click|fill|shot|eval|tabs|conv`),
> `kb-chat.sh "câu hỏi" [out.json]` (hội thoại 1 lệnh),
> `kb-home.sh <lệnh>` (màn hình chính), `kb-note.sh "tiêu đề" "nội dung"` (ghi chú),
> `kb-source.sh <search|import>` (tìm+nhập sources),
> `kb-studio.sh gen "<tile>" ["<mẫu>"]` (generate Studio) — mọi file ra `evidence/`.

Khi user yêu cầu agent thao tác NotebookLM trên trình duyệt thật (dùng session login của user):

1. Daemon: `~/.kimi-webbridge/bin/kimi-webbridge start` nếu connection refused.
   (Lần đầu trong task này daemon báo `no extension connected`; sau khi user mở
   Chrome có extension thì `navigate` thành công.)
2. Session: **1 task = 1 session = 1 tab group**. Ví dụ session `notebooklm-task`, `group_title` tiếng Việt.
   - Navigate: `{"action":"navigate","args":{"url":"https://notebook.google.com","newTab":true,"group_title":"NotebookLM"},"session":"notebooklm-task"}`
   - Trang chủ title thực tế: **"Gemini Notebook"** (URL vẫn notebook.google.com, redirect nội bộ).
   - URL notebook thực tế: `https://notebook.google.com/notebook/<uuid>` (ví dụ `6a9abdf5-...`).
   - Quay lại tab cũ: `find_tab` với full URL; mượn tab user đang xem: `find_tab` + `active:true`.
3. **Ưu tiên `snapshot` (@e refs) hơn CSS selector** — DOM NotebookLM là SPA, class hash thay đổi liên tục.
   Đã xác minh: toàn bộ 3 panel đều có @e refs ổn định trong snapshot
   (trang chủ ~@e1–@e22; trong notebook 33 nguồn có tới @e190).
4. Tên điều khiển thực tế (UI tiếng Việt, đã snapshot — dùng để nhận diện, KHÔNG hardcode @e vì ref đổi mỗi snapshot):
   - Trang chủ: radio `Tất cả` / `Sổ ghi chú của tôi` / `Khám phá` / `Tuyển tập`,
     nút `Tạo sổ ghi chú mới` / `Tạo mới`, card notebook dạng link + nút `Trình đơn thao tác trong dự án`,
     mỗi card hiện `ngày · N nguồn` (ví dụ "33 nguồn").
   - Panel Nguồn (trái): heading `Nguồn`, nút `Thêm nguồn`, `Thu gọn bảng điều khiển nguồn`,
     textbox `Khám phá nguồn dựa trên truy vấn đã nhập`, nút `Web` / `Nghiên cứu nhanh` / `Gửi`,
     checkbox `Chọn tất cả các nguồn`, mỗi source = 1 group (button tên source + `Tuỳ chọn khác` + checkbox `Chọn ...`),
     source lỗi hiện nút `Thông tin về lỗi` ("Không thể nhập trang web này do các hạn chế về nguồn").
   - Panel Cuộc trò chuyện (giữa): heading `Cuộc trò chuyện`, nút `Định cấu hình sổ ghi chú` /
     `Lựa chọn trò chuyện` / `Tuỳ chỉnh sổ ghi chú`, citation là các button `N: <tên source>`,
     nút `Thoughts`, `Lưu tin nhắn vào ghi chú`, `Sao chép câu trả lời...`, đánh giá tốt/không tốt,
     ô input đáy `Đặt câu hỏi hoặc tạo nội dung` + nhãn `N nguồn` + nút gửi.
   - Panel Studio (phải): heading `Studio`, 9 tiles đã thấy trên screenshot:
     `Tổng quan bằng âm thanh`, `Bản trình bày`, `Tổng quan bằng video`, `Bản đồ tư duy`,
     `Báo cáo`, `Thẻ ghi nhớ`, `Bài kiểm tra`, `Bản đồ họa thông tin`, `Bảng dữ liệu`;
     vùng trống hiện "Đầu ra của Studio sẽ được lưu ở đây..."; nút đáy `Thêm ghi chú`.
   - Top bar trong notebook: `Tạo sổ ghi chú`, `Sao chép` (Sao chép sổ ghi chú),
     `Số liệu phân tích`, `Chia sẻ` (Chia sẻ sổ ghi chú), `Cài đặt`.
5. `fill` cho input/textarea và rich editor; là clear-and-insert (muốn append: đọc value qua `evaluate` rồi nối).
6. Không có tool "nhấn Enter" — click nút submit; cần phím đặc biệt thì dispatch KeyboardEvent qua `evaluate`.
7. Site check `isTrusted` (captcha) → báo user thao tác tay, đừng cố vòng qua.
8. Cross-origin iframe (embedded YouTube player trong source viewer): nếu snapshot/click không chạm được, navigate thẳng tới iframe URL.
9. Lưu ý snapshot: panel Studio (tiles) KHÔNG xuất hiện trong accessibility tree
   (đã kiểm chứng — snapshot 61KB chỉ có Nguồn + Cuộc trò chuyện), nhưng THẤY RÕ trên screenshot.
   → Để thao tác Studio: chụp `screenshot`, `Read` ảnh để xác định tile, rồi dùng
   `evaluate` (click theo text) hoặc `click` CSS fallback thay vì @e ref.
10. Quy tắc file — BẮT BUỘC, không ngoại lệ:
    - Mọi file (screenshot, PDF, snapshot JSON, request body, evidence) lưu TRONG DỰ ÁN này,
      ví dụ `.agents/skills/notebooklm/evidence/<ten>-<ngay>.jpg`.
    - KHÔNG dùng `/tmp`, `/var/folders/...`, thư mục temp hệ thống hay thư mục ngoài dự án.
    - `screenshot` và `save_as_pdf` LUÔN truyền `path` tuyệt đối trỏ vào dự án
      (daemon ghi đúng path được cho, tự tạo thư mục cha). Không bao giờ để daemon tự chọn path temp.
    - Request body JSON: nếu phải gửi qua file (lỗi quote / ký tự UTF-8), viết file
      `.agents/skills/notebooklm/evidence/req-<random>.json` bằng write tool rồi POST `--data-binary`,
      xóa ngay sau khi xong. Không dùng `echo`/heredoc qua shell.
    - CẤM pattern `cmd | python3 - args <<EOF`: heredoc chiếm stdin nên python không
      đọc được pipe (đã mất nửa ngày debug — stdin EOF → JSONDecodeError). Luôn ghi
      đáp daemon ra file trung gian rồi cho python đọc file đó.
    - Khi nhúng text UTF-8 vào JS qua bash `${var//pat/rep}`: dùng
      `json.dumps(..., ensure_ascii=False)` — bản mặc định `\uXXXX` bị bash ăn backslash.
    - Tự tạo thư mục evidence khi chưa có, tự đặt tên file duy nhất theo ngày + mục đích,
      KHÔNG hỏi user những việc này — chỉ hỏi khi thiếu thông tin nghiệp vụ (URL, nội dung cần làm).
11. Đóng tabs: chỉ khi user yêu cầu rõ ("đóng lại", "clear tabs") → `close_session`.

Flow gợi ý cho task NotebookLM: navigate → snapshot → xác định notebook trong list → click → snapshot panel Sources/Chat/Studio → hành động (add source / hỏi / generate) → screenshot để verify → báo citation/artifact path cho user.

## 5. Troubleshooting nhanh

- Import YouTube fail: check public + có caption + có lời nói + >72h tuổi + ngôn ngữ được hỗ trợ.
- Web URL chỉ ra text khô: đúng behavior — paywall/ảnh/video nhúng không import.
- Source Drive "inaccessible": mất quyền view hoặc file bị xóa — xin quyền hoặc remove khỏi source list (vẫn tính vào limit 50).
- Audio/Video gen lâu: bình thường (video có thể >30 phút); cứ để background rồi quay lại, đừng gen trùng.
- Share link audio/video chết sau khi xóa artifact: đúng behavior — phải gen lại.
- "Please update the Kimi Browser Extension": báo user update extension tại https://www.kimi.com/en/products/kimi-webbridge rồi thử lại.

## References
- **3 luồng cốt lõi (đọc trước): `references/hoi-thoai-nhap-tim.md`** — hội thoại, nhập sources, tìm tài liệu.
- **Usecases thực tế: `references/usecases.md`** — UC-1→UC-7 đã chạy thật, in/out cụ thể + evidence.
- Sources: `references/sources.md`
- Studio artifacts: `references/studio.md`
- Sharing & limits: `references/sharing-limits.md`
- Bằng chứng xác minh thực tế: `references/verified-ui.md` (+ file trong `evidence/`)
