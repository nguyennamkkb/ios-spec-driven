# Experience Audit — mobile-spec landing

## 1. Phạm vi

- Sản phẩm: landing page cho bộ skill `mobile-spec`, nằm tại `landing/index.html`.
- Hiện trạng: một file HTML tĩnh, CSS và JavaScript thuần, không build step, không framework.
- Tài nguyên ngoài: Google Fonts (Space Grotesk, Playfair Display, IBM Plex Sans, JetBrains Mono).
- Mục tiêu kinh doanh: giới thiệu pipeline spec 7 bước, thuyết phục đội iOS cài và dùng `/mobile-spec` trước khi viết code.

## 2. Cấu trúc hiện tại

1. Nav sticky: brand, 3 anchor, CTA cài đặt, menu mobile.
2. Hero: meta row, headline `Viết spec. Rồi code.`, lede, 2 CTA, 3 proof stats, terminal minh hoạ, sticker `07 bước`, spec status strip.
3. Ticker chạy ngang: `spec trước · code sau · 7 gate duyệt · Figma hai chiều`.
4. Pipeline: tiêu đề, 7 dòng bước (PRD → Roadmap), file output, gate, ghi chú `trace.py scan`.
5. Features: 4 card bento (research, spec sống, Figma, sync), một card cam.
6. Install: band nền peach, mô tả, 3 note, panel terminal với 4 tab IDE, nút copy.
7. Final CTA: statement lớn, vòng CTA tròn.
8. Footer: brand, pipeline links, repo, colophon.

## 3. Nội dung cốt lõi phải giữ

- Định vị: spec trước, code sau; mỗi bước có gate duyệt.
- Pipeline 7 bước và output file tương ứng.
- 4 IDE: Claude Code, OpenCode, Trae, Agents.
- Lệnh cài thật và hành vi copy.
- Ghi chú `spec/` không bị đụng, cần Figma từ bước 2, spec output là English.
- Toàn bộ copy tiếng Việt; không thêm claim/testimonial không có thật.

## 4. Đánh giá UI hiện tại

### Điểm mạnh

- Hệ màu ấm, cam làm primary, độ tương phản tốt; không khí studio/editorial rõ.
- Typography có cá tính: Space Grotesk + Playfair italic + mono label.
- Bố cục hero và bento gọn, dễ đọc; mobile đã được xử lý overflow.
- Chức năng cài đặt rõ: tab IDE, copy, link repo.
- Đã có một số motion nhẹ: reveal, ticker, hover row.

### Điểm yếu so với brief immersive

- Trang vẫn là chuỗi section tĩnh; không có hành trình thị giác xuyên suốt.
- Hero chưa chiếm trọn viewport, chưa có cảm giác bước vào một không gian.
- Pipeline là danh sách phẳng; không thể hiện “trace”/gate như linh hồn sản phẩm.
- Các diagram trong feature card đứng yên; không có phản hồi theo scroll hoặc pointer.
- Install band chưa phải một “scene” tương phản; terminal chưa phải điểm nhấn điện ảnh.
- Final CTA chưa có nghi thức kết thúc (approval/handoff).
- Chưa có scroll progress, active step, depth/parallax có chủ đích.
- Motion hiện tại rời rạc, chưa có nhịp điệu chung.

## 5. Cơ hội chuyển hoá

| Khu vực | Cơ hội |
|---|---|
| Hero | Full-viewport opening, scene 3D nhẹ bằng CSS, pointer depth, scroll cue, spotlight |
| Ticker | Giữ như “trace manifest”, chuyển tiếp từ opening sang pipeline |
| Pipeline | Sticky trace rail + active step theo scroll; gate node sáng dần; vẫn giữ danh sách accessible |
| Features | Diagram sống dậy khi vào viewport; card có depth nhẹ; giữ nội dung đọc được |
| Install | Dark chamber scene, terminal là tâm điểm, tab/copy giữ nguyên chức năng |
| Final | Statement + approved stamp + magnetic CTA, kết thúc hành trình |
| Toàn trang | Trace line/progress, reveal có nhịp, background chuyển act, reduced-motion fallback |

## 6. Tech stack & khả năng triển khai

- Hiện tại: HTML/CSS/JS thuần, không package manager, không bundler.
- Quyết định: **không thêm GSAP/Three.js/WebGL**. Lý do:
  - Không có build step; thêm thư viện CDN làm tăng phụ thuộc, rủi ro offline và performance.
  - Nội dung không cần 3D thật; depth bằng CSS 3D + parallax nhẹ đủ tạo immersion.
  - Giữ single-file, dễ deploy cùng repo installer.
- Công nghệ dùng:
  - IntersectionObserver cho reveal/active step.
  - `requestAnimationFrame` + passive scroll cho progress/rail.
  - CSS custom properties cho pointer tilt/spotlight.
  - CSS 3D transforms, SVG, gradient; không canvas/WebGL.
- Performance budget: không layout shift, không scroll hijack, animation chỉ trên transform/opacity, 60fps mục tiêu, tôn trọng `prefers-reduced-motion`.

## 7. Rủi ro & guardrails

- Không biến trang thành demo animation rời rạc; mọi motion phải gắn với trace/gate/spec.
- Giữ khả năng đọc: không giảm contrast, không chữ quá nhỏ, không chặn nội dung sau animation.
- Không thêm stroke cam đậm ở cạnh phải; hover row không dùng viền cam.
- Không làm hỏng tab IDE, copy, anchor nav, menu mobile.
- Không thêm testimonial/khách hàng giả.
- Mobile: tắt sticky rail/tilt nếu gây rối; fallback danh sách tuyến tính.

## 8. Kết luận audit

Nền tảng nội dung và visual đã tốt; thiếu **hành trình trải nghiệm**. Hướng đúng là biến “spec pipeline” thành một **trace xuyên trang**: mở bằng không gian spec, đi qua 7 gate, chứng minh bằng artifact, xuống terminal chamber, kết thúc bằng handoff. Không cần thay toàn bộ nội dung; cần tổ chức lại nhịp điệu, depth và interaction.
