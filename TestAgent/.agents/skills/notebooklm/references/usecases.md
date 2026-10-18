# Usecases thực tế (đã chạy thật qua kimi-webbridge, 2026-09-18)

Session `notebooklm-task`. Tất cả evidence trong `../evidence/`.
Nguyên tắc khi chạy: chỉ thao tác ĐỌC (navigate/snapshot/screenshot/fill ô tìm kiếm).
KHÔNG bấm `Nhập` (sẽ thêm source, tính vào limit 50), KHÔNG gửi chat (lưu lịch sử
vào notebook của user, tốn quota ~50 query/ngày), KHÔNG generate Studio (tốn quota ~3/ngày).
UC-4 ghi lại các bước để chạy khi user đồng ý.

## UC-1 — Liệt kê notebooks của user

IN (commands):
1. `navigate` → `{"url":"https://notebook.google.com","newTab":true,"group_title":"NotebookLM"}`
2. `snapshot`

OUT (thật, `evidence/usecase-home-20260918.json`, title "Gemini Notebook"):
- Radio filter: `Tất cả` / `Sổ ghi chú của tôi` / `Khám phá` / `Tuyển tập`.
- Nút `Tạo sổ ghi chú mới` / `Tạo mới`. Mỗi card: link tiêu đề + `Trình đơn thao tác trong dự án` + `ngày · N nguồn`.
- 4 notebooks thấy được:
  1. "Sổ ghi chú không có tiêu đề" — 18 thg 9, 2026 · 0 nguồn
  2. "Android and Apple Human Interface Design Guidelines" — 17 thg 9, 2026 · 33 nguồn
  3. "Unowned Decisions: The Doctrine of AI Agent Orchestration" — 6 thg 9, 2026 · 1 nguồn
  4. "Apple CarPlay Developer Guide 2026" — 22 thg 8, 2026 · 24 nguồn

## UC-2 — Mở notebook, đọc sources + hội thoại + citations

IN:
1. `click` link card notebook (ví dụ notebook 33 nguồn)
2. `snapshot` (thu được 187 refs @e1–@e190) + `screenshot` (xác minh 3 panel bằng mắt)

OUT (thật, `evidence/notebook-snapshot-20260918.json` + `notebook-studio-20260918.jpg`):
- URL chuyển sang `https://notebook.google.com/notebook/<uuid>`.
- Top bar: `Tạo sổ ghi chú`, `Sao chép`, `Số liệu phân tích`, `Chia sẻ`, `Cài đặt`.
- Panel Nguồn: 33 sources, mỗi source = button tên + `Tuỳ chọn khác` + checkbox `Chọn ...`;
  1 source lỗi (`canvas.workday.com/...`) hiện `Thông tin về lỗi`.
- Panel Cuộc trò chuyện: answer có `Thoughts`, citation dạng `N: <tên source>`
  (ví dụ `1: Báo Cáo Chuyên Sâu...`, `3: Master Digital...`), nút
  `Lưu tin nhắn vào ghi chú` / `Sao chép...` / đánh giá tốt-không tốt;
  ô input `Đặt câu hỏi hoặc tạo nội dung` + nhãn `33 nguồn`.
- Panel Studio: 9 tiles (`Tổng quan bằng âm thanh`, `Bản trình bày`,
  `Tổng quan bằng video`, `Bản đồ tư duy`, `Báo cáo`, `Thẻ ghi nhớ`,
  `Bài kiểm tra`, `Bản đồ họa thông tin`, `Bảng dữ liệu`) — chỉ thấy trên
  screenshot, VẮNG trong accessibility tree → thao tác Studio qua screenshot + evaluate.

## UC-3 — Tìm tài liệu bằng Nghiên cứu nhanh (Fast Research)

IN (chạy thật trong notebook 33 nguồn):
1. `fill` textbox `Khám phá nguồn dựa trên truy vấn đã nhập` (@e12, là TEXTAREA,
   trả về `{"mode":"value","success":true}`) với `"Material Design 3 dark mode color roles"`.
2. `click` nút `Gửi` (@e15, trả về `{"success":true,"tag":"BUTTON"}`).
3. Đợi ~15s → `snapshot` + `screenshot` (path trong dự án).

OUT (thật, `evidence/usecase-search.json` + `usecase-search-20260918.jpg`):
- Card kết quả: `Đã hoàn tất Nghiên cứu nhanh!` + nút `Xem nguồn` + link `7 nguồn khác`.
- 3 kết quả đầu (mỗi cái có mô tả tiếng Việt do NotebookLM tóm tắt):
  1. "Material Design 3, Theming, Dark Mode & Dynamic Color - Teamz Lab Learning"
     — "Giải thích 30 vai trò màu sắc M3 và cách áp dụng chúng trong chế độ tối."
  2. "Material3 Color System Basics for Android Developers | by Matti Mäki-Kihniä"
     — "Phân tích các vai trò màu chính, phụ và bổ trợ để xây dựng hệ thống phân cấp thị giác."
  3. "Material Design 3 Summary #7 Color - Color system｜パジェロ｜COMPASS - note"
     — "Mô tả chi tiết bảng màu sắc thái (tonal palette) và cách ánh xạ vai trò Neutral."
- Hàng action: `Thích` / `Không thích` / `Xoá` / `Nhập` (nút xanh).
- Ô tìm kiếm giữ lại query vừa gửi; list 33 sources bên dưới không đổi.
- ĐÃ VERIFY BƯỚC NHẬP (sổ mới a320746a, query monetization): `click Nhập` → import
  toàn bộ kết quả (8 sources: Amplitude PDF, AppsLift, Audiencelab, Substack/Subsets,
  Bidlogic hybrid guide, Apple EU...), panel Nguồn hiện checkbox `Chọn ...` từng cái.

## UC-4 — Nhập + Chat + Generate Studio (ĐÃ CHẠY THẬT, notebook test 1 nguồn)

Chạy trong sổ tay trắng `152f6867-...` (lúc đầu 0 nguồn, tên "Sổ ghi chú không có tiêu đề").
Quota đã dùng: 1 chat + 1 report. Evidence: `evidence/uc4-*.json/.jpg`.

### UC-4a — Nhập source bằng Văn bản đã sao chép
IN: `click Thêm nguồn` → dialog `?addSource=true` (`Tải tệp lên`, `Trang web`,
`Drive`, `Google Play Sách`, `Văn bản đã sao chép`, `Đóng`) → `click Văn bản đã sao chép`.
LƯU Ý THẬT: lần click đầu dialog tự đóng mà không mở màn hình dán (bẫy đã gặp) —
cách xử lý: bấm lại `Thêm nguồn`, `click Văn bản đã sao chép` lần nữa → hiện
textbox `Văn bản được dán` + nút `Chèn`/`Quay lại`/`Đóng`.
IN tiếp: `fill` textbox nội dung test (UTF-8 tiếng Việt qua file body, OK) →
`click Chèn` → dialog `Dán văn bản đã sao chép` hiện đúng text → `click Chèn` lần nữa.
OUT: URL mất `?addSource=true`; panel Nguồn có 1 source, tên tự lấy từ dòng đầu:
"Kỹ năng notebooklm — ghi chú kiểm thử. Ba luồng c…" + checkbox `Chọn ...`.

### UC-4b — Hội thoại: gửi câu hỏi, đọc citations
IN: `fill` ô `Hộp truy vấn` (@e23) `"Liệt kê ba luồng cốt lõi... grounding ở đâu?"`
→ `click Gửi` (@e24) → đợi ~25s → `snapshot` + `screenshot`.
OUT (thật):
- Notebook TỰ ĐỔI TÊN thành "NotebookLM Mastery: Core Testing and Grounding Workflows".
- Answer liệt kê đúng 3 luồng + grounding, kèm 4 citations `1: Kỹ năng notebooklm...`
  (@e29–@e32), `Thoughts`, `Lưu tin nhắn vào ghi chú` / `Sao chép...` / tốt-không tốt.
- Cuối answer: câu mời follow-up + 3 chip gợi ý (`Tạo bộ thẻ ghi nhớ`,
  `Tạo câu hỏi trắc nghiệm`, `Cách hoạt động của citation`) — click chip = gửi luôn câu đó.
- Ô chat hiện `1 nguồn` (phạm vi grounding hiện tại).

### UC-4c — Studio: generate Báo cáo
IN: `click` tile `Báo cáo` (@e47) → dialog `Tạo báo cáo` (`Tạo sau`/`Tạo ngay`,
lúc đầu `Đang tải đề xuất...`) → `click Tạo ngay` → hiện 8 mẫu (Định dạng:
`Tạo báo cáo của riêng bạn`, `Tài liệu tóm tắt`, `Hướng dẫn ôn tập`,
`Bài đăng trên blog`; Đề xuất: `Hướng dẫn quy trình chuyên môn`,
`Đề án quản trị tri thức`, `Cẩm nang khái niệm cơ bản`, `Sổ tay thực hành nhanh`)
→ `click Tài liệu tóm tắt`.
OUT: Studio hiện `Đang tạo Báo cáo... dựa trên 1 nguồn` (+ `Để sau`/`Bật thông báo`).
Sau ~60–90s artifact xuất hiện cuối panel Studio:
"Phân Tích Cơ Chế Vận Hành Và Các Luồng Hoạ... — Briefing Doc · 1 nguồn · 1 phút trước".
Mở bằng cách click artifact; 3-dot menu có `View custom prompt`.
KẾT LUẬN THẬT: mẫu `Tài liệu tóm tắt` sinh ra loại `Briefing Doc` — tên mẫu ≠ tên loại artifact.

### Quy tắc khi chạy lại UC-4
- Chỉ chạy trên notebook test/scratch, KHÔNG chạy trên notebook thật của user.
- Mỗi lần chạy tốn: 1 chat/ngày (limit ~50) + 1 artifact (report ~10/ngày, audio/video ~3/ngày).
- Luôn `snapshot` + ghi JSON sau mỗi bước để ghi in/out. KHÔNG dùng screenshot
  để đọc nội dung — xem UC-5.

## UC-5 — Xuất hội thoại ra JSON (không dùng ảnh)

Lệnh nhanh (từ gốc dự án): `.agents/skills/notebooklm/scripts/kb.sh conv [file.json]`
(mặc định `evidence/conversation-<ngày>.json`).
IN: 1 lệnh duy nhất. OUT: JSON `{turns: [{i, query, answer, citations}]}` —
ví dụ thật `evidence/conversation-20260918.json` (8 turns, 26KB) của notebook 33 nguồn.

Cách làm (đã xác minh): chat DOM gồm các `.chat-message-pair`, mỗi pair có 2
`chat-message.individual-message` (user query + model answer); citation là các
`button` chỉ chứa số. `evaluate` trích `innerText` (gọn whitespace) của từng pair.
Snapshot accessibility tree KHÔNG đủ ( cây có thể thiếu turn mới nhất và ô chat
composer), screenshot CHỈ để verify layout — nội dung lấy từ JSON này.

## UC-6 — Script hội thoại tối ưu `scripts/kb-chat.sh` (trong skill này)

`.agents/skills/notebooklm/scripts/kb-chat.sh "câu hỏi..." [file-out.json]` — 1 lệnh làm cả 4 bước:
1. Đếm pairs hiện tại. 2. Điền ô `Hộp truy vấn` + dispatch Enter (composer không có
trong accessibility tree nên KHÔNG dùng snapshot/click ở bước này).
3. Gửi lại nếu ô còn chữ; chờ tới khi pairs tăng + hết chữ `Đang trả lời`
(ổn định 2 lần poll 5s, tối đa `KB_WAIT` giây, mặc định 150).
4. Trích turn mới nhất ra JSON `{query, answer, citations}`.
Đã chạy xanh thật nhiều lần trên notebook test (ví dụ đáp `CHATFIXED` đúng 1 từ).
3 bẫy đã trả giá và cách tránh (xem SKILL.md §4.10 + comment trong script):
- `cmd | python3 - args <<EOF` luôn hỏng (heredoc chiếm stdin) → qua file trung gian.
- `json.dumps` mặc định `\uXXXX` bị bash ăn backslash → dùng `ensure_ascii=False`.
- Daemon thỉnh thoảng trả rỗng khi trang đang stream → `call()` retry 5 lần, validate `ok+value`.

## UC-7 — Script màn hình chính `scripts/kb-home.sh` (trong skill này)

`.agents/skills/notebooklm/scripts/kb-home.sh <lệnh>` — thao tác toàn bộ trang chính:
`list [file.json]` (nhóm CỦA TÔI / KHÁM PHÁ) · `count` · `open <tên|STT>`
· `new` · `tab <tên>` (Tất cả/Sổ ghi chú của tôi/Khám phá/Tuyển tập) · `search <từ-khóa>`.
Đã chạy thật: `count` (Của tôi: 4 | Tổng: 54), `tab` Khám phá↔Tất cả,
`search mood` (FILLED:INPUT), `open unowned` (đúng notebook, verify bằng snapshot title).
2 bẫy đã trả giá:
- Trang chủ trộn ~50 sổ công khai (desc "ở trạng thái công khai...") với sổ của user
  (desc "ngày·N nguồn") → phân biệt bằng mô tả, KHÔNG bằng heading; `open` theo tên
  ưu tiên sổ của user.
- `list`/`open` từng dùng `cmd | python3 - args <<EOF` → mất stdin như UC-6;
  đã chuyển sang biến trung gian + argv.
- `new` ĐÃ chạy thật 18/9: click `Tạo sổ ghi chú mới` → tạo ngay notebook rỗng
  (URL `notebook/<uuid>?addSource=true`) + mở sẵn dialog Thêm nguồn, không hỏi thêm.

## UC-8 — Tạo ghi chú mới trong notebook (ĐÃ CHẠY THẬT)

IN (notebook 33 nguồn, tab hiện tại):
1. Nút `Thêm ghi chú` ở đáy panel Studio KHÔNG có trong accessibility tree và
   `innerText` thật là `"sticky_note_2 Thêm ghi chú"` (prefix icon) → tìm bằng
   `includes("Thêm ghi chú")` trong `evaluate`, rồi `click()`.
2. Click xong mở editor: `INPUT.note-header__editable-title` (ô tiêu đề, trống) +
   `DIV.ProseMirror[contenteditable=true]` (khung nội dung) trong `.studio-panel`.
3. Điền tiêu đề: `focus()` + gán `value` + dispatch `input`.
   Điền nội dung: `focus()` + `execCommand("selectAll")` + `execCommand("insertText", text)`
   (ProseMirror — không gán `textContent` trực tiếp). Text UTF-8 phải đi qua file
   request body (write tool + `--data-binary`), đã xác minh dấu tiếng Việt nguyên vẹn.
OUT (thật): ghi chú "Onboard Mood Tracker — ý chính" + 4 gạch đầu dòng, đọc lại
bằng `evaluate` khớp 100%. NotebookLM tự lưu, không có nút Save riêng.
## UC-9 — Script ghi chú `scripts/kb-note.sh` (trong skill này)

`.agents/skills/notebooklm/scripts/kb-note.sh "Tiêu đề" "Nội dung..." [out.json]`
(hoặc `"Tiêu đề" @body.txt`) — collapse editor cũ (poll toolbar tắt) → bấm `Thêm ghi chú`
→ chờ đếm editor tăng → điền editor mới theo INDEX → verify đọc lại ra JSON.
Đã chạy xanh thật trên sổ scratch ("Test kb-note 5", title+bodyLen khớp).
Bẫy đã trả giá:
- Nút `Thêm ghi chú` có `innerText` prefix icon (`sticky_note_2 ...`) → khớp bằng
  `includes`, và CHỈ bấm nút VISIBLE (bản ẩn trong panel collapsed bấm không ăn).
- Click giữa lúc panel re-render trả `{}` lạ → retry + poll trạng thái panel
  (toolbar `format_bold` tắt + nút add hiện) thay vì sleep cố định.
- NotebookLM auto-đặt tiêu đề "Ghi chú mới" ngay khi mở → KHÔNG tìm "editor trống",
  mà đếm index trước/sau click.
- Điền ProseMirror bằng `execCommand("selectAll"+"insertText")`, tiêu đề bằng
  `focus+select+insertText`; UTF-8 qua file request body.

## UC-10 — Script sources `scripts/kb-source.sh` (trong skill này)

- `search "truy vấn" [out.json]`: snapshot → lấy textbox `Khám phá...` + nút `Gửi`
  đứng SAU nó (nút chỉ có icon `arrow_forward`, không tìm bằng text DOM) → daemon
  `fill` + `click` → poll `Đã hoàn tất` → trích JSON danh sách kết quả.
  Đã chạy xanh thật ("meal planning healthy weekly" → Meal prep Wikipedia, Hello Bacsi...).
  Bẫy: matcher text-DOM cũ bấm nhầm nút khác khiến search không chạy mà vẫn báo SENT.
- `import`: click nút `Nhập` (tìm đúng tên trong snapshot) → đếm checkboxes nguồn.
  Đã chạy xanh thật (11 sources trong sổ scratch).
- Đáp daemon `fill`/`click` KHÔNG có key `value` (chỉ `evaluate` có) → in `success/mode`,
  cấm dùng chung `val()` cho mọi loại đáp.

## UC-11 — Script Studio `scripts/kb-studio.sh` (trong skill này)

`.agents/skills/notebooklm/scripts/kb-studio.sh gen "<tên-tile>" ["<tên-mẫu>"] [out.json]`
— click tile (includes-match, nút visible) → `Tạo ngay` nếu có dialog → click mẫu →
poll hết `Đang tạo` (10s/lần, `KB_WAIT` mặc định 600) → trích artifact mới nhất ra JSON.
TỐN QUOTA — chỉ chạy khi user đồng ý. Generate lâu (phút → chục phút) nên chạy
background, không chạy foreground (vượt timeout shell).
Smoke test 18/9 (không generate, giữ quota): tile click OK sau khi fix matcher sang
`button,.studio-panel [role=button]` (tiles là DIV role=button, text prefix icon);
`Tạo sau` KHÔNG đóng dialog — đóng bằng nút X trong `[role=dialog]`; script fail-fast
nếu không thấy tile (panel đang mở editor ghi chú thì collapse trước).

## UC-12 — Xoá nhật ký trò chuyện (ĐÃ CHẠY THẬT, thao tác tay)

Tin nhắn lẻ KHÔNG có nút xóa. Luồng duy nhất: nút `Lựa chọn trò chuyện` (more_vert,
header panel chat, có trong snapshot) → click mở panel → item `Xoá nhật ký trò chuyện`
(BUTTON role=menuitem, text kèm "Nhật ký trò chuyện của bạn được giữ riêng tư" —
tìm bằng `includes` trong DOM vì panel đóng/mở toggle, snapshot thường hụt) →
click → dialog xác nhận "Bạn sắp xoá toàn bộ nhật ký trò chuyện của sổ ghi chú này.
Bạn không thể huỷ thao tác này." [Huỷ/Xoá] → click `Xoá` (khớp exact trong dialog).
Verify: `.chat-message-pair` = 0. ĐÃ CHẠY THẬT ở sổ scratch (10 turns test → 0).
CẢNH BÁO: không hoàn tác được — chỉ chạy khi user yêu cầu rõ + đúng notebook.

## UC-13 — Script xoá nhật ký `scripts/kb-chat-clear.sh` (trong skill này)

`.agents/skills/notebooklm/scripts/kb-chat-clear.sh --yes` — không có `--yes` thì
từ chối chạy (an toàn mặc định). Luồng: snapshot lấy ref nút `Lựa chọn trò chuyện`
→ click mở panel → click item `Xoá nhật ký` (DOM includes, retry mở lại panel vì
toggle) → dialog xác nhận → click `Xoá` (retry 3 lần: click giữa re-render hụt) →
poll verify `pairs:0`.
Đã chạy xanh vòng đầy đủ: chat LOOP3 → clear → pairs:0.
Bẫy: turn kẹt ở "Đang suy nghĩ" (4+ phút không ra chữ) — clear xóa luôn turn kẹt;
backend chậm bất thường thì tăng `KB_WAIT` cho `kb-chat.sh`.

## UC-14 — Dựng sổ chuyên gia UI UX Mobile (ĐÃ CHẠY THẬT, tài khoản AI maid)

IN: `kb-home new` → sổ trắng `e2954dda` → 3 vòng `kb-source search`
("usability heuristics evaluation", "HIG+M3 components", "audit scoring rubric")
→ `import` vòng 1 (7 nguồn) → thêm URL tay muz.li qua `Trang web` (THẤT BẠI im lặng —
Medium paywall, bài học: URL paywall không báo lỗi rõ) → tổng 8 nguồn:
Nielsen heuristics mobile, M3 Usability, iOS HIG, MUG-10, Lollypop checklist,
Ultimate UI Checklist, accessibility, SkillNet.
OUT: sổ đủ tài liệu để đánh giá/chấm điểm/đề xuất/góp ý UI.
BÀI HỌC TÊN SỔ: `fill` ô tiêu đề + change/blur/Enter/Tab đều KHÔNG lưu được —
NotebookLM auto-title theo nội dung và đè mọi rename tay ("Mobile Design Heuristics...").
Muốn tên khác: user đổi tay trong UI hoặc chấp nhận auto-title.
