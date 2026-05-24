---
name: ios-project-docs
description: Create project documentation (PRD, Overview, Use Cases, FR, Wireframes, UX Flows, UI/UX Analysis, Roadmap)
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch, Bash
---

# COMMAND: Create Project Documentation

Create full project documentation for $ARGUMENTS.

## Workflow: 10 Steps in Order

Each step must run in order. For each step:
1. Read **only the template file** for that document
2. Invoke the **per-doc skill** listed in the table below
3. Run the **quality gate skill** after creating the document
4. Ask user to **Approve / Modify / Pause** before proceeding to next step

| Step | Document | Template | Per-Doc Skill | Quality Gate |
|------|----------|----------|---------------|--------------|
| 1 | PRD.md | `{{IDE_CONFIG_DIR}}doc-templates/PRD.md` | `project-docs-prd` | `project-docs-quality-gates` with gate for PRD |
| 2 | Project_Overview.md | `{{IDE_CONFIG_DIR}}doc-templates/Project_Overview.md` | `project-docs-overview` | `project-docs-quality-gates` with gate for Overview |
| 3 | Use_Cases.md | `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md` | `project-docs-uc` | `project-docs-quality-gates` with gate for UC |
| 4 | Functional_Requirements.md | `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` | `project-docs-fr` | `project-docs-quality-gates` with gate for FR |
| 5 | Wireframes.md | `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` | `project-docs-wireframes` | `project-docs-quality-gates` with gate for Wireframes |
| 6 | UX_Flows.md | `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md` | `project-docs-flows` | `project-docs-quality-gates` with gate for UX Flows |
| 6b | UI/UX Analysis | none | `uiux-analysis-workflow` | `project-docs-quality-gates` with gates for design-ui files |
| 7 | Project_Implementation_Roadmap.md | `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` | `project-docs-roadmap` | `project-docs-quality-gates` with gate for Roadmap |
| 8 | Cross-Review | none | `project-docs-review` | none |
| 9 | Handoff | none | none | none |

## Per-Step Instructions

### Step 1: PRD.md
1. Read `{{IDE_CONFIG_DIR}}doc-templates/PRD.md`
2. Invoke skill `project-docs-prd` to create PRD
3. Run quality gate for PRD
4. Ask user: **Approve / Modify / Pause**

### Step 2: Project_Overview.md (after Step 1 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Project_Overview.md`
2. Invoke skill `project-docs-overview` to create Overview
3. Run quality gate for Overview
4. Ask user: **Approve / Modify / Pause**

### Step 3: Use_Cases.md (after Step 2 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md`
2. Invoke skill `project-docs-uc` to create Use Cases
3. Run quality gate for UC
4. Ask user: **Approve / Modify / Pause**

### Step 4: Functional_Requirements.md (after Step 3 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md`
2. Invoke skill `project-docs-fr` to create FR
3. Run quality gate for FR
4. Ask user: **Approve / Modify / Pause**

### Step 5: Wireframes.md (after Step 4 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md`
2. Invoke skill `project-docs-wireframes` to create Wireframes
3. Run quality gate for Wireframes
4. Ask user: **Approve / Modify / Pause**

### Step 6: UX_Flows.md (after Step 5 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md`
2. Invoke skill `project-docs-flows` to create UX Flows
3. Run quality gate for UX Flows
4. Ask user: **Approve / Modify / Pause**

### Step 6b: UI/UX Analysis (after Step 6 approved)
1. Invoke skill `uiux-analysis-workflow` — skill will:
   - Create `design-ui/` directory structure
   - Create `design-system.md` (color, typography, spacing, animations)
   - Create per-screen analysis files (1 per screen from Wireframes)
   - Create `micro-interactions.md`
   - Create `accessibility-report.md`
   - Create `consistency-report.md` (if warranted)
   - Create `analysis-summary.md`
   - Run quality gate after each phase
2. Ask user: **Approve / Modify / Pause**

### Step 7: Project_Implementation_Roadmap.md (after Step 6b approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md`
2. Invoke skill `project-docs-roadmap` to create Roadmap
3. Run quality gate for Roadmap
4. Ask user: **Approve / Modify / Pause**

### Step 8: Cross-Review (after Step 7 approved)
1. Invoke skill `project-docs-review`
2. Produce `Cross_Review_Report.md`
3. If issues found: fix relevant document, re-run its quality gate
4. If clean: proceed to handoff

### Step 9: Handoff
1. Display completion summary
2. Offer next step: `/ios-spec <feature-name>`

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
