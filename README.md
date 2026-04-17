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
