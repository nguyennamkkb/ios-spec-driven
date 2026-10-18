---
name: ios-trace
description: Người gác cổng ID của bộ spec iOS (ios-prd → ios-roadmap) — chạy script quét thư mục spec/ để sinh registry và ma trận truy vết, phát hiện ID mồ côi, trùng, bịa, biến mất, lỗ hổng coverage, file bị drift (stale), wireframe vẽ lén, và kiểm tra gate duyệt. Dùng khi người dùng hỏi về ID, ma trận, coverage, "còn thiếu gì", "spec có nhất quán không", muốn xem tác động khi sửa một mục, ghi đề xuất thay đổi (CR), hoặc gọi /ios-trace.
---

# ios-trace — Truy vết và kiểm tra spec

Skill này không viết nội dung spec. Nó chạy script để trả lời chắc chắn những câu mà model hay đếm sai: ID nào chưa có màn hình, màn hình nào chưa có wireframe, FR nào chưa có task, file nào viết từ bản cũ của tầng trên. Bảy skill còn lại tự gọi script này ở đầu (gate) và cuối (scan) mỗi bước; người dùng cũng có thể gọi riêng.

## Trước khi bắt đầu

`SKILL_DIR` = thư mục chứa file này. Đọc `SKILL_DIR/references/spec-conventions.md` nếu cần giải thích một luật. Chạy lệnh từ thư mục gốc dự án (nơi có `spec/`); cần Python 3.8+, không cần cài gì thêm.

## Lệnh

| Mục đích | Lệnh |
|---|---|
| Quét và kiểm tra toàn bộ, ghi `00-registry.md` + `00-matrix.md` | `python3 SKILL_DIR/scripts/trace.py scan` |
| Chỉ áp dụng kiểm tra tới một tầng | `python3 SKILL_DIR/scripts/trace.py scan --layer 3` |
| Kiểm tra gate duyệt | `python3 SKILL_DIR/scripts/trace.py gate 01-prd 03-screens` |
| ID kế tiếp | `python3 SKILL_DIR/scripts/trace.py next-id F` (hoặc `SCR-05.B`, `FL-02.E`, `FR-018.AC`, `PH-09.T`) |
| Ngữ cảnh / tác động của một ID | `python3 SKILL_DIR/scripts/trace.py context SCR-05` |
| Ghi `status: stale` cho file bị drift | `python3 SKILL_DIR/scripts/trace.py mark-stale` (chỉ sau khi người dùng đồng ý) |

`scan` tự đoán tầng hiện tại theo file có mặt (đã có `03-screens/` thì kiểm tới tầng 3), nên lỗi kiểu "F chưa có wireframe" không xuất hiện khi chưa tới bước wireframe.

## Cách xử lý theo yêu cầu

**"Kiểm tra spec" / "còn thiếu gì":** chạy `scan`. Trình bày lỗi theo nhóm (cấu trúc, ID, coverage, flow, roadmap), mỗi nhóm nói **skill nào nên sửa** (tầng của file chứa lỗi). Không tự sửa nội dung spec của các bước khác — chỉ chỉ ra.

**"Nếu đổi X thì ảnh hưởng gì":** chạy `context X`. Liệt kê các mục tầng dưới sẽ cần xem lại, theo file.

**Có file stale:** báo người dùng file nào viết từ bản cũ của tầng trên. Hỏi họ muốn chạy lại skill tầng đó, hay đánh dấu `stale` (`mark-stale`) để xử lý sau.

**Người dùng muốn đổi một tầng đã approved từ tầng dưới:** ghi một `CR` vào `spec/00-change-requests.md` (tạo từ `SKILL_DIR/assets/00-change-requests.template.md` nếu chưa có), ID bằng `next-id CR`, `Status: open`. Chỉ người dùng đổi trạng thái CR.

## Đọc kết quả

- **Lỗi (❌)** chặn việc chuyển `review` → `approved`.
- **Cảnh báo (⚠️)** cần người xem quyết định: token không ai dùng, trace dồn vào một ID (nghi trace đối phó), từ chung chung, tham chiếu tới mục deprecated, CR đang mở trên file đã duyệt, file stale.
- `00-registry.md` và `00-matrix.md` là file sinh tự động — không sửa tay; sửa nguồn rồi chạy lại `scan`.

## Không làm

- Không đổi `status` sang `approved` (chỉ người dùng quyết định).
- Không xoá ID để hết lỗi — dùng `Status: deprecated`.
- Không thêm dòng `Trace:` chỉ để script hết báo lỗi; nếu không có quan hệ thật, lỗ hổng là thật và cần được sửa ở tầng đúng.
