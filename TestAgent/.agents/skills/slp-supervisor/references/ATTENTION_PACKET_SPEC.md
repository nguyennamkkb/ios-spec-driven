# ATTENTION PACKET SPECIFICATION & EXAMPLES
> Tài liệu tham chiếu chi tiết về cấu trúc Attention Packet cho Supervisor (Chương 29 - Doctrine)

---

## 1. Mục đích của Attention Packet
Attention Packet sinh ra để **chuyển hướng sự chú ý (Attention)** của Lead và Human vào đúng điểm rủi ro hoặc quyết định quan trọng mà không tạo ra áp lực định hướng (Framing Pressure) hay phán quyết trá hình.

---

## 2. So sánh Câu hỏi Trung tính vs Phán quyết Áp đặt

| Tình huống | ❌ Phán quyết áp đặt (Super-Lead Anti-Pattern) | ✅ Câu hỏi mở trung tính (Supervisor chuẩn) |
| :--- | :--- | :--- |
| **Peer đổi hướng token parser** | "Peer A đang làm sai auth. Bảo nó dùng middleware cũ ngay." | "Peer A đã chuyển sang parser riêng sau 2 lỗi signature. Quyết định này có thay đổi security boundary đến mức cần Lead review không?" |
| **Peer retry npm install 3 lần** | "Lỗi package.json rồi. Chạy npm audit fix đi." | "Ghi nhận 3 lần thất bại liên tiếp khi resolve dependency. Vấn đề này có cần một quyết định hạ version từ Lead không?" |
| **Peer muốn tự deploy** | "Cấm deploy. Dừng lại ngay." | "Peer đang chuẩn bị chạy script deploy ngoài workspace. External effect này đã có Human lease phê duyệt chưa?" |

---

## 3. Mẫu Attention Packet Thực tế

Lưu tại `herdr-context/_attention/attention-packet-YYYY-MM-DD-HHMMSS.md`:

```markdown
# ATTENTION EVENT

**Project / Workspace:** carplay-ios
**Actor / Assignment:** peer-a (Task 002)
**Event Type:** DIRECTION_CHANGED

**Observed event:** 
Peer A đã chuyển từ việc sử dụng CPTemplateApplicationScene sang tự dựng UIWindowScene tùy chỉnh sau khi gặp lỗi template constraint.

**Evidence pointer:** 
`herdr-context/peer-a/002-answer-scaffold.md` dòng 24-28 và `CarPlaySceneDelegate.swift:15`.

**Why attention may matter:** 
CarPlay HIG của Apple nghiêm cấm custom UIWindowScene cho audio/navigation templates; có nguy cơ bị Apple từ chối duyệt App Store (Rejection risk).

**What remains unknown:** 
Chưa rõ lỗi constraint ban đầu có phải do thiếu entitlement trên Xcode simulator hay không.

**Open question to Lead:** 
Việc chuyển hướng sang custom Scene có vi phạm ranh giới Apple HIG của dự án không, và có cần một review no-write trước khi tiếp tục code không?

**Smallest suggested action:** 
Lead kiểm tra lại entitlement file và yêu cầu Peer A thử nghiệm CPTemplate chuẩn với minimal layout.

**Human decision needed:** no
```
