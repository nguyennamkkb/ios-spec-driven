---
description: Create project documentation (PRD, Overview, Use Cases, FR, Wireframes, UX Flows, Roadmap)
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch, Bash
---

# COMMAND: Create Project Documentation

Create full project documentation for $ARGUMENTS.

## Options (parse from $ARGUMENTS)

- `--size small`: skip Step 2 (Overview), reduce thresholds (14 sources, 12 screens, 1-2 phases, no sub-spec rule)
- `--size medium` (default): full pipeline, 28 sources, 25 screens, 2-4 phases, sub-spec rule
- `--size large`: enforce sub-spec rule strictly, 35+ sources, 40+ screens, 4+ phases
- `--design-system [name]`: pre-select design system token file (e.g., `DESIGN_TOKEN_GLASSMORPHISM.json`) — saves the Q? in Step 5
- `--strict`: fail on Major severity too (default: only Critical fail blocks progression)

**Quality Check integration (default: ON)**:

- After each step, the per-doc skill runs the `## Quality Check` section at end of the corresponding template (self-verified by the AI).
- Critical fails block progression. Major fails warn but allow continue (use `--strict` to fail).

**State file (`.project-docs-state.json`)**:

- Created on first run (after Step 1 Size Prompt)
- Stores `size`, `design_system`, `current_step`, `completed_steps`, `gate_results`
- Quality Check sections read it to apply per-size thresholds
- Resume protocol reads this file first

## Workflow: 7 Steps in Order

Each step must run in order. For each step:
1. Read **only the template file** for that document
2. Invoke the **per-doc skill** listed in the table below
3. Run the **Quality Check section** at end of the template (AI self-verifies every item)
4. Ask user to **Approve / Modify / Pause** before proceeding to next step

| Step | Document | Template | Per-Doc Skill | Quality Check |
|------|----------|----------|---------------|--------------|
| 1 | PRD.md | `{{IDE_CONFIG_DIR}}doc-templates/PRD.md` | `project-docs-prd` | `gate-prd` (Quality Check in PRD.md template) |
| 2 | Project_Overview.md (skip if `--size small`) | `{{IDE_CONFIG_DIR}}doc-templates/Project_Overview.md` | `project-docs-overview` | `gate-overview` (Quality Check in Overview.md template) |
| 3 | Use_Cases.md + `use-cases/` | `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md` | `project-docs-uc` | `gate-uc` (Quality Check in master + per-domain + cross-cutting) |
| 4 | Functional_Requirements.md + `functional-requirements/` | `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` | `project-docs-fr` | `gate-fr` (Quality Check in master + per-domain + traceability) |
| 5 | Wireframes.md + `wireframes/` | `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` | `project-docs-wireframes` | `gate-wireframes` (Quality Check in master + per-domain) |
| 6 | UX_Flows.md + `ux-flows/` | `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md` | `project-docs-flows` | `gate-flows` (Quality Check in master + per-domain + cross-cutting) |
| 7 | Project_Implementation_Roadmap.md + `roadmap/` | `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` | `project-docs-roadmap` | `gate-roadmap` (Quality Check in master + per-domain + dep graph + phase summary) |

## Per-Step Instructions

### Step 1: PRD.md
1. Read `{{IDE_CONFIG_DIR}}doc-templates/PRD.md`
2. Invoke skill `project-docs-prd` to create PRD
3. Run `Quality Check` section at end of PRD.md template — self-verify every item
4. Ask user: **Approve / Modify / Pause**

### Step 2: Project_Overview.md (after Step 1 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Project_Overview.md`
2. Invoke skill `project-docs-overview` to create Overview
3. Run `Quality Check` section at end of Project_Overview.md template
4. Ask user: **Approve / Modify / Pause**

### Step 3: Use_Cases.md (after Step 2 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md`
2. Invoke skill `project-docs-uc` to create Use Cases
3. Run `Quality Check` sections in Use_Cases.md master + per-domain + `_screen-uc-coverage.md`
4. Ask user: **Approve / Modify / Pause**

### Step 4: Functional_Requirements.md (after Step 3 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md`
2. Invoke skill `project-docs-fr` to create FR
3. Run `Quality Check` sections in FR master + per-domain + `_fr-uc-traceability.md`
4. Ask user: **Approve / Modify / Pause**

### Step 5: Wireframes.md (after Step 4 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md`
2. Invoke skill `project-docs-wireframes` to create Wireframes
3. Run `Quality Check` sections in Wireframes.md master + per-domain
4. Ask user: **Approve / Modify / Pause**

### Step 6: UX_Flows.md (after Step 5 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md`
2. Invoke skill `project-docs-flows` to create UX Flows
3. Run `Quality Check` sections in UX_Flows.md master + per-domain + `_cross-cutting-flows.md`
4. Ask user: **Approve / Modify / Pause**

### Step 7: Project_Implementation_Roadmap.md (after Step 6 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md`
2. Invoke skill `project-docs-roadmap` to create Roadmap
3. Run `Quality Check` sections in Roadmap master + per-domain + `_dependency-graph.md` + `_phase-summary.md`
4. Ask user: **Approve / Modify / Pause**

### Step 8: Completion (after Step 7 approved)
1. Display completion summary listing all 7 files created
2. Offer next step: `/ios-spec <feature-name>` to begin feature-level spec creation
3. Record final status in the project directory

> **Note:** `project-docs-review` is available as a standalone tool (invoke directly when needed) but is not part of the standard pipeline.

## Rules
- Write files only under `{{IDE_CONFIG_DIR}}specs/<project-name>/`
- Never skip a step without user approval
- Never proceed past a failing Quality Check
- Never overwrite without user confirmation

## Usage
```
/ios-project-docs MyProjectName
/ios-project-docs MyProjectName --mode strict
```
