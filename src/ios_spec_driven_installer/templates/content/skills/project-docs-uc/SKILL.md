---
name: project-docs-uc
description: Create Use_Cases.md with user stories and scenarios. Use when defining user interactions, writing user stories, documenting scenarios.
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
---

# Create Use_Cases.md

## Objective

Create `Use_Cases.md` at `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md`, documenting how users interact with the application in real-world scenarios. Source of truth is PRD.md.

---

## Step 1: Read Context

Read `PRD.md` and extract:

- **Persona count** determines persona-based scenario sections
- **Feature count** determines user story sections (one section per feature group)
- **MVP scope** determines which UCs appear in Must-Have vs. Should-Have vs. Nice-to-Have
- **Business goals** drive prioritization

If PRD.md does not exist, stop and report the gap. Never fabricate context.

---

## Step 2: Create Directory

Follow `project-docs-lifecycle` Phase 2. Ensure `{{IDE_CONFIG_DIR}}specs/[project-name]/` exists before writing.

---

## Step 3: Write Use_Cases.md

Reference the template structure from `doc-templates/Use_Cases.md` for section layout.

### ID Format

- `UC-XXX` for use case stories (sequential: UC-001, UC-002)
- `AF-XXX.Y` for alternative flows (AF-001.1, AF-001.2)
- `AC-XXX.Y` for acceptance criteria (AC-001.1, AC-001.2)

Once assigned, IDs never change. New items get new IDs, no renumbering.

### Document Structure

1. Introduction (Purpose, Scope)
2. User Stories by Feature Group (sections driven by PRD feature groups)
3. Scenarios (Happy Path, Edge Cases, Persona-Based)
4. Use Case Priorities (Must-Have / Should-Have / Nice-to-Have tables)
5. User Journey Map (one diagram per persona)

### Each UC Entry Must Have

Actor (from PRD personas), goal, preconditions, main flow steps, alternative flows with AF-IDs, postconditions, acceptance criteria with AC-IDs.

### Scaling

| Project Size | Features | Sections | UC Count |
|-------------|----------|----------|----------|
| Small | < 5 | 1-2 | 3-5 |
| Medium | 5-10 | 3-4 | 10-20 |
| Large | 10+ | 5+ | 20+ |

---

## Step 4: Quality Gate and Confirmation

1. Invoke `project-docs-quality-gates` with gate `gate-uc`
2. Fix any issues the gate raises
3. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Non-Negotiable Rules

- **Read PRD first.** No UC creation without PRD context.
- **No placeholders.** `[Feature]`, `[Description]`, TBD fail the quality gate.
- **Stable IDs.** UC-XXX, AF-XXX.Y, AC-XXX.Y, sequential, never renumbered.
- **Every MVP feature gets at least one UC.** Check against PRD scope.
- **EARS notation for ACs.** WHEN/IF/THEN wording, concrete and testable.
- **File safety.** Write only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.