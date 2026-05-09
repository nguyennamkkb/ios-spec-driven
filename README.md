# iOS Spec-Driven Development Toolkit

> Professional iOS development workflow for Claude Code, OpenCode, and Trae IDE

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

**For Trae IDE:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@dev ios-spec-driven install --ide trae
```

**Interactive install:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@dev ios-spec-driven install
```

### Your First Feature

Just describe what you want:

```
/ios-spec user-login
```

OpenCode will guide you through:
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
📋 /ios-spec → requirements.md
  ↓ [✓ User Confirms]
🎨 /ios-spec → design.md
  ↓ [✓ User Confirms]
📝 /ios-spec → tasks.md
  ↓ [✓ User Confirms]
💻 /ios-execute → Code
  ↓ [Build + Test + Commit]
✅ Done
```

### Quick Implementation (Simple Features)

For features under 4 hours:

```
/ios-quick dark-mode-toggle
```

No spec files, direct implementation, ~2-5 minutes.

### Individual Steps

```
/ios-spec user-profile
/ios-spec user-profile --design
/ios-spec user-profile --tasks
/ios-execute user-profile
```

### Update Existing Specs

```
/ios-spec user-profile --add-requirement "filter by priority"
/ios-spec user-profile --update-design "add caching layer"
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
✅ /ios-spec login
✅ Tạo spec user profile
✅ /ios-execute shopping-cart
```

**Vietnamese examples**:
```
/ios-project-docs MyProject
Tạo spec cho giỏ hàng
/ios-execute checkout-flow
```

---

## File Structure

For Claude Code:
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

For OpenCode:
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

For Trae IDE:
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

## Documentation

- **Skills**: `.claude/skills/*/SKILL.md` or `.opencode/skills/*/SKILL.md` or `.trae/skills/*/SKILL.md` - Detailed skill documentation
- **Commands**: `.claude/commands/*.md` or `.opencode/commands/*.md` or `.trae/commands/*.md` - Command definitions
- **Guides**: `.claude/shared/*.md` or `.opencode/shared/*.md` or `.trae/shared/*.md` - Best practices
  - `COMPONENT_FORMAT.md` - SwiftUI component standards
  - `PBT_GUIDE.md` - Property-based testing guide

---

## License

MIT License - See [LICENSE](LICENSE)

---

**Status**: ✅ Production Ready

*Built for iOS developers using Claude Code, OpenCode, and Trae IDE*