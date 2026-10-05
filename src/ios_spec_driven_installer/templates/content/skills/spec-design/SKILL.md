---
name: spec-design
description: Write technical design for features. Use when designing architecture, wireframes, file/folder structure, data flow, state management.
---

# Required Skills & Files

Before executing this skill, invoke these skills and read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/spec-design.md` — Design template
2. Invoke the `spec-creation-contract` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-creation-contract/SKILL.md` instead) — Spec workflow contract (stage model, traceability rules)
3. Invoke the `ios-architecture` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/ios-architecture/SKILL.md` instead) — iOS file/folder structure, MVVM
4. Invoke the `spec-quality-gates` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-quality-gates/SKILL.md` instead) — Quality gate skill

## Non-Negotiable Rules

- **AC Coverage is MANDATORY before approval.** Every AC from requirements.md MUST appear in design.
- Section 1: list ALL AC-XXX.Y IDs that this design implements.
- Section 7: each feature MUST have **ACs Implemented** field listing specific AC IDs.
- Section 9: each property MUST have **Validates AC** column referencing specific AC.
- Use `X.Y` section numbering convention (7.1, 7.2, etc.) — these become Design Ref in tasks.md.
- Every key decision MUST reference one or more ACs.
- Testing strategy MUST mention concrete test files/targets.
- MUST NOT include production code snippets in design.
- If ANY AC is missing from design → BLOCK approval with explicit list.
- Write files only under `specs/[feature-name]/`.

# Create Design

## When to Use

- `requirements.md` exists and is approved
- `spec-state.json` has `stage = approved_requirements`
- Need to define architecture, file structure, data flow, state management, test strategy

## Objective

Create `design.md` from approved requirements with explicit implementation boundaries and traceable design decisions.

## Prerequisites

- `requirements.md` exists and is valid
- `spec-state.json` has `stage = approved_requirements`
- (For iOS apps) `ios-architecture` and `ios-components` skills loaded

If prerequisites fail, stop and ask user to complete requirements approval first.

---

## Workflow

### Phase 1: Read Context

1. Read `requirements.md` to extract all AC-XXX.Y IDs
2. Read project docs for architecture context (PRD.md §7.2.1, Functional_Requirements.md)
3. Determine implementation intent:
   - Ask user: "Do you prefer logic-first, UI-first, or hybrid approach?"
   - Logic-first: start with domain models, services, then wire to UI
   - UI-first: start with screens and flows, then implement supporting logic
   - Hybrid: interleave based on feature complexity

### Phase 2: Write Design

Create `design.md` at `specs/[feature-name]/design.md`.

Reference the template structure from `doc-templates/spec-design.md` for section layout.

Set `stage = draft_design` in spec-state.json.

#### Key Rules

- **AC Coverage (MANDATORY)**:
  - Section 1: List ALL AC-XXX.Y IDs that this design implements
  - Section 7: Each feature MUST have **ACs Implemented** field listing specific AC IDs
  - Section 9: Each property MUST have **Validates AC** column referencing specific AC
  - No feature may be marked complete without AC coverage
- **Section Numbering Convention**: Use `X.Y` format (7.1, 7.2, etc.) — these become Design Ref in tasks.md
- **Traceability**: Every AC from requirements.md must appear in at least one design feature section
- No production code snippets in design
- Every key decision references one or more ACs
- Testing strategy must mention concrete test files/targets

#### iOS Implementation Depth Rules

- Prefer SwiftUI + MVVM unless requirement says otherwise
- Include component reuse plan before proposing new UI components
- Include accessibility expectations for core views (labels, dynamic type, contrast targets)
- If Figma is available, note token/component mapping expectations for execution phase
- Reference `ios-architecture` skill for file/folder structure conventions
- Reference `ios-components` skill for reusable component patterns

### Phase 3: AC Coverage Validation

**BEFORE showing approval prompt, validate AC coverage:**

1. Read `requirements.md` and extract ALL AC-XXX.Y IDs
2. Read `design.md` and extract ALL AC-XXX.Y IDs from:
   - Section 1: AC Coverage Summary
   - Section 7: **ACs Implemented** fields
   - Section 9: **Validates AC** column
3. Compare: Every AC from requirements MUST appear in design
4. If any AC is missing → **BLOCK approval** with error

```text
AC Coverage Check:
- Requirements ACs: [list from requirements.md]
- Design ACs: [list from design.md]
- Missing ACs: [list any missing]
```

If coverage is incomplete:
```text
❌ Cannot approve design - missing AC coverage:
- [AC-XXX.Y from requirements] is NOT referenced in design
Fix required: Add [AC-XXX.Y] to Feature [7.X] section
```

### Phase 4: Quality Gate and Confirmation

1. Run the design quality gate: invoke `spec-quality-gates` with gate `gate-design`
2. Fix any issues the gate raises
3. Present delivery summary to user:

```text
✅ Created: specs/[feature-name]/design.md

Design summary:
- Architecture decisions: X
- Components: Y
- AC Coverage: [complete/incomplete]
- Feature sections: Z

AC Coverage Check:
- Requirements ACs: [list]
- Design ACs: [list]
- Missing ACs: [none or list]

Does the design look good?

1. ✅ Approve and continue to tasks (only if AC coverage complete)
2. ✏️ Request changes
3. ⏸️ Stop here
```

- **Approve**: set `stage = approved_design` in spec-state.json
- **Approve but AC incomplete**: BLOCK — require fixes first
- **Modify**: revise design, keep `stage = draft_design`, re-run gate

---

## Quality Gates

| Gate | Skill | Pass Criteria |
|------|-------|---------------|
| `gate-design` | `spec-quality-gates` | AC Coverage = 100% of requirements ACs (Section 1 + Section 7 ACs Implemented + Section 9 Validates AC); section numbering X.Y format; test strategy with concrete files; no code snippets |

---

## Error Handling

- **Missing requirements.md or stage ≠ approved_requirements**: stop. Direct user to complete requirements.
- **AC Coverage incomplete**: BLOCK. List missing ACs explicitly. Do not present approval prompt.
- **Gate failure**: revise, re-run gate.
- **User pauses at confirm**: keep `stage = draft_design`, end session cleanly. Do NOT mark approved.

---

## Output Contract

- File: `specs/[feature-name]/design.md`
- File: `specs/[feature-name]/spec-state.json` (updated: `stage = draft_design` on start, `approved_design` on user approval with full AC coverage)
- Sections per template: 1 (AC Coverage Summary), 7 (Feature sections with ACs Implemented), 9 (Properties with Validates AC)
- IDs: X.Y section numbers (used as Design Ref in tasks.md)
