# Experience Map — “Sợi chỉ đỏ”

## 1. Hành trình

```
00  Mối          Hero: nét chỉ ở lề trái, không chạm chữ
01  Lý do        Statement: vì sao phải viết trước khi code
02  Bảy mắc      Pipeline: 7 gate, 7 specimen, một đường trace
03  Dây phơi     Bằng chứng: 4 artifact treo trên chỉ
04  Giếng tối    Install: terminal trong một cảnh tối
05  Nút thắt     Handoff: con dấu approved / CTA
```

Không có “section” theo nghĩa cũ. Mỗi cảnh là một composition; sợi chỉ là thứ duy nhất
đi xuyên qua tất cả. Scroll là hành động kéo sợi chỉ.

---

## 2. Storyboard

| # | Cảnh | Câu chuyện | Composition | Signature | Transition |
|---|---|---|---|---|---|
| 00 | Mối | Một nét chỉ bắt đầu ở lề trái, không chạm chữ | H1 cực lớn, lede + proofs, receipt lệnh cài; không có visual card bên phải | Nét chỉ vẽ xuống lề; receipt như tờ giấy được đặt xuống | Chỉ dừng ở chân headline, nhường chỗ cho statement |
| 01 | Lý do | Vì sao spec phải có trước code | Statement 3 dòng, lề trái; không có visual bên phải | Typography là visual chính, khoảng thở lớn | Statement dẫn xuống pipeline |
| 02 | Bảy mắc | 7 bước, 7 gate, không nhảy cóc | Cột giữa là chỉ; text/specimen đổi bên từng bước; specimen riêng cho từng skill | Sợi chỉ vẽ theo scroll, gate đổi cam, gate label approved | Trace tape → rẽ ngang sang dây phơi |
| 03 | Dây phơi | 4 bằng chứng giữ spec sống | Dây chỉ ngang, 4 specimen treo lệch độ cao, caption dưới | Dây phơi artifact; hover đung đưa | Dây chỉ rơi vào giếng tối |
| 04 | Giếng tối | Một lệnh, 30 giây | Nền tối full-bleed, mép cong; notes trái, terminal phải | Terminal như vật thể trong giếng; chỉ chạy qua | Giấy trở lại, chỉ trồi lên |
| 05 | Nút thắt | Bàn giao khi đã duyệt | Statement lớn, con dấu CTA bên phải | Chỉ thắt quanh con dấu 07/07 | Footer tĩnh |

---

## 3. Chi tiết từng cảnh

### 00 — Mối / Hero

- **Mục đích:** trong 3 giây biết đây là mobile-spec, spec trước code, và cảm được “trace”.
- **Nội dung:** meta version; H1 `Viết spec. / Rồi code.`; lede 2 câu; 2 CTA; 3 proofs;
  receipt chứa lệnh cài thật + copy; tag `07 bước · 7 gate`.
- **Bố cục:** một cột typography chiếm trọn viewport, không chia đôi hero. Proofs nằm
  cuối cột trái. Receipt chạy ngang gần đáy như một tờ giấy được đặt lên bàn.
- **Tương tác:** copy lệnh; anchor xuống quy trình; scroll cue “kéo sợi chỉ”.
- **Motion:** nét chỉ ở lề trái vẽ xuống 1.2s, không chạm chữ; receipt là tờ giấy đặt
  xuống, không fade toàn khối. Pointer fine: receipt nghiêng ±0.4° rất nhẹ; tắt mobile/reduced motion.
- **Mobile:** H1 2 dòng, lede dưới, proofs 3 cột nhỏ, receipt wrap lệnh; không tràn ngang.

### 01 — Lý do / Statement

- **Mục đích:** tạo nhịp thở và đặt vấn đề trước khi vào 7 bước.
- **Nội dung:** “Một dòng code không sai. / Sai là khi không ai biết / nó phục vụ điều gì.”
  + một đoạn ngắn giải thích pipeline.
- **Bố cục:** statement lệch trái; không có visual bên phải, nhường khoảng thở.
- **Motion:** không animate từng dòng chữ; chỉ dùng khoảng thở và nhịp type.
- **Mobile:** statement 4 dòng; `không sai.` xuống dòng có chủ đích, không tạo dòng trống.

### 02 — Bảy mắc / Pipeline

- **Mục đích:** biến 7 bước thành một chuyến đi có gate, không phải danh sách tính năng.
- **Bố cục desktop:**
  - Header 2 cột: H2 trái, mô tả phải.
  - 7 station; mỗi station là grid `1fr | 132px | 1fr`; cột giữa là rãnh chỉ.
  - Station lẻ: text trái, specimen phải. Station chẵn: đảo lại.
  - Gate ở cuối mỗi station, trên rãnh giữa; dot lệch ±20px để chỉ uốn.
  - Specimen có ghim + leader line mảnh về phía chỉ.
  - Trace tape ở cuối: `trace.py scan` + 7/7 gates + 0 broken IDs; giải thích gate chặn.
- **Specimen:**
  1. PRD — tờ 01-prd.md, requirement F-01/F-02, note 00-market.md, tag approved.
  2. Design direction — type specimen, 3 màu, 3 proof frames, DD/TOK/CMP.
  3. Screens — 2–3 phone frame chồng, SCR-01/02/03, state matrix note.
  4. Wireframe — frame nét đứt, dimension, WF-04, self-review tick.
  5. Flow — 3 node + mũi tên, FL-01, prototype link.
  6. Logic — bảng state/result, FR-02, edge cases.
  7. Roadmap — phase bars, MVP/next/later, → /q-plan.
- **Motion:** path vẽ theo scroll; gate active đúng lúc path đi qua; specimen hiện đầy
  đủ (không stamp lặp). Scroll ngược: path có thể rút, gate đã duyệt thì giữ.
- **Mobile:** grid `28px | 1fr`; chỉ chạy lề trái; text rồi specimen; bỏ leader line
  để tránh rối; gate label vẫn nằm trong meta.

### 03 — Dây phơi / Bằng chứng

- **Mục đích:** chứng minh pipeline tạo artifact thật, không chỉ nói.
- **Bố cục:** header trái; bên dưới là dây chỉ ngang hơi chùng, 4 specimen treo bằng
  dây ngắn dài khác nhau; caption dưới từng specimen. Không card, không grid đều.
- **4 exhibit:**
  1. Research — 00-market.md, bars, reviews/persona/KPI, mũi tên → 01-prd.md.
  2. Documents — spec/ live, tag SCR/WF/AST/FL/FR/PH/CR, lifecycle draft → review →
     approved, một file stale.
  3. Figma — 3 proof frames, scorecard/stress test, 3 proof screens trước khi lock.
  4. Sync — spec/ ↔ figma hai chiều, node id, variable, hex coverage.
- **Motion:** dây vẽ khi vào viewport; specimen hover đung đưa ±1.2°, nhấc 3px; không
  animation vô hạn.
- **Mobile:** dây ngang thành dây dọc lề trái; specimen xếp dọc, caption dưới.

### 04 — Giếng tối / Install

- **Mục đích:** khoảnh khắc spec được “chạy thật”; tương phản mạnh nhất trang.
- **Bố cục:** full-bleed chamber; mép trên cong lõm, mép dưới cong lên; header lớn;
  notes trái; terminal phải. Sợi chỉ chạy giữa, vào ở đáy mép trên và ra ở đỉnh mép dưới.
- **Nội dung:** 3 notes thật; 4 tab IDE; command; copy; “spec/ không bị đụng”; require
  uv · git; “v1 · dev”.
- **Motion:** chỉ vẽ khi vào cảnh; tab đổi command bằng nhịp swap ngắn; không cursor nhấp nháy.
- **Mobile:** notes trên, terminal dưới; tabs 2×2; command wrap; copy đủ 44px.

### 05 — Nút thắt / Handoff

- **Mục đích:** kết thúc bằng nghi thức duyệt, trao quyền cho người đọc.
- **Nội dung:** “Đừng viết code / khi chưa có spec.”; đoạn bàn giao; con dấu CTA
  “Cài mobile-spec / 07/07 approved”; footer repo.
- **Bố cục:** statement trái, con dấu phải, nhiều khoảng thở; chỉ trồi từ giếng lên,
  chạy xuống cạnh phải của headline rồi thắt một vòng quanh con dấu.
- **Motion:** chỉ vẽ tới con dấu; vòng chỉ khép kín; hover/focus con dấu dập xuống (scale .97, shadow);
  không magnetic quá mạnh.
- **Mobile:** statement trên, con dấu dưới; ẩn chỉ ở cuối để headline sạch.

---

## 4. Mapping nội dung cũ → cảnh mới

| Nội dung | Cảnh |
|---|---|
| Nav, brand, CTA cài | Global |
| H1, lede, 2 CTA, 3 proofs, terminal command | 00 |
| Ticker (spec trước, code sau, 7 gate, Figma, iPhone, 29 skills) | Bỏ ticker; facts nằm ở proofs + PRD + evidence |
| 7 bước, skill, file, gate | 02 |
| `trace.py scan` gate note | 02 trace tape |
| 4 feature card | 03 exhibits |
| Install notes, 4 IDE tabs, copy, command | 04 |
| Final statement, CTA | 05 |
| Footer, repo, colophon | Footer |

Không thêm testimonial, khách hàng, số liệu không có thật.

---

## 5. Yêu cầu kỹ thuật

- Một file HTML, CSS/JS thuần; Google Fonts; không build step, không thư viện.
- Sợi chỉ:
  - Hero: path ở lề trái, không chạm chữ; final: path tính từ vị trí con dấu, `pathLength=1`,
    dash draw.
  - Pipeline: SVG phủ `.stations`; JS đo tâm các gate, dựng path Catmull-Rom; scroll
    đổi `stroke-dashoffset`; gate active theo tỉ lệ y.
  - Statement/well/evidence: path tay, draw khi vào viewport.
- Scroll: một listener passive + rAF; resize debounce; không scroll hijack.
- Nội dung hiển thị mặc định; `.js` chỉ bật animation. JS lỗi → trang vẫn đọc được.
- `prefers-reduced-motion`: path đầy đủ, không draw/swing/tilt/blink.
- Accessibility: thread `aria-hidden`; tablist đúng; focus-visible; skip link; control
  ≥44px; contrast giữ nguyên.
- Mobile: 390px không tràn ngang; chỉ ở lề trái; terminal wrap; nav dropdown.

---

## 6. Quality check trước khi chốt

- [ ] Không còn hero split, ticker, bento, rail dọc, section header lặp lại.
- [ ] Sợi chỉ thật sự là bố cục, không phải overlay trang trí.
- [ ] 7 specimen khác nhau, đọc được, không phải card chung một khuôn.
- [ ] Transition giấy → dây phơi → giếng → giấy → con dấu có nghĩa.
- [ ] 390px không tràn ngang; tab/copy/nav hoạt động.
- [ ] Reduced motion vẫn đầy đủ nội dung.
- [ ] Không có stroke cam đậm bên phải; hover không thêm viền cam.
