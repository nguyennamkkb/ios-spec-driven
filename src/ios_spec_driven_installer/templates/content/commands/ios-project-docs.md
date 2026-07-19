---
description: Create project documentation (PRD, Overview, Use Cases, FR, Wireframes, UX Flows, Roadmap)
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch, Bash
---

# COMMAND: Create Project Documentation

Create full project documentation for $ARGUMENTS.

## Options (parse from $ARGUMENTS)

- `--size small`: skip Step 2 (Overview), reduce thresholds (14 sources, 12 screens, 1-2 phases, no sub-spec rule)
- `--size medium` (default): full pipeline, 28 sources, 25 screens, 2-4 phases, sub-spec rule
- `--size large`: enforce sub-spec rule strictly, 35+ sources, 40+ screens, 4+ phases, UI/UX Analysis recommended
- `--design-system [name]`: pre-select design system token file (e.g., `DESIGN_TOKEN_GLASSMORPHISM.json`) — saves the Q? in Step 5
- `--skip-validator`: bypass Companion CLI / lint_visual / graph_validator (NOT RECOMMENDED for production — risks soft-rule misses)
- `--strict`: fail on Major severity too (default: only Critical fail blocks progression)

**Validator integration (default: ON)**:

- After each step, the per-doc skill runs Companion CLI checks automatically (unless `--skip-validator`).
- `validate_project_docs.py` (22 checks across 7 gates)
- `lint_visual.py` (10 checks for Steps 5-6)
- `validate_dependency_graph.py` (10 checks for Step 7)
- Critical fails block progression. Major fails warn but allow continue (use `--strict` to fail).

**State file (`.project-docs-state.json`)**:

- Created on first run (after Step 1 Size Prompt)
- Stores `size`, `design_system`, `current_step`, `completed_steps`, `gate_results`
- Validator reads it to apply per-size thresholds
- Resume protocol reads this file first

## Workflow: 7 Steps in Order

Each step must run in order. For each step:
1. Read **only the template file** for that document
2. Invoke the **per-doc skill** listed in the table below
3. Run the **deterministic validator scripts** (per skill's Step 7/8/9 instructions)
4. Run the **quality gate skill** (`project-docs-quality-gates`) — interprets validator + LLM-judged checks
5. Ask user to **Approve / Modify / Pause** before proceeding to next step

| Step | Document | Template | Per-Doc Skill | Deterministic Validators | Quality Gate |
|------|----------|----------|---------------|---------------------------|--------------|
| 1 | PRD.md | `{{IDE_CONFIG_DIR}}doc-templates/PRD.md` | `project-docs-prd` | `validate_project_docs.py` (evidence + master counts) | `project-docs-quality-gates` with `gate-prd` |
| 2 | Project_Overview.md (skip if `--size small`) | `{{IDE_CONFIG_DIR}}doc-templates/Project_Overview.md` | `project-docs-overview` | `validate_project_docs.py` (master line count) | `project-docs-quality-gates` with `gate-overview` |
| 3 | Use_Cases.md + `use-cases/` | `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md` | `project-docs-uc` | `validate_project_docs.py` + `catalog-discipline --doc-set uc` | `project-docs-quality-gates` with `gate-uc` |
| 4 | Functional_Requirements.md + `functional-requirements/` | `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` | `project-docs-fr` | `validate_project_docs.py` + `catalog-discipline --doc-set fr` | `project-docs-quality-gates` with `gate-fr` |
| 5 | Wireframes.md + `wireframes/` | `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` | `project-docs-wireframes` | `validate_project_docs.py` + `lint_visual.py` + `catalog-discipline --doc-set wireframes` | `project-docs-quality-gates` with `gate-wireframes` |
| 6 | UX_Flows.md + `ux-flows/` | `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md` | `project-docs-flows` | `validate_project_docs.py` + `lint_visual.py` + `catalog-discipline --doc-set flows` | `project-docs-quality-gates` with `gate-flows` |
| 7 | Project_Implementation_Roadmap.md + `roadmap/` | `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` | `project-docs-roadmap` | `validate_project_docs.py` + `validate_dependency_graph.py` + `catalog-discipline --doc-set roadmap` | `project-docs-quality-gates` with `gate-roadmap` |

## Per-Step Instructions

### Step 1: PRD.md
1. Read `{{IDE_CONFIG_DIR}}doc-templates/PRD.md`
2. Invoke skill `project-docs-prd` to create PRD
3. Run `gate-prd` via `project-docs-quality-gates`
4. Ask user: **Approve / Modify / Pause**

### Step 2: Project_Overview.md (after Step 1 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Project_Overview.md`
2. Invoke skill `project-docs-overview` to create Overview
3. Run `gate-overview` via `project-docs-quality-gates`
4. Ask user: **Approve / Modify / Pause**

### Step 3: Use_Cases.md (after Step 2 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md`
2. Invoke skill `project-docs-uc` to create Use Cases
3. Run `gate-uc` via `project-docs-quality-gates`
4. Ask user: **Approve / Modify / Pause**

### Step 4: Functional_Requirements.md (after Step 3 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md`
2. Invoke skill `project-docs-fr` to create FR
3. Run `gate-fr` via `project-docs-quality-gates`
4. Ask user: **Approve / Modify / Pause**

### Step 5: Wireframes.md (after Step 4 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md`
2. Invoke skill `project-docs-wireframes` to create Wireframes
3. Run `gate-wireframes` via `project-docs-quality-gates`
4. Ask user: **Approve / Modify / Pause**

### Step 6: UX_Flows.md (after Step 5 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md`
2. Invoke skill `project-docs-flows` to create UX Flows
3. Run `gate-flows` via `project-docs-quality-gates`
4. Ask user: **Approve / Modify / Pause**

### Step 7: Project_Implementation_Roadmap.md (after Step 6 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md`
2. Invoke skill `project-docs-roadmap` to create Roadmap
3. Run `gate-roadmap` via `project-docs-quality-gates`
4. Ask user: **Approve / Modify / Pause**

### Step 8: Completion (after Step 7 approved)
1. Display completion summary listing all 7 files created
2. Offer next step: `/ios-spec <feature-name>` to begin feature-level spec creation
3. Record final status in the project directory

> **Note:** `project-docs-review` is available as a standalone tool (invoke directly when needed) but is not part of the standard pipeline.

## Rules
- Write files only under `{{IDE_CONFIG_DIR}}specs/<project-name>/`
- Never skip a step without user approval
- Never proceed past a failing quality gate
- Never overwrite without user confirmation

## Usage
```
/ios-project-docs MyProjectName
/ios-project-docs MyProjectName --mode strict
```
