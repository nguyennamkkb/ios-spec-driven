---
name: project-docs-fr
description: Create Functional_Requirements.md with detailed system behavior specs. Use when defining features, specifying requirements, documenting system behavior.
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
skills:
  - project-docs-lifecycle
  - project-docs-contract
  - project-docs-quality-gates
  - ios-architecture
---

# Create Functional_Requirements.md

## Objective

Create `Functional_Requirements.md` at `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md`, specifying WHAT the system must do. This document bridges user needs (Use_Cases.md) to technical implementation (Design specs).

---

## Step 1: Read Context

Read both `PRD.md` and `Use_Cases.md`:

- **UC feature groups** determine FR section structure (one section per group)
- **UC count** determines FR count (each UC maps to one or more FRs)
- **MVP scope** determines priority (Must-Have UCs drive High-priority FRs)
- **App type** determines NFR categories (fitness, fintech, social, SaaS, etc.)

If either prerequisite file is missing, stop and report the gap. Never fabricate context.

---

## Step 2: Create Directory

Follow `project-docs-lifecycle` Phase 2. Ensure `{{IDE_CONFIG_DIR}}specs/[project-name]/` exists before writing.

---

## Step 3: Write Functional_Requirements.md

Reference the template structure from `doc-templates/Functional_Requirements.md` for section layout.

### ID Format

- `FR-XXX` for functional requirements
- `NFR-XXX` for non-functional requirements
- `BR-XXX.Y` for business rules
- `VR-XXX.Y` for validation rules
- `ERR-XXX.Y` for error scenarios
- `AC-XXX.Y` for acceptance criteria

Once assigned, IDs never change. New items get new IDs, no renumbering.

### Each FR Entry Must Have

Source UC, Priority, Description, Input, Processing, Output, Business Rules (BR-IDs), Validation Rules (VR-IDs), Error Handling (ERR-IDs), Acceptance Criteria (AC-IDs). All mandatory. No shortcuts.

### Non-Functional Requirements

**Core (all projects)**: Performance (app launch, API response), Security (data protection, encryption).

**Additional by app type**:
- Fitness/Health: HIPAA compliance, HealthKit integration, offline sync
- Fintech: PCI compliance, biometric auth, audit logging
- Social: Content moderation, rate limiting, media processing
- SaaS: Multi-tenancy, RBAC, API rate limits

Every NFR must be measurable. Reject "fast", "secure", "reliable". Require numbers.

### Scaling

| Project Size | Features | Sections | FR Count |
|-------------|----------|----------|----------|
| Small | < 5 | 1-2 | 3-5 |
| Medium | 5-10 | 3-4 | 10-20 |
| Large | 10+ | 5+ | 20+ |

### Sub-Spec Rule

Per `project-docs-contract` Sub-Spec Splitting: any FR section with >5 requirements must be split into a dedicated sub-spec file (e.g., `FR_auth.md`). The main file becomes an index linking to sub-specs. IDs stay globally unique across all files.

---

## Step 4: Quality Gate and Confirmation

1. Invoke `project-docs-quality-gates` with gate `gate-fr`
2. Fix any issues the gate raises
3. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Non-Negotiable Rules

- **Read PRD + UC first.** No FR creation without both prerequisites.
- **Every FR traces to a UC.** Orphan FRs fail the quality gate. Period.
- **Measurable NFRs.** Numbers, percentages, milliseconds. No vague targets.
- **No placeholders.** TBD, TODO, blank sections fail the quality gate.
- **Stable IDs.** FR-XXX, NFR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y.
- **File safety.** Write only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.
- **iOS awareness.** Reference `ios-architecture` for platform constraints (SwiftUI limits, iOS version support, device capabilities).