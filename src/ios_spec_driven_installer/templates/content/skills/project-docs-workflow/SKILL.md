---
name: project-docs-workflow
description: Orchestrate the 8-stage Concept-First project documentation chain (PRD → Overview → Design Direction → screenFeature → wireframe → function → UX Flow → Roadmap). Invokes per-doc skills, runs Checklists, handles resume and mode switching. Wireframe runs before function; UI direction runs before function. Use when orchestrating the 8-stage project documentation chain end to end.
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch
---

# PREREQUISITES (read in order before starting)

Before executing this workflow, you MUST read these files:

**Templates (one per stage):**

1. `{{IDE_CONFIG_DIR}}doc-templates/PRD.md` (incl. Product Truth §5)
2. `{{IDE_CONFIG_DIR}}doc-templates/Overview.md` (medium/large; skipped when small)
3. `{{IDE_CONFIG_DIR}}doc-templates/Design_Direction.md` **[stage-3 persist target]**
4. `{{IDE_CONFIG_DIR}}doc-templates/Feature_Screen.md` (one per screen)
5. `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` + `{{IDE_CONFIG_DIR}}doc-templates/wireframes/` folder (split format)
6. `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` + `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/` folder (split format)
7. `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md` + `{{IDE_CONFIG_DIR}}doc-templates/ux-flows/` folder (split format)
8. `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` + `{{IDE_CONFIG_DIR}}doc-templates/roadmap/` folder (split format)

**Per-doc skills (invoke by name, one per stage):**

9. Invoke the `project-docs-prd` skill.
10. Invoke the `project-docs-feature-screens` skill (Feature Screens at stage 4: function map, `FS-XXX`/`F-XXX`, per-screen files, handoff gate).
11. Invoke the `project-docs-wireframes` skill (wireframes at stage 5: divergent concepts, prototype sprint, UX Direction Gate, WF allocation, FS back-fill).
12. Invoke the `project-docs-fr` skill.
13. Invoke the `project-docs-flows` skill.
14. Invoke the `project-docs-roadmap` skill.
15. Invoke the `project-docs-contract` skill (sub-spec rule + slug alignment + ID ownership).
16. Invoke the `project-docs-lifecycle` skill (4-phase process).
17. Invoke the `mobile-ui-master` skill (creative composition principles + `mode=review` substance criteria for concept/lowfi/prototype, and `mode=ui` at stage 3 UI direction).

Only after reading all prerequisites, proceed with the workflow below.

## Non-Negotiable Rules

- MUST write files only under `specs/[project-name]/`
- MUST NOT skip a stage in the chain without explicit user confirmation (concept collection and UI direction are mandatory — no skip)
- MUST NOT proceed past unchecked **[REQUIRED]** items without asking the user (missing info → `DEFERRED`, never invent)
- MUST NOT overwrite an existing file without user confirmation
- MUST NOT fabricate prerequisite content for missing upstream documents
- MUST invoke per-doc skills for document creation, never inline the content here
- MUST read the `## Checklist` section at end of each template for validation, never inline the checks here
- MUST pause for user confirmation between steps
- MUST keep section IDs and naming stable across all documents for traceability (WF-XXX, VD-XXX and FS-XXX included)
- MUST run the `## Checklist` section on existing documents before skipping on resume
- **MUST NOT let PRD allocate WF-XXX** — PRD owns Product Truth only; WF-XXX allocated only at stage 5 Wireframes
- **MUST NOT let PRD, concept, or wireframes choose design token/preset** — Design System selection only at stage 3 UI direction
- **MUST apply Layout Leakage Test** to every FR before accepting it (FR must survive layout swap)
- **MUST NOT let Wireframe silently create FR** — use Design-Discovered Requirement Protocol (FS/DD → candidate → PRD §5 → FR)
- **MUST require Counter Hypothesis** for Core screens (Supporting mandatory; Commodity allows N/A + justification)
- **MUST enforce loop-back rules** when downstream detects upstream issues (see contract §Loop-back Rules)
- MUST have the orchestrator record the user-selected `concept_direction` (state `design_direction.concept_direction` + `Design_Direction.md` §1) before per-screen composition (concept collection complete, no pause)
- MUST complete the Low-Fi substance checklist after concept rationale is persisted and before UX Direction Gate / WF allocation (no pause)
- MUST record user approval of the UI direction after stage 3 UI-direction approval and before FR (design_direction approval checkpoint)

### State file management

Every project MUST have `.project-docs-state.json` at root, mirroring the template at `{{IDE_CONFIG_DIR}}doc-templates/project-docs-state.json.template`.

**State fields:**
- `project-docs-prd` creates it on first run (after Q6 Size confirmation in Phase 1.5). Schema = `project-docs-state-v5`.
- `project-docs-prd` writes `size` (small/medium/large) + `size_confirmed_at` (ISO timestamp) immediately after user picks.
- `project-docs-feature-screens` writes `checklists.featurescreen = "complete"` after the machine handoff gate passes bare (pre-backfill).
- `project-docs-wireframes` writes `checklists.wireframes = "complete"` after UX Direction Gate evidence is recorded.
- `project-docs-design-direction` writes `checklists.design_direction = "complete"` after the VD-annex checklist completes (NOT `status`/`confirmed_at` — User Approval).
- **Orchestrator** writes `status = "approved"` + `confirmed_at = <ISO>` for `design_direction` and `featurescreen` AFTER user explicitly says "Approve". Skills never set User Approved state.
- Each subsequent skill updates `current_step`, `completed_steps`, and `checklists.<doc>` for its document.
- Validator runs append a record to `validator_runs`.
- Resume protocol reads this file FIRST before scanning files.

**State lifecycle:**

```text
pending
  ↓ (skill produces artifact)
generated
  ↓ (skill self-verifies via Checklist)
complete
  ↓ (orchestrator presents summary to user)
approved           ← user says "Approve"
  (or)
modified          ← user says "Modify" → loop back to skill
paused            ← user says "Pause" → record progress for resume
```

`checklists.<doc>` is set to `"complete"` by the skill after self-verify.
`status` and `confirmed_at` are set to `"approved"` + ISO timestamp by the orchestrator ONLY after user "Approve".

Skills NEVER set User Approved state. This separation prevents skills from conflating self-verification with user authorization.

If the state file is missing on resume, default `size = "medium"` (backward compat for old projects).

# Project Docs Workflow

## When to Use

- User invokes the `ios-project-docs` skill with `[project-name]` to start a new project doc set
- User invokes the `ios-project-docs` skill with `[project-name] --continue` to resume an interrupted set
- All eight project stages need to be created or updated end-to-end (the `Overview.md` file may be skipped if `size=small` with user confirmation)

## Objective
Orchestrate the full 8-stage documentation chain. Delegate document creation to per-doc skills, validation to the `## Checklist` section at the end of each template, and lifecycle steps to `project-docs-lifecycle`. Enforce chain non-negotiables: PRD owns Product Truth (§5, no WF-XXX); Design Direction owns concept + UI direction + perceptual contracts; wireframes own WF-XXX (no design tokens, allocated at stage 5); UI direction owns VD-XXX + design tokens; Concept Sprint direction selection is a user decision.

## Prerequisites

- `specs/[project-name]/` does not exist OR only contains files for completed stages
- All doc-templates exist in `{{IDE_CONFIG_DIR}}doc-templates/` (incl. Design_Direction.md; Overview.md skipped iff size=small + user confirm)
- `mobile-ui-master` available for Screen Value, creative information composition, and `mode=ui` at stage 3 UI direction
- User has confirmed project scope and naming

---

## Document Chain

Each step produces a **master index** + **per-domain files** (split format from Step 2 onward). Steps must run in order because downstream docs depend on upstream ones.

**8-stage chain:**
| Stage | Document | Per-doc skill | Checklist | Depends on | Template + folder |
|------|----------|--------------|-------------|-----------|---------------------|
| 1 | PRD.md + Overview.md (medium/large) | project-docs-prd | checklist-prd | none | PRD.md + Overview.md |
| 2 | Overview.md (medium/large) | project-docs-prd | overview Checklist | PRD | Overview.md |
| 3 | Design_Direction.md §§1–5 | project-docs-design-direction (concept collection + VD production) | checklist-concept, checklist-ui | PRD, Overview | Design_Direction.md |
| 4 | `Feature_Screen.md` (master index) + `feature-screens/FS-NNN-[slug].md` (one per screen) | project-docs-feature-screens | checklist-fs | PRD, Overview, Design Direction | Feature_Screen.md |
| 5 | Wireframes.md + wireframes/ + WF allocation | project-docs-wireframes | checklist-wireframes | PRD, Design Direction, FS | Wireframes.md + wireframes/ folder |
| 6 | Functional_Requirements.md + functional-requirements/ | project-docs-fr | checklist-fr | PRD, Overview, Design Direction, FS, WF (design evidence) | Functional_Requirements.md + functional-requirements/ folder |
| 7 | UX_Flows.md + ux-flows/ | project-docs-flows | checklist-flows | PRD, WF, FR, FS | UX_Flows.md + ux-flows/ folder |
| 8 | Project_Implementation_Roadmap.md + roadmap/ | project-docs-roadmap | checklist-roadmap | all above + UI-direction approval | Project_Implementation_Roadmap.md + roadmap/ folder |
**Stage 3 segments:** concept collection (design-direction skill; concept-sprint.md completeness checklist on doc-artifacts) → stage 3 UI direction (project-docs-design-direction, VD-annex checklist) → UI-direction approval (user Approve).

**Slug alignment** (stages 5-8): per-domain files share the same `{NN}-{slug}.md` filename across `wireframes/`, `functional-requirements/`, `ux-flows/`, `roadmap/`. Index `{NN}` matches PRD feature-group order.

**Sub-spec rule**: per-doc triggers (see `project-docs-contract` §Sub-Spec Splitting):
- WF / FR / UX Flow / Roadmap: >5 High-priority items OR >15 total items OR >~500 dòng.

Templates live in `{{IDE_CONFIG_DIR}}doc-templates/`.

All output files go to `specs/[project-name]/`.

---

## Workflow

### Step-by-step execution protocol

For each step in the chain:

1. **Check prerequisites**: verify all upstream documents exist in `specs/[project-name]/`
2. **Invoke per-doc skill**: use the skill listed in the chain table
3. **Run Checklist**: read the `## Checklist` section at end of each template file (master + per-domain + cross-cutting as applicable) — self-verify every item
4. **Checklist decision**:
   - Complete: ask user to confirm before proceeding to next step
   - Incomplete: report unchecked **[REQUIRED]** items, ask the user (missing info → `DEFERRED`, never invent), loop back to step 2
5. **User confirmation**: pause after each document and ask:
   - **Approve**: proceed to next step
   - **Modify**: revise current document, re-run Checklist
   - **Pause**: stop workflow, record progress for resume
### Stage 3 evidence collection (doc-artifacts, no renders, no pauses)

**Concept collection — directions before per-screen composition:**

1. Persist every product-level direction in `Design_Direction.md` §§1–3 (directions + rejected archive + Identity Statement).
2. Completeness-check the doc directions (collection checklist, no scoring); record checks.
3. Present complete directions; the orchestrator records the user-selected `concept_direction` in state (skill writes `Design_Direction.md` §1 only).

**Low-Fi substance before UX Direction Gate (runs at stage 5):**

1. Persist every concept rationale in the canonical `wireframes/0N-[slug].md §B`.
2. Apply the Low-Fi substance checklist (wireframes skill). Then run UX Direction Gate and allocate WF-XXX.

**UI-direction approval before FR (stage 6):**

1. After the stage 3 UI-direction checklist completes and the user approves it, verify `Design_Direction.md` §§4–5 (chosen direction + VD annex).
2. FR (Step 6) records only after UI-direction approval (`design_direction.status = "approved"`, non-null `confirmed_at`) is recorded.

### Completion

After Roadmap (stage 8) is approved:
- Display completion summary listing all files created (single files for stages 1-4, master + per-domain for stages 5-8)
- For each doc set show: master file path, per-domain folder, # of per-domain files, total IDs across all files
- ID inventory: WF count, FR count, NFR count, BR/AC/AF/TF/SF/ERR/VR counts, VD count, FS count
- Concept Sprint summary: selected direction (`concept_direction`), Identity Statement signature elements
- UI Design summary: VD ID, strategy (adopt/blend/derive), primary/secondary preset (if any)
- Offer next step: the `ios-spec` skill with `<feature-name>` to begin feature-level spec creation
- Record final status in the project directory

---

## Validation

Validation is performed per-step by reading the `## Checklist` section at end of each template file. The check is self-verified by the agent — there is no external skill to invoke.

**8-stage validation sources:**

| Stage | Validation Source |
|------|-------------------|
| 1 PRD | `Checklist` in `doc-templates/PRD.md` |
| 2 Overview | `Checklist` in `doc-templates/Overview.md` |
| Concept collection | Collection checklist (concept-sprint.md) on `Design_Direction.md` §§1–3; directions, rejected archive, Identity Statement completeness; user-recorded `concept_direction`. **Plus the machine design-direction gate**: `python {{IDE_CONFIG_DIR}}scripts/validate_design_direction.py <spec-dir>` — non-zero blocks Stage 4, and the run is appended to `state.validator_runs`. A checklist ticked in prose is not a gate; this is. |
| 4 Feature Screens | `Checklist` in `doc-templates/Feature_Screen.md` (trace + states + error cover). **Plus the machine handoff gate**: `python {{IDE_CONFIG_DIR}}scripts/validate_handoff.py <spec-dir>` — non-zero blocks Stage 5, and the run is appended to `state.validator_runs`. A checklist ticked in prose is not a gate; this is. Run BARE here (pre-backfill: any WF/FR cite fails). Re-runs AFTER Stage 5 back-filled WF into FS §1 must pass `--allow-backfill`, or the gate correctly fires on the legal back-fill. |
| 5 Wireframes | `Checklist` in `Wireframes.md` master (covers per-domain Checklist; per-domain §A-G structure defined inline in `project-docs-wireframes/SKILL.md` §5.2). **Plus UX Direction Gate** (judgment gate, no weighted rubric — see the UX Direction Gate section of `project-docs-wireframes/SKILL.md` for the evidence rule) for divergent concepts + Functional Prototype evidence. **Plus the machine wireframe gate**: `python {{IDE_CONFIG_DIR}}scripts/validate_wireframe.py <spec-dir>` — non-zero blocks Stage 6, and the run is appended to `state.validator_runs`. A checklist ticked in prose is not a gate; this is. Run BARE here (pre-FR-backfill: any FR cite in the back-fill column fails). Re-runs AFTER Stage 6 back-filled FR into that column must pass `--allow-backfill`, or the gate correctly fires on the legal back-fill. |
| 6 Functional Reqs | `Checklist` in `Functional_Requirements.md` master + `functional-requirements/_fr-skeleton.md` per-domain + `functional-requirements/_fr-uc-traceability.md` cross-cutting. **Plus Layout Leakage items** (contract §Layout Leakage Rule). **Plus the machine FR gate**: `python {{IDE_CONFIG_DIR}}scripts/validate_fr.py <spec-dir>` — non-zero blocks Stage 7, and the run is appended to `state.validator_runs`. A checklist ticked in prose is not a gate; this is. |
| 7 UX Flows | `Checklist` in `UX_Flows.md` master + `ux-flows/_ux-flows-skeleton.md` per-domain + `ux-flows/_cross-cutting-flows.md` cross-cutting. **Checklist only — no machine gate**: Stage 7 ships on checklist + review, and no script gates it. |
| **Stage 3 UI direction** | `Checklist` in `Design_Direction.md` §§4–5 + VD annex. **Plus VD-annex checklist** called by `project-docs-design-direction`. First Glance Preservation checks. |
| 8 Roadmap | `Checklist` in `Project_Implementation_Roadmap.md` master + `roadmap/_roadmap-skeleton.md` per-domain + `roadmap/_dependency-graph.md` + `roadmap/_phase-summary.md`. **Plus the machine roadmap gate**: `python {{IDE_CONFIG_DIR}}scripts/validate_roadmap.py <spec-dir>` — non-zero blocks Stage 8, and the run is appended to `state.validator_runs`. A checklist ticked in prose is not a gate; this is. |

**Note:** `validate_traceability.py` belongs to the execution chain (`execution-implement`, `execution-quality-gates`), not to project-docs — it is never called from this workflow.

---

## Error Handling / Resume

### Resume protocol

When resuming an interrupted workflow:
1. Read `.project-docs-state.json` first. Validate `checklists` for completed steps and `concept_direction` once concept collection passes before scanning for the next document.
2. If checklist evidence is incomplete, hold at the current step and report the exact missing artifact or check. Never infer completion from document presence alone.
2a. Treat unknown top-level state keys (e.g. stray `concept_direction`/`confirmed_at` outside `design_direction`) as drift: canonical keys live under `design_direction.*` per the template — move them there, never read the strays.
3. Scan `specs/[project-name]/` for existing files.
4. For each step's doc set, check both master file AND per-domain folder:
   - Step 2+: master `{Name}.md` + `{name}/` folder with `0N-*.md` files
   - If any per-domain file is missing but the master exists, treat step as incomplete
5. For each existing document (master + per-domain), run the `## Checklist` section at end of its template to verify integrity
6. Skip steps whose docs exist and pass the Checklist
7. Re-enter the chain at the first incomplete step
8. If a document exists but has unchecked **[REQUIRED]** items, offer the user:
   - **Fix**: revise and re-validate the failing document
   - **Recreate**: delete and regenerate from scratch

Never assume a document is complete without Checklist verification.

### Mode handling

**fast mode (default):**
- Skip external research unless user requests it
- Concise output with essential sections only
- Checklists check Core requirements only
- Reduced section depth in documents

**strict mode:**
- Full research with `WebSearch` and `WebFetch` for every evidence claim
- All sections present, detailed content
- Checklists check every criterion
- Complete cross-references and traceability

Switch modes when user explicitly requests. Document the active mode at the start of each step.

### Validation verification between steps

Before advancing from step N to step N+1:
1. Confirm the output file exists at `specs/[project-name]/[DocumentName].md`
2. Confirm the `## Checklist` for step N is complete (every item checked or `DEFERRED` with a user question)
3. Confirm user approved the document
4. Log progress: which step completed, mode used, issues found

If any check fails, hold at the current step and report the issue.

---

## Output Contract

After Roadmap (stage 8) is approved, present:

- **Completion summary** listing all files created (single files for stages 1-4, master + per-domain for stages 5-8)
- **ID inventory** per prefix: WF, FR, NFR, AC, AF, TF, SF, BR, ERR, VR, VD, FS
- **Concept Sprint summary**: selected direction + Identity Statement
- **UI Design summary**: VD ID + strategy + presets
- **Checklist status map**: checklists status per doc (prd, overview, design_direction, featurescreen, fr, wireframes, flows, roadmap)
- **Next-step recommendation**: the `ios-spec` skill with `<feature-name>` for first feature
- **Final status recorded** in project directory

The `.project-docs-state.json` file ends in final state with all `checklists.*` = "approved" and `completed_steps` containing all 8 stage numbers.
