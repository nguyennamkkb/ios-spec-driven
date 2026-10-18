# Splash và onboarding — kiến thức cho bước 3 (màn hình)

Đọc file này **trước khi** lập danh mục màn hình. Splash và onboarding được xử lý **đầu tiên**: lên danh mục trước, đánh số trước, viết file trước. Lý do: đây là trải nghiệm đầu tiên của mọi người dùng mới, nó quyết định thời điểm xin quyền và dữ liệu cá nhân hoá mà các màn hình chính sẽ dùng. Làm sau cùng thì thường thành phần "dán thêm" và mâu thuẫn với màn hình chính.

Nguồn chính: Apple HIG — [Launching](https://developer.apple.com/design/human-interface-guidelines/launching), [Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding) (đọc 2026-10-17).

---

## 1. Ba thứ khác nhau, đừng gộp

| Thứ | Là gì | Có phải SCR không |
|---|---|---|
| **Launch screen** | Ảnh tĩnh hệ thống hiện ngay khi mở app, rồi được thay bằng màn hình đầu tiên. Chỉ để app *có vẻ* mở nhanh. | **Không.** Ghi một dòng trong `_inventory.md`: launch screen giống màn hình đầu tiên nào |
| **Splash** | Một hình ảnh/khoảnh khắc thương hiệu ngắn, *sau khi* app đã mở xong. Tuỳ chọn. | Có, `Kind: splash`, tối đa 1 |
| **Onboarding** | Chuỗi bước ngắn giúp người mới bắt đầu nhanh. Tuỳ chọn. | Có, `Kind: onboarding`, mỗi bước một SCR |

Quy tắc của Apple cần giữ:

- **Launch screen gần như giống hệt màn hình đầu tiên**, không có chữ (không bản địa hoá được), không logo hay quảng cáo trừ khi đó là phần cố định của màn hình đầu tiên. Nó không phải splash.
- **Splash, nếu có, đặt ở đầu luồng onboarding**; không có onboarding thì hiện ngay sau khi mở xong. Chỉ hiện đủ lâu để nhìn lướt, không được cảm giác như bắt chờ.
- **Onboarding diễn ra sau khi launch xong**, phải nhanh, dễ chịu và **có thể bỏ qua**.
- **Người dùng quay lại** không thấy lại splash/onboarding: app khôi phục đúng chỗ họ đang dở.

## 2. Có cần splash không?

Mặc định là **không**. Chỉ thêm khi trả lời "có" cho ít nhất một câu và ghi lý do trace được:

- Có việc thật phải làm lúc mở lần đầu (chuẩn bị dữ liệu, migrate) và cần một khoảnh khắc che đi? → splash chỉ kéo dài bằng thời gian việc đó, không thêm thời gian giả.
- DD có nguyên tắc về cảm xúc thương hiệu mà khoảnh khắc mở đầu thể hiện tốt nhất? → splash chỉ ở lần mở đầu tiên.

Splash không bao giờ: chặn người dùng quay lại, hiện mỗi lần mở app, chứa điều khoản/quảng cáo.

## 3. Chọn kiểu onboarding

Chọn **ít nhất có thể**. Tốt nhất là người dùng hiểu app bằng cách dùng nó.

| Kiểu | Dùng khi | Bước điển hình |
|---|---|---|
| **A. Không có onboarding + tip ngữ cảnh** | Tác vụ chính tự giải thích | 0 SCR onboarding; tip là khối trên màn hình chính (TipKit) |
| **B. Làm thử tác vụ chính** | Giá trị nằm ở một hành động (ví dụ: ghi cảm xúc lần đầu) | 1–2 SCR: làm thật trên dữ liệu thật hoặc an toàn |
| **C. Cá nhân hoá ngắn** | Câu trả lời **thay đổi thật** trải nghiệm | 1 SCR, 1–3 câu hỏi, có mặc định, bỏ qua được |
| **D. Giải thích quyền trước** | App **không hoạt động được** khi thiếu quyền (thông báo nhắc check-in, HealthKit…) | 1 SCR mỗi nhóm quyền; còn lại xin quyền khi người dùng chạm tới tính năng |
| **E. Tài khoản** | PRD bắt buộc có tài khoản trước khi dùng | Trì hoãn tối đa; ưu tiên Sign in with Apple |

Gộp kiểu được (ví dụ B + D), nhưng tổng **không quá 3–5 bước**. Hơn thế phải có lý do trace được và người dùng duyệt.

Không đưa vào onboarding: điều khoản/giấy phép (để App Store hiển thị), cách dùng iOS hay thiết bị, cài đặt không thiết yếu (đặt mặc định hợp lý), xin đánh giá hay mua hàng (để sau khi người dùng đã trải nghiệm).

## 4. Đánh số và danh mục

Trong `_inventory.md`, mục **Splash và onboarding** đứng đầu:

- `SCR-01` là splash (nếu có), tiếp theo là các bước onboarding theo thứ tự hiện, **sau đó** mới tới các màn hình chính.
- Mỗi SCR splash/onboarding có field `Kind: splash` hoặc `Kind: onboarding`. Script kiểm tra số của chúng phải nhỏ hơn mọi màn hình chính.
- Ghi dòng **Launch screen**: giống màn hình đầu tiên nào (với người mới: splash hoặc bước onboarding đầu tiên; với người quay lại: màn hình được khôi phục). Hai trường hợp này có thể khác nhau — nói rõ cách xử lý.
- Ghi dòng **Người dùng quay lại**: bỏ qua splash/onboarding, khôi phục trạng thái thế nào; onboarding/tutorial có thể mở lại ở đâu (thường là Cài đặt hoặc Trợ giúp).

## 5. Trace của màn hình splash/onboarding

- `Trace:` tới `F` mà bước đó giới thiệu hoặc phục vụ (ví dụ bước "làm thử" trace F check-in), hoặc tới `NFR` (quyền riêng tư, quyền hệ thống, hiệu năng mở app).
- PRD không có F/NFR nào để trace (ví dụ muốn cá nhân hoá nhưng PRD không có tính năng dùng dữ liệu đó) → ghi **CR**, không tự thêm. Đây là dấu hiệu bước đó không cần thiết.

## 6. Viết file màn hình onboarding

Dùng template SCR như mọi màn hình, thêm các ý sau:

- **Mục tiêu**: một điều người dùng *làm được* hoặc *quyết định* sau bước này, không phải "biết về app". Chỉ số: tỷ lệ hoàn thành bước, thời gian, tỷ lệ bỏ qua.
- **Khối chức năng**: mỗi bước **một ý**. Thường có: khối nội dung chính (tương tác hoặc thông điệp), khối hành động chính, khối bỏ qua. Khối thuần hiển thị → `Static: true`.
- **Phương án triển khai**: so sánh ít nhất 2 cách cho bước quan trọng nhất, ví dụ "trang giới thiệu 3 slide" với "làm thử ngay tác vụ chính" — đánh giá bằng thời gian tới giá trị đầu tiên và DD.
- **Trường hợp biên**: bỏ qua giữa chừng; từ chối quyền (app vẫn đi tiếp được, chỉ giảm tính năng); mất mạng ở bước tài khoản; mở app lần hai khi chưa xong onboarding (tiếp tục bước dở hay bắt đầu lại); cỡ chữ lớn nhất làm nội dung dài hơn màn hình.
- **Điểm hấp dẫn**: thường nằm ở khoảnh khắc người dùng hoàn thành hành động đầu tiên, không phải ở hình minh hoạ.

## 7. Ghi chú cho các bước sau (chỉ tham chiếu, không viết thay)

- Bước 4 (wireframe): splash/onboarding cũng được làm wireframe trước tiên.
- Bước 5 (flow): cần cạnh `ENTRY:first-launch` → splash/bước onboarding đầu, và `ENTRY:launch` → màn hình khôi phục.
- Bước 6 (logic): cờ "đã hoàn thành onboarding", lưu lựa chọn cá nhân hoá, xử lý kết quả xin quyền.
