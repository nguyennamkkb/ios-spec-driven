# iOS Spec-Driven Development Toolkit

> Professional iOS development workflow for Claude Code and Open Code

A complete toolkit that transforms iOS development with AI-powered automation. Instead of scattered AI conversations, you get a structured workflow from idea to production-ready code.

---

## What You Get

### 7 Specialized Skills

| Skill | Purpose |
|-------|---------|
| **dev-spec-driven** | Core workflow orchestration |
| **ios-architecture** | MVVM, Clean Architecture, SwiftUI patterns |
| **ios-components** | Reusable UI component standards |
| **ios-ui-ux** | Design patterns & accessibility |
| **ios-debug** | Error fixing & optimization |
| **mcp-xcode** | Build, test, run simulator |
| **mcp-figma** | Fetch designs, extract specs |

### 7 Workflow Agents

| Agent | Output |
|-------|--------|
| **write-spec** | `requirements.md` with user stories + EARS criteria |
| **write-design** | `design.md` with architecture + properties |
| **write-tasks** | `tasks.md` with implementation plan |
| **execute-tasks** | SwiftUI code + tests |
| **refine-spec** | Update existing specs |
| **quick-implement** | Skip specs, code directly |
| **research-prd** | PRD from research |

---

## Quick Start

### Installation

**Prerequisite**: Install [UV](https://docs.astral.sh/uv/getting-started/installation/) first

**For Claude Code:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@dev ios-spec-driven install --ide claude
```

**For OpenCode:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@dev ios-spec-driven install --ide opencode
```

**Interactive install:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@dev ios-spec-driven install
```

### Your First Feature

Just describe what you want:

```
"Create spec for user login feature"
```

Claude will guide you through:
1. **Requirements** → User stories + acceptance criteria
2. **Design** → Architecture + properties  
3. **Tasks** → Implementation plan
4. **Code** → SwiftUI implementation + tests

**Result**: Complete feature with full documentation in ~10 minutes.

---

## Workflow

### Full Spec Workflow

```
💡 Idea
  ↓
📋 write-spec → requirements.md
  ↓ [✓ User Confirms]
🎨 write-design → design.md
  ↓ [✓ User Confirms]
📝 write-tasks → tasks.md
  ↓ [✓ User Confirms]
💻 execute-tasks → Code
  ↓ [Build + Test + Commit]
✅ Done
```

### Quick Implementation (Simple Features)

For features under 4 hours:

```
"Quick implementation of dark mode toggle"
```

No spec files, direct implementation, ~2-5 minutes.

### Individual Steps

```
"Write requirements for user profile"
"Write design for user profile"  
"Write tasks for user profile"
"Implement task 3.1.2.1"
"Show me task status"
```

### Update Existing Specs

```
"Add requirement: filter by priority"
"Update design: add caching layer"
"Sync tasks for todo-list feature"
```

---

## Spec Structure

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

## Complete Traceability

Every line of code traces back:

```
US-001 (User Story)
  └── AC-001.1 (Acceptance Criteria)
      └── Design 3.1 (Architecture)
          └── Property P1 (Correctness)
              └── Task 3.1.1.2 [PBT]
                  └── LoginViewModel.swift
```

Validate traceability:
```bash
python .ideAgent/scripts/validate_traceability.py shopping-cart
```

---

## Quality Gates

Every checkpoint ensures:
- ✅ Build passes (via mcp-xcode)
- ✅ Tests pass
- ✅ Code committed to git
- ✅ User confirms to continue

---

## Property-Based Testing

Auto-generated tests with SwiftCheck:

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

**4 Property Types**:
1. **Round-trip**: `encode(decode(x)) == x`
2. **Invariant**: `condition(x) == true`
3. **Idempotent**: `f(f(x)) == f(x)`
4. **Commutative**: `f(x,y) == f(y,x)`

---

## CLI Commands

```bash
ios-spec-driven install [DIR]     # Install toolkit
ios-spec-driven status [DIR]      # Check status
ios-spec-driven uninstall [DIR]   # Uninstall
ios-spec-driven info              # Show info
```

---

## Language Support

Use any language you prefer:

```
✅ "Create spec for login feature"
✅ "Tạo spec cho tính năng đăng nhập"
✅ "Create spec cho login feature"
```

**Vietnamese examples**:
```
"Viết requirements cho giỏ hàng"
"Implement task 3.1.2.1"
"Thêm requirement: lọc theo độ ưu tiên"
"Quick implementation của dark mode toggle"
```

---

## File Structure

```
.ideAgent/
├── skills/
│   ├── dev-spec-driven/SKILL.md
│   ├── ios-architecture/SKILL.md
│   ├── ios-components/SKILL.md
│   ├── ios-ui-ux/SKILL.md
│   ├── ios-debug/SKILL.md
│   ├── mcp-xcode/SKILL.md
│   └── mcp-figma/SKILL.md
├── agents/
│   ├── write-spec.md
│   ├── write-design.md
│   ├── write-tasks.md
│   ├── execute-tasks.md
│   ├── refine-spec.md
│   ├── quick-implement.md
│   └── research-prd.md
├── specs/
│   └── [feature-name]/
│       ├── requirements.md
│       ├── design.md
│       └── tasks.md
└── scripts/
    └── validate_traceability.py
```

---

## Documentation

- **Skills**: `.ideAgent/skills/*/SKILL.md` - Detailed skill documentation
- **Agents**: `.ideAgent/agents/*.md` - Agent workflows
- **Guides**: `.ideAgent/shared/*.md` - Best practices
  - `COMPONENT_FORMAT.md` - SwiftUI component standards
  - `PBT_GUIDE.md` - Property-based testing guide

---

## License

MIT License - See [LICENSE](LICENSE)

---

**Status**: ✅ Production Ready

*Built for iOS developers using Claude Code and Open Code*