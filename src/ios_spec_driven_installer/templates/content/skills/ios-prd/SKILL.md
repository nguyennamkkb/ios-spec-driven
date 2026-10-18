---
name: ios-prd
description: Bước 1/7 của bộ spec iOS SwiftUI — nghiên cứu thị trường và viết PRD (spec/01-prd.md) gồm insight MKT, persona PER, tính năng F có độ ưu tiên và NFR, mọi mục có ID để truy vết. Dùng skill này bất cứ khi nào người dùng muốn bắt đầu một app iOS mới từ ý tưởng, nghiên cứu đối thủ để tìm tính năng, viết hoặc sửa PRD, hoặc gọi /ios-prd — kể cả khi họ chỉ nói "tôi có ý tưởng app…" mà chưa nhắc chữ PRD.
---

# ios-prd — Nghiên cứu thị trường và PRD

Vị trí trong chuỗi: **bước 1/7** · Ghi ra `spec/01-prd.md` · Bước sau: `ios-design-direction`.

PRD là gốc của toàn bộ chuỗi: mọi màn hình, wireframe, logic và phase về sau đều phải trace ngược về một `F` ở đây. Một tính năng thiếu căn cứ ở bước này sẽ kéo theo cả chục mục sai ở các bước sau, nên bước này cần chậm và có bằng chứng.

## Trước khi bắt đầu

1. Gọi `SKILL_DIR` là thư mục chứa file SKILL.md này.
2. Đọc `SKILL_DIR/references/spec-conventions.md` — luật chung cho cả bộ skill (ID, field, frontmatter, gate, chống chệch hướng). Khi luật chung và file này mâu thuẫn, luật chung thắng.
3. Đọc `SKILL_DIR/references/research-method.md` — cách nghiên cứu đối thủ và chấm RICE.
4. Nếu `spec/01-prd.md` đã tồn tại: đây là lần **sửa**, không phải viết mới. Đọc file, giữ nguyên mọi ID, sửa tại chỗ, tăng `version` và ghi `## Changelog` (luật chung mục 8). Chạy `python3 SKILL_DIR/scripts/trace.py next-id F` để lấy ID mới thay vì tự đếm.

## Quy trình

### 1. Phỏng vấn ngắn
Hỏi người dùng tối đa 5 câu, gộp trong một lượt, rồi **dừng chờ trả lời**:
- Ai là người dùng chính, họ đang gặp vấn đề gì?
- Điều gì khiến app này khác các app đang có?
- Ràng buộc: thời gian, ngân sách, kiếm tiền, phiên bản iOS, có backend hay không.
- Có đối thủ hoặc app tham khảo nào họ đã biết?

Bỏ qua câu nào người dùng đã trả lời trong yêu cầu ban đầu. Câu trả lời đi vào `## 1. Tổng quan`.

### 2. Nghiên cứu thị trường → `MKT`
Dùng công cụ tìm kiếm web của bạn (nếu agent có). Tìm 5–8 đối thủ trực tiếp, đọc trang App Store, trang sản phẩm và review của người dùng.
- Mỗi insight là một `MKT` có `Source:` là link bạn **đã thực sự mở**, kèm ngày truy cập. Không có link thì không có MKT.
- Một MKT là một phát hiện có hệ quả cho sản phẩm (điểm đau lặp lại trong review, khoảng trống không ai làm, xu hướng nền tảng), không phải bản mô tả đối thủ.
- Nếu agent không có công cụ web: nói rõ với người dùng, đề nghị họ dán thông tin, và đánh dấu mọi nhận định là `Assumption:`.

### 3. Persona → `PER`
2–3 persona, mỗi persona trace tới MKT chứng minh họ tồn tại. Viết theo **khoảnh khắc dùng app** (lúc nào, ở đâu, tâm trạng gì) vì bước thiết kế màn hình cần đúng thông tin này.

### 4. Tính năng → `F`
- Mỗi `F` trace tới `MKT` hoặc `PER`, có `Priority:` (Must/Should/Could/Won't), nêu giá trị cho người dùng và **điểm khác biệt** so với đối thủ cụ thể.
- Chấm RICE theo `research-method.md`.
- Giữ MVP gọn: số `Must` nên ≤ 6–8. Nhiều hơn thì hỏi người dùng muốn cắt gì — MVP phình là nguyên nhân số một khiến roadmap không bao giờ xong.
- Tính năng chỉ "chép đối thủ" mà không có khác biệt: hạ xuống Could hoặc bỏ.

### 5. Yêu cầu phi chức năng → `NFR`
Tối thiểu chốt: phiên bản iOS tối thiểu, nơi lưu dữ liệu (cục bộ/đồng bộ), quyền riêng tư, offline, accessibility (Dynamic Type, VoiceOver), hiệu năng có con số. Với dữ liệu nhạy cảm (sức khoẻ, cảm xúc, tài chính) phải có NFR riêng về bảo vệ dữ liệu.

### 6. Ngoài phạm vi
Liệt kê rõ những gì **không** làm ở phiên bản này và lý do. Mục này chặn các bước sau tự thêm tính năng.

## Đầu ra

Copy `SKILL_DIR/assets/01-prd.template.md` thành `spec/01-prd.md` rồi điền. Giữ đúng các heading `##` của template — script kiểm tra chúng. Frontmatter: `spec: 01-prd`, `built_from: []`.

## Self-check (đã có sẵn trong template, đổi ⬜ thành ✅/❌)

- Mọi `MKT` có `Source:` là link đã mở được.
- Mọi `PER` và `F` có `Trace:` hợp lệ.
- Mọi `F` có `Priority:` và nêu điểm khác biệt cụ thể.
- Số `Must` ≤ 8, hoặc người dùng đã đồng ý vượt.
- Có NFR cho: iOS tối thiểu, lưu trữ, quyền riêng tư, accessibility.
- Mọi giả định được ghi bằng `Assumption:` (không quá 3, quá thì đã hỏi người dùng).
- Không dùng từ chung chung mà thiếu bằng chứng (luật chung 10.7).

## Kết thúc bước (gate)

1. Đặt `status: review` (không bao giờ tự đặt `approved`).
2. Chạy `python3 SKILL_DIR/scripts/trace.py scan`. Sửa hết lỗi ❌ thuộc file của bạn.
3. Trình bày cho người dùng: số MKT/PER/F/NFR, danh sách F theo Priority, các `Assumption:`, câu hỏi mở, kết quả scan.
4. Dừng. Hỏi người dùng duyệt. Chỉ khi họ đồng ý mới đổi `status: approved` và báo bước sau là `ios-design-direction`.

## Bẫy thường gặp

- **Bịa số liệu / đối thủ.** Không có nguồn đã mở thì ghi `Assumption:` hoặc bỏ.
- **PRD chung chung**, đổi tên app là dùng được cho app khác → mỗi F phải nhắc đối thủ và insight cụ thể.
- **Mô tả UI trong PRD** ("nút to ở giữa màn hình") → đó là việc của bước 3–4. PRD nói *giá trị*, không nói *bố cục*.
