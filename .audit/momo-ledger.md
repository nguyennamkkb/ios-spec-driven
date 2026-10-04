# Audit Momo spec set — evidence ledger

Spec: `TestAgent/.agents/specs/momo/` · 84 file · 26.477 dòng · 8 tầng
Toolkit: `src/ios_spec_driven_installer/templates/content/`
Owner key: **[TK]** = lỗi toolkit (repo này) · **[AG]** = lỗi agent (bộ spec)
Severity: **[A]** chặn/đứt trace · **[B]** mâu thuẫn nội dung · **[C]** vặt/inconsistent

---

## Stage 0 — state & control

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| S-01 | [AG] | C | `validator_runs: []` — state schema có trường `validator_runs` nhưng cả 8 stage đều `complete` mà **chưa lần nào chạy validator**. Template ship `scripts/validate_traceability.py` (installer copy ở `TestAgent/.agents/scripts/`). Cổng kiểm máy chưa từng đóng. |
| S-02 | [AG] | C | `current_step: 8` + `completed_steps: [1..8]`; `checklists` 8/8 `complete`. Nhưng `Design_Direction.md` §7 tự ghi trạng thái gate là "`gate_passed`, chờ Approve" trong khi §5 ghi `approved` (2026-10-03T22:33) — trạng thái tự thuật lệch nhau. |
| S-03 | [AG] | C | Toàn bộ 4 master (`Functional_Requirements.md:51`, `Wireframes.md:39`, `UX_Flows.md:48`, `Project_Implementation_Roadmap.md:40`) để `Status | Draft` (và `**Status**: Draft` ở bản sao :195/:180/:167/:195) — tức tài liệu tự khai là bản nháp, nhưng state khai `complete`. "Complete" ≠ "approved". |

## Stage 1 — PRD.md (923 dòng)

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| P-01 | [AG] | **A** | **Thang AC hỏng.** §5 MVP cấp `AC-002.*` và `AC-003.*` **hai lần** (tính năng #2/#4 dùng chung AC-002; #3/#5 dùng chung AC-003); **`AC-012` không tồn tại**; `AC-013.*` xuất hiện **trước** `AC-011.*`. Máy đếm: `AC-001…AC-011, AC-013` (12 cha cho 14 tính năng). Đây là gốc của lỗi "34 FR không có AC nguồn" ở tầng 5. |
| P-02 | [AG] | **A** | **66 UC không hề được định nghĩa.** §5 Product Truth chỉ cấp **khoảng** ("UC-001 đến UC-008") và tuyên bố "toàn bộ 66 trường hợp sử dụng được phân bổ bên dưới". Grep toàn bộ 84 file: **không một heading `UC-0NN` nào**. UC-001…UC-066 được viện dẫn ở 60+ file nhưng rỗng ruột. |
| P-03 | [AG] | B | **Nguồn dẫn chứng tự mâu thuẫn.** §14 ghi "Company **45**" (tổng phân bố = 155); footer Evidence Table ghi "Company **46**" và phân bố của chính nó cộng lại = **156** nhưng vẫn khẳng định "155 dòng". Máy đếm lại: **157 dòng bảng, 115 URL duy nhất** — cả hai đều lệch so với con số tự khai (155 / 114). |
| P-04 | [AG] | B | §1:45 "dự báo lên 5 tỷ USD vào **2033**" vs Evidence (`PRD.md:667`): "5 tỷ USD vào **2035**". Cùng một claim, hai mốc. |
| P-05 | [AG] | B | §7.1:326 dẫn "điều này được ghi nhận là Rủi ro **R-06**" cho rủi ro trần iOS 18 — rủi ro đó là **R-03**. (`Overview.md` dẫn đúng R-03.) Riêng `PRD.md:899` dẫn R-06 cho App Review là **đúng**. |
| P-06 | [AG] | B | §13 Gantt: Phase 1 = 2+5+3+2+1+2+2 = **17 tuần**; Phase 2 = 4+3+4 = **11 tuần**. §5 lại ghi "MVP — Ước tính: **12 tuần**" và "Hậu MVP (Giai đoạn 2) — Ước tính: **8 tuần**". Ba bộ số (mốc ngày, Gantt, ước tính) không khớp nhau. |
| P-07 | [AG] | C | §5 bảng thứ hai có tiêu đề "**Tính năng hỗ trợ (Nên có — P1)**" nhưng dòng #13 (Dashboard) ghi ưu tiên **P0**. Ưu tiên hàng > ưu tiên bảng; §8 và `Overview.md` §3 đều xếp Dashboard vào Giai đoạn 1 nên P0 mới đúng — cái sai là tiêu đề bảng. |
| P-08 | [AG] | C | Tiền tố FR được **gieo ở PRD** ("FR-001 đến FR-013, điền ở Step 5"). Step 5 do đó không có quyền đánh số lại — mọi lệch số ở tầng 5 là đứt trace, không phải "diễn giải". |
| P-09 | [AG] | C | §5 #3 "Trục Valence và Năng lượng" và #4 "Chiều sâu nhãn cảm xúc" chồng nội dung: AC của #4 (sửa điều khiển valence → lưu số trong −1,0…1,0) trùng AC của #3. |
| P-10 | [AG] | C | Mốc "Design Direction và cả 8 stage hoàn thành 2026-10-15" (§13) vs state.json thực tế `roadmap.confirmed_at = 2026-10-04T04:30`. Kế hoạch vs thực tế, không sai — nhưng PRD không được cập nhật sau khi lệch 11 ngày. |

## Stage 2 — Overview.md (116 dòng)

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| O-01 | [AG] | C | §1 dẫn R-03 **đúng** (PRD §7.1 dẫn sai) — xác nhận P-05 không phải lỗi suy luận của tôi mà là lỗi của PRD. |
| O-02 | [AG] | C | Có luật thắng thua rõ ràng ("PRD §7 thắng"), tốt. Nhưng luật đó khiến mọi mâu thuẫn PRD/Overview đều phải sửa ở Overview — và P-05 chỉ ra Overview đúng trong khi PRD sai, tức luật đã không được áp. |
| O-03 | [AG] | C | §2 quyết định #8 mô tả trục Năng lượng "ánh xạ thành nhãn khi ghi sang Health"; PRD §5 ghi chú + R-11 + màn 30 (WF-030) đồng nhất. **Không lệch.** |

## Stage 3 — Design_Direction.md (373) + ui-design/_visual-direction-contract.md (279)

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| D-01 | [AG] | **A** | **PDR-01 bỏ treo.** Concept-D (DD §1) tuyên bố "Hỗ trợ RTL từ **Giai đoạn 1**, không phải Giai đoạn 4… PRD §13 hiện để bản địa hoá ở Giai đoạn 4 — điều này **phải sửa**"; DD §6 lặp lại "RTL: Hỗ trợ từ Giai đoạn 1". `Feature_Screen.md` đăng ký nó thành `PDR-01` và ghi rõ "**không** được tự áp dụng… PRD phải cập nhật **trước**". **PRD §13 vẫn để bản địa hoá ở Giai đoạn 4 và §7.1 vẫn nói tiếng Anh khi phát hành** → yêu cầu do thiết kế phát hiện chưa bao giờ vào PRD, nhưng pipeline vẫn chạy tiếp 5 tầng. Vi phạm đúng luật của chính nó. |
| D-02 | [AG] | **A** | **PDR-02 bỏ treo.** Concept-D phát hiện widget/Live Activity trên màn hình khoá là rò rỉ riêng tư, đề nghị thêm **R-13**; `Feature_Screen.md` đăng ký thành `PDR-02` (sinh tính năng "Mặt nạ quyền riêng tư" trong FG-10). **PRD §11 vẫn chỉ có R-01…R-12.** |
| D-03 | [AG] | B | **Mâu thuẫn số ngôn ngữ.** DD Concept-D: "từ vốn cảm xúc bản địa hoá riêng (**≥5 ngôn ngữ ở Giai đoạn 1**)". PRD §7.1: "Tiếng Anh khi phát hành. Tiếng Việt, Pháp, Đức, Nhật, Tây Ban Nha dự kiến cho **Giai đoạn 4**". |
| D-04 | [TK] | **A** | **Ref chết do skill không ship reference.** DD §4 dẫn "§11 của `references/12-creative-information-composition.md`". File này **chỉ** nằm ở `skills/mobile-ui-master/references/12-...`; `skills/project-docs-design-direction/` **không có thư mục `references/` nào**. `project-docs-design-direction/SKILL.md` có nhắc tới file đó nhưng skill không mang nó theo. |
| D-05 | [AG] | C | §5 VD annex ghi `approved`, §7 tự kiểm lại ghi "`gate_passed`, chờ Approve" — xem S-02. |
| D-06 | [AG] | C | §5 bảng token để **hai tỷ lệ trong một ô** không nhãn ("**16,74:1** / 17,46:1"), người đọc không biết mẫu số nào là bề mặt nào. |
| D-07 | [AG] | C | DD §5 (VD annex) là bảng token; nhưng `Feature_Screen.md` gán cho nó nội dung "cấm mọi yếu tố 'vĩnh viễn hiện mặc định'" — luật đó ở `mobile-ui-master/references/12-...` §11 (qua DD §4), **không** ở DD §5. Dẫn nguồn sai. |

## Stage 4 — Feature_Screen.md (93) + feature-screens/ ×12

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| F-01 | [AG] | **A** | FS §1 pha 1 chỉ được ghi `UC-XXX` "từ PRD §5" → 12/12 file FS đều chứa `UC-`. Nhưng **không UC nào tồn tại** (P-02) ⇒ mọi pha-1 của mọi FS đang trace tới mã rỗng. |
| F-02 | [AG] | B | PDR-01/PDR-02 đăng ký nhưng bỏ treo (D-01/D-02) — FS tự ghi "Mỗi mục cần người dùng duyệt trước khi đi tiếp sang Step 5", rồi tự đi tiếp. |
| F-03 | [AG] | C | Bảng "Không được đưa vào FS" cấm `WF-XXX`; bảng "Quy tắc trace hai pha" lại nói Step 6 **ghi ngược** `WF-XXX` vào FS §1. Hai câu trong cùng một file đọc lên như đá nhau. |
| F-04 | [AG] | C | FS viết `FG-001…FG-012` (3 chữ số) trong khi PRD §5 ghi `FG-01…FG-12` (2 chữ số). Drift định dạng ID giữa hai tầng. |
| F-05 | — | ok | Ánh xạ 63 màn hình: hợp của 12 file = **1..63 đúng, không trùng, không thiếu** (đã kiểm bằng máy). Đây là phần làm chắc tay nhất của cả bộ spec. |

## use-cases/ — tầng rỗng

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| U-01 | [TK] | **A** | `doc-templates/use-cases/` **chỉ ship `_actions-catalog.md`**, không ship `_domain-skeleton.md`. Nhưng chính `_actions-catalog.md` viết: "The `## Quality Check` in `use-cases/_domain-skeleton.md` will reject any UC step…". Template tự dẫn một file toolkit không bao giờ ship. Bốn tầng kia (`_fr-skeleton`, `_ux-flows-skeleton`, `_roadmap-skeleton`, `_app-wide-patterns`, `_common-components`) đều **có** skeleton — chỉ tầng UC thiếu. |
| U-02 | [AG] | **A** | `TestAgent/.agents/specs/momo/use-cases/` chứa **đúng một file**: `_actions-catalog.md`, nguyên bản template (Extension Log trống, "Owner: PM lead"). Agent copy template rồi **không viết file UC nào** ⇒ tầng "định nghĩa hành vi" trống hoàn toàn, dù catalog tuyên bố "Every UC in PRD §5 MUST cite a §X.Y". |
| U-03 | [TK] | B | Catalog dùng nguyên mẫu mobile phổ thông, xung đột với chính ràng buộc sản phẩm: `§1.7 Popover (iPad)` (iPad là Giai đoạn 4), `§3.6 Error ... network down`, `§5.6 Hard block ... no internet for core, login required`, `§2.4 Inline Success (username available)`, `§2.6 Badge (cart count)` — một app không tài khoản, không mạng, không iPad ở Giai đoạn 1 không thể cite các mục này, mà luật catalog lại bắt "pick one from here or extend this catalog explicitly". |
| U-04 | [AG] | C | `_actions-catalog.md` viết **hoàn toàn bằng tiếng Anh** trong một bộ tài liệu tự khai "Ngôn ngữ tài liệu: Tiếng Việt" (PRD dòng 6). |
| U-05 | [TK] | B | Luật "Keep format consistent across all 5 catalogs (UC actions, FR NFR, WF app-wide, Flow app-wide, WF common-components)" — toolkit ship đúng 5 catalog, nhưng chỉ 5/5 **catalog**, còn **skeleton** thiếu đúng bản UC. Bất đối xứng giữa 5 tầng. |

## Stage 3 (bổ sung) — `ui-design/_visual-direction-contract.md`

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| D-08 | [TK] | B | Cùng một tài liệu tham chiếu được dẫn **hai kiểu**, chỉ một kiểu giải được: `_visual-direction-contract.md` §12 ghi "theo `mobile-ui-master` §12" (theo **tên skill** → giải được), còn `Design_Direction.md` §4 và `feature-screens/03` §3 ghi `references/12-creative-information-composition.md` (**đường dẫn tương đối** → không tồn tại trong skill đang ghi). |
| D-09 | [AG] | C | DD §6 nói vùng "đề xuất" và "Dải" có chiều cao **cố định** và "**không chứa văn bản dài"; VDC §3 lại ghi đề xuất là "**≥**88pt … cần chiều cao cho chữ lớn", FS-001 §3.4 lại ghi "một câu, **tối đa hai dòng**". Ba mô tả cho cùng một vùng. |
| D-10 | [AG] | C | VDC §11 có dòng tiêu đề hỏng: "**Xem lý giác**" (vô nghĩa). |

## Stage 4 (bổ sung) — feature-screens 01/02/03

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| F-06 | [AG] | **A** | **P-01 gây hư trace thật, không chỉ xấu tên.** `feature-screens/01:174` (FS-005) dẫn "`AC-003.2` của `PRD.md` §5" cho luật "năng lượng = null, không phải 0". Nhưng PRD cấp `AC-003.1/.2/.3` cho **hai** tính năng: #3 (Trục Valence/Năng lượng — khớp cách đọc trên) **và** #5 (Kho dữ liệu cục bộ — AC-003.1 "không phát ra yêu cầu mạng", AC-003.2 "không tồn tại kết nối ra ngoài"). Cùng một mã, hai chủ, hai nghĩa. |
| F-07 | [AG] | B | **FS-001 §3.3 gọi "Dải **bốn** cảm xúc"** trong khi sản phẩm là thang **năm** cảm xúc, và chính FS-001 §8 ghi "Thang 5 cảm xúc". Sai nhãn ở màn hình trung tâm của sản phẩm. |
| F-08 | [AG] | B | **FS-008 §4 liệt kê 18 liên kết dưới nhãn "17"**: community, currentEvents, dating, education, family, fitness, friends, health, hobbies, identity, money, partner, selfCare, spirituality, tasks, travel, work, weather = **18**, nhưng kiểu trường là `tập enum(17)` và màn hình tên "Lưới 17 liên kết"; chính câu đó còn tự thú "một số tài liệu liệt kê 16–18 giá trị". PRD §1/§5 khẳng định 17. |
| F-09 | [AG] | B | **FS-007 §5 và §7 cho hai cách ánh xạ lỗi khác nhau cho cùng một key**: §5 `labelOutOfSet` → "từ chối, hiển thị nhãn chưa bản địa hoá"; §7 `labelOutOfSet` → thông điệp "Nhãn này không có trong bộ Momo hỗ trợ" + khôi phục "Bỏ qua mục đó". |
| F-10 | [AG] | B | **Mặt nạ quyền riêng tư đặt sai nhóm và sai mặc định.** `PRD`/`Feature_Screen` ghi PDR-02 "sinh ra tính năng Mặt nạ quyền riêng tư **trong FG-10**"; nhưng nó được đặc tả ở `feature-screens/03` (FG-03) `FS-040` §1/§3. Và FS-040 §3 đặt **mặc định = bật** + "trạng thái trung tính", trong khi `Design_Direction.md` Concept-D đặt **mặc định = widget hiển thị "dạng mã hoá trừu tượng"** (vệt cung, có hình) và để người dùng tự chọn hiện tên. |
| F-11 | [AG] | C | FS-007 §4 thêm **trần mềm 6 nhãn** (`labelOverSix`, "cảnh báo, không chặn") — không có AC nào trong PRD cho ràng buộc này, mà PRD lại nói "có thể lưu **bất kỳ số nhãn nào**". Hành vi mới sinh ở Step 4 mà không qua Product Truth. |
| F-12 | [AG] | C | DD §6/VDC §6 cấm "**0 bản ghi**" ở trạng thái rỗng; `feature-screens/03` FS-040 §6 lại chỉ định "dòng chỉ số hiển thị **số 0**". |
| F-13 | [AG] | C | FS-002 §3.2 ghi "không gửi **tên miều**" — chuỗi hỏng ("miều" = mèo), câu mất nghĩa. |

## Ngôn ngữ — bằng chứng máy (không phải cảm nhận)

`python3` quét toàn bộ 84 file, `errors='strict'`:

- **5 ký tự U+FFFD (thay thế, dấu hiệu hỏng mã hoá lúc ghi):** `PRD.md:746`, `PRD.md:778`, `PRD.md:809` ("sức kho**�**è"), `feature-screens/02:70` ("từ vựng đi**�**u phía trong app"), `feature-screens/04:266` ("dữ liệu sức kho**�**è").
- **11 lỗi chính tả/gõ xác nhận bằng `grep`:** `liên tụp`×2 (→liên tục), `hậu thẫng`×1 (→hậu thuẫn), `bao trồm`×1 (→bao trùm), `Việt phạm`×1 (→Vi phạm), `chuyển thế tức thời`×1 (→thay thế tức thời), `Xem lý giác`×1, `lải thế`×1 (→lợi thế), `đổ nhẫn`×1, `sức khoẹ`×2 (→sức khoẻ), `tên miều`×1.
- Tổng **16 lỗi ngôn ngữ** trên 26.477 dòng. Không stage nào có bước soát chính tả, và checklist của mọi tầng đều tự đánh `[x]` "Không có placeholder" mà không ai kiểm phần chữ.

## Stage 4 (tiếp) — feature-screens 05 · 04/03 bổ sung

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| F-14 | [AG] | **A** | **Cả nhóm Watch (FG-05) cần một cơ chế đồng bộ mà PRD cấm.** PRD §7.6 ghi thẳng: "**Đồng bộ dữ liệu (Data Sync): Không có.** Không có cơ chế đồng bộ vì không có kho từ xa"; `Overview.md` quyết định #2: "SwiftData … **không lớp đồng bộ**". Nhưng `feature-screens/05` §1 mở đầu bằng `watchReachability` và toàn bộ nhóm dựa trên "hàng đợi cục bộ của watch" + "đồng bộ tự động khi kết nối" (`FS-059` §5/§7, `FS-060` §7, `FS-061` §6/#3), và checklist nhóm còn đặt luật "điện thoại ngoài tầm là **hàng đợi bình thường**". Một hàng đợi watch↔phone là một lớp đồng bộ — đúng thứ PRD §7.6 khẳng định không tồn tại. Sinh ở Step 4, không bao giờ được đẩy ngược về PRD. |
| F-15 | [AG] | B | **`HKStateOfMind` thiếu `kind`.** `feature-screens/04` §đầu ghi "**Ba** tham số: valence, labels, associations", `FS-028` §4 `writeTypes = tập enum(3)`, `FS-029` §3 "ba dòng quyền ghi", và checklist nhóm tự chứng nhận "Dữ liệu về HealthKit **chính xác**". Nhưng Evidence của chính PRD (`PRD.md:742`) ghi Apple cung cấp "**bốn** tham số … (Kind, Valence, Label, Associations)" và §1 nhắc `Kind (momentaryEmotion hoặc dailyMood)`. Mẫu ghi thiếu trường bắt buộc, và bảng tự kiểm vẫn tick "chính xác". |
| F-16 | [AG] | B | **Hai mặc định khác nhau cho cùng một bề mặt.** `FS-040` §3/§4: Mặt nạ quyền riêng tư **mặc định bật** ⇒ mọi bề mặt công cộng về "trạng thái trung tính". `FS-063` §3/§4: `displayMode` mặc định `masked` = "**chỉ vệt cung trừu tượng**" (có hình, khác trung tính). `Design_Direction.md` Concept-D đứng về phía FS-063. Hai file trong cùng bộ spec mô tả hai kết quả quan sát được khác nhau. |
| F-17 | [AG] | B | **FS-059 tự mâu thuẫn về nơi bản ghi được lưu.** §6 giải thích lỗi ghi không phủ màn hình "vì bản ghi đã lưu cục bộ **trên điện thoại** qua đường đồng bộ cục bộ" — nhưng §5/§7 lại nói `deviceUnreachable` thì bản ghi nằm trong "hàng đợi cục bộ **của watch**". Nếu điện thoại ngoài tầm thì nó chưa ở điện thoại. |
| F-18 | [AG] | C | `FS-063` §3 đánh số lỗi: hai mục cùng số **2** ("2. Chữ trạng thái" rồi "2. Nhãn ngày"). |
| F-19 | [AG] | C | Trần nhãn bịa tiếp tục nở ra: `FS-060` §4 `selectedLabels` "tối đa **4** nhãn trên cổ tay — ít hơn giới hạn **6** của iPhone". PRD không có trần nào; PRD nói "bất kỳ số nhãn nào". Giờ có ba luật khác nhau (iPhone 6 mềm, watch 4 cứng, PRD không giới hạn). |
| F-20 | [AG] | C | `FS-031` §5 chặn nút back tới khi xử lý hết xung đột, trong khi `FS-050` §2 cùng nhóm ghi "**Luôn cho phép** — người dùng không bị giữ ở màn hình lỗi". Hai chính sách giam người dùng trái nhau trong cùng một tầng. |
| F-21 | [AG] | C | `feature-screens/04` `FS-050` §6 có lỗi markdown làm vỡ danh sách: "`- **permission-denied`: `CONTEXTUAL`** —" (backtick lệch). |
| F-22 | [AG] | C | `FS-061` §5 hành động `openComplication` ghi "Vuốt **ng** sang" (cụt từ). |

### Ngôn ngữ — bổ sung

- `PRD.md` §7.5 bảng tích hợp: "Đọc chính tả tại thiết bị trong trình soạn thảo ghi chú và **chép chép** ghi âm" — lặp từ. `feature-screens/05` §3 "nép vòng cung"/"nép sát mép" dùng từ sai ngữ cảnh.
- Cộng vào danh sách 16 lỗi đã ghi ⇒ **18**.

## Stage 4 (tiếp) — feature-screens 06 · 07

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| F-23 | [AG] | **B** | **Mặt nạ có hai ngữ nghĩa trong cùng một nhóm.** `feature-screens/06` quy tắc 3 đầu file: "`privacyMaskEnabled == true` ⇒ `displayMode = masked`" (tức **vẫn là vệt cung mang dữ liệu**); `FS-063` §3 và `FS-054` §4 lặp lại cùng ngữ nghĩa đó. Nhưng `FS-040` §3/§7 nói mặt nạ đẩy về "**trạng thái trung tính**", và `FS-057` §4/§7 cũng nói "vệt trong nút **trung tính**". Cùng một công tắc, hai kết quả quan sát được khác nhau *trong cùng file 06*. |
| F-24 | [AG] | **B** | **Cùng enum `displayMode`, ba bộ luật hợp lệ khác nhau.** `FS-054` §4: nhận cả `namedEmotion` (chỉ bị mặt nạ ghi đè). `FS-055` §4: "`namedEmotion` **không hợp lệ** với widget này" (`modeNotAllowed`). `FS-058` §4: "`namedEmotion` **không hợp lệ**". Ba bề mặt công cộng, ba luật, không nơi nào tổng hợp lại. |
| F-25 | [AG] | **B** | **FS-054 §3 vs §4 đá nhau về nhãn đầy đủ.** §3: "Widget **không bao giờ** hiển thị nhãn cảm xúc đầy đủ, kể cả ở kích thước lớn — vì nó nằm trên Màn hình khoá"; §4 lại cho `displayMode` nhận `namedEmotion` (chỉ chặn khi mặt nạ bật). |
| F-26 | [AG] | **B** | **FS-010 tự mâu thuẫn về mạng.** §4: `transcriptText` "Phải được chép **tại thiết bị**; **không có đường gọi mạng**"; §6 `offline`: "nếu **chép chính cần mạng** và không có…". `FS-062` (cùng tính năng, trên watch) §6 ghi "đọc chính chạy tại thiết bị, không cần mạng" — FS-010 là ngoại lệ sai. |
| F-27 | [AG] | **B** | **Điểm vào không tồn tại.** `FS-010` §2: "từ nút **'Ghi âm'** trên `FS-009`" — `FS-009` §3 chỉ có trường ghi chú + bộ đếm + Lưu/Huỷ, **không có nút Ghi âm**. `FS-011` §2: "từ `FS-010` qua nút **'Thêm ảnh'**" — `FS-010` §3/§5 không có nút đó. `FS-011` §2 còn "từ `FS-009` qua **biểu tượng ảnh trong thanh công cụ**" — `FS-009` §3 không có thanh công cụ nào. Ba tầng 5 mô tả điều hướng từ những nút không ai định nghĩa. |
| F-28 | [AG] | C | `FS-010` §6 `offline` và `FS-058` §6 `permission-denied` đều đặt ra **bộ luật hiển thị mới không có trong §4** của chính màn hình đó (quyền ghi Health tắt ⇒ Live Activity chỉ `masked`; chép chính cần mạng). |
| F-29 | [AG] | C | Bốn màn hình liên tiếp (`FS-054`, `FS-056`, `FS-057`, `FS-058`) có **backtick hỏng trong danh sách §6**: "**content`:**", "**empty`:**", "**loading`:**", "`error`:**". Lặp ~8 lần. |
| F-30 | [AG] | C | `FS-056` §3 tự phản lập luận: khẳng định đây là widget duy nhất ghi trực tiếp được "vì vùng chạm của nó là cung tuần, và việc chạm vào cung để đi sâu còn hợp lý **hơn là ghi bản ghi**" — rồi §3.3 vẫn định nghĩa vùng check-in, §5 có `checkIn`, và §8 xếp `checkIn` xuống `SECONDARY`. |
| F-31 | [AG] | C | Trần bịa tiếp: `FS-011` §4 "tối đa **4** ảnh", `FS-010` §4 `audioDuration` "tối đa **120** giây" — cả hai không có nguồn trong PRD. Cùng họ với trần nhãn (F-11/F-19). |

### Ngôn ngữ — bổ sung (⇒ tổng 21)

- `FS-057` §7 tiêu đề cột: "Thông điệp người **düng**".
- `FS-011` §4: "Vị **trị** chụp và thiết bị bị gỡ".
- `FS-061` §5: "Vuốt **ng** sang".

## Stage 4 — BẰNG CHỨNG QUYẾT ĐỊNH cho P-02 (máy đếm, không phải suy đoán)

`grep -ohE '`UC-0[0-9]{2}` \([^)]*\)'` trên toàn bộ `feature-screens/`:

| UC | Số nghĩa | Các nghĩa (mỗi dòng là một file khác nhau) |
|----|---------|---------------------------------------------|
| **UC-025** | **8** | bản ghi không lưu được · giải quyết không mất dữ liệu · sửa bản ghi · thu hồi quyền · thu hồi · thử lại không mất gì · trạng thái đồng bộ Health · xoá bản ghi |
| **UC-042** | **7** | duyệt hồ sơ (×2) · duyệt nhật ký khi rỗng · duyệt nhật ký độc lập với lịch sử số · không rời thiết bị · lịch sử rỗng lần chạy đầu · mục có hoặc không liên kết check-in |
| **UC-046** | 5 | chuyển lớp thời gian (×2) · không để lỗi kỹ thuật chặn việc đọc dữ liệu · so sánh với tuần trước · điều gì cần trước khi xem được xu hướng |
| **UC-043** | 5 | duyệt theo thời gian (×3) · giữ đồ riêng tư · xem lại một bản ghi đầy đủ |
| **UC-024** | 5 | bản ghi cục bộ và mẫu Health không khớp · bản ghi cục bộ đã lưu · không để lại bản ghi hỏng · không đồng bộ được ghi nhận trung thực · xử lý dữ liệu trên thiết bị |
| **UC-045** | 4 | lớp Hôm nay · lớp Tuần · lớp Tháng · lớp Năm |
| **UC-040** | 4 | ghi chú ngắn cho check-in · ghi lại điều đã xảy ra · nói thay vì gõ · viết dài hơn một dòng |
| **UC-021** | 4 | biết trước chính xác điều gì được đọc/ghi · hiểu trước khi cấp quyền · minh bạch giới hạn · minh bạch |
| **UC-019** | 4 | không bao giờ chặn lần check-in đầu tiên · không bị khoá trong ứng dụng (×2) · xuất chỉ số tùy chọn |
| **UC-018** | 4 | giới thiệu tùy chọn · mang dữ liệu sang thiết bị khác · mang dữ liệu đi bất cứ đâu · quyền sở hữu dữ liệu |

Cộng thêm các ca vượt miền: `UC-026` mang ba nghĩa ở ba file ("bề mặt công cộng" / "check-in từ cổ tay" / "truyền thay đổi sang Health"), `UC-011` mang hai ("không mất nội dung người dùng đã nhập" / "nhãn bản địa hoá"), `UC-036` hai, `UC-063`…`UC-066` cũng có ca lệch.

**Đọc kèm checklist của chính các file đó:** mọi màn hình đều tick
`[x] **[REQUIRED]** §1 trace đầy đủ (chỉ mã UC; **xung đột giải quyết theo hướng UC**)`
— tức mỗi file tự khai đã giải xung đột *theo UC*. Nhưng UC không tồn tại, nên mỗi file tự phát minh một định nghĩa rồi cấm kết luận. Đây không còn là "thiếu tài liệu": nó là **66 mã cùng lúc là 66+ thứ khác nhau**, và cấu trúc trace của cả 8 tầng đứng trên đó.

## Stage 4 — feature-screens 07

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| F-32 | [AG] | **A** | Hệ quả trực tiếp của bảng trên: `FS-047` mang cùng `UC-042` với `FS-025`, `FS-042` với `FS-040` — các màn hình trạng thái-rỗng và màn hình dữ liệu chia nhau một mã không có định nghĩa. |
| F-33 | [AG] | C | `FS-026` §9 mục 5 là tiêu chí Given/When/Then **hỏng cấu trúc**: "Given mục đã liên kết với một check-in, When check-in đó bị xoá, **When** lưu mục, Then…" — hai `When`. |
| F-34 | [AG] | C | `FS-026` §8: "Trường tiêu đề | IMMEDIATE | … **tuy chọn** nhưng…" (thiếu dấu). |
| F-35 | [AG] | C | Trần bịa tiếp: `FS-025` §4 `searchQuery` "tối đa 50 ký tự" + ngưỡng "ít nhất 10 mục" cho tìm kiếm; `FS-027` ngưỡng "trên 50 câu"; `FS-026` §4 `entryTitle` 120 / `entryBody` 20.000 ký tự. Không con số nào có nguồn trong PRD. |
| F-36 | — | ok | Kiểm chéo được: 12 header (`chứa N màn hình`) cộng lại = **63**, khớp bảng ánh xạ của `Feature_Screen.md` và khớp 63 màn của PRD §8. Phần ID ở tầng này làm chắc tay. |

### Ngôn ngữ — bổ sung (⇒ 22)

- `FS-026` §8: "tuy chọn".

## Stage 4 — feature-screens 08 (file lớn nhất, 1.504 dòng)

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| F-37 | [AG] | **B** | **Hoàn tác được giao cho một màn hình không có nó.** `FS-022` §3: "Không có nút 'Hoàn tác' ở đây, nhưng sau khi xoá, `FS-018` phải cho phép **Hoàn tác trong 10 giây**". Đọc trọn `FS-018`: §3 có bốn mục (bộ lọc, danh sách, chuyển chế độ, tìm kiếm), §5 có bốn hành động (`openEntry`, `setRange`, `setViewMode`, `search`) — **không có hành động hoàn tác nào**. Cơ chế duy nhất cứu được thao tác phá huỷ trong nhóm chưa bao giờ được định nghĩa. |
| F-38 | [AG] | **B** | **Dẫn sai AC lần nữa.** `FS-022` §7 biện minh "xoá bản ghi không kéo theo xoá mục nhật ký" bằng "**AC-011.1** của `PRD.md` §5 ràng buộc nguyên tắc 'người dùng luôn giữ được những gì họ đã viết'". AC-011.1 thực tế trong PRD nói về **xuất dữ liệu** ("một bản xuất hoàn chỉnh, dễ đọc của toàn bộ bản ghi"), không nói gì về bảo toàn mục nhật ký khi xoá bản ghi. |
| F-39 | [AG] | C | `FS-021` §1 trace `UC-026` ("truyền thay đổi sang Health") — nhưng `UC-026` thuộc **FG-05 (Apple Watch)** theo khoảng UC của PRD, và ở `FS-059`/`FS-063` cùng mã đó mang nghĩa "check-in từ cổ tay" và "bề mặt công cộng". Một mã, ba nghĩa, hai nhóm. |
| F-40 | [AG] | C | `FS-044` §3.3 dựng "**hình bóng ba** vệt ngày" cho trạng thái rỗng Dashboard, trong khi quy ước Dải thời gian sống là **bảy** vệt (DD §6, VDC §6). Ba vệt không khớp hình bóng của chính sản phẩm. |
| F-41 | [AG] | C | Lỗ hổng trạng thái rỗng: `FS-045` §4/_§9#3_ nói nếu có mục nhật ký nhưng không có check-in thì màn hình rỗng **không hiện** — nhưng `FS-018` cũng không có trạng thái rỗng nào khác cho trường hợp đó. Người dùng có nhật ký mà chưa check-in sẽ thấy danh sách lịch sử trống không có lời giải thích. |
| F-42 | [AG] | C | Chính sách "giam người dùng" bất nhất trong cùng tầng (nối F-20): `FS-022` chặn back đến khi xử lý hết, `FS-048` §2 chặn quay lại `FS-012`, nhưng `FS-050` §2 và `FS-049` §2 ghi rõ "**Luôn cho phép** — không bị giữ ở màn hình lỗi". |
| F-43 | [AG] | C | Backtick hỏng tiếp tục ở `FS-020` §6 ("**loading`: "), `FS-021` ("**content`:"), `FS-022`, `FS-045`, `FS-048`, `FS-051`, `FS-017` ("**offline`: `N/A`**"). Đến hết file 08 đã có ~14 lần cùng một lỗi đánh máy markdown. |
| F-44 | [AG] | C | Trần bịa: `FS-016` §4 "mốc tối đa 5", `FS-018` §4 tìm kiếm "tối đa 50 ký tự" + ngưỡng "trên 50 bản ghi", `FS-021` §4 giữ trần 6 nhãn. Không con số nào từ PRD. |
| F-45 | — | ok | Đây là file làm tốt nhất của bộ spec: ràng buộc vùng (ngày bắt đầu tuần, tháng nhuận, không hardcode 30 ngày), "chưa ghi nhận ≠ 0" xuyên suốt, không bịa quan sát/mốc/so sánh, không hiện phần trăm xác suất, tách rõ `FS-048` (chưa lưu) vs `FS-050` (đã lưu), chạm ngày tương lai không báo lỗi, dữ liệu gốc không bị sửa để vẽ được biểu đồ. |

## Stage 4 — feature-screens 09 · 10 · 11 · 12

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| F-46 | [AG] | **A** | **Một AC được viện dẫn chưa từng được cấp.** `FS-053` §4 `isCoreFlowBlocked`: "**Luôn `false`** theo **AC-009.2 và AC-022**"; §7 lặp lại "vi phạm AC-004.1 và AC-009.2". Toàn bộ PRD chỉ cấp tới `AC-013` (`AC-001`…`AC-011`, `AC-013`). `grep -c AC-022 PRD.md` = **0**. Một màn hình đang biện minh cho một hằng số bảo mật bằng một mã chưa từng tồn tại. |
| F-47 | [AG] | **B** | **Dẫn sai số mục PRD có hệ thống ở cả nhóm FG-12.** Toàn bộ định nghĩa tầng (danh sách 7 tính năng Momo Plus, "4,99 USD/tháng hoặc 29,99 USD/năm", "không tính năng premium nào bắt buộc để ghi, xem lại hoặc xuất") nằm ở **PRD §9 Mô hình kinh doanh** (`PRD.md:484-488`) và đã được chép gần nguyên văn. Nhưng `feature-screens/12` dẫn "`PRD.md` **§7** định nghĩa Momo Plus", "theo `PRD.md` **§7**, dùng làm chuẩn cho cả nhóm", "Khớp **§7** định nghĩa tầng miễn phí" — `§7` là Đặc tả kỹ thuật. Đếm được **20 lần** dẫn `§7` trong một file. |
| F-48 | [AG] | **B** | **Nguyên tắc của nhóm bị chính nhóm vi phạm.** `feature-screens/11` mở đầu bằng bảng "ba điều Momo không làm", trong đó: "**Không có thanh tuỳ chỉnh trực quan (trượt độ mờ, trượt độ tương phản)** — Người dùng đã có các công tắc này trong **Cài đặt hệ thống**. Thêm bản sao trong app tạo ra hai nơi cấu hình cho cùng một thứ". Hai mục sau, chính `FS-036` §3.1–§3.2 tạo **ba mức chuyển động trong app** đè lên Reduce Motion, và một **"Dải giới hạn tương phản"** đè lên Increase Contrast. |
| F-49 | [AG] | **B** | **Nhắc bị cấm lại được định nghĩa.** PRD §7.6: "Lời nhắc về một lần check-in bị bỏ lỡ bị **cấm** theo thiết kế". `FS-038` §3.3: "**Nhắc check-in buổi tối** — bật thì chỉ nhắc khi **ngày đó chưa có** bản ghi". Điều kiện kích hoạt của nó *chính là* một lần check-in bị bỏ lỡ trong ngày. Cùng file còn khai `missedCheckInReminderExists` là hằng số **luôn `false`** — tức file tự khẳng định loại nhắc đó không tồn tại trong khi §3.3 định nghĩa nó. |
| F-50 | [AG] | **B** | **Bố cục cài đặt gốc tự đếm sai.** `FS-035` §3 mở đầu "chia theo **bốn** nhóm có tiêu đề văn bản", rồi liệt kê **năm** (Riêng tư · Kết nối · Giao diện và trợ năng · Nhắc nhở · Tài khoản). §6 lại ghi "**năm** nhóm hàng phẳng". |
| F-51 | [AG] | **B** | **Khoá app tự mâu thuẫn về đường thoát dữ liệu.** `FS-043` §3.4 và §7 khẳng định xuất dữ liệu là đường lấy dữ liệu luôn còn (`dataAccessibleViaExport` "**Luôn `true`**") kể cả khi quên mật mã; nhưng xuất nằm ở `FS-041`, **bên trong app**, mà mở app thì bị chính khoá đó chặn. Không file nào định nghĩa đường tới `FS-041` khi đã bị khoá ngoài. |
| F-52 | [AG] | C | `FS-037` §4 `deviceConfigurationNote`: "Nội dung phải khớp **`deviceConfigurationNote`**" — trường được kiểm tra đối chiếu với chính tên nó. |
| F-53 | [AG] | C | `FS-036` §3.2 gọi thành phần là "**Dải** giới hạn tương phản" (vùng trượt) nhưng §4 mô hình nó bằng `highContrastOverride` **bool**, và §5 bằng hành động `toggleHighContrast`. |
| F-54 | [AG] | C | `FS-032` §2 xếp `FS-060` vào nhóm "widget" — `FS-060` là *Watch: Check-in sâu*; và bỏ sót `FS-054` (widget check-in tương tác), vốn là màn hình bị paywall thật. |
| F-55 | [AG] | C | `FS-023` §3 dẫn "theo `PRD.md` **§7**" cho định nghĩa tầng ưu đãi paywall (thật ra là §9); `FS-036` §1 dẫn "`PRD.md` **§14**" cho ma trận trợ năng Giai đoạn 1 (thật ra ở §13 và R-09 §11). Cộng với F-47 ⇒ **tầng FS dẫn số mục PRD sai ở ít nhất bốn nhóm khác nhau.** |
| F-56 | [AG] | C | `FS-023`/`FS-046` cùng khẳng định ngưỡng dữ liệu cho thông tin chiếu "là **hằng số công bố**", "hiển thị được, giải thích được, không trượt theo thời gian" — nhưng **không file nào nêu giá trị đó**. Cả bộ spec không có con số M trong "hiện có N, cần M". |
| F-57 | [AG] | C | `FS-032` §7: "Không chặn **tắv** tác vụ". `FS-038` §9 #4: "không có nhắc nào **nào** bị chặn" (lặp từ). |

### Ngôn ngữ — bổ sung (⇒ tổng **25**)

- `FS-018` §9 #2: "kho **dướng** 50 bản ghi".
- `FS-032` §7: "tắv".
- `FS-038` §9 #4: "nào nào".

### Kết luận tầng 4

19 file đọc trọn. 63 màn hình khớp 1:1 giữa PRD §8, bảng ánh xạ `Feature_Screen.md` và 12 header — **phần ID của tầng này chắc**. Nhưng: mọi màn hình trace tới UC không tồn tại (mỗi UC tới 8 nghĩa), mọi màn hình tự tick checklist trong khi cùng file tự mâu thuẫn, 25 lỗi ngôn ngữ, và ít nhất 4 nhóm màn hình dẫn sai số mục PRD.

## ĐỌC LẠI STEPS 1–3 (lượt đọc mới, máy kiểm) — 2026

Đọc trọn lại: `PRD.md` (923 dòng) · `Overview.md` (116) · `Design_Direction.md` (372) · `ui-design/_visual-direction-contract.md` (279) = **1.690 dòng**. Mọi con số dưới đây do máy đếm.

### Đính chính sổ

- **P-03 cũ (157 hàng / 115 URL) SAI phương pháp.** Số đúng: **155 hàng có URL · 158 lượt URL · 116 URL duy nhất**. §14 khai "155 dòng / 114 nguồn duy nhất" ⇒ 155 khớp, **114 lệch (thật 116)**.
- **Phân bố nguồn tự khai sai 2/6** (đếm cột Source Type): §14 khai Community 51 · Company **45** · News **21** · App Store 19 · Academic 12 · IP 7; máy: Community 51 ✓ · Company **46** · News **20** · App Store 19 ✓ · Academic 12 ✓ · IP 7 ✓. Tổng 155 ✓ nhưng hai số thành phần sai.

### Stage 1 — lỗi mới

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| P-11 | [AG] | **A** | **34/66 UC không được Goal Flow nào viện dẫn.** §5 khai "toàn bộ 66 trường hợp sử dụng được phân bổ bên dưới". Máy: 12 GF nêu đích danh **32** UC (mỗi GF chỉ liệt kê 2–4 mã đầu của nhóm); **34 UC chỉ tồn tại như đầu mút khoảng** (UC-005…008, 012…014, 018…019, 023…025, …). Cộng với P-02 ⇒ không chỉ thiếu định nghĩa: **bảng tự khai là "thẩm quyền phân nhóm" cũng không phân hết 66.** |
| P-12 | [AG] | **A** | **`AC-012` và `AC-014` không tồn tại; hai cặp tính năng dùng chung một mã có hai văn bản khác nhau.** Máy: **14 hàng tính năng**, chỉ có **12 AC cha** (`AC-001`…`AC-011`, `AC-013`). Hàng #2 và #4 **cùng ghi `AC-002.1/.2/.3`** nhưng nội dung `AC-002.1` khác hẳn: #2 = "chạm 1 trong 5 mặt → bản ghi hoàn chỉnh", #4 = "điều chỉnh điều khiển valence → lưu số trong −1,0…1,0". Hàng #3 và #5 cùng ghi `AC-003.1/.2/.3` với hai nội dung khác nhau. ⇒ **Cùng một mã, hai văn bản, trong cùng một bảng**; `AC-012` gần như chắc chắn là mã bị đánh nhầm thành `AC-002` cho tính năng #4. |
| P-13 | [AG] | **B** | **Hai năng lực Giai đoạn 1 không có hàng tính năng và không có AC nào.** Máy: `sed -n '/### MVP/,/### Product Truth/p' PRD.md | grep -c "Nhập"` = **0**; `grep -c "nhắc nhở cục bộ"` = **0**. Nhưng §8 cấp màn **42** (Nhập dữ liệu) và **38** (Nhắc nhở); §9 đưa "xuất **và nhập** cục bộ đầy đủ" và "nhắc nhở cục bộ" vào tầng miễn phí; và **R-04** (Cao/Cao — mất thiết bị là mất vĩnh viễn) có biện pháp giảm thiểu nguyên văn "**Xuất và nhập đầy đủ được phát hành ngay ở Giai đoạn 1, không hoãn**". ⇒ Biện pháp giảm thiểu của một rủi ro mức **Cao** không có tiêu chí chấp nhận nào để nghiệm thu. |
| P-14 | [AG] | **B** | **Số học thời gian không khớp** (tính bằng `datetime`): Gantt cộng dồn = **45 tuần**, kết thúc **2027-08-12**; bảng cột mốc khai Giai đoạn 4 xong **2027-10-29** → **lệch 11 tuần không giải thích**. Giai đoạn 1 theo Gantt = 17 tuần (xong 2027-01-28) vs §5 khai MVP **12 tuần** (→ 2026-12-24) vs cột mốc khai 2026-12-26. Và **"Phát hành App Store 2027-01-23" nằm TRƯỚC ngày Gantt xong Giai đoạn 1 (2027-01-28)** — lịch phát hành sớm hơn lịch hoàn thành xây dựng. |
| P-15 | [AG] | **B** | **Cùng một chỉ số, nhiều giá trị, không hoà giải.** Máy đếm trong PRD: số lượt đánh giá App Store của Finch có **3** giá trị (`689.214` ×2 · `748K` ×1 · `754.061` ×3); của Daylio **2** (`59.487` ×1 · `61K lượt` ×2). Hai hàng Evidence cho **cùng một URL** App Store Mỹ của Finch ghi 748K (thu thập **2026-09-29**) và 754.061 (thu thập **2026-09-21**) — **ngày thu thập muộn hơn lại ra số nhỏ hơn**. §1 và §3 đều dùng 754.061. Đối chiếu: PRD có hẳn một "Ghi chú phân biệt dữ liệu" cho ca *hai công ty* khác nhau cùng tên Finch, nhưng không phân biệt ca *cùng một app, ba con số*. |
| P-16 | [AG] | **B** | **Phân bố nguồn tự khai sai 2/6 số** + "114 nguồn duy nhất" trong khi máy đếm **116**. Xem mục Đính chính ở đầu. |
| P-17 | [AG] | **B** | **Mâu thuẫn giai đoạn hoá — step 1 ↔ step 2.** PRD §5 bảng "Hậu MVP (Giai đoạn 2)" có hàng #4 "**Tương quan yếu tố đời sống**" (P2); nhưng chính PRD §13 Gantt xếp "Life factor correlation" + "Insights engine" vào **Phase 3**, và `Overview.md` §3 xếp FG-09 (Thông tin chiếu & Mối liên hệ) vào **Giai đoạn 3**. Gantt Phase 2 chỉ có 3 hạng mục (không có tương quan) — khớp Overview, **không khớp §5**. ⇒ Cùng một tính năng, hai vị trí giai đoạn, trong *cùng một tài liệu*. |
| P-18 | [AG] | C | **Nhãn ưu tiên P0/P1 nói một chuyện, giai đoạn/cổng chất lượng nói chuyện khác.** §9 đưa "khoá app bằng Face ID" (hàng #11, **P1**) và "xuất và nhập cục bộ đầy đủ" (hàng #14, **P1**) vào **tầng miễn phí**; R-09 lại biến "ma trận trợ năng" (hàng #12, **P1**) thành **cổng phát hành Giai đoạn 1**, và §13 Gantt cho nó một khối 2 tuần trên **đường găng (`crit`)**. |
| P-19 | [AG] | C | **§9 hứa "bố cục xuất dành cho bác sĩ lâm sàng" trong khi §12 loại trừ "năng lực lâm sàng", "không bảng điều khiển cho bác sĩ".** Hai mục chưa bao giờ được hoà giải; và nếu bố cục đó khác `FS-041` (xuất dữ liệu) thì §8 không có màn hình nào cho nó. |
| P-20 | [AG] | C | §14 ghi "Community 51 · Company 45 · News 21" trong khi chính §14 dòng 2 khai "114 nguồn duy nhất" và dòng 5 khai "157 dòng" (máy: 155). **Ba con số khác nhau cho cùng một bảng trong cùng một mục.** |

### Stage 2 — lỗi mới

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| O-04 | [AG] | **B** | **Luật thắng thua của Overview hẹp đúng bằng §7 — nên hở mọi mâu thuẫn ngoài §7.** Overview §2 viết: "Nếu một dòng ở đây mâu thuẫn với **PRD §7** thì **PRD §7 thắng**". Nhưng mâu thuẫn thật duy nhất giữa Overview và PRD là **giai đoạn hoá** (P-17, §5/§13 — không nằm trong §7) và **mô hình điều hướng** (D-11, §7.2 — nhưng mâu thuẫn với `Design_Direction.md`, không phải với Overview). ⇒ Luật đúng về chữ, vô dụng về việc. |
| O-05 | [AG] | C | §1 bảng "Tiêu chí thành công có tác động kỹ thuật": "Việt **phạm** quyền riêng tư của app phải được kiểm chứng được, nên mọi SDK đều là một sự kiện cần phê duyệt" — typo *Việt phạm → Vi phạm*, và typo này **phá luôn nghĩa câu** (hệ quả kiến trúc phải là "tuyên bố quyền riêng tư kiểm chứng được", không phải "một vi phạm kiểm chứng được"). |
| O-06 | [AG] | — | ok | Overview §3 là tài liệu duy nhất trong ba tầng **tự đính chính**: "Giả định còn mở" có người giải quyết + hạn chót + "nếu sai thì sao", và bảng rủi ro chỉ liệt kê rủi ro **làm thay đổi thứ tự xây**. Đây là mẫu tốt nhất của cả ba tầng. |

### Stage 3 — lỗi mới (xếp theo mức)

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| D-11 | [AG] | **A** | **Hướng thiết kế được chọn phủ định mô hình điều hướng mà PRD §7.2 bắt buộc.** `Concept-D` §1: "**không tab bar**"; kho lưu trữ §3 từ chối "Tab bar + danh sách + chi tiết" với "Điều kiện xem xét lại: **Không bao giờ** — đây là mẫu mà Momo được sinh ra để phá"; §7 checklist còn ghi "không có tab bar là **ràng buộc bắt buộc cho Step 6**". PRD §7.2: "**Điều hướng**: `TabView` ở gốc với một `NavigationStack` cho mỗi tab", và §7.2.1 tự tuyên bố "Nếu `Overview.md` mâu thuẫn với §7 thì **§7 là chuẩn**". ⇒ **Step 3 phủ định §7 của step 1 và không ai sửa §7**; Step 6 nhận hai chỉ thị trái nhau cho cấu trúc của mọi màn hình. |
| D-12 | [AG] | **A** | **`AC-013.4` bị dẫn sai hai lần, cho hai luật khác nhau, không lần nào đúng.** Văn bản thật (`PRD.md:233`): "GIVEN bất kỳ **biểu đồ** nào WHEN nó hiển thị THEN mọi **chuỗi dữ liệu** được phân biệt bằng hình dạng, nhãn văn bản hoặc vị trí chứ không chỉ bằng màu sắc" — luật về chuỗi dữ liệu trong biểu đồ. `Design_Direction.md:242` dẫn nó làm nguồn cho luật "**Cấm tuyệt đối** khung có chiều cao cố định chứa văn bản". `ui-design/_visual-direction-contract.md:133` dẫn nó làm nguồn cho luật "**biểu tượng phải có nhãn**". Cùng loại lỗi với `AC-022` ở tầng 4, nhưng **xuất hiện tại tầng 3**. |
| D-13 | [AG] | **B** | **Ba vùng thường trực: DD và VDC mô tả khác nhau, luật cấm của DD bị chính bảng của DD vi phạm, và vùng đó chứa tính năng Giai đoạn 3.** DD §6: "Dải neo trên cùng và đề xuất dưới đáy có **chiều cao cố định** vì chúng là neo điều hướng — đây là ngoại lệ duy nhất, và chúng **không chứa văn bản dài**"; VDC §3: "**Đề xuất** (dưới) | ≥88pt | **Chứa nhãn cảm xúc + nhãn giá trị — cần chiều cao cho chữ lớn**". DD §5 bảng thang chữ cấm "**tuyệt đối** khung chiều cao cố định chứa văn bản" → chính hai khung đó chứa nhãn. Và VDC §12 khẳng định "**đề xuất tối đa 17pt regular**" trong khi nhãn cảm xúc là `callout` **19pt medium** ⇒ **bất biến First Glance bị chính thang chữ của nó phá**. Thêm: DD §1/§6 đặt "đề xuất" là **một trong ba vùng hiển thị đồng thời trên mọi màn hình chính**, nhưng nội dung của nó (ngưỡng thông tin chiếu) thuộc **FG-09 = Giai đoạn 3** theo `Overview.md` §3 và PRD §13 ⇒ vỏ Giai đoạn 1 phải dựng sẵn vùng thường trực cho tính năng chưa tồn tại. |
| D-14 | [AG] | **B** | **Hợp đồng thiết kế đòi một hằng số mà PRD không bao giờ định nghĩa.** DD §6: "**Rỗng ngưỡng thông tin chiếu**: nêu rõ **cần bao nhiêu bản ghi nữa** và hiển thị thanh tiến đơn giản (không phải streak — không bao giờ)". PRD §8 màn 46 cũng chỉ nói "Giải thích ngưỡng dữ liệu cần có". **Không tài liệu nào nêu giá trị ngưỡng** ⇒ tầng 3 cam kết hiển thị một con số không tồn tại ở tầng 1. |
| D-15 | [AG] | **B** | **Ngôn ngữ/RTL: DD tự mâu thuẫn trong hai câu liền nhau, và cả hai đều chống PRD §7.1.** DD Concept-D: "**Hỗ trợ RTL từ Giai đoạn 1, không phải Giai đoạn 4.** PRD §13 hiện để bản địa hoá ở Giai đoạn 4 — điều này **phải sửa**" rồi ngay sau: "Ngôn ngữ RTL đưa vào danh sách phát hành **Giai đoạn 4** cùng tiếng Ả Rập." Cùng lúc: "từ vốn cảm xúc bản địa hoá riêng (**≥5 ngôn ngữ ở Giai đoạn 1**)" trong khi PRD §7.1: "**Tiếng Anh khi phát hành.** Tiếng Việt, Pháp, Đức, Nhật, Tây Ban Nha dự kiến cho **Giai đoạn 4**". VDC §11 lặp lại "RTL | **Từ Giai đoạn 1**" ⇒ lỗi đã lan sang hợp đồng. Và DD §8 vẫn tự chấm "Phù hợp nền tảng | `complete` | ... hỗ trợ RTL từ Giai đoạn 1". |
| D-16 | [AG] | **B** | **PDR-01/PDR-02 bỏ treo — nay có lời tự thú nguyên văn tại tầng 3.** DD Concept-D viết: "**PRD §11 chưa có rủi ro này; nó cần được thêm ở Step 4**" (Mặt nạ quyền riêng tư → R-13); và về RTL: "PRD §13 hiện để bản địa hoá ở Giai đoạn 4 — điều này **phải sửa**". PRD sau đó vẫn là §11 **R-01…R-12** và §13 **Giai đoạn 4**. ⇒ Tài liệu tầng 3 **tự ghi rõ PRD phải sửa**; PRD không được sửa, pipeline vẫn chạy tiếp 5 tầng. |
| D-18 | [AG] | **B** | **DD để hở mặc định của Mặt nạ, tầng 4 kế thừa lỗ hổng và sinh ra hai kết quả quan sát được.** DD mô tả hai cơ chế: (a) mặc định **từng widget** = "dạng mã hoá trừu tượng" (vệt cung, không tên cảm xúc); (b) "che khuất toàn cục" trong Control Settings, khi bật thì "ghi đè mọi widget và Live Activity thành **trạng thái trung tính**". DD **không nói mặc định của công tắc toàn cục**. Tầng 4 chọn "mặc định **bật**" (`FS-040`) ⇒ mặc định từng-widget và mặc định toàn cục cho hai hình ảnh khác nhau ⇒ nối thẳng vào `F-10`/`F-16`/`F-23`. |
| D-17 | [AG] | C | **Sáu chỗ không chốt được con số trong cùng một tầng:** (a) "**Ba** hướng dưới đây" (§1) vs §7 tự chấm "có **4** hướng"; (b) "không chỉ dựa vào màu" ở **5** vị trí (DD §6) vs "**6 vị trí**" (DD §8, VDC §10); (c) bảng token để **hai tỷ lệ trong một ô không nhãn** ("**16,74:1** / 17,46:1") — không ai biết mẫu số nào thuộc bề mặt nào; (d) cùng `VD-001`: §5 ghi `approved` (`confirmed_at` 2026-10-03 22:33) vs §7 ghi "`gate_passed`, chờ Approve"; (e) VDC §11 tiêu đề dòng hỏng "**Xem lý giác**"; (f) DD §5 quy tắc `body`: "Đạm chữ mặc định; **không bao giờ** dùng cho chữ < 15pt" — `body` là 17pt nên câu này vô nghĩa. |
| D-19 | [AG] | C | **VD-annex 8/8 `complete`, hai chiều có bằng chứng ngược ngay trong cùng file.** (i) "Trung thực sản phẩm / hành vi | `complete` | ... Cổng thanh toán chỉ xuất hiện tại đúng **3 điểm vào mà PRD §5 cho phép**" — máy: chuỗi "3 điểm vào" **chỉ tồn tại trong `Design_Direction.md`**, PRD §5 không nêu số điểm vào nào; (ii) "Phù hợp nền tảng | `complete`" trong khi RTL tự mâu thuẫn (D-15). |
| D-21 | [AG] | — | ok | Tầng 3 **không** dùng `FR-XXX`/`WF-XXX`; chỉ dùng `GF-XXX`/`FG-XX`/`UC-XXX` đúng hệ mã PRD (DD §1 neo + phủ). Đây là tầng giữ luật mã sạch nhất trong ba tầng đã đọc. |

### Toolkit — xác nhận bằng máy

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| D-04b | **[TK]** | **A** | `ls skills/project-docs-design-direction/` → **chỉ có `SKILL.md`**, không có thư mục `references/`. `ls skills/mobile-ui-master/references/12-creative-information-composition.md` → **tồn tại**. `Design_Direction.md` §4 dẫn tài liệu đó bằng **đường dẫn tương đối** (`references/12-…`) ⇒ không giải được; `ui-design/_visual-direction-contract.md` §12 dẫn **cùng tài liệu** bằng **tên skill** (`theo mobile-ui-master §12`) ⇒ giải được. **Cùng một stage, cùng một nguồn, hai kiểu dẫn, một kiểu chết.** |

## ĐỌC LẠI RANH GIỚI STEP 3 → STEP 4 (lượt đọc mới, máy kiểm)

Đọc lại: `Feature_Screen.md` (93) + `feature-screens/05-apple-watch.md` (540, đọc trọn) + quét máy toàn bộ 12 file FS (6.918 dòng). Máy đếm mọi con số.

### A — đứt ranh giới

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| **B-01** | [AG] | **A** | **Hợp đồng hình ảnh VD-001 không tồn tại trong tầng 4.** Máy: `VD-001` = **0/12 file**; `_visual-direction-contract` = **1/12** (chỉ file 04); `Design_Direction.md` = **6/12** (01, 02, 04, 07, 08, 11) — **6 file không nhắc gì** (03, 05, 06, 09, 10, 12). Tầng 4 tự khai *"token hình ảnh… nằm ở `Design_Direction.md` §§4–5"* nhưng chỉ 6/12 file nhắc tới nó và **0 file trỏ `VD-001`**. ⇒ Bàn giao step3→4 **không có một liên kết nào kiểm được**; một file FS có thể tự tick `[x]` hoàn tất mà chưa từng mở artifact đã phê duyệt của step 3 (6/12 đã làm đúng vậy). |
| **B-02** | [AG] | **A** | **9 thành phần dùng chung của `VDC §9` vào tầng 4: 0/9.** Máy: `TwinScale` 0 · `LivingTimeline` 0 · `DepthRail` 0 · `Curtain` 1 (là **tên hành động** `openCurtain` ở `01:67`, không phải `COMP / Curtain`) · `ChoiceArc` 0 · `QuadrantGrid` 0 · `DayVein` 0 · `SuggestionLine` 0 · `PrivacyMaskedWidget` 0. Tầng 4 thay bằng văn xuôi tiếng Việt **và tự không nhất quán với chính nó**: "Thang trượt kép" ×3 vs "Trượt Kép" ×1 vs `VDC` "TwinScale"; `SuggestionLine` = 0 trong khi "đề xuất" = 16. ⇒ `VDC §9` tuyên bố đây là *"Đạo diện thành phần dùng chung"* cho tầng 6 — nhưng ở ranh giới step3→4 **bộ từ vựng đó không được dùng một lần nào**. |
| **B-03** | [AG] | **A** | **Tầng 4 thực thi step 3 và ghi đè PRD §7.2 — công khai, có ghi chú.** `feature-screens/01:16`: *"**Không có tab bar** — mở app là thấy màn hình này"*; `01:471`: *"[x] Không có xung đột với `Design_Direction.md` — đã giữ nguyên ba vùng bề mặt thường trực, Trượt Kép, Dải thời gian sống, và **cấm tab bar**"*. ⇒ Mắt xích chứng minh `D-11` đã lan: tầng 4 **thực thi** step 3, **ghi đè** PRD §7.2, và checklist của chính nó **chỉ kiểm "không xung đột với Design_Direction"** — không có ô nào kiểm "không xung đột với PRD §7", nên xung đột không thể bị bắt. |
| **B-04** | [AG] | **A** | **Nhóm watch bịa ra một lớp đồng bộ mà PRD §7.6 khẳng định không tồn tại — 12 lần trong một file.** Máy: `feature-screens/05` có **12** lần "đồng bộ", gồm **3** lần "**đồng bộ cục bộ**" (`FS-059` §5/§6/§7, `FS-061` §6/§9#3). Đối chiếu: `PRD.md:895` tự kiểm *"Đồng bộ dữ liệu ghi rõ là **Không có** kèm lý do"*; `PRD §7.6`: *"Không có cơ chế đồng bộ vì không có kho từ xa"*; `Overview.md:45` quyết định #2: *"SwiftData… **không lớp đồng bộ**"*. Và `FS-060` §2 nói thẳng `Watch: Check-in sâu` **kế thừa `FS-059` §2** — tức `FS-059` vẫn là nguồn sự thật cho entry/exit. |

### B — mâu thuẫn nội dung ở ranh giới

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| **B-05** | [AG] | **B** | **Bảng "Ràng buộc hình học (bắt buộc)" gán nguồn `Design_Direction.md` §6 cho cả 4 dòng — chỉ 2 dòng là thật.** Máy: `ngón cái` → DD **0**, VDC **0**, FS **83**; `390pt` → DD **0**, VDC **0**, FS **63**; `393pt` → DD **1**, VDC **1**, FS **0**. ⇒ (a) *"CTA chính trong vùng ngón cái"* ×83 được gán nguồn DD §6 nhưng **step 3 không hề phát biểu luật nào về vùng ngón cái**; (b) *"Độ rộng tham chiếu **390pt**"* ×63 **không có ở step 3** — `DD §6` và `VDC §11` đều ghi reference = **393pt**. Tầng 4 vừa đổi số tham chiếu vừa gán sai nguồn. |
| **B-06** | [AG] | **B** | **`IMMEDIATE` mất nghĩa: 29/63 màn hình vi phạm luật của chính `Feature_Screen.md`.** Luật (§"Ma trận Visibility"): *"`IMMEDIATE`… **Chỉ dùng cho yếu tố trả lời câu hỏi trung tâm**"* — số ít. Máy: **167 lượt `IMMEDIATE`** trên 63 màn hình (TB 2,65); **29 màn hình có ≥3**, cao nhất **`FS-032` (paywall) = 7**; kế: `FS-042:4`, `FS-050:4`, `FS-026:4`, `FS-020/021/022:4`, `FS-023/024/046:4`, `FS-052:4`, `FS-009:4`. Và `VDC §12` khai luận điểm First Glance của step 3 là *"**câu hỏi hôm nay chiếm ưu thế**"* (một yếu tố). ⇒ Khi mọi thứ đều `IMMEDIATE`, không còn gì ưu tiên — và bất biến First Glance mà step 3 dựng trở nên không kiểm được ở tầng 4. |
| **B-07** | [AG] | **B** | **Ràng buộc step 3 mà chính nó gọi là ảnh hưởng *mọi* bố cục đã tới đúng 1/12 file.** `RTL` trong `feature-screens/`: **chỉ `01-checkin-5-tang.md`** — 11/12 file không nhắc một lần nào. Đối chiếu: `DD Concept-D`: *"cấu trúc RTL ảnh hưởng **mọi quyết định bố cục**"*, `VDC §11`: *"RTL — **từ Giai đoạn 1**. Mọi trục đảo chiều"*, và `Feature_Screen.md` đăng ký `PDR-01` đúng cho việc này. ⇒ `PDR-01` được đăng ký ở file hợp đồng nhưng **không một file màn hình nào tham chiếu** (`PDR-01`/`PDR-02` xuất hiện trong **1/12 file** = chính `Feature_Screen.md`). |
| **B-08** | [AG] | **B** | **Ba vùng thường trực chỉ sống ở 3/12 file; thành phần chữ ký số 1 ở 1/12.** Máy (per-file "ba vùng\|bề mặt thường trực"): `01`=6, `07`=2, `04`=1, `08`=1 — **8/12 file = 0**. "Dải thời gian": `08`=9, `01`=6, `03`=2, `04`=2, `02`=1 — **6/12 file = 0**. "Trượt Kép": **chỉ `01`=4**; 11/12 file = 0. Và "**đề xuất**" (vùng thường trực thứ ba, `DD §1` nói có trên **mọi** màn hình chính): `08`=9, `01`=6, `09`=**1** — **9/12 file = 0**, trong đó file **sở hữu nội dung đề xuất (FG-09) chỉ nhắc nó 1 lần**. |
| **B-09** | [AG] | **B** | **Lỗ hổng mặc định của `D-18` được tầng 4 kế thừa thành ≥3 mặc định cho một công tắc.** Máy (grep "mặt nạ"+"mặc định"): `05:455` `FS-063`: `masked` (**mặc định**) = *"Chỉ vệt cung trừu tượng"* (có dữ liệu, không tên); `06:534` `FS-058`: *"mặc định **tắt**, và dừng **ngay** khi bật"*; checklist nhóm 05: *"Mọi bề mặt công khai (`FS-063`) mặc định trừu tượng"*. Còn `FS-040` (mặt nạ bật) đẩy về *"trạng thái trung tính"*. ⇒ Một công tắc, ba kết quả quan sát được, và **nguyên nhân nằm ở step 3** (`DD` không nói mặc định của công tắc toàn cục). |

### C — vặt nhưng đúng loại việc tầng 4 tự cấm

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| **B-10** | [AG] | ~~C~~ **RÚT LẠI** | **ĐÍNH CHÍNH: `350pt` KHÔNG phải số bịa — nó suy ra được.** Toolkit, không phải tầng 4, sở hữu bộ số nền: `skills/ios-project-docs/SKILL.md:295-297` ghi `≥44pt` · `thumb zone` · `390pt (390×844)`. Với lề 20pt của step 3: `390 − 2×20 = 350` — đúng bằng `350pt` trong `01:35`; và `7×44 = 308pt` — đúng bằng `308pt`. ⇒ Số học của `FS-001` **tự nhất quán với baseline**, không bịa. Phần còn đúng của phát hiện này chỉ là **gán sai nguồn**: bảng "Ràng buộc hình học" của tầng 4 ghi cột *Nguồn* = `Design_Direction.md` §6 cho cả 4 dòng, trong đó `thumb zone` và `390pt` **không có** ở step 3 (DD §6/VDC §11 ghi reference = **393pt**). ⇒ Đây là lỗi **thuộc tính nguồn**, không phải lỗi số. Và phát hiện này còn bị **khoá bằng test**: `tests/test_doc_evidence_contract.py:147` bắt `Feature_Screen.md` phải chứa `≥44pt`/`thumb zone`/`390pt`.
| **B-11** | [AG] | C | `FS-063` §3 đánh số hai mục cùng số **2** ("2. Chữ trạng thái" rồi "2. Nhãn ngày") — xác nhận lại `F-18`. |

### Toolkit — hai lỗ hổng cấu trúc của chính ranh giới này

| # | Own | Sev | Bằng chứng |
|---|-----|-----|-----------|
| **TK-1** | **[TK]** | **A** | **Checklist của template tầng 4 không có ô nào kiểm bàn giao step3→4.** Máy: `grep -n "REQUIRED"` trên template/checklist FS → các ô chỉ gồm: trace · field · action · 6 trạng thái · lỗi · §8 visibility · tiện nghi · **không token** · nghiệm thu · không placeholder · + 2 ô cross-document (UX Flows, Roadmap). **Không ô nào hỏi "có khớp `Design_Direction.md`/`VD-001` không", "có xung đột với PRD §7 không"**. Hệ quả đo được: **6/12 file không nhắc step 3**, **0/12 trỏ `VD-001`**, và file duy nhất có ô kiểm xung đột (`01:471`) là do agent **tự thêm** — và chính ô đó phát hiện việc ghi đè PRD §7.2. Một cổng không được ship thì cổng đó không tồn tại. |
| **TK-2** | **[TK]** | **B** | **Hai hệ từ vựng thành phần song song, không luật nào nối.** Máy: `grep -rl "COMP/"` toàn toolkit → **0 file**. Nhưng template tầng 4 có mục **`## §3. Sections + Components`** (tức tầng 4 *được yêu cầu* nêu thành phần), và toolkit ship riêng catalogue tầng 6: `doc-templates/wireframes/_common-components.md` + `_app-wide-patterns.md`. ⇒ Tầng 3 tự phát minh quy ước `COMP / Xxx` (9 tên, không có trong toolkit); tầng 6 có catalogue riêng của nó; **không luật nào buộc hai bên dùng chung một bộ tên** → tầng 4 sập vào khoảng trống giữa hai cái (`B-02`). |

---

## Đối chiếu chéo tầng 5 (đọc được sớm qua 3 file cross-cutting)

Rất quan trọng để đánh giá công bằng: **tầng FR đã tự bắt lỗi của chính nó.**

- `functional-requirements/_fr-uc-traceability.md:394` — "**Ghi chú về hàng lỗi đã xoá**: trong lúc soạn §6 tôi đã tạo nhầm một hàng `AC-060` (không tồn tại trong PRD…)"
- `functional-requirements/_fr-uc-traceability.md:465` — "[x] 39/39 AC có hàng (sau khi xoá hàng lỗi AC-060)"
- `Functional_Requirements.md:119` — "[x] Traceability §6 all ✓ (1 hàng lỗi AC-060 đã xoá)"

Hệ quả kép:

1. **`AC-022` ở `feature-screens/10:280` là cùng loại lỗi, nhưng tầng 4 không bắt.** Tầng 5 chứng minh loại lỗi này *phát hiện được bằng máy* — nó tự tìm ra `AC-060` của chính nó và ghi lại vết sửa. Tầng 4 tự tick `[x]` mà bỏ sót `AC-022`.
2. Quét toàn bộ 65 file còn lại: các AC được dẫn **chỉ gồm** `AC-001`…`AC-011`, `AC-013` đúng như PRD. ⇒ Lỗi AC ma **chỉ nằm ở tầng 4**, và tầng 5 đã tự sửa. Đây là điểm cộng thực của pipeline.

---

## Chưa đọc (đến hết stage 4)

**Đã đọc trọn (19 file = 8.887 dòng / 26.477 ≈ 33,6%):** `PRD.md`, `Overview.md`, `Design_Direction.md`, `ui-design/_visual-direction-contract.md`, `Feature_Screen.md`, `use-cases/_actions-catalog.md`, `feature-screens/01`–`12`, `.project-docs-state.json`.

**Còn phải đọc (65 file, ~17.590 dòng):**

- `functional-requirements/` 01–12 + `_fr-skeleton` + `_fr-uc-traceability` + `_layout-leakage-audit` + `_nfr-catalog` + `Functional_Requirements.md` (~7.545 dòng)
- `Wireframes.md` + `wireframes/` 01–12 + 2 cross-cutting (~3.208 dòng)
- `UX_Flows.md` + `ux-flows/` 01–12 + 3 cross-cutting (~3.442 dòng)
- `Project_Implementation_Roadmap.md` + `roadmap/` 00–12 + 3 cross-cutting (~2.567 dòng)
