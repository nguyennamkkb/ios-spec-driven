---
name: project-docs-fr
description: Create Functional_Requirements.md with detailed system behavior specs. Use when defining features, specifying requirements, documenting system behavior.
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` — Functional Requirements template
2. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle (dir setup, file safety, user confirmation)
3. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (sub-spec splitting rule)
4. `{{IDE_CONFIG_DIR}}skills/project-docs-quality-gates/SKILL.md` — Quality gate skill
5. `{{IDE_CONFIG_DIR}}skills/ios-architecture/SKILL.md` — iOS platform constraints (when iOS)
6. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` — PRD (REQUIRED; stop if missing)
7. `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` — Use Cases (REQUIRED; stop if missing)
8. `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md` — Project Overview (REQUIRED; stop if missing — provides architecture context: tech stack, design system, platform constraints)

## Non-Negotiable Rules

- **Read PRD + Overview + UC first.** No FR creation without all three prerequisites. Overview provides architecture context (tech stack, design system, platform constraints) needed for NFR design.
- **Every FR traces to a UC.** Orphan FRs fail the quality gate. Period.
- **Derive, don't invent.** Every FR field must come from a specific UC field (see Step 2 protocol). No FR content without UC source.
- **Carry forward ACs verbatim.** Do not rewrite UC acceptance criteria. If untestable, flag — don't fix silently.
- **Measurable NFRs.** Numbers, percentages, milliseconds. No vague targets.
- **No placeholders.** TBD, TODO, blank sections fail the quality gate.
- **Stable IDs.** FR-XXX, NFR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y.
- **File safety.** Write only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.
- **iOS awareness.** Reference `ios-architecture` for platform constraints (SwiftUI limits, iOS version support, device capabilities).
- **FR count ≥ UC count.** Each UC produces at least one FR. Complex UCs produce multiple FRs.
- **Context-dependent behaviors derived from UC Context Variations.** Every High-priority UC's context variations must become rows in FR §2 ter.
- **Component behaviors derived from UC Feature Expression Matrix.** Every multi-screen UC expression must become rows in FR §2 bis.

# Create Functional_Requirements.md

## When to Use

- PRD and Use_Cases.md are approved
- Need to specify WHAT the system must do (system behavior, not implementation)
- This document bridges user needs (Use_Cases.md) to technical implementation (Design specs)

## Objective

Create `Functional_Requirements.md` at `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md`, specifying WHAT the system must do. This document bridges user needs (Use_Cases.md) to technical implementation (Design specs).

Every FR must trace to a UC. Every UC must be covered by at least one FR. This is the central traceability contract — broken traces fail the quality gate.

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` exists and is approved
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` exists and is approved (split-by-domain format v2.0+: master index + `use-cases/` folder)
- (For iOS apps) `ios-architecture` skill loaded for platform constraints

## Reading the Use Cases (split v2.0+ format)

The Use Cases are split per feature domain. To find what you need for one FR:

1. Read `Use_Cases.md` §1 Project Meta + §3 Domain Map (lightweight context).
2. For each FR source UC: read **only** the owning `use-cases/0N-[slug].md` file's §B Use Cases (UC main flow + alternative flows + acceptance criteria).
3. For state-variation behaviors: read the same domain file's §C Screen-Context.
4. For task-flow recovery paths: read the same domain file's §D.
5. Cache `use-cases/_actions-catalog.md` once per session — used for reaction specifications in §2 bis Component Behavior Matrix.
6. Use `use-cases/_screen-uc-coverage.md §2 Screen → UC Coverage` for the canonical screen↔UC mapping.

**DO NOT** load every `0N-*.md` file. **DO NOT** assume a single Use_Cases.md with all sections in one file — the split-by-domain format is the only structure used.

---

## Workflow

### Step 1: Read Context

1. Read `Project_Overview.md` for architecture context (tech stack, design system, platform constraints). Required for NFR design.
2. Read `PRD.md` and `Use_Cases.md` (split v2.0+ format). Then map UC sections to FR sections explicitly:

#### 1.1 UC → FR Source Mapping (split v2.0+ format)

Use the **selective-read protocol** above: for each UC, read only its owning `use-cases/0N-[slug].md` file.

| From `use-cases/0N-[slug].md` | Extract | Becomes in FR |
|---|---|---|
| **§B Use Cases** — each UC entry | UC ID, actor, goal, main flow, alternative flows, acceptance criteria (AC-IDs) | FR-XXX Description, Input, Processing, Output, Error Handling. One FR per UC minimum. |
| **§B per-UC: Preconditions** | Conditions that must be true before UC executes | FR Business Rules (BR-XXX.Y) — conditions enforced by system |
| **§B per-UC: Main Flow steps** (table 7-col with reaction cites) | Step-by-step user+system interaction | FR Processing steps (1:1 mapping from UC flow steps) |
| **§B per-UC: Alternative Flows (AF-XXX.Y)** (each as subsection, cites catalog §X.Y) | Error scenarios, alternative paths | FR Error Handling (ERR-XXX.Y) — each AF becomes one error scenario |
| **§B per-UC: Acceptance Criteria (AC-XXX.Y)** | Testable conditions | FR Acceptance Criteria — carry forward verbatim, do not rewrite |
| **§B per-UC: State Variations** (first-time/returning/power/offline/error) | How behavior changes per user state | FR §2 ter Context-Dependent Behaviors — one row per context variation |
| **§C Screen-Context Use Cases** (per-screen, with secondary actions across 4 layers + Content Zones A-D + Entry/Exit) | Per-screen: entry/exit, primary action, state variations | FR Input/Output: entry screen = input context, exit screen = output destination. State variations → Error Handling |
| **§D Task Flows** | Cross-screen journeys with decision points and recovery paths (cite §5 recovery patterns) | FR Error Handling + Validation Rules — each decision point with recovery becomes ERR or VR |
| **§E Sub-Flows** (cite §3 haptic + §4 visual + §5 recovery) | Within-screen micro-interactions | FR Processing detail — sub-flow steps refine main flow steps |
| **`use-cases/_screen-uc-coverage.md §3 Screen-Intent Summary`** | Quick screen metadata | Validate FR scope per screen |
| **`use-cases/_actions-catalog.md`** | Canonical reaction vocabulary | FR §2 bis Component Behavior Matrix references reactions by §X.Y |
| **PRD §5 MVP scope** | Priority (P0/P1/P2) | FR Priority field |
| **PRD §7 Technical Specs** | Platform, architecture, third-party services | NFR §3 — performance targets, security requirements, platform constraints |

#### 1.1.bis Feature Expression Matrix location

In the split-by-domain format, multi-screen UC expressions live in each domain file's §B Alternative Flows and §C Screen-Context secondary actions by Layer. The FR §2 bis Component Behavior Matrix is built from these per-domain entries (one row per multi-screen UC expression).

#### 1.2 Coverage Verification (BEFORE writing a single FR)

Before writing, verify coverage by creating a checklist:

```
UC-XXX → FR-XXX (will write)   [from use-cases/0N-[slug].md §B]
UC-XXX → FR-XXX (will write)   [from use-cases/0N-[slug].md §B]
...
Total UCs across all use-cases/0N-*.md §B files: [N]
Total FRs planned: [M] — must be ≥ N (each UC → ≥1 FR)
```

If any UC has no planned FR, go back to the owning domain file's §B and extract what the system must do. Complex UCs (many steps, many alternative flows) should produce 2-3 FRs each.

### Step 2: Derive FR Content from UC (Field-by-Field Protocol)

For each UC, derive the FR using this exact protocol. Do not invent content — extract from UC.

#### FR Description
**Source**: UC goal + UC name
**Format**: "System shall [UC goal from 'I want to...' statement]"

#### FR Priority
**Source**: UC Priority field (High = P0, Medium = P1, Low = P2)
**Do not override**: If UC says High, FR says High. Priority changes require upstream UC change.

#### FR Input
**Source**: UC Preconditions + UC Entry Point
**Format**: List each precondition as a required input. Include data type and constraints if specified in UC.

#### FR Processing
**Source**: UC Main Flow steps (all steps, 1:1)
**Rule**: Each UC main flow step becomes one Processing step. Do not merge steps. Do not add steps not in the UC.
**Refinement**: If UC §5 bis Sub-Flows exist for this UC's primary screen, incorporate sub-flow detail into the relevant processing step.

#### FR Output
**Source**: UC Postconditions + UC Exit Point
**Format**: List expected system state after completion. Reference the exit screen (WF-XXX).

#### FR Business Rules (BR-XXX.Y)
**Source**: UC Preconditions + UC Acceptance Criteria that reference system constraints
**Derivation**: Each precondition that the SYSTEM must enforce (not user action) becomes a BR. Example: "User must be logged in" → BR-XXX.1: Authentication required.

#### FR Validation Rules (VR-XXX.Y)
**Source**: UC Acceptance Criteria that reference data validation
**Derivation**: Each AC about input format, range, or required fields. Example: "WHEN email is entered THEN format is validated" → VR-XXX.1: Email format validation.

#### FR Error Handling (ERR-XXX.Y)
**Source**: UC Alternative Flows (AF-XXX.Y)
**Derivation**: Each AF becomes one ERR entry. Include: error condition (from AF trigger), error message (from AF description), recovery action (from AF system behavior).
**Also source from**: §5 Task Flow Recovery Paths — every recovery path adds context to error handling.

#### FR Acceptance Criteria (AC-XXX.Y)
**Source**: UC Acceptance Criteria
**Rule**: Carry forward verbatim. Do not rewrite. Do not add. If the UC AC is testable, use it. If it is not testable, flag it and ask user to refine the UC first.

### Step 3: Build FR §2 bis — Component Behavior Matrix

**Source**: Each `use-cases/0N-[slug].md` §B Alternative Flows + §C Screen-Context secondary actions by Layer (the multi-screen UC expressions live here in v2.0+ format, not in a centralized §2 bis)

For each row where a UC is expressed on multiple screens:

1. Create one row in the FR Component Behavior Matrix
2. Map UC Expression Type → FR Component (e.g., "Full CTA" → BtnPrimary, "Swipe Action" → SwipeAction)
3. Document what changes per screen: component used, input required, validation rules applied, output behavior
4. Cite the reaction from `_actions-catalog.md §X.Y` (e.g., "uses `[Toast §2.1]` for non-blocking confirmation")

**Rule**: Only create FR Component Behavior rows for UCs that appear on ≥2 screens. Single-screen UCs skip this section.

### Step 4: Build FR §2 ter — Context-Dependent Behaviors

**Source**: Each `use-cases/0N-[slug].md` §B per-UC State Variations subsection

For each UC's state variations (first-time user, returning user, power user/edge case, offline, error):

1. Create one row per context variation
2. **Context**: First Visit / Returning / Power User / Offline / Error
3. **Trigger**: What condition activates this context (from UC State Variation description)
4. **Behavior Change**: WHAT the system does differently — must be concrete (component change, flow change, data change). Not "better UX" — specify which component, which flow step.

**Rule**: Every High-priority UC must have ≥2 context-dependent behavior rows derived from its UC State Variations.

### Step 5: Write Functional_Requirements.md

Reference the template structure from `doc-templates/Functional_Requirements.md` for section layout.

#### ID Format

- `FR-XXX` for functional requirements
- `NFR-XXX` for non-functional requirements
- `BR-XXX.Y` for business rules
- `VR-XXX.Y` for validation rules
- `ERR-XXX.Y` for error scenarios
- `AC-XXX.Y` for acceptance criteria (carried forward from UC, not renumbered)

Once assigned, IDs never change. New items get new IDs, no renumbering.

#### Non-Functional Requirements

**Core (all projects)**: Performance (app launch, API response), Security (data protection, encryption).

**Additional by app type**:
- Fitness/Health: HIPAA compliance, HealthKit integration, offline sync
- Fintech: PCI compliance, biometric auth, audit logging
- Social: Content moderation, rate limiting, media processing
- SaaS: Multi-tenancy, RBAC, API rate limits

Every NFR must be measurable. Reject "fast", "secure", "reliable". Require numbers.

#### Scaling

| Project Size | Features | Sections | FR Count |
|---|---|---|---|
| Small | < 5 | 1-2 | 5-15 |
| Medium | 5-10 | 3-4 | 15-35 |
| Large | 10+ | 5+ | 35+ |

> **Scope note:** These counts are **floors** for minimum viable FR. Production-quality targets are defined in `project-docs-contract` (typically 2-3× higher). When using these floor counts, document the trade-off (e.g., deferred edge-case FRs) so downstream docs know which FRs are intentionally out of scope.

FR count scales with UC count, not feature count. A project with 20 UCs produces ≥20 FRs.

#### Sub-Spec Rule

Per `project-docs-contract` Sub-Spec Splitting: any FR section with >5 requirements must be split into a dedicated sub-spec file (e.g., `FR_auth.md`). The main file becomes an index linking to sub-specs. IDs stay globally unique across all files.

### Step 6: Traceability Verification (AFTER writing)

After writing all FRs, verify the bidirectional trace:

1. **Forward check**: Every UC across all `use-cases/0N-*.md §B` has Source UC: field in at least one FR → list any missing
2. **Backward check**: Every FR has a valid UC-XXX in its Source UC field → list any orphans
3. **Context check**: Every FR's ERR-XXX.Y entries correspond to an AF-XXX.Y in the owning domain file → list mismatches
4. **AC carry-forward check**: Every AC-XXX.Y in the FR matches the AC-XXX.Y in the owning domain file verbatim → list rewrites
5. **Reaction check**: Every reaction cited in any FR corresponds to a `_actions-catalog.md §X.Y` → flag any orphan reaction

Output the verification summary as a checklist at the top of Functional_Requirements.md (or in a traceability appendix).

### Step 7: Quality Gate and Confirmation

1. Invoke `project-docs-quality-gates` with gate `gate-fr`
2. Fix any issues the gate raises
3. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Quality Gates

| Gate | Skill | Pass Criteria |
|------|-------|---------------|
| `gate-fr` | `project-docs-quality-gates` | Every FR → UC; FR count ≥ UC count; ACs carried forward verbatim; measurable NFRs; no placeholders; bidirectional trace verified |

---

## Error Handling

- **Missing PRD or Use_Cases.md**: stop. Direct user to complete prerequisites first.
- **FR with no UC source**: re-trace or remove. Orphan FRs fail gate.
- **AC rewritten (not verbatim)**: revert. Flag untestable ACs back to the domain file author.
- **NFR without measurable target**: ask user. Reject "fast", "secure", "reliable".
- **FR section >5 requirements not split**: apply sub-spec rule, create separate file.
- **Quality gate failure**: revise, re-run gate.
- **Loaded every domain file instead of one**: re-do Step 1 with the selective-read protocol — read only the owning `use-cases/0N-[slug].md` for each FR's source UC.
- **Reaction cited without catalog reference**: replace with the matching `_actions-catalog.md §X.Y` reference, or extend the catalog explicitly.

---

## Output Contract

- File: `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md`
- Plus sub-spec files (`FR_[topic].md`) when FR section >5 requirements
- IDs: FR-XXX, NFR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y (stable, never renumbered)
- Every FR has a Source UC field
- ACs carried forward verbatim from UC
- NFRs with measurable targets (numbers, percentages, milliseconds)
- Traceability summary at top or appendix
