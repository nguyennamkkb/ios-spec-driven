# Implementation Report — mobile-spec landing

## 1. Kết quả

Landing page được dựng lại thành một trải nghiệm liên tục theo hướng **“Sợi chỉ đỏ”**.
Không còn hero split, ticker, bento feature grid, rail dọc hay các section header lặp lại.
Sợi chỉ là xương sống bố cục; 7 bước là 7 specimen treo trên chỉ; bằng chứng là một dây
phơi ngang; install là một giếng tối; cuối trang là con dấu được chỉ thắt một vòng quanh.

- File: `landing/index.html` (một file, HTML/CSS/JS thuần).
- Không thêm thư viện, không build step, không WebGL.
- Toàn bộ copy tiếng Việt; giữ nguyên thông tin, lệnh cài, 4 IDE, hành vi copy và nav mobile.
- Tài liệu kèm theo: `experience-audit.md`, `creative-direction.md`, `experience-map.md`,
  `implementation-report.md`.

## 2. Đã thay đổi gì so với bản trước

| Bản trước | Bản này |
|---|---|
| Hero hai cột, terminal card bên phải | Hero typographic một cột; receipt lệnh cài là tờ giấy |
| Ticker chạy ngang | Bỏ; nhịp chuyển do sợi chỉ và statement |
| Pipeline là danh sách + rail sticky | 7 station weave quanh sợi chỉ; dot gate active theo scroll |
| Bento 4 feature card | 4 artifact treo trên dây phơi; không card |
| Install band nền peach | Giếng tối full-bleed, mép cong, terminal là vật thể chính |
| Final CTA tròn + stamp nhỏ | Con dấu CTA 07/07, sợi chỉ thắt một vòng quanh |
| Fade-up đồng loạt | Draw path + hover vật lý; không fade-up mặc định |

**Sửa theo feedback trực tiếp về chỗ “spec”:** bản đầu thử một vòng chỉ quấn quanh chữ
`spec`; vòng này cắt qua headline và tạo cảm giác rối. Đã bỏ hoàn toàn vòng quấn. Phần
đầu hiện chỉ còn **một nét chỉ gọn ở lề trái**, dừng ở chân headline, không chạm vào chữ.
Trên mobile, nét này được bỏ; hero là typography thuần.

## 3. Kiến trúc trải nghiệm

```
00 Mối        Hero: “Viết spec. Rồi code.” + receipt lệnh cài
01 Lý do      Statement typography, khoảng thở
02 Bảy mắc    7 station + gate dot + specimen + trace tape
03 Dây phơi   4 artifact treo trên dây chỉ ngang
04 Giếng tối  Install: notes + terminal 4 IDE
05 Nút thắt   “Đừng viết code…” + con dấu CTA
```

Chi tiết scene, transition và content mapping nằm trong `experience-map.md`.

## 4. Triển khai kỹ thuật

### Design system

- Palette: paper `#F7F2E8`, ink `#1C1710`, orange `#E8560C`, peach `#FBE7D7`,
  green `#047857`, chamber `#17110A`.
- Fonts: Space Grotesk (display), Playfair Display Italic (accent), IBM Plex Sans (body),
  JetBrains Mono (file/gate/terminal).
- Không dùng card trắng bo tròn làm khung chung; artifact là giấy, frame, phone, bảng,
  timeline — mỗi loại một chất liệu.
- Không có stroke cam bên phải; hover không thêm viền cam.

### Sợi chỉ

- **Hero:** JS đo mép content, vẽ một path dọc lề trái, kết thúc bằng một móc nhỏ ở chân
  headline. Không đo/vẽ quanh chữ.
- **Pipeline:** SVG phủ `.stations`; JS đo tâm 7 gate dot, dựng path Catmull-Rom uốn qua
  các dot, `stroke-dashoffset` theo scroll. Gate dot đổi cam khi path đi qua. Resize
  rebuild path; mobile dùng cùng logic với gutter 30px bên trái.
- **Bằng chứng:** path ngang hơi chùng, 4 specimen treo bằng string; mobile chuyển thành
  một đường dọc liên tục ở lề trái, mỗi artifact có một nhánh ngang.
- **Giếng tối:** path S nhẹ chạy giữa notes và terminal, vẽ khi scene vào viewport.
- **Final:** JS đo vị trí con dấu, đưa path xuống cạnh phải headline rồi thắt một vòng
  kín quanh con dấu. Trên mobile, path được ẩn để headline sạch.

### Specimen

- 7 station: PRD sheet, design direction, 3 phone frame, wireframe, flow graph, logic
  table, roadmap bars.
- 4 evidence: market note + bars, spec ledger + lifecycle + stale tag, 3 proof frames,
  spec ↔ Figma sync.
- Tất cả bằng HTML/CSS/SVG, `aria-hidden`; nội dung thật nằm trong caption/copy.

### Install

- 4 tab IDE giữ nguyên; click và ArrowLeft/ArrowRight cập nhật command, `aria-selected`,
  `aria-labelledby`.
- Copy ở hero và trong console; có fallback `execCommand`; nút đổi “Đã copy ✓”.
- Notes giữ đúng: `spec/` không bị đụng, Figma từ bước 2 + `figma-agent-UI`, output English.
- Console dùng `<code role="tabpanel">`, tab `role="tab"`, tablist có label.

### Responsive

- `>1100`: hero có nét chỉ lề trái; station 3 cột; evidence 4 exhibit ngang.
- `≤1100`: hero bỏ nét chỉ; vẫn giữ layout desktop.
- `≤900`: nav burger; station 1 cột với chỉ lề trái; evidence dọc; well stack; final
  stack; ẩn final thread.
- `≤620`: type scale nhỏ hơn; console tabs 2×2; command wrap; receipt wrap.
- `≤430`: statement `không sai.` xuống dòng có chủ đích, không tạo dòng trống.
- `≤380`: thu padding, scale phone frame, giữ command không tràn.

### Accessibility & performance

- Skip link, focus-visible, control ≥44px ở mobile.
- Thread/SVG trang trí `aria-hidden`; không có thông tin chỉ trong hình.
- `prefers-reduced-motion`: path hiện đầy đủ, tắt draw/swing/tilt/animation.
- JS lỗi hoặc tắt: nội dung vẫn hiển thị; CSS draw-thread chỉ ẩn path khi có `.js`.
- Một scroll listener passive + rAF; resize debounce; không scroll hijack, không custom
  cursor, không parallax toàn trang.
- Không dùng ảnh raster; page ~86KB HTML/CSS/JS + Google Fonts.

## 5. Kiểm tra thực tế

Đã chạy Chrome headless qua CDP và đọc ảnh chụp tại:

| Viewport | Điểm đã xem |
|---|---|
| 1440×1000 | hero, statement, pipeline (gate 01–07), trace tape, evidence, well, final, footer |
| 1024×800 | hero, statement, receipt, nav desktop |
| 390×844 | hero, statement, pipeline, evidence dọc, well, console, final, footer |
| 320×700 | hero, receipt, statement, pipeline header, không tràn ngang |

Kết quả:

- HTML parse sạch: không thẻ chưa đóng, không duplicate ID.
- JS parse sạch (`node --check`).
- `scrollWidth` = viewport tại 1440, 1024, 390, 320 → không tràn ngang.
- Tab IDE đổi command đúng (`claude` → `trae` → `opencode`); `aria-selected` đúng.
- Nút Copy đổi trạng thái “Đã copy ✓” sau khi handler chạy.
- Mobile burger mở menu, `aria-expanded` đúng; đóng bằng link/Escape/click ngoài.
- Nav active đổi theo scene; nav nền đục để sợi chỉ không xuyên qua chữ.
- Ảnh chụp đã xác nhận: hero không còn vòng chỉ quanh “spec”; sợi chỉ pipeline vẽ đúng;
  dây phơi hiện đủ 4 artifact; giếng tối và con dấu hiển thị đúng.

## 6. Hạn chế / bước tiếp theo

- Google Fonts là dependency mạng; nếu cần offline, tải woff2 về local.
- Clipboard phụ thuộc quyền trình duyệt; fallback đã có nhưng không thể xác nhận clipboard
  thật trong headless.
- Nét chỉ hero bị ẩn dưới 1100px để tránh chạm chữ; nếu muốn giữ, cần thiết kế lại margin.
- Chưa có analytics/UTM; không thêm vì ngoài scope.
- Nếu muốn, có thể thêm một bản `prefers-reduced-motion` screenshot regression hoặc
  visual test tự động; hiện tại kiểm tra thủ công bằng ảnh chụp.

## 7. Cách chạy

```bash
cd landing
python3 -m http.server 8000
# mở http://localhost:8000
```

Hoặc mở trực tiếp `landing/index.html` trong browser.
