<a id="readme-top"></a>

[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]

# Bộ Công Cụ Phát Triển iOS Theo Spec

[English](README.md) | Tiếng Việt

> Workflow phát triển iOS chuyên nghiệp cho Claude Code, OpenCode và Trae IDE

Bộ công cụ hoàn chỉnh giúp chuyển hóa phát triển iOS bằng tự động hóa AI. Thay vì các đoạn hội thoại AI rời rạc, bạn có một workflow có cấu trúc đi từ ý tưởng đến code production-ready.

---

## Bạn nhận được những gì

### 7 Skills chuyên biệt

| Skill | Mục đích |
|-------|----------|
| **dev-spec-driven** | Điều phối core workflow |
| **ios-architecture** | MVVM, Clean Architecture, SwiftUI patterns |
| **ios-components** | Chuẩn UI component tái sử dụng |
| **ios-ui-ux** | Design patterns và accessibility |
| **ios-debug** | Sửa lỗi và tối ưu |
| **mcp-xcode** | Build, test, chạy simulator |
| **mcp-figma** | Lấy design, trích xuất specs |

### 7 Workflow Agents

| Agent | Output |
|-------|--------|
| **write-spec** | `requirements.md` với user stories + EARS criteria |
| **write-design** | `design.md` với architecture + properties |
| **write-tasks** | `tasks.md` với plan triển khai |
| **execute-tasks** | Code SwiftUI + tests |
| **refine-spec** | Cập nhật spec đã có |
| **quick-implement** | Bỏ qua spec, code thẳng |
| **research-prd** | PRD từ nghiên cứu |

---

## Bắt đầu nhanh

### Cài đặt

**Yêu cầu**: Cài [UV](https://docs.astral.sh/uv/getting-started/installation/) trước

**Cho Claude Code:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@dev ios-spec-driven install --ide claude
```

**Cho OpenCode:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@dev ios-spec-driven install --ide opencode
```

**Cho Trae IDE:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@dev ios-spec-driven install --ide trae
```

**Cài tương tác (chọn IDE qua prompt):**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@dev ios-spec-driven install
```

### Tính năng đầu tiên

Chỉ cần mô tả thứ bạn muốn:

```
/ios-spec user-login
```

OpenCode sẽ dẫn bạn qua:
1. **Requirements** → User stories + acceptance criteria
2. **Design** → Architecture + properties
3. **Tasks** → Plan triển khai
4. **Code** → SwiftUI implementation + tests

**Kết quả**: Tính năng hoàn chỉnh kèm tài liệu đầy đủ trong ~10 phút.

---

## Workflow

### Spec workflow đầy đủ

```
💡 Ý tưởng
  ↓
📋 /ios-spec → requirements.md
  ↓ [✓ User xác nhận]
🎨 /ios-spec → design.md
  ↓ [✓ User xác nhận]
📝 /ios-spec → tasks.md
  ↓ [✓ User xác nhận]
💻 /ios-execute → Code
  ↓ [Build + Test + Commit]
✅ Xong
```

### Triển khai nhanh (tính năng đơn giản)

Cho tính năng dưới 4 giờ:

```
/ios-quick dark-mode-toggle
```

Không tạo file spec, code thẳng, ~2-5 phút.

### Bước riêng lẻ

```
/ios-spec user-profile
/ios-spec user-profile --design
/ios-spec user-profile --tasks
/ios-execute user-profile
```

### Cập nhật spec đã có

```
/ios-spec user-profile --add-requirement "filter by priority"
/ios-spec user-profile --update-design "add caching layer"
```

---

## Cấu trúc spec

### requirements.md

```markdown
# User Stories
US-001: As a user, I want to login with email...

# Acceptance Criteria (EARS format)
AC-001.1: WHEN user enters valid email
          THEN system validates format
```

### design.md

```markdown
# Architecture
- MVVM pattern
- Combine for reactive updates

# Properties
P1: Valid email always passes validation
P2: Login state persists across sessions
```

### tasks.md

```markdown
# Implementation Plan
3.1.1.1 [AC-001.1] Create LoginViewModel
3.1.1.2 [AC-001.1, P1] Add email validation [PBT]
3.1.1.3 [AC-001.1] Implement login flow
```

---

## Truy vết hoàn chỉnh

Mọi dòng code đều truy ngược được:

```
US-001 (User Story)
  └── AC-001.1 (Acceptance Criteria)
      └── Design 3.1 (Architecture)
          └── Property P1 (Correctness)
              └── Task 3.1.1.2 [PBT]
                  └── LoginViewModel.swift
```

Kiểm tra traceability:
```bash
python .ideAgent/scripts/validate_traceability.py shopping-cart
```

---

## Quality Gates

Mỗi checkpoint đảm bảo:
- ✅ Build pass (qua mcp-xcode)
- ✅ Tests pass
- ✅ Code đã commit vào git
- ✅ User xác nhận tiếp tục

---

## Property-Based Testing

Test tự sinh với SwiftCheck:

```swift
func testLoginValidation() {
    property("Valid email passes") <- forAll {
        (email: String) in
        email.contains("@") ==> {
            LoginValidator.validate(email) == true
        }
    }
}
```

**4 loại Property**:
1. **Round-trip**: `encode(decode(x)) == x`
2. **Invariant**: `condition(x) == true`
3. **Idempotent**: `f(f(x)) == f(x)`
4. **Commutative**: `f(x,y) == f(y,x)`

---

## Lệnh CLI

```bash
ios-spec-driven install [DIR]     # Cài toolkit
ios-spec-driven status [DIR]      # Kiểm tra trạng thái
ios-spec-driven uninstall [DIR]   # Gỡ cài
ios-spec-driven info              # Hiện thông tin
```

---

## Hỗ trợ ngôn ngữ

Dùng ngôn ngữ tùy thích:

```
✅ /ios-spec login
✅ Tạo spec user profile
✅ /ios-execute shopping-cart
```

**Ví dụ tiếng Việt**:
```
/ios-project-docs MyProject
Tạo spec cho giỏ hàng
/ios-execute checkout-flow
```

---

## Cấu trúc thư mục

Cho Claude Code:
```
.claude/
├── skills/
│   ├── dev-spec-driven/SKILL.md
│   ├── ios-architecture/SKILL.md
│   ├── ios-components/SKILL.md
│   ├── ios-ui-ux/SKILL.md
│   ├── ios-debug/SKILL.md
│   ├── mcp-xcode/SKILL.md
│   └── mcp-figma/SKILL.md
├── commands/
│   ├── ios-spec.md
│   ├── ios-execute.md
│   └── ios-project-docs.md
├── specs/
│   └── [feature-name]/
│       ├── requirements.md
│       ├── design.md
│       └── tasks.md
└── scripts/
    └── validate_traceability.py
```

Cho OpenCode:
```
.opencode/
├── skills/
│   └── [34 SKILL.md files]
├── commands/
│   ├── ios-spec.md
│   ├── ios-execute.md
│   └── ios-project-docs.md
└── doc-templates/
    └── [15 templates]
```

Cho Trae IDE:
```
.trae/
├── skills/
│   └── [34 SKILL.md files]
├── commands/
│   ├── ios-spec.md
│   ├── ios-execute.md
│   └── ios-project-docs.md
├── doc-templates/
│   └── [15 templates]
└── scripts/
    └── validate_traceability.py
```

---

## Tài liệu

- **Skills**: `.claude/skills/*/SKILL.md` hoặc `.opencode/skills/*/SKILL.md` hoặc `.trae/skills/*/SKILL.md` - Tài liệu skill chi tiết
- **Commands**: `.claude/commands/*.md` hoặc `.opencode/commands/*.md` hoặc `.trae/commands/*.md` - Định nghĩa command
- **Guides**: `.claude/shared/*.md` hoặc `.opencode/shared/*.md` hoặc `.trae/shared/*.md` - Best practices
  - `COMPONENT_FORMAT.md` - Chuẩn SwiftUI component
  - `PBT_GUIDE.md` - Hướng dẫn property-based testing

---

## License

MIT License - Xem [LICENSE](LICENSE)

---

**Trạng thái**: ✅ Production Ready

*Xây dựng cho lập trình viên iOS dùng Claude Code, OpenCode và Trae IDE*

<!-- MARKDOWN LINKS -->
[contributors-shield]: https://img.shields.io/github/contributors/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[contributors-url]: https://github.com/nguyennamkkb/ios-spec-driven/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[forks-url]: https://github.com/nguyennamkkb/ios-spec-driven/network/members
[stars-shield]: https://img.shields.io/github/stars/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[stars-url]: https://github.com/nguyennamkkb/ios-spec-driven/stargazers
[issues-shield]: https://img.shields.io/github/issues/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[issues-url]: https://github.com/nguyennamkkb/ios-spec-driven/issues
