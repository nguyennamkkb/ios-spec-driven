---
name: spec-quality-gates
description: Unified quality gates for feature spec types (requirements, design, tasks). Use when creating or reviewing specs to enforce completeness, traceability, and AC coverage before approval.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Spec Quality Gates

Enforce minimum quality standards for each spec document type. Each gate is a pass/fail check, not a style preference.

---

## General Principles (All Gates)

1. **No unresolved placeholders.** Any `[Feature]`, `[Description]`, or TBD marks the spec as incomplete.
2. **Stable IDs across documents.** Use consistent identifiers (US-*, AC-*, task IDs) that chain through requirements → design → tasks.
3. **Traceability chain.** FR/UC → Requirement → AC → Design section → Task must link forward and backward.
4. **File safety.** Write only to `{{IDE_CONFIG_DIR}}specs/[feature-name]/`. Never write outside this directory.
5. **Testable language.** Reject "fast", "user-friendly", "secure". Require quantified alternatives.
6. **Source references.** Every requirement must cite FR-XXX and UC-XXX IDs from project docs.

---

## Gate: Requirements

**Output:** `{{IDE_CONFIG_DIR}}specs/[feature-name]/requirements.md`

### Core Requirements (all required, any missing = Fail)

1. **User Stories** - Every requirement has a user story (As a [role], I want [capability], so that [benefit])
2. **EARS Acceptance Criteria** - Every requirement has testable ACs using WHEN/THEN/IF/SHALL format
3. **Source Field** - Every requirement has a Source field referencing FR-XXX and UC-XXX IDs
4. **Evidence References** - Section exists citing PRD evidence data
5. **Negative/Error Handling** - At least one AC per requirement covers error or edge case behavior
6. **NFR Section** - Non-functional requirements listed with measurable targets
7. **ID Stability** - IDs follow REQ-XXX or AC-XXX.Y format consistently
8. **No Placeholders** - No [TBD], [Feature], or empty sections

### Quality Gate Decision

- **Pass**: All 8 core requirements met
- **Fail**: Any core requirement missing → list specific failures

---

## Gate: Design

**Output:** `{{IDE_CONFIG_DIR}}specs/[feature-name]/design.md`

### Core Requirements (all required, any missing = Fail)

1. **AC Coverage Summary** - Section 1 lists ALL AC-XXX.Y IDs from requirements.md
2. **Architecture Section** - Runtime boundaries, module responsibilities defined
3. **Component Interfaces** - Views/ViewModels/Services with file plan
4. **Error Handling** - Failure modes, user-visible behavior, recovery rules
5. **Feature Breakdown** - Section 7 with numbered subsections (7.1, 7.2, etc.)
6. **ACs Implemented** - Every feature section (7.X) has ACs Implemented field listing specific AC IDs
7. **Correctness Properties** - Section 9 with Validates AC column for each property
8. **Navigation and Integration** - Flow diagram or navigation table present
9. **Complete AC Coverage** - Every AC from requirements.md appears in design (Sections 1, 7, or 9)
10. **Design Ref Stability** - Section numbers (7.1, 7.2, etc.) are used consistently for task references
11. **No Placeholders** - No [TBD], [Feature], or empty sections

### AC Coverage Validation (BLOCKING)

Before approval, validate:
- Extract all AC-XXX.Y IDs from requirements.md
- Extract all AC-XXX.Y IDs from design.md (Sections 1, 7, 9)
- Every requirement AC MUST appear in design
- **If any AC is missing → BLOCK approval**

### Quality Gate Decision

- **Pass**: All 11 core requirements met + AC coverage complete
- **Fail**: Any core requirement missing or any AC uncovered → list specific failures

---

## Gate: Tasks

**Output:** `{{IDE_CONFIG_DIR}}specs/[feature-name]/tasks.md`

### Core Requirements (all required, any missing = Fail)

1. **Task Registry** - Machine-readable table with ID, Title, Type, Status, Refs AC, Refs Design, Files, Checkpoint
2. **Dependency Matrix** - Every task with dependencies listed
3. **Three Phases** - Shared (1), Feature (2), Integration (3) sections present
4. **Phase Gates** - Gate markers at end of each phase (Phase Gate 2, 3, 4)
5. **AC Traceability** - Every task references at least one AC from requirements
6. **Design Traceability** - Every task references a design section number (7.1, 7.2, etc.)
7. **Design Ref Format** - Task `Refs Design` column matches exact design section numbers
8. **Traceability Matrix** - Rows linking Task ID → AC → Design section → Property → Status
9. **Progress Table** - Section counts for Shared/Feature/Integration
10. **No Placeholders** - No [TBD], [Task], or empty sections

### Quality Gate Decision

- **Pass**: All 10 core requirements met
- **Fail**: Any core requirement missing → list specific failures

---

## Gate Invocation

When a per-spec skill invokes a quality gate:

1. Read the target spec file
2. Check all core requirements for the relevant gate
3. Report Pass/Fail with specific details:
   - **Pass**: list what was verified
   - **Fail**: list every missing requirement with details
4. For design gate: additionally run AC coverage validation
5. Return the gate result to the calling skill