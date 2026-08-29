---
description: Create project documentation (PRD, Overview, Use Cases, Experience Model, Wireframes, FR, UX Flows, UI Design, Roadmap) — 9-step pipeline v2
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch, Bash
---

# COMMAND: Create Project Documentation

Create full project documentation for $ARGUMENTS.

## Options (parse from $ARGUMENTS)

- `--size small`: skip Step 2 (Overview), reduce thresholds (14 sources, 12 screens, 1-2 phases, no sub-spec rule)
- `--size medium` (default): full pipeline, 28 sources, 25 screens, 2-4 phases, sub-spec rule
- `--size large`: enforce sub-spec rule strictly, 35+ sources, 40+ screens, 4+ phases
- `--design-system [name]`: **DEPRECATED in v2**. Design system selection happens at Step 8 UI Design (adopt / blend / derive).
- ~~`--visual-direction [id]`~~: **REMOVED in v2.1**. Visual Direction cannot be pre-declared via CLI flag because that bypasses Step 8's Adopt/Blend/Derive reasoning and violates "No premature styling" rule. VD-XXX is allocated ONLY by `project-docs-ui` skill after UI Gate + User Approval.
- `--strict`: fail on Major severity too (default: only Critical fail blocks progression)

**v2 Quality Check integration (default: ON)**:

- After each step, the per-doc skill runs the `## Quality Check` section at end of the corresponding template (self-verified by the AI).
- Experience Gate (Step 4) and UI Gate (Step 8) run their respective rubrics from `mobile-ui-master-skill` §18.1 + §18.2.
- Critical fails block progression. Major fails warn but allow continue (use `--strict` to fail).

**State file (`.project-docs-state.json`)**:

- Schema v2 (`project-docs-state-v2`)
- Stores `size`, `experience.status`, `visual_direction.{id, strategy, primary_preset, secondary_preset, secondary_scope}`, resumable `pencil.{phase, handoff_step, review_target, lowfi_status, lowfi_review_status, highfi_status, highfi_review_status, review_status, manifest, approved_at}`, `migration.legacy_design_system`, `current_step`, `completed_steps`, `gate_results` (9 keys: prd, overview, uc, experience, wireframes, fr, flows, ui, roadmap)
- Quality Check sections read it to apply per-size thresholds
- Resume protocol reads this file first

## Workflow: 9 Steps in Order (v2)

Each step must run in order. For each step:
1. Read **only the template file(s)** for that document
2. Invoke the **per-doc skill** listed in the table below
3. Run the **Quality Check section** at end of the template (AI self-verifies every item) + relevant Gate (Experience Gate / UX Direction Gate / UI Gate)
4. Ask user to **Approve / Modify / Pause** before proceeding to next step

| Step | Document | Template(s) | Per-Doc Skill | Gate |
|------|----------|-------------|---------------|------|
| 1 | PRD.md | `doc-templates/PRD.md` | `project-docs-prd` | `gate-prd` |
| 2 | Project_Overview.md (skip if `--size small`) | `doc-templates/Project_Overview.md` | `project-docs-overview` | `gate-overview` |
| 3 | Use_Cases.md + `use-cases/` | `doc-templates/Use_Cases.md` | `project-docs-uc` | `gate-uc` |
| **4** | **Experience_Model.md + `experience-model/` [v2 NEW]** | `doc-templates/Experience_Model.md` + `experience-model/_experience-skeleton.md` + `_uc-ei-coverage.md` | **`project-docs-experience`** | **Experience Gate (mobile-ui-master-skill §18.1)** |
| 5 | Wireframes.md + `wireframes/` | `doc-templates/Wireframes.md` | `project-docs-wireframes` | UX Direction Gate |
| 6 | Functional_Requirements.md + `functional-requirements/` | `doc-templates/Functional_Requirements.md` + `_layout-leakage-audit.md` (v1→v2 migration) | `project-docs-fr` | `gate-fr` + Layout Leakage Test |
| 7 | UX_Flows.md + `ux-flows/` | `doc-templates/UX_Flows.md` | `project-docs-flows` | `gate-flows` |
| **8** | **UI_Design.md + `ui-design/` [v2 NEW]** | `doc-templates/UI_Design.md` + `ui-design/_ui-skeleton.md` + `_visual-direction-contract.md` | **`project-docs-ui`** | **UI Gate (mobile-ui-master-skill §18.2)** |
| 9 | Project_Implementation_Roadmap.md + `roadmap/` | `doc-templates/Project_Implementation_Roadmap.md` | `project-docs-roadmap` | `gate-roadmap` |

**v2 changes from v1:**
- **Step 4 Experience Model NEW** — Designer Brain layer between UC and Wireframes. Allocates EI-XXX IDs.
- **Step 8 UI Design NEW** — Visual Expression layer. Allocates VD-XXX IDs. Design system selection here (not Wireframes).
- **Step 6 FR shifted later** — derives from UC + EI rationale + WF design evidence (NOT from layout). Layout Leakage Test mandatory.
- **Wireframes Step 5** — uses EI from Step 4. Generates divergent composition concepts + UX Direction Gate.

## Per-Step Instructions

### Step 1: PRD.md
1. Read `{{IDE_CONFIG_DIR}}doc-templates/PRD.md`
2. Invoke skill `project-docs-prd` to create PRD
3. Run `Quality Check` section at end of PRD.md template — self-verify every item
4. Ask user: **Approve / Modify / Pause**

### Step 2: Project_Overview.md (after Step 1 approved; skip if `--size small`)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Project_Overview.md`
2. Invoke skill `project-docs-overview` to create Overview
3. Run `Quality Check` section at end of Project_Overview.md template
4. Ask user: **Approve / Modify / Pause**

### Step 3: Use_Cases.md (after Step 2 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md`
2. Invoke skill `project-docs-uc` to create Use Cases (split format: master + per-domain + Goal Flows)
3. Run `Quality Check` sections in Use_Cases.md master + per-domain + `_domain-skeleton.md`
4. Ask user: **Approve / Modify / Pause**

### Step 4: Experience_Model.md (after Step 3 approved) [v2 NEW]
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Experience_Model.md` + `experience-model/_experience-skeleton.md` + `_uc-ei-coverage.md`
2. Invoke skill `project-docs-experience` (which invokes `mobile-ui-master-skill` with `mode=experience`)
3. Generate EI-XXX, Screen Value Contract, divergent value carriers/concepts, Counter Hypothesis, and `_uc-ei-coverage.md`
4. Run **Experience Gate** rubric (mobile-ui-master-skill §18.1) + Quality Check in templates
5. Update state: `experience.status = "completed"`, `gate_results.experience = "passed"`
6. Ask user: **Approve / Modify / Pause**

### Step 5: Wireframes.md (after Step 4 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` + Experience Model + Use Cases
2. Invoke skill `project-docs-wireframes` to restate EI/Screen Value, persist divergent composition concepts, information budgets, and container justifications in each matching `wireframes/0N-[slug].md §B`. Do **not** allocate WF-XXX yet.
3. Seed/update `pencil/Pencil_Manifest.md`. Set `pencil.phase = "lowfi"`, `handoff_step = 5`, `review_target = "lowfi"`, `lowfi_status = "requested"`, then **pause** and hand off to `/pencil-ui <project> --lowfi`.
4. On `/ios-project-docs <project> --continue`, require `lowfi_status = "reviewed"`, `lowfi_review_status = "passed"`, and Low-Fi evidence for every required EI concept in the manifest.
5. Select Functional Prototype candidates by EI class; persist the Function Visibility Matrix and state sequences in §D. Set `pencil.phase = "prototype"`, `review_target = "prototype"`, `prototype_status = "requested"`, then pause for `/pencil-ui <project> --prototype`.
6. Resume only when `prototype_status = "reviewed"`, `prototype_review_status = "passed"`, and every required prototype state has manifest evidence.
7. Run Prototype Critique, Remove 30% Stress Test, Power User Stress Test, and Prototype Comparison. Run the existing **UX Direction Gate** using rationale + Low-Fi + Functional Prototype evidence.
8. Allocate WF-XXX only for the approved winner and complete §G Approved Wireframes.
9. **Do NOT select design system** (that happens at Step 8).
10. Update state: `gate_results.wireframes = "passed"`, `pencil.phase = "idle"`, `handoff_step = null`, `review_target = null`.
11. Ask user: **Approve / Modify / Pause**.

### Step 6: Functional_Requirements.md (after Step 5 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` + UC + EI + WF
2. Invoke skill `project-docs-fr` (derive FR from UC + EI rationale + WF evidence, apply Layout Leakage Test)
3. Run **Layout Leakage Test** on every FR (survive layout swap?)
4. Run Quality Check sections in FR master + per-domain + `_fr-uc-traceability.md`
5. Update state: `gate_results.fr = "passed"`
6. Ask user: **Approve / Modify / Pause**

### Step 7: UX_Flows.md (after Step 6 approved)
1. Read `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md` + UC + EI + WF + FR
2. Invoke skill `project-docs-flows` (Detailed Interaction Flow: loading/error/recovery/interruption/cancel/back/retry/permission/offline)
3. Run Quality Check sections in UX_Flows.md master + per-domain + `_cross-cutting-flows.md`
4. Update state: `gate_results.flows = "passed"`
5. Ask user: **Approve / Modify / Pause**

### Step 8: UI_Design.md (after Step 7 approved) [v2 NEW]
1. Read `{{IDE_CONFIG_DIR}}doc-templates/UI_Design.md` + `ui-design/_ui-skeleton.md` + `_visual-direction-contract.md` + UC + EI + WF + FR + UX Flow
2. Invoke skill `project-docs-ui` (which invokes `mobile-ui-master-skill` with `mode=ui`)
3. Choose Design Token strategy: Adopt / Blend (max 2 visual axes) / Derive
4. Allocate VD-XXX ID + generate Visual Direction Contract (12 sections)
5. Generate per-WF creative information composition (value density + anti-boxing audit), component realization, motion spec, a11y mapping, and adaptive behavior
6. Run **UI Gate** rubric (mobile-ui-master-skill §18.2) + First Glance Preservation checks
7. Update state: `visual_direction` block, `gate_results.ui = "passed"`
8. Ask user: **Approve / Modify / Pause**.
9. After explicit approval, seed/update High-Fi rows in `pencil/Pencil_Manifest.md`; set `pencil.phase = "highfi"`, `handoff_step = 8`, `review_target = "highfi"`, `highfi_status = "requested"`, then **pause** and hand off to `/pencil-ui <project> --highfi`.

### Step 9: Project_Implementation_Roadmap.md (after Step 8 + Pencil High-Fi approved)
0. On resume, require `pencil.highfi_status = "reviewed"`, `highfi_review_status = "passed"`, aggregate `review_status = "passed"`, non-null `approved_at`, complete manifest evidence, and `UI_Design.md` Visual Status = `Render-Validated`. Otherwise remain paused at the Step 8 handoff.
1. Read `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` + all 8 upstream doc-sets (PRD, Overview, UC, EI, WF, FR, UX Flow, UI)
2. Invoke skill `project-docs-roadmap`
3. Run risk detection from EI + UI (animation / custom interaction / image processing / complex state / design-system / a11y complexity)
4. Run Quality Check sections in Roadmap master + per-domain + `_dependency-graph.md` + `_phase-summary.md`
5. Update state: `gate_results.roadmap = "passed"`
6. Ask user: **Approve / Modify / Pause**

### Step 10: Completion (after Step 9 approved)
1. Display completion summary listing all 9 documents created (master + per-domain for Steps 3-9)
2. ID inventory: UC count, EI count, WF count, FR count, NFR count, BR/AC/AF/TF/SF/ERR/VR counts, VD count
3. Experience Model summary: Core/Supporting/Commodity EI counts, Experience Gate score
4. UI Design summary: VD ID + strategy + presets + UI Gate score
5. Offer next step: `/ios-spec <feature-name>` to begin feature-level spec creation
6. Record final status in the project directory

> **Note:** `project-docs-review` is available as a standalone tool (invoke directly when needed) but is not part of the standard pipeline.

## Rules
- Write files only under `{{IDE_CONFIG_DIR}}specs/<project-name>/`
- Never skip a step without user approval (v2: Step 4 Experience Model is mandatory — no skip)
- Never proceed past a failing Quality Check or Gate
- Never bypass a Pencil handoff: Step 5 requires reviewed Low-Fi evidence; Step 9 requires approved High-Fi evidence and `Render-Validated` metadata
- Never overwrite without user confirmation
- **Step 4 EI allocation**: only `project-docs-experience` allocates EI-XXX
- **Step 5 WF allocation**: only `project-docs-wireframes` allocates WF-XXX (after Experience Gate passes)
- **Step 8 VD allocation**: only `project-docs-ui` allocates VD-XXX (after UI Gate passes)
- **No premature styling**: design tokens loaded only at Step 8, not Wireframes
- **No premature screen binding**: UC never references WF-XXX

## Usage
```
/ios-project-docs MyProjectName
/ios-project-docs MyProjectName --size medium
/ios-project-docs MyProjectName --visual-direction VD-001  ← DEPRECATED, will fail with "No premature styling" error
/ios-project-docs MyProjectName --continue
```
