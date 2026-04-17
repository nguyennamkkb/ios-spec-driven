# iOS Spec-Driven Development Toolkit

> Professional iOS development workflow for Claude Code and Open Code

A complete toolkit that transforms iOS development with AI-powered automation. Instead of scattered AI conversations, you get a structured workflow from project documentation to production-ready code.

---

## What You Get

### 3 Core Commands

| Command | Purpose | Usage |
|---------|---------|-------|
| **/ios-project-docs** | Create full project documentation (PRD, Overview, Use Cases, FR, Wireframes, UX Flows, Roadmap) | `/ios-project-docs MyProject` |
| **/ios-spec** | Create feature specification (requirements → design → tasks) | `/ios-spec user-login` |
| **/ios-execute** | Execute implementation from approved tasks | `/ios-execute user-login` |

These three commands cover the complete workflow from project documentation → feature specification → code implementation.

---

## Installation

**Prerequisite**: Install [UV](https://docs.astral.sh/uv/getting-started/installation/) first

**For Claude Code:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@main ios-spec-driven install --ide claude
```

**For OpenCode:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@main ios-spec-driven install --ide opencode
```

**Interactive install:**
```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven-claude@main ios-spec-driven install
```

---

## Your First Project Docs

Start with project-level documentation:

```
/ios-project-docs MyAwesomeApp
```

This creates:
1. **PRD.md** → Product vision and goals
2. **Project_Overview.md** → High-level architecture
3. **Use_Cases.md** → UC-XXX user scenarios
4. **Functional_Requirements.md** → FR-XXX requirements
5. **Wireframes.md** → Screen layouts
6. **UX_Flows.md** → User navigation flows
7. **Project_Implementation_Roadmap.md** → Phased delivery plan

**Result**: Complete project foundation in ~15 minutes.

---

## Your First Feature Spec

After project docs, create feature specifications:

```
/ios-spec user-login
```

OpenCode will guide you through:
1. **Requirements** → User stories + EARS acceptance criteria
2. **Design** → Architecture + properties
3. **Tasks** → Implementation plan with traceability

**Result**: Complete spec ready for implementation in ~10 minutes.

---

## Your First Execute

Once tasks are approved, implement:

```
/ios-execute user-login
```

This will:
1. **Load Context** → Read requirements.md, design.md, tasks.md
2. **Execute Tasks** → Write SwiftUI code + unit tests
3. **Verify** → Build, test, validate acceptance criteria
4. **Commit** → Git commit with traceability notes

**Result**: Production-ready code with full test coverage.

---

## Complete Workflow

```
📱 PROJECT LEVEL
  ↓
/ios-project-docs MyApp
  ↓ [Creates: PRD, Overview, UC, FR, Wireframes, Flows, Roadmap]
  
📋 FEATURE LEVEL  
  ↓
/ios-spec user-login
  ↓ [Creates: requirements.md, design.md, tasks.md]
  
💻 IMPLEMENTATION LEVEL
  ↓
/ios-execute user-login
  ↓ [Creates: SwiftUI code + tests + commit]
  
✅ DONE
```

---

## Quick Usage

### Run entire workflow

```
/ios-project-docs MyApp
/ios-spec login
/ios-execute login
```

### Quick spec (skip detailed steps)

```
/ios-spec login --quick
```

### Update existing

```
/ios-spec login --add-requirement "support Face ID"
/ios-spec login --update-design "add biometric layer"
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
python .opencode/scripts/validate_traceability.py shopping-cart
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
✅ /ios-project-docs MyApp
✅ /ios-spec login
✅ /ios-execute checkout-flow
```

**Vietnamese examples**:
```
Tạo docs cho project MyApp
/ios-spec đăng nhập
Thêm requirement: hỗ trợ Face ID
```

---

## File Structure

For Claude Code:
```
.claude/
├── commands/
│   ├── ios-project-docs.md
│   ├── ios-spec.md
│   └── ios-execute.md
├── skills/
│   └── [34 workflow skills]
├── specs/
│   └── [project-name]/
│       └── [feature-name]/
│           ├── requirements.md
│           ├── design.md
│           └── tasks.md
└── scripts/
    └── validate_traceability.py
```

For OpenCode:
```
.opencode/
├── commands/
│   ├── ios-project-docs.md
│   ├── ios-spec.md
│   └── ios-execute.md
├── skills/
│   └── [34 workflow skills]
└── doc-templates/
    └── [15 templates]
```

---

## Documentation

- **Skills**: `.claude/skills/*/SKILL.md` or `.opencode/skills/*/SKILL.md` - Detailed skill documentation
- **Commands**: `.claude/commands/*.md` or `.opencode/commands/*.md` - Command definitions
- **Guides**: `.claude/shared/*.md` or `.opencode/shared/*.md` - Best practices
  - `COMPONENT_FORMAT.md` - SwiftUI component standards
  - `PBT_GUIDE.md` - Property-based testing guide

---

## License

MIT License - See [LICENSE](LICENSE)

---

**Status**: ✅ Production Ready

*Built for iOS developers using Claude Code and Open Code*
