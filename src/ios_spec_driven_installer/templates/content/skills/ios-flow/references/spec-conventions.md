# Spec Conventions — bộ skill ios-*

Phiên bản 1.2 · Luật chung cho 8 skill: `ios-prd`, `ios-design-direction`, `ios-screens`, `ios-wireframe`, `ios-flow`, `ios-logic`, `ios-roadmap`, `ios-trace`.

Mọi skill đọc file này trước khi chạy. Khi file này và SKILL.md mâu thuẫn, file này thắng.

---

## 1. Phạm vi

- Nền tảng: **iOS, SwiftUI**. Phiên bản iOS tối thiểu được chốt trong `NFR` của `01-prd.md`.
- Ngôn ngữ: nội dung viết **tiếng Việt**; ID, tên field (`Trace:`…), từ khoá EARS (`WHEN`, `SHALL`…) và tên token viết **tiếng Anh**.
- Đầu ra của `ios-roadmap` phải dùng được làm đầu vào cho `/q-plan`.

## 2. Thư mục

```
spec/
├── 00-registry.md          ← ios-trace (sinh tự động, không sửa tay)
├── 00-matrix.md            ← ios-trace (sinh tự động, không sửa tay)
├── 00-change-requests.md   ← mọi skill (đề xuất sửa tầng trên, xem mục 10.2)
├── 01-prd.md               ← ios-prd
├── 02-design-direction.md  ← ios-design-direction
├── 03-screens/             ← ios-screens
│   ├── _inventory.md       ←   danh mục màn hình (gate nội bộ)
│   └── SCR-01-<slug>.md …
├── 04-wireframes/          ← ios-wireframe     (WF-SCR-01.md …)
├── 05-flows.md             ← ios-flow
├── 06-logic/               ← ios-logic
│   ├── FR-<nhóm>.md …
│   └── data-model.md
└── 07-roadmap.md           ← ios-roadmap
```

- Mỗi skill **chỉ ghi** vào vị trí của mình (và `00-change-requests.md`). Được **đọc** mọi file tầng trên.
- Slug file: chữ thường, không dấu, nối bằng `-`. Ví dụ: `SCR-03-mood-checkin.md`.

## 3. Hệ thống ID

### 3.1 Bảng tiền tố

| Tiền tố | Ý nghĩa | Định dạng | Ví dụ | Định nghĩa tại |
|---|---|---|---|---|
| `MKT` | Insight thị trường / đối thủ | `MKT-NN` | `MKT-04` | 01-prd |
| `PER` | Persona | `PER-NN` | `PER-01` | 01-prd |
| `F` | Tính năng | `F-NN` | `F-07` | 01-prd |
| `NFR` | Yêu cầu phi chức năng | `NFR-NN` | `NFR-02` | 01-prd |
| `DD` | Nguyên tắc thiết kế | `DD-NN` | `DD-03` | 02-design-direction |
| `TOK` | Design token | `TOK-NN` | `TOK-12` | 02-design-direction |
| `SCR` | Màn hình | `SCR-NN` | `SCR-05` | 03-screens |
| `SCR.B` | Khối chức năng trong màn hình | `SCR-NN.BNN` | `SCR-05.B02` | 03-screens |
| `WF` | Wireframe của màn hình | `WF-SCR-NN` | `WF-SCR-05` | 04-wireframes |
| `WF.S` | Trạng thái wireframe | `WF-SCR-NN.S-<state>` | `WF-SCR-05.S-empty` | 04-wireframes |
| `FL` | Luồng người dùng | `FL-NN` | `FL-02` | 05-flows |
| `FL.E` | Cạnh nối giữa hai màn hình | `FL-NN.ENN` | `FL-02.E04` | 05-flows |
| `FR` | Yêu cầu chức năng | `FR-NNN` | `FR-018` | 06-logic |
| `FR.AC` | Tiêu chí chấp nhận | `FR-NNN.ACN` | `FR-018.AC2` | 06-logic |
| `DM` | Thực thể dữ liệu | `DM-NN` | `DM-03` | 06-logic |
| `PH` | Phase | `PH-NN` | `PH-09` | 07-roadmap |
| `PH.T` | Task trong phase | `PH-NN.TNN` | `PH-09.T03` | 07-roadmap |
| `CR` | Đề xuất sửa tầng trên | `CR-NN` | `CR-03` | 00-change-requests |

`N` là chữ số, luôn đệm số 0 đủ độ dài (`F-07`, không viết `F-7`). `FR` dùng 3 chữ số, các loại khác 2.

### 3.2 Trạng thái wireframe được phép

`S-default`, `S-empty`, `S-loading`, `S-error`, `S-success`, `S-offline`, `S-permission`.
Cần trạng thái khác thì thêm vào danh sách này trước (tăng phiên bản convention), không tự đặt tên tuỳ ý.

### 3.3 Regex chuẩn (dùng cho script ios-trace)

```
\b(?:MKT|PER|F|NFR|DD|TOK|SCR|WF-SCR|FL|FR|DM|PH|CR)-\d{2,3}(?:\.(?:B\d{2}|E\d{2}|T\d{2}|AC\d+|S-[a-z]+))?\b
```

## 4. Định nghĩa và tham chiếu

**Định nghĩa** một ID: chỉ một lần duy nhất trong toàn bộ `spec/`, bằng heading theo đúng mẫu `ID · Tiêu đề` (dấu `·` là bắt buộc), theo sau là các dòng field:

```markdown
### F-07 · Ghi cảm xúc trong 3 giây
Trace: MKT-02, PER-01
Priority: Must
Status: active
```

- Các dòng field nằm **ngay dưới heading**, mỗi dòng bắt đầu ở đầu dòng, dạng `Tên: giá trị`.
- Khối con (`SCR-NN.BNN`, `FL-NN.ENN`, `FR-NNN.ACN`, `PH-NN.TNN`, `WF-SCR-NN.S-…`) dùng heading cấp thấp hơn heading cha, cùng mẫu.

**Tham chiếu** một ID: chỉ viết ID, không chép lại nội dung. Ví dụ: "Khối này phục vụ `F-07`, tuân theo `DD-02`."

### 4.1 Các field

| Field | Dùng cho | Giá trị |
|---|---|---|
| `Trace:` | mọi mục trừ `MKT`, `CR`, `PH` | danh sách ID tầng trên, cách nhau bằng dấu phẩy |
| `Status:` | mọi mục | `active` (mặc định) hoặc `deprecated` |
| `Source:` | `MKT` (bắt buộc) | link đã mở được, kèm ngày truy cập |
| `Priority:` | `F` (bắt buộc) | `Must`, `Should`, `Could`, `Won't` |
| `Kind:` | `SCR` | `main` (mặc định), `splash` hoặc `onboarding` |
| `Static:` | `SCR.B` | `true` nếu khối chỉ hiển thị nội dung tĩnh, không cần logic |
| `From:` / `To:` | `FL.E` (bắt buộc) | `SCR-NN`, hoặc `From: ENTRY:<tên>` cho điểm vào |
| `Nav:` | `FL.E` (bắt buộc) | `push`, `sheet`, `fullScreenCover`, `tab`, `replace`, `pop`, `dismiss` |
| `Depends:` | `PH` | danh sách `PH-NN` phải xong trước |
| `QPlan:` | `PH` | cấp gợi ý cho `/q-plan`: `L1`–`L4` |
| `Raised-by:` / `Affects:` | `CR` (bắt buộc) | tên skill / danh sách ID bị ảnh hưởng |

Tên điểm vào hợp lệ cho `ENTRY:`: `first-launch`, `launch`, `notification`, `widget`, `deeplink`, `shortcut`, `live-activity`.

## 5. Luật truy vết

### 5.1 Mỗi loại phải trỏ lên đâu

| Mục | `Trace:` phải chứa ít nhất một |
|---|---|
| `MKT` | — (gốc; bắt buộc có `Source:`) |
| `PER` | `MKT` |
| `F` | `MKT` hoặc `PER` |
| `NFR` | `F`, `PER` hoặc `MKT` |
| `DD` | `PER` hoặc `NFR` |
| `TOK` | `DD` |
| `SCR` | `F` hoặc `NFR` |
| `SCR.B` | `F` hoặc `NFR` |
| `WF-SCR` | `SCR` **và** `DD` |
| `WF.S` | — (thuộc `WF-SCR` cha) |
| `FL` | `F` |
| `FL.E` | — (dùng `From:` / `To:` thay cho `Trace:`) |
| `FR` | `SCR.B` hoặc `FL.E` |
| `FR.AC` | — (thuộc `FR` cha) |
| `DM` | `FR` |
| `PH` | — (dùng `Depends:`) |
| `PH.T` | `FR`, `SCR`, `DM`, `TOK` hoặc `NFR` |
| `CR` | — (dùng `Affects:`) |

### 5.2 Kiểm tra mà ios-trace thực hiện

| Kiểm tra | Mức |
|---|---|
| Mọi `F` có Priority Must/Should có ≥1 `SCR` hoặc `SCR.B` trỏ tới (trước khi có file màn hình: có trong `_inventory.md`) | Lỗi |
| Màn hình `Kind: splash`/`onboarding` có số ID nhỏ hơn mọi màn hình chính; tối đa 1 splash | Lỗi |
| Mọi `SCR` có đúng 1 `WF-SCR` | Lỗi |
| Mọi `SCR` xuất hiện trong ≥1 `FL.E` | Lỗi |
| Mọi `SCR` tới được từ một `ENTRY:` | Lỗi |
| `SCR` vào bằng `fullScreenCover`/`replace` nhưng không có cạnh đi ra (ngõ cụt) | Lỗi |
| Mọi `SCR.B` có ≥1 `FR` (trừ khối `Static: true`) | Lỗi |
| Mọi `FR` có ≥1 `PH.T` | Lỗi |
| Roadmap có ≥15 `PH`; `Depends:` chỉ trỏ tới phase số nhỏ hơn | Lỗi |
| Mọi `DD` được ≥1 `WF-SCR` tham chiếu | Cảnh báo |
| Mọi `TOK` được ≥1 `WF-SCR` tham chiếu | Cảnh báo |
| Mục thiếu field bắt buộc hoặc `Trace:` sai loại (mồ côi) | Lỗi |
| ID được định nghĩa hai lần | Lỗi |
| ID tham chiếu nhưng không tồn tại | Lỗi |
| ID tham chiếu tới mục `deprecated` | Cảnh báo |
| ID có trong registry lần trước nhưng biến mất | Lỗi |
| File thiếu heading bắt buộc theo template của loại mình | Lỗi |
| Mục `## Self-check` còn ❌ hoặc ⬜ (chưa chấm) | Lỗi |
| Wireframe chứa mã màu, px/pt, toạ độ hoặc ký tự vẽ khung | Lỗi |
| Một ID bị trỏ tới bất thường nhiều (nghi trace đối phó) | Cảnh báo |
| Từ chung chung trong danh sách mục 10.7 | Cảnh báo |
| `CR` đang `open` ảnh hưởng tới file đã `approved` | Cảnh báo |
| File có `built_from` cũ hơn phiên bản hiện tại của tầng trên (stale) | Cảnh báo |

## 6. Frontmatter của mọi file spec

```yaml
---
spec: 03-screens/SCR-05-mood-history
version: 1.0
status: draft
built_from:
  - 01-prd@1.2
  - 02-design-direction@1.0
updated: 2026-10-17
---
```

- `spec` là đường dẫn tương đối trong `spec/`, bỏ đuôi `.md`.
- `status`: `draft`, `review`, `approved` hoặc `stale`.
- `built_from` ghi phiên bản các file tầng trên tại thời điểm viết. ios-trace so với phiên bản hiện tại để phát hiện drift và báo trong `00-registry.md`.
- `stale` chỉ được ghi vào frontmatter bằng lệnh `mark-stale` của ios-trace, sau khi người dùng đồng ý. Không gán tay.

## 7. Gate duyệt (sau từng bước)

1. Skill viết xong → đặt `status: review`, chạy ios-trace, trình bày: tóm tắt, số ID mới, kết quả kiểm tra của tầng mình, câu hỏi mở.
2. Người dùng duyệt → `status: approved` (người dùng tự sửa, hoặc bảo agent sửa đúng dòng đó).
3. Skill tầng dưới **từ chối chạy** nếu file tầng trên chưa `approved` (lệnh `gate` của ios-trace), và nói rõ file nào đang chặn.

## 8. Thay đổi và lan truyền

- Sửa ở tầng trên trước, sau đó mới sửa tầng dưới. Không sửa thẳng tầng dưới để "chữa cháy".
- Mỗi lần sửa file đã `approved`: tăng `version` (sửa nhỏ +0.1, đổi cấu trúc +1.0), đưa về `review`, và thêm dòng vào mục `## Changelog` cuối file, ghi các ID bị ảnh hưởng.
- **Không bao giờ** tái sử dụng hay đánh lại số ID. Mục bỏ đi thì đặt `Status: deprecated` và giữ nguyên chỗ.

## 9. Luật viết

- Mỗi tầng chỉ thêm thông tin mới, không diễn đạt lại tầng trên.
- Tách rõ **dữ kiện có nguồn** (`Source:`) và **giả định** (dòng bắt đầu bằng `Assumption:`).
- Không ghi giá trị cụ thể (mã màu, cỡ chữ, toạ độ) ngoài `02-design-direction.md`. Các tầng dưới gọi token bằng ID.
- `04-wireframes/` tuân thêm danh sách cấm riêng trong skill `ios-wireframe`.

## 10. Chống chệch hướng

### 10.1 Điểm dừng bắt buộc

Agent phải **dừng và hỏi** người dùng khi:

- Tầng trên mâu thuẫn, hoặc thiếu thông tin để viết tầng mình.
- Cần hơn 3 dòng `Assumption:` trong cùng một file.
- Muốn thêm thứ không trace được lên tầng trên.
- Gặp lỗi kiểm tra không sửa được trong phạm vi tầng mình.

### 10.2 Đề xuất ngược (CR)

Khi thấy tầng trên thiếu hoặc sai, agent **không sửa tầng trên và không tự thêm** vào tầng mình. Ghi một mục vào `spec/00-change-requests.md` (tạo file từ template của ios-trace nếu chưa có):

```markdown
### CR-03 · Thiếu tính năng xuất dữ liệu
Raised-by: ios-screens
Affects: F-04, PER-02
Status: open

Proposal: <đề xuất cụ thể>
```

`Status` của CR: `open`, `accepted`, `rejected`. Chỉ người dùng đổi. Khi `accepted`: chạy lại skill của tầng bị ảnh hưởng, tăng `version`; ios-trace sẽ báo stale các tầng dưới.

### 10.3 Luật ID khi làm việc

- **Không bịa ID.** Mọi ID được tham chiếu phải có trong `00-registry.md`.
- **ID mới** lấy bằng lệnh `next-id` của ios-trace (số lớn nhất của loại đó, tính cả `deprecated` và registry cũ, + 1).
- **Sửa tại chỗ.** Khi cập nhật file, sửa từng mục; không viết lại cả file từ đầu.
- **Không trace đối phó.** Mỗi dòng `Trace:` phải trả lời được "mục này phục vụ ID kia như thế nào".

### 10.4 Không tự duyệt

Agent chỉ được đặt `status: draft` hoặc `status: review`. Chỉ người dùng quyết định `approved`.

### 10.5 Đọc ngữ cảnh có chọn lọc và neo lại

- Đọc `00-registry.md` trước, dùng lệnh `context <ID>` để biết cần đọc mục nào, sau đó chỉ đọc các mục đó. Không nạp toàn bộ `spec/` khi không cần.
- Khi viết nhiều file cùng loại (màn hình, wireframe…): làm **từng file một**. Trước mỗi file, đọc lại mục tiêu của skill và danh sách cấm.

### 10.6 Self-check

Mỗi file spec kết thúc bằng `## Self-check` (trước `## Changelog`), liệt kê từng tiêu chí trong SKILL.md (template đã điền sẵn với ⬜) và đổi thành ✅ hoặc ❌. File còn ❌ không được chuyển sang `review`.

### 10.7 Chống chung chung

Không dùng các từ sau nếu không kèm bằng chứng cụ thể: *thân thiện, hiện đại, trực quan, mượt mà, tối ưu, đơn giản, đẹp, user-friendly, clean, modern, intuitive, seamless*.
Mỗi khẳng định phải đi kèm ít nhất một trong: ID nguồn, con số, hoặc ví dụ "làm / không làm".

## 11. Lệnh ios-trace

Mỗi skill mang theo một bản giống hệt nhau tại `scripts/trace.py` (cạnh SKILL.md của skill đó). Chạy từ thư mục gốc dự án (nơi có `spec/`), cần Python 3.8+, không cần cài thư viện. Trong bảng dưới, `trace.py` là viết tắt của `python3 <thư mục skill đang chạy>/scripts/trace.py`.

| Lệnh | Việc làm |
|---|---|
| `python3 trace.py scan` | Quét `spec/`, ghi `00-registry.md`, `00-matrix.md`, in lỗi/cảnh báo. Thoát mã 1 khi có lỗi |
| `python3 trace.py scan --layer 03` | Như trên nhưng chỉ in lỗi thuộc các tầng ≤ 03 (dùng khi tầng sau chưa viết) |
| `python3 trace.py gate 01-prd 02-design-direction` | Kiểm tra các file đã `approved` chưa |
| `python3 trace.py next-id F` | ID kế tiếp. Dùng `SCR-05.B`, `FL-02.E`, `FR-018.AC`, `PH-09.T` cho khối con |
| `python3 trace.py context SCR-05` | Liệt kê các ID liên quan (lên và xuống) kèm file và dòng |
| `python3 trace.py mark-stale` | Ghi `status: stale` vào frontmatter các file bị drift |

## 12. Splash và onboarding đi trước

Splash và onboarding là trải nghiệm đầu tiên của mọi người dùng mới, và quyết định thời điểm xin quyền cũng như dữ liệu cá nhân hoá mà màn hình chính dùng. Vì vậy:

- **Bước 3 (`ios-screens`)**: lên danh mục, đánh số (`SCR-01`… trước mọi màn hình chính) và viết file splash + onboarding trước tiên, theo `references/onboarding-screens.md` của skill đó.
- **Bước 4 (`ios-wireframe`)**: làm wireframe splash + onboarding (và vùng launch screen của màn hình đầu tiên) trước tiên, theo `references/onboarding-wireframes.md`, rồi cho người dùng xem trước khi làm màn hình chính.
- Launch screen **không phải** SCR và không phải splash: nó chỉ là ảnh tĩnh giống màn hình đầu tiên.
