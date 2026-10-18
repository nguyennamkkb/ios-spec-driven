# Splash và onboarding — kiến thức cho bước 4 (wireframe)

Đọc file này **trước khi** viết wireframe đầu tiên. Màn hình `Kind: splash` và `Kind: onboarding` có số ID nhỏ nhất nên được làm wireframe **trước tiên**, theo đúng thứ tự ID. Mọi luật của `wireframe-guide.md` vẫn áp dụng: không ASCII, không toạ độ, không px/pt, không mã màu — chỉ vùng, thứ bậc, slot, tương tác, trạng thái, thích ứng.

Nguồn chính: Apple HIG — [Launching](https://developer.apple.com/design/human-interface-guidelines/launching), [Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding) (đọc 2026-10-17).

---

## 1. Launch screen (ghi trong wireframe của màn hình đầu tiên)

Launch screen không có file wireframe riêng. Trong wireframe của màn hình mà `_inventory.md` ghi là "launch screen giống màn hình này", thêm một vùng **R0 · Launch screen** mô tả:

- **Giữ lại gì**: chỉ các phần *không đổi* của khung đầu tiên — nền (token màu), thanh điều hướng/tab nếu màn hình có. Không có chữ (không bản địa hoá được). Không logo trừ khi logo là phần cố định của màn hình này.
- **Bỏ đi gì**: mọi nội dung động (dữ liệu, chữ, số).
- **Khớp chế độ**: light/dark theo hệ thống và hướng màn hình hiện tại.
- **Chuyển tiếp**: không có "khoảnh khắc nháy" khi launch screen được thay bằng màn hình thật — nền và thanh phải trùng nhau.

## 2. Splash

Một khoảnh khắc, **một ý**:

- **Vùng**: R1 · Điểm nhấn thương hiệu — primary, duy nhất. Không nút, không chữ dài, không điều khoản.
- **Thời lượng**: mô tả bằng điều kiện, không bằng con số cứng — "kết thúc ngay khi việc chuẩn bị dữ liệu xong; nếu không có việc thật thì chỉ đủ để nhìn lướt; không bao giờ giữ người dùng chờ thêm". Nếu có việc dài, nêu hành vi khi việc chạy quá lâu (chuyển sang `S-loading` có tiến trình).
- **Chuyển động**: tham chiếu TOK motion và DD. Phải có phiên bản tĩnh khi bật **Reduce Motion**.
- **VoiceOver**: đọc tên app một lần hoặc không đọc gì; không bắt người dùng nghe hết một đoạn giới thiệu.
- **Chỉ lần đầu**: ghi rõ splash có xuất hiện khi mở lại app hay không (thường là không).

## 3. Bước onboarding — khung chung

Mỗi bước là một ý, với thứ bậc rõ:

| Vùng | Ưu tiên | Nội dung |
|---|---|---|
| Nội dung chính | primary | Một hành động làm thử, một câu hỏi, hoặc một thông điệp — không phải cả ba |
| Hành động chính | primary | Một nút đi tiếp; nhãn nói đúng điều sẽ xảy ra ("Bật nhắc nhở", không phải "Tiếp") |
| Bỏ qua | secondary | Luôn có, trừ bước mà app thật sự không chạy được nếu thiếu |
| Tiến trình | tertiary | "Bước 2/3"; ẩn nếu chỉ có 1 bước |

Slot nội dung cần giới hạn thực tế: tiêu đề ngắn (một dòng ở cỡ chữ mặc định), mô tả ≤ 2 câu. Ghi giới hạn bằng số ký tự, không bằng kích thước.

Tương tác:

- Đi tiếp bằng nút; vuốt chỉ là phụ — không để thao tác duy nhất là cử chỉ ẩn.
- Có cách quay lại bước trước (trừ khi bước trước là xin quyền đã trả lời).
- Hành động chính và bỏ qua phải luôn nhìn thấy được, kể cả ở cỡ chữ lớn nhất (nội dung cuộn, hành động không bị đẩy ra khỏi màn hình).

## 4. Theo từng kiểu bước

**Làm thử tác vụ chính** (kiểu B): dùng **cùng điều khiển** với màn hình chính (tham chiếu khối của màn hình chính) để người dùng không phải học hai lần. Ghi kết quả của lần làm thử có được lưu thật không. Điểm hấp dẫn nằm ở phản hồi khi làm xong.

**Cá nhân hoá** (kiểu C): mỗi câu hỏi có lựa chọn mặc định hoặc bỏ qua được; ghi rõ câu trả lời làm thay đổi gì ở màn hình nào. Không quá 3 câu trên một bước.

**Giải thích quyền** (kiểu D): app vẽ màn hình giải thích, **hệ thống** vẽ hộp thoại xin quyền — wireframe không mô tả hộp thoại hệ thống. Bắt buộc có các trạng thái:

- `S-default`: giải thích lợi ích cụ thể cho người dùng, hành động "bật" và "để sau".
- `S-permission`: đang chờ người dùng trả lời hộp thoại hệ thống.
- `S-success`: đã cho phép → đi tiếp.
- `S-error`: đã từ chối → **vẫn đi tiếp**, nói ngắn tính năng nào bị giới hạn và có thể bật lại trong Cài đặt. Không bao giờ là ngõ cụt.

**Tài khoản** (kiểu E): `S-loading` khi đăng nhập, `S-error` có cách thử lại, `S-offline` nếu cần mạng; đăng nhập bằng Apple là lựa chọn đầu.

## 5. Bước cuối và chuyển sang app

- Bước cuối kết thúc ở màn hình chính đầu tiên, với trạng thái phù hợp người mới (thường là `S-empty` của màn hình đó — tham chiếu WF tương ứng).
- Nếu người dùng thoát giữa chừng: ghi lần mở sau sẽ tiếp tục bước dở hay vào thẳng app (phải khớp với `_inventory.md`).

## 6. Self-check bổ sung cho wireframe splash/onboarding

- Splash: một vùng primary duy nhất, thời lượng mô tả bằng điều kiện, có bản Reduce Motion.
- Launch screen (R0) được mô tả ở wireframe của màn hình đầu tiên: không chữ, khớp nền và thanh.
- Mỗi bước onboarding một ý; hành động chính có nhãn cụ thể; bỏ qua luôn nhìn thấy.
- Bước xin quyền có đủ `S-default`, `S-permission`, `S-success`, `S-error`, và từ chối vẫn đi tiếp.
- Hành động chính và bỏ qua vẫn với tới được ở cỡ chữ lớn nhất; đi tiếp không chỉ dựa vào cử chỉ vuốt.
- VoiceOver đọc tiến trình ("Bước 2/3") và nhãn rõ cho mọi điều khiển.
