# iOS Spec-Driven Development Toolkit

> Workflow phát triển iOS chuyên nghiệp cho Claude Code và Open Code

Bộ công cụ hoàn chỉnh biến đổi quy trình phát triển iOS với tự động hóa AI. Thay vì các cuộc trò chuyện AI rời rạc, bạn có một workflow có cấu trúc từ tài liệu dự án đến code production-ready.

---

## Bạn Nhận Được Gì

### 3 Lệnh Cốt Lõi

| Lệnh | Mục Đích | Cách Dùng |
|---------|---------|-------|
| **/ios-project-docs** | Tạo tài liệu dự án đầy đủ (PRD, Overview, Use Cases, FR, Wireframes, UX Flows, Roadmap) | `/ios-project-docs MyProject` |
| **/ios-spec** | Tạo đặc tả tính năng (requirements → design → tasks) | `/ios-spec user-login` |
| **/ios-execute** | Thực thi implementation từ tasks đã phê duyệt | `/ios-execute user-login` |

Ba lệnh này bao phủ toàn bộ workflow từ tài liệu dự án → đặc tả tính năng → triển khai code.

---

## Cài Đặt

**Yêu cầu**: Cài [UV](https://docs.astral.sh/uv/getting-started/installation/) trước

**Cho Claude Code:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@main ios-spec-driven install --ide claude
```

**Cho OpenCode:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@main ios-spec-driven install --ide opencode
```

**Cài đặt tương tác:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@main ios-spec-driven install
```

---

## Project Docs Đầu Tiên Của Bạn

Bắt đầu với tài liệu cấp dự án:

```
/ios-project-docs MyAwesomeApp
```

Tạo ra:
1. **PRD.md** → Tầm nhìn và mục tiêu sản phẩm
2. **Project_Overview.md** → Kiến trúc high-level
3. **Use_Cases.md** → Kịch bản người dùng UC-XXX
4. **Functional_Requirements.md** → Yêu cầu chức năng FR-XXX
5. **Wireframes.md** → Layout màn hình
6. **UX_Flows.md** → Luồng điều hướng người dùng
7. **Project_Implementation_Roadmap.md** → Kế hoạch giao hàng theo giai đoạn

**Kết quả**: Nền tảng dự án hoàn chỉnh trong ~15 phút.

---

## Feature Spec Đầu Tiên Của Bạn

Sau tài liệu dự án, tạo đặc tả tính năng:

```
/ios-spec user-login
```

OpenCode sẽ hướng dẫn bạn qua:
1. **Requirements** → User stories + tiêu chí chấp nhận EARS
2. **Design** → Architecture + properties
3. **Tasks** → Kế hoạch implementation với traceability

**Kết quả**: Đặc tả hoàn chỉnh sẵn sàng triển khai trong ~10 phút.

---

## Execute Đầu Tiên Của Bạn

Khi tasks được phê duyệt, triển khai:

```
/ios-execute user-login
```

Sẽ thực hiện:
1. **Load Context** → Đọc requirements.md, design.md, tasks.md
2. **Execute Tasks** → Viết SwiftUI code + unit tests
3. **Verify** → Build, test, validate tiêu chí chấp nhận
4. **Commit** → Git commit với traceability notes

**Kết quả**: Code production-ready với test coverage đầy đủ.

---

## Workflow Hoàn Chỉnh

```
📱 CẤP DỰ ÁN
  ↓
/ios-project-docs MyApp
  ↓ [Tạo: PRD, Overview, UC, FR, Wireframes, Flows, Roadmap]
  
📋 CẤP TÍNH NĂNG  
  ↓
/ios-spec user-login
  ↓ [Tạo: requirements.md, design.md, tasks.md]
  
💻 CẤP IMPLEMENTATION
  ↓
/ios-execute user-login
  ↓ [Tạo: SwiftUI code + tests + commit]
  
✅ HOÀN THÀNH
```
