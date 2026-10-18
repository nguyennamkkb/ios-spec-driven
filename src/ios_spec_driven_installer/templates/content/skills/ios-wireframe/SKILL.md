---
name: ios-wireframe
description: Bước 4/7 của bộ spec iOS SwiftUI — viết wireframe NGỮ NGHĨA cho từng màn hình (spec/04-wireframes/WF-SCR-NN.md) mô tả vùng, thứ bậc, slot nội dung, tương tác, trạng thái và ràng buộc thích ứng bằng ID token/nguyên tắc, tuyệt đối không vẽ ASCII, không toạ độ, không mã màu, để agent vẽ UI giữ trọn khả năng sáng tạo; luôn làm splash + onboarding (và launch screen) trước tiên. Dùng khi người dùng muốn wireframe, mô tả bố cục, layout spec, wireframe màn hình onboarding hay splash, hoặc gọi /ios-wireframe.
---

# ios-wireframe — Wireframe ngữ nghĩa

Vị trí trong chuỗi: **bước 4/7** · Đọc `02-design-direction.md`, `03-screens/` · Ghi ra `spec/04-wireframes/` · Bước sau: `ios-flow`.

## Vì sao wireframe ở đây không được vẽ

Agent vẽ UI (người hoặc AI) làm tốt nhất khi biết **ý đồ và ràng buộc**, và làm tệ nhất khi bị đưa một bản phác thô để sao chép. Một khung ASCII hay một danh sách toạ độ sẽ bị chép nguyên văn — kể cả những chỗ người viết chỉ vẽ tạm. Vì vậy wireframe ở đây mô tả **cái gì quan trọng hơn cái gì, vì sao, và phải chịu được những điều kiện nào**, rồi để việc dàn trang cụ thể cho bước vẽ. Script sẽ báo lỗi nếu thấy mã màu, px/pt, toạ độ hoặc ký tự vẽ khung.

## Trước khi bắt đầu

1. `SKILL_DIR` = thư mục chứa file này. Đọc `SKILL_DIR/references/spec-conventions.md`, **`SKILL_DIR/references/wireframe-guide.md`** (định dạng, danh sách cấm, ví dụ tốt/tồi) và **`SKILL_DIR/references/onboarding-wireframes.md`** (launch screen, splash, các bước onboarding).
2. Gate: `python3 SKILL_DIR/scripts/trace.py gate 02-design-direction 03-screens`. Chưa `approved` → dừng, báo file chặn.
3. Đọc danh sách DD và TOK (chỉ tên và vai trò) trong `02-design-direction.md`, và mục **Splash và onboarding** trong `03-screens/_inventory.md` (kiểu onboarding, launch screen giống màn hình nào).

## Quy trình — từng màn hình một

Với mỗi `SCR-NN` đã approved, theo thứ tự ID. **Trước mỗi màn hình, đọc lại mục "Danh sách cấm" trong `wireframe-guide.md`.**

**Splash và onboarding đi trước.** Các màn hình `Kind: splash` / `Kind: onboarding` mang số nhỏ nhất, nên thứ tự ID tự đưa chúng lên đầu. Với các màn hình này, áp dụng thêm `onboarding-wireframes.md`. Màn hình mà launch screen phải giống có thêm vùng `R0 · Launch screen` (vùng duy nhất được phép không chứa khối `SCR.B`). Viết xong toàn bộ phần splash + onboarding thì trình bày cho người dùng xem trước, rồi mới làm màn hình chính — đây là chỗ dễ lệch phong cách nhất.

1. Chạy `trace.py context SCR-NN`, đọc file màn hình đó (mục tiêu, khối, phương án đã chọn).
2. Copy `SKILL_DIR/assets/WF.template.md` thành `spec/04-wireframes/WF-SCR-NN.md`. Trace tới `SCR-NN` và các `DD` chi phối màn hình.
3. **Vùng bố cục**: chia màn hình thành các vùng có tên (R1, R2…). Mỗi vùng: vai trò, khối `SCR-NN.Bxx` nó chứa, mức ưu tiên thị giác (`primary` / `secondary` / `tertiary`), quan hệ với vùng khác ("R2 phải nhìn thấy mà không cuộn khi R1 đang thu gọn"). Mỗi khối của màn hình phải nằm trong đúng một vùng; không thêm phần tử không thuộc khối nào.
4. **Slot nội dung**: mỗi mảnh nội dung: loại (văn bản, số, biểu tượng, ảnh, điều khiển), nguồn dữ liệu, độ dài/khoảng giá trị thực tế, token chữ/màu theo ID, hành vi khi tràn.
5. **Tương tác**: mỗi điều khiển: cử chỉ, kết quả, phản hồi (TOK haptic/motion), ý đồ ("chạm một lần là lưu, vì DD-01").
6. **Trạng thái**: viết các `WF-SCR-NN.S-<state>` cần thiết trong danh sách cho phép (`default`, `empty`, `loading`, `error`, `success`, `offline`, `permission`). Mỗi trạng thái: vùng nào đổi, nội dung gì thay thế, người dùng làm gì tiếp.
7. **Thích ứng**: cỡ Dynamic Type lớn nhất, màn hình nhỏ nhất hỗ trợ, dark mode, thứ tự đọc VoiceOver (theo tên vùng/slot), Reduce Motion.

## Self-check (mỗi file)

- Trace tới đúng `SCR-NN` và ít nhất một DD.
- (Splash/onboarding) Đạt các tiêu chí ở mục 6 của `onboarding-wireframes.md`; màn hình đầu tiên có vùng R0 · Launch screen.
- Mọi khối `SCR-NN.Bxx` có mặt trong đúng một vùng; không có phần tử ngoài khối.
- Mọi vùng có mức ưu tiên thị giác và lý do.
- Màu, chữ, spacing, motion, haptic chỉ được gọi bằng ID `TOK`.
- Có trạng thái `default` và mọi trạng thái mà trường hợp biên của màn hình yêu cầu.
- Có mục thích ứng đủ: Dynamic Type, màn hình nhỏ, dark mode, VoiceOver, Reduce Motion.
- Không có ASCII, toạ độ, px/pt, mã màu, hay "giống app X".

## Kết thúc bước (gate)

1. Mọi file `status: review`. Chạy `trace.py scan`; lỗi `[wireframe-cấm]` phải sửa hết. Cảnh báo `DD/TOK chưa được wireframe nào dùng` cần xem: token không ai dùng có thể là thừa, hoặc màn hình đang bỏ sót nguyên tắc.
2. Trình bày: bảng (WF, số vùng, số trạng thái, DD chi phối), các quyết định thứ bậc đáng bàn, câu hỏi mở.
3. Dừng chờ duyệt. Bước sau: `ios-flow`.

## Bẫy thường gặp

- **Vẽ lén**: dùng `|`, `+---+`, `[ Nút ]` trong khối code để "minh hoạ". Không minh hoạ — mô tả.
- **Quá mơ hồ**: "khu vực nội dung chính hiển thị thông tin". Slot phải có dữ liệu thật và giới hạn thật.
- **Thêm phần tử**: nút, banner, thẻ quảng cáo không có trong khối nào → ghi CR nếu cần.
- **Lặp lại file màn hình**: không chép mục tiêu, phương án; chỉ tham chiếu ID và thêm thông tin bố cục.
- **Quên trạng thái**: màn hình có danh sách thì gần như luôn cần `empty` và `loading`.
- **Bước xin quyền thành ngõ cụt**: người dùng từ chối mà không đi tiếp được. Từ chối luôn phải có đường đi tiếp.
- **Launch screen thành splash**: chèn logo và câu chào vào launch screen. Launch screen chỉ giữ phần không đổi của màn hình đầu tiên.
