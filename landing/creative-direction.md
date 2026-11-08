# Creative Direction — “Sợi chỉ đỏ”

> Override 2026-11-08: không kế thừa layout cũ. Trang cũ chỉ còn là nguồn thông tin.
> Mục tiêu: biến toàn trang thành **một trải nghiệm liên tục**, không phải landing page
> chia section rồi gắn animation.

---

## 1. Ba hướng, ba bản chất khác nhau

### Hướng A — “Sợi chỉ đỏ” / The Red Thread

**Ẩn dụ trung tâm:** traceability là một sợi chỉ vật lý. Mọi artifact — PRD, Figma frame,
screen inventory, wireframe, flow, logic, roadmap — đều được ghim vào cùng một sợi chỉ,
từ ý tưởng đến lúc bàn giao. Sợi chỉ không phải trang trí: nó là **xương sống bố cục**.

**Nhận diện:** giấy kem ấm, mực than, một sợi cam duy nhất có bóng đổ nhẹ; artifact là
các mẩu giấy, frame, bản vẽ được ghim lệch; typography cực lớn; không card, không grid
đều, không section chrome. Sợi chỉ đi qua giấy, chui vào một “giếng tối” (install) rồi
trồi lên thắt thành dấu duyệt cuối trang.

**Cách trình bày nội dung:** một đường liên tục. 7 bước là 7 mắc/gate trên chỉ, mỗi mắc
có một specimen riêng. 4 bằng chứng (research, spec sống, Figma, sync) treo trên một
“dây phơi” ngang ở cuối đường — không phải section tính năng. Nội dung phụ nằm ở lề như
ghi chú bút chì.

**Motion:** sợi chỉ tự vẽ theo scroll; specimen được “ghim” xuống (clip + xoay nhẹ);
gate đổi từ rỗng sang cam khi sợi chỉ đi qua; con dấu cuối dập xuống như con dấu; dây
phơi khẽ đung đưa khi hover. Không fade-up đồng loạt.

**Signature:** một nét chỉ vẽ xuống ở lề trái hero (không chạm chữ), sợi chỉ dệt qua 7
gate, chui vào giếng tối ở install, và thắt một vòng quanh con dấu “07/07 approved” ở
cuối. Người xem thấy được nguyên lý trace bằng mắt, không cần đọc định nghĩa.

**Rủi ro:** dễ thành “một đường line trang trí” nếu nội dung vẫn nằm trong card. Cách
chống: bỏ hoàn toàn card/grid, artifact phải là vật thể thật, sợi chỉ phải đổi trạng
thái theo từng cảnh.

---

### Hướng B — “Bản vẽ thi công” / The Working Drawing

**Ẩn dụ trung tâm:** app là một công trình; spec là bộ bản vẽ thi công. Mỗi skill là một
sheet (A-01, A-02…), mỗi gate là một lần ký duyệt bản vẽ.

**Nhận diện:** giấy can kem, linework than, redline cam, số sheet ở mép, title block,
thước tỉ lệ, dấu duyệt. Không bo góc, không shadow mềm — chỉ nét và giấy.

**Cách trình bày nội dung:** một bản vẽ lớn với plan / elevation / detail callout. Scroll
là camera pan và zoom qua bản vẽ; 7 bước là 7 detail sheet; features là callout có
leader line; install là title block. Cuối cùng zoom out để lộ ra toàn bộ bản vẽ chính là
một màn hình iPhone.

**Motion:** camera pan/zoom có gia tốc, nét vẽ hiện dần, redline khoanh vùng, con dấu
dập. Signature: zoom-out reveal.

**Rủi ro:** camera pan/zoom trên web dễ gây chóng mặt, mobile khó, và “pan qua canvas”
đã thành một genre quen thuộc. Ẩn dụ công trình cũng không native bằng trace.

---

### Hướng C — “App trong app” / The Prototype

**Ẩn dụ trung tâm:** landing page chính là một app iOS đang chạy. Người xem không đọc
về pipeline; họ mở app, đi qua các screen, gặp gate, và cài đặt trong Settings.

**Nhận diện:** bề mặt iOS-native nhưng không nhại Apple: status bar cỡ lớn, sheet
transition, mono metadata, tint cam; điện thoại là khung nhìn, không phải mockup trang trí.

**Cách trình bày nội dung:** home screen có 7 “gate” notification; tap/scroll mở PRD,
Figma, wireframe, flow, logic, roadmap; install nằm trong Settings; features là system
sheets. Signature: vuốt approve gate cuối, icon app nhảy badge 07/07.

**Motion:** push/sheet/morph kiểu iOS, spring, micro-scale như haptic. Signature rõ,
nhưng interaction cost cao và nội dung dài bị nhốt trong màn hình nhỏ.

**Rủi ro:** dễ thành trò khéo tay; người đọc mất khả năng quét thông tin; mobile/desktop
khác nhau hoàn toàn; accessibility khó.

---

## 2. So sánh và chọn

| Tiêu chí | A — Sợi chỉ | B — Bản vẽ | C — Prototype |
|---|---|---|---|
| Khác biệt so với landing page cũ | Rất cao: bỏ hero split, card, grid, section | Cao: đổi toàn bộ sang bản vẽ | Rất cao: đổi cả mô hình tương tác |
| Phù hợp bản chất sản phẩm | Rất cao: trace/gate là lõi | Cao: spec/sheet là lõi | Cao: iOS là đối tượng |
| Khả năng đọc nội dung dài | Cao | Trung bình | Thấp |
| Signature không phụ thuộc chữ | Cao: sợi chỉ + specimen + con dấu | Cao: zoom-out | Cao: prototype |
| Khả thi trong một file HTML/CSS/JS | Cao | Trung bình (camera) | Thấp (state machine) |
| Mobile | Cao | Thấp | Trung bình |
| Rủi ro thành “template có animation” | Thấp nếu bỏ card/grid | Trung bình | Trung bình |

**Chọn A — “Sợi chỉ đỏ”.**

Lý do: đây là hướng duy nhất lấy đúng cơ chế sản phẩm (`trace.py`, ID xuyên file, gate
duyệt) làm **kiến trúc của trang**, không phải làm theme. Nó cho phép giữ toàn bộ nội
dung thật, đọc được, mà vẫn tạo được những khoảnh khắc thị giác mạnh: nét chỉ ở lề hero,
7 specimen treo dọc đường, dây phơi bằng chứng, giếng tối install, con dấu cuối.

A học từ B sự chính xác của bản vẽ (dimension, ID, specimen) nhưng bỏ camera pan/zoom.
A học từ C tinh thần “show, don’t tell” nhưng không nhốt nội dung vào màn hình điện thoại.
A không phải “Spec Trace” cũ: bản cũ là các section đặt cạnh một đường trace; bản mới là
**một bố cục liên tục treo trên sợi chỉ**, không card, không bento, không ticker, không
rail dọc, không section header lặp lại.

---

## 3. Hệ hình ảnh

| Thành tố | Vai trò | Quy tắc |
|---|---|---|
| Sợi chỉ cam | Xương sống, tiến trình, trace | 2px, hơi chùng, có bóng; không bao giờ thành viền card |
| Specimen | Vật thể thật của quy trình | PRD sheet, Figma proof, phone frame, wireframe, flow graph, logic table, roadmap bars |
| Ghim / mối | Điểm neo | Chấm cam nhỏ, đường chỉ nối; không dùng icon trang trí rời |
| Dây phơi | Cụm bằng chứng | Ngang, chùng nhẹ, 4 specimen treo lệch độ cao |
| Giếng tối | Install | Một cảnh tối duy nhất, mép trên/dưới cong, terminal là vật thể chính |
| Con dấu | Gate cuối / CTA | Stamp tròn, xoay nhẹ, dập xuống khi hover/focus |
| Giấy | Nền | Kem ấm, grain rất nhẹ; không gradient cầu vồng, không blob |

Không dùng: card trắng bo tròn làm khung chung, bento grid, ticker, ảnh raster, testimonial,
số liệu bịa, icon minh hoạ chung chung.

## 4. Typography

- Display: **Space Grotesk** 500–600; hero `clamp(64px, 10.5vw, 158px)`, line-height .88,
  tracking -.055em; sentence case, dấu chấm cam.
- Accent: **Playfair Display Italic** cho đúng một từ mỗi cảnh: `spec`, `Không nhảy cóc`,
  `Ba mươi giây`, `điều gì`.
- Body: **IBM Plex Sans** 15.5–18px, line-height 1.6–1.7, tối đa 58ch.
- Mono: **JetBrains Mono** 10–12px cho folio, file, gate, terminal; uppercase chỉ cho
  nhãn ngắn, không dùng cho câu dài.
- Số bước dùng tabular nums, cỡ lớn, không dùng outline text.

## 5. Màu

| Token | Hex | Dùng |
|---|---|---|
| `--paper` | `#F7F2E8` | nền giấy |
| `--paper-2` | `#FFFDF8` | specimen giấy |
| `--ink` | `#1C1710` | heading, text |
| `--ink-2` | `#574C3F` | body |
| `--ink-3` | `#6E6355` | meta |
| `--orange` | `#E8560C` | chỉ, CTA, gate |
| `--orange-2` | `#F97316` | highlight nhỏ |
| `--orange-ink` | `#A63A0B` | text cam nhỏ trên giấy |
| `--peach` | `#FBE7D7` | note, tag |
| `--green` | `#047857` | approved |
| `--chamber` | `#17110A` | giếng install |

Cam chỉ là tín hiệu: chỉ, gate, CTA, stamp. Không dùng cam làm nền chữ dài. Không thêm
stroke cam đậm bên phải bất kỳ item nào; hover không dùng viền cam.

## 6. Motion language

Nguyên tắc: **motion = sợi chỉ đang được kéo**. Mọi chuyển động phải trả lời “chỉ đang
đi tới đâu” hoặc “artifact vừa được ghim vào lúc nào”.

| Lớp | Hành vi |
|---|---|
| Hero | Nét chỉ ở lề trái vẽ xuống (1.2s), không chạm chữ; receipt vào như tờ giấy |
| Scroll | Sợi chỉ trong pipeline vẽ theo tiến độ; gate đổi cam đúng lúc chỉ đi qua |
| Gate | Dot chuyển từ rỗng sang cam, gate label `approved`; không stamp lặp |
| Specimen | Hiện đầy đủ, hover nhấc nhẹ; không clip-reveal hàng loạt |
| Dây phơi | Specimen khẽ đung đưa khi hover; không animation vô hạn |
| Giếng tối | Sợi chỉ chạy qua nền tối; terminal là vật thể chính của cảnh |
| Cuối | Sợi chỉ thắt quanh con dấu; con dấu dập khi hover/focus |
| Reduced motion | Tất cả path hiện đầy đủ, bỏ draw/swing/tilt, nội dung không đổi |

Không dùng fade-up mặc định. Không parallax toàn trang. Không scroll hijack. Không
custom cursor. Easing chung `cubic-bezier(.22,1,.36,1)`; thời lượng 300–900ms.

## 7. Tương tác

- Sợi chỉ là decoration (`aria-hidden`); mọi thông tin nằm trong text.
- Gate đã duyệt không “un-approve” khi scroll ngược.
- Tab IDE giữ đủ 4 lựa chọn, keyboard arrow, copy thật.
- Mobile: sợi chỉ chạy ở lề trái; specimen xếp dọc; dây phơi thành dây dọc.
- Focus ring rõ; mọi control ≥44px; không nội dung chỉ có khi hover.
- Nội dung hiển thị đầy đủ khi JS tắt; animation chỉ là lớp tăng cường.

## 8. Quality bar

- Nhìn không giống template SaaS; bỏ được chữ vẫn nhận ra sản phẩm nhờ specimen + chỉ + gate.
- Mỗi cảnh có một vai trò: mối → lý do → 7 mắc → bằng chứng → giếng → nút thắt.
- Không có section nào chỉ để “đẹp”; không có animation nào không gắn với trace/gate.
- Transition có nghĩa: giấy → dây phơi → giếng tối → giấy → con dấu.
- Đọc được ở 390px, không tràn ngang, không mất chức năng.
