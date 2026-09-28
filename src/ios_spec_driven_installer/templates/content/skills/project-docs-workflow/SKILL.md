---
name: project-docs-workflow
description: Orchestrate the 8-stage Concept-First project documentation chain (PRD → Overview → Design Direction → screenFeature → function → wireframe → UX Flow → Roadmap). Invokes per-doc skills, runs Quality Gates, handles resume and mode switching. UI direction runs before function; wireframe runs after.
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch
---

# PREREQUISITES (read in order before starting)

Before executing this workflow, you MUST read these files:

**Templates (one per stage):**

1. `{{IDE_CONFIG_DIR}}doc-templates/PRD.md` (incl. Product Truth §5)
2. `{{IDE_CONFIG_DIR}}doc-templates/Overview.md` (medium/large; skipped when small)
3. `{{IDE_CONFIG_DIR}}doc-templates/Design_Direction.md` **[stages 3B+3G persist target]**
4. `{{IDE_CONFIG_DIR}}doc-templates/Feature_Screen.md` (one per screen)
5. `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` + `{{IDE_CONFIG_DIR}}doc-templates/wireframes/` folder (split format)
6. `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` + `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/` folder (split format)
7. `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md` + `{{IDE_CONFIG_DIR}}doc-templates/ux-flows/` folder (split format)
8. `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` + `{{IDE_CONFIG_DIR}}doc-templates/roadmap/` folder (split format)

**Per-doc skills (one per stage):**

9. `{{IDE_CONFIG_DIR}}skills/project-docs-prd/SKILL.md`
10. `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/SKILL.md` (Feature Screens at stage 4, wireframes at stage 6)
11. `{{IDE_CONFIG_DIR}}skills/project-docs-fr/SKILL.md`
12. `{{IDE_CONFIG_DIR}}skills/project-docs-flows/SKILL.md`
13. `{{IDE_CONFIG_DIR}}skills/project-docs-ui/SKILL.md`
14. `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/SKILL.md`
15. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` (sub-spec rule + slug alignment + ID ownership)
16. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` (4-phase process chung)
17. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/SKILL.md` (v1.7+, `mode=review` rubric/substance criteria for concept/lowfi/prototype, and `mode=ui` at 3G)

Only after reading all prerequisites, proceed with the workflow below.

## Non-Negotiable Rules

- MUST write files only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`
- MUST NOT skip a stage in the chain without explicit user confirmation (Concept Sprint 3B and UI direction 3G are mandatory — no skip)
- MUST NOT proceed past a failing Quality Check
- MUST NOT overwrite an existing file without user confirmation
- MUST NOT fabricate prerequisite content for missing upstream documents
- MUST invoke per-doc skills for document creation, never inline the content here
- MUST read the `## Quality Check` section at end of each template for validation, never inline the checks here
- MUST pause for user confirmation between steps
- MUST keep section IDs and naming stable across all documents for traceability (WF-XXX, VD-XXX and FS-XXX included)
- MUST run the `## Quality Check` section on existing documents before skipping on resume
- **MUST NOT let PRD allocate WF-XXX** — PRD owns Product Truth only; WF-XXX allocated only at stage 6 Wireframes
- **MUST NOT let PRD, concept, or wireframes choose design token/preset** — Design System selection only at 3G UI direction
- **MUST apply Layout Leakage Test** to every FR before accepting it (FR must survive layout swap)
- **MUST NOT let Wireframe silently create FR** — use Design-Discovered Requirement Protocol (FS/DD → candidate → PRD §5 → FR)
- **MUST require Counter Hypothesis** for Core screens (Supporting mandatory; Commodity allows N/A + justification)
- **MUST enforce loop-back rules** when downstream detects upstream issues (see contract §Loop-back Rules)
- **MUST record Concept Gate rubric results in Design_Direction before per-screen composition** (3B checkpoint, no pause)
- **MUST complete the Low-Fi substance check** after concept rationale is persisted and before UX Direction Gate / WF allocation (3C checkpoint, no pause)
- **MUST complete the 3H design validation sign-off** after UI Blueprint approval and block FR until the sign-off is recorded

### State file management

Every project MUST have `.project-docs-state.json` at root, mirroring the template at `{{IDE_CONFIG_DIR}}doc-templates/project-docs-state.json.template` (v4 schema).

**v4 state fields:**
- `project-docs-prd` creates it on first run (after Q6 Size confirmation in Phase 1.5). Schema = `project-docs-state-v4`.
- `project-docs-prd` writes `size` (small/medium/large) + `size_confirmed_at` (ISO timestamp) immediately after user picks.
- `project-docs-wireframes` writes `gate_results.wireframes` after UX Direction Gate passes.
- `project-docs-ui` writes `design_direction` block (`concept_direction`, `ui_strategy`, `status = "gate_passed"`) after UI Gate passes (NOT `confirmed_at` — User Approval).
- **Orchestrator** writes `status = "approved"` + `confirmed_at = <ISO>` for `design_direction` and `featurescreen` AFTER user explicitly says "Approve". Skills never set User Approved state.
- Each subsequent skill updates `current_step`, `completed_steps`, and `gate_results` field for its gate.
- Validator runs append a record to `validator_runs`.
- Resume protocol reads this file FIRST before scanning files.

**State lifecycle (v2):**

```text
pending
  ↓ (skill produces artifact)
generated
  ↓ (skill self-verifies via Quality Check + Gate)
gate_passed
  ↓ (orchestrator presents summary to user)
approved           ← user says "Approve"
  (or)
modified          ← user says "Modify" → loop back to skill
paused            ← user says "Pause" → record progress for resume
```

`gate_results.<step>` is set to `"passed"` by the skill when gate passes.
`status` and `confirmed_at` are set to `"approved"` + ISO timestamp by the orchestrator ONLY after user "Approve".

Skills NEVER set User Approved state. This separation prevents skills from conflating self-verification with user authorization.

**Schema migration history:**
- v1 → v2/v3: see `migration.legacy_design_system` + `migration.from_schema` values in old state files.
- v3 → v4: see the migration note in the entry skill state block (pre-v4 blocks become `design_direction` + `featurescreen`).
- Fresh projects: `migration` block present with `from_schema = null`.

If the state file is missing on resume, default `size = "medium"` (backward compat for old projects).

# Project Docs Workflow

## When to Use

- User invokes the `ios-project-docs` skill with `[project-name]` to start a new project doc set
- User invokes the `ios-project-docs` skill with `[project-name] --continue` to resume an interrupted set
- All eight project stages need to be created or updated end-to-end (the `Overview.md` file may be skipped if `size=small` with user confirmation)

## Objective

Orchestrate the full 8-stage documentation chain. Delegate document creation to per-doc skills, validation to the `## Quality Check` section at the end of each template, and lifecycle steps to `project-docs-lifecycle`. Enforce chain non-negotiables: PRD owns Product Truth (§5, no WF-XXX); Design Direction owns concept + UI direction + perceptual contracts; wireframes own WF-XXX (no design tokens, allocated at stage 6); UI direction owns VD-XXX + design tokens; Concept Sprint direction selection is a user decision.

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/` does not exist OR only contains files for completed stages
- All v2.3 templates exist in `{{IDE_CONFIG_DIR}}doc-templates/` (incl. Design_Direction.md; Project_Overview.md retired)
- All ten per-doc skills loaded (6 step skills + project-docs-contract + project-docs-lifecycle + supporting)
- `mobile-ui-master` v1.7+ available for Screen Value, creative information composition, Concept Gate rubric, Low-Fi/Prototype substance criteria, and `mode=ui` at 3G
- User has confirmed project scope and naming
- For v1 projects resuming, see contract §v1 → v2 Migration Rules

---

## Document Chain

Each step produces a **master index** + **per-domain files** (split format from Step 2 onward). Steps must run in order because downstream docs depend on upstream ones.

**8-stage chain:**

| Stage | Document | Per-doc skill | Quality gate | Depends on | Template + folder |
|------|----------|--------------|-------------|-----------|---------------------|
| 1 | PRD.md + Overview.md (medium/large) | project-docs-prd | gate-prd | none | PRD.md + Overview.md |
| 2 | Overview.md (medium/large) | project-docs-prd | overview QC | PRD | Overview.md |
| 3 | Design_Direction.md §§1–5 | project-docs-design-direction (Phase A → 3B/3G orchestration) → project-docs-ui (VD production) | gate-concept, gate-ui | PRD, Overview | Design_Direction.md |
| 4 | Feature_Screen.md per screen (`FS-XXX`) | project-docs-wireframes | gate-fs | PRD, Overview, Design Direction | Feature_Screen.md |
| 5 | Functional_Requirements.md + functional-requirements/ | project-docs-fr | gate-fr | PRD, Overview, Design Direction, FS | Functional_Requirements.md + functional-requirements/ folder |
| 6 | Wireframes.md + wireframes/ + WF allocation | project-docs-wireframes | gate-wireframes | PRD, Design Direction, FS | Wireframes.md + wireframes/ folder |
| 7 | UX_Flows.md + ux-flows/ | project-docs-flows | gate-flows | PRD, WF, FR, FS | UX_Flows.md + ux-flows/ folder |
| 8 | Project_Implementation_Roadmap.md + roadmap/ | project-docs-roadmap | gate-roadmap | all above + 3H sign-off | Project_Implementation_Roadmap.md + roadmap/ folder |

**Stage 3 segments:** 3B Product Concept Sprint (design-direction skill; concept-sprint.md, Concept Gate rubric on doc-artifacts) → 3G UI direction (project-docs-ui, UI Gate) → 3H Design Validation sign-off.

**Slug alignment** (stages 5-8): per-domain files share the same `{NN}-{slug}.md` filename across `wireframes/`, `functional-requirements/`, `ux-flows/`, `roadmap/`. Index `{NN}` matches PRD feature-group order.

**Sub-spec rule**: per-doc triggers (see `project-docs-contract` §Sub-Spec Splitting):
- WF / FR / UX Flow / Roadmap: >5 High-priority items OR >15 total items OR >~500 dòng.

Templates live in `{{IDE_CONFIG_DIR}}doc-templates/`.

All output files go to `{{IDE_CONFIG_DIR}}specs/[project-name]/`.

---

## Workflow

### Step-by-step execution protocol

For each step in the chain:

1. **Check prerequisites**: verify all upstream documents exist in `{{IDE_CONFIG_DIR}}specs/[project-name]/`
2. **Invoke per-doc skill**: use the skill listed in the chain table
3. **Run Quality Check**: read the `## Quality Check` section at end of each template file (master + per-domain + cross-cutting as applicable) — self-verify every item
4. **Quality Check decision**:
   - Pass: ask user to confirm before proceeding to next step
   - Fail: report failing items, require fixes, loop back to step 2
5. **User confirmation**: pause after each document and ask:
   - **Approve**: proceed to next step
   - **Modify**: revise current document, re-run Quality Check
   - **Pause**: stop workflow, record progress for resume

### Stage 3 evidence checkpoints (doc-artifacts, no renders, no pauses)

**3B — Concept directions before per-screen composition:**

1. Persist every product-level direction in `Design_Direction.md` §§1–3 (directions + rejected archive + Identity Statement).
2. Apply the Concept Gate rubric (§18.6) to the doc directions; record per-direction scores.
3. Present scored directions; record the user-selected `concept_direction`.

**3C — Low-Fi substance before UX Direction Gate (runs at stage 6):**

1. Persist every concept rationale in the canonical `wireframes/0N-[slug].md §B`.
2. Apply the Low-Fi substance check (§18.4 criteria). Then run UX Direction Gate and allocate WF-XXX.

**3H — Design validation before FR:**

1. After the UI Blueprint passes its gate and the user approves it, verify `Design_Direction.md` §§4–5 (chosen direction + VD annex).
2. FR (Step 4) remains blocked until the 3H design validation sign-off (`gate_results.ui = "passed"`, `visual_direction.status = "approved"`, non-null `confirmed_at`) is recorded.

### Completion

After Roadmap (stage 8) is approved:
- Display completion summary listing all files created (single files for stages 1-4, master + per-domain for stages 5-8)
- For each doc set show: master file path, per-domain folder, # of per-domain files, total IDs across all files
- ID inventory: WF count, FR count, NFR count, BR/AC/AF/TF/SF/ERR/VR counts, VD count, FS count
- Concept Sprint summary: selected direction (`concept_direction`), Identity Statement signature elements, Concept Gate score
- UI Design summary: VD ID, strategy (adopt/blend/derive), primary/secondary preset (if any), UI Gate score
- Offer next step: the `ios-spec` skill with `<feature-name>` to begin feature-level spec creation
- Record final status in the project directory

> **Note:** `project-docs-review` is available as a standalone tool (invoke directly when needed) but is not part of the standard pipeline. Each per-doc skill's Quality Check already covers traceability, orphan IDs, and placeholders.

---

## Validation

Validation is performed per-step by reading the `## Quality Check` section at end of each template file. The check is self-verified by the agent — there is no external skill to invoke.

**8-stage validation sources:**

| Stage | Validation Source |
|------|-------------------|
| 1 PRD | `Quality Check` in `doc-templates/PRD.md` |
| 2 Overview | `Quality Check` in `doc-templates/Overview.md` |
| **3B Concept Sprint** | Concept Gate rubric §18.6 (mobile-ui-master) on `Design_Direction.md` §§1–3; directions, rejected archive, Identity Statement completeness; user-recorded `concept_direction`. |
| 4 Feature Screens | `Quality Check` in `doc-templates/Feature_Screen.md` (trace + states + error cover) |
| 5 Functional Reqs | `Quality Check` in `Functional_Requirements.md` master + `functional-requirements/_fr-skeleton.md` per-domain + `functional-requirements/_fr-uc-traceability.md` cross-cutting. **Plus Layout Leakage Test** (contract §Layout Leakage Rule). |
| 6 Wireframes | `Quality Check` in `Wireframes.md` master (covers per-domain Quality Check; per-domain §A-G structure defined inline in `project-docs-wireframes/SKILL.md §5.2`). **Plus UX Direction Gate** (judgment gate, no weighted rubric — see `project-docs-wireframes/SKILL.md:227` for the evidence rule) for divergent concepts + Functional Prototype evidence. |
| 7 UX Flows | `Quality Check` in `UX_Flows.md` master + `ux-flows/_ux-flows-skeleton.md` per-domain + `ux-flows/_cross-cutting-flows.md` cross-cutting |
| **3G UI Direction** | `Quality Check` in `Design_Direction.md` §§4–5 + VD annex. **Plus UI Gate rubric** (mobile-ui-master §18.2) called by `project-docs-ui`. First Glance Preservation hard checks. |
| 8 Roadmap | `Quality Check` in `Project_Implementation_Roadmap.md` master + `roadmap/_roadmap-skeleton.md` per-domain + `roadmap/_dependency-graph.md` + `roadmap/_phase-summary.md` |

---

## Error Handling / Resume

### Resume protocol

When resuming an interrupted workflow:
1. Read `.project-docs-state.json` first. Validate `gate_results` for completed steps and `concept_direction` once 3B passes before scanning for the next document.
2. If gate evidence is incomplete, hold at the current step and report the exact missing artifact or check. Never infer completion from document presence alone.
3. Scan `{{IDE_CONFIG_DIR}}specs/[project-name]/` for existing files.
4. For each step's doc set, check both master file AND per-domain folder:
   - Step 2+: master `{Name}.md` + `{name}/` folder with `0N-*.md` files
   - If any per-domain file is missing but the master exists, treat step as incomplete
5. For each existing document (master + per-domain), run the `## Quality Check` section at end of its template to verify integrity
6. Skip steps whose docs exist and pass the Quality Check
7. Re-enter the chain at the first incomplete step
8. If a document exists but fails the Quality Check, offer the user:
   - **Fix**: revise and re-validate the failing document
   - **Recreate**: delete and regenerate from scratch

Never assume a document is complete without Quality Check verification.

### Mode handling

**fast mode (default):**
- Skip external research unless user requests it
- Concise output with essential sections only
- Quality gates check Core requirements only
- Reduced section depth in documents

**strict mode:**
- Full research with `WebSearch` and `WebFetch` for every evidence claim
- All sections present, detailed content
- Quality gates check every criterion
- Complete cross-references and traceability

Switch modes when user explicitly requests. Document the active mode at the start of each step.

### Validation verification between steps

Before advancing from step N to step N+1:
1. Confirm the output file exists at `{{IDE_CONFIG_DIR}}specs/[project-name]/[DocumentName].md`
2. Confirm the `## Quality Check` for step N passed (every item checked)
3. Confirm user approved the document
4. Log progress: which step completed, mode used, issues found

If any check fails, hold at the current step and report the issue.

---

## Output Contract

After Roadmap (stage 8) is approved, present:

- **Completion summary** listing all files created (single files for stages 1-4, master + per-domain for stages 5-8)
- **ID inventory** per prefix: WF, FR, NFR, AC, AF, TF, SF, BR, ERR, VR, VD, FS
- **Concept Sprint summary**: selected direction + Identity Statement + Concept Gate score
- **UI Design summary**: VD ID + strategy + presets + UI Gate score
- **Gate results map**: status of all gates (prd, concept, wireframes, ui, fr, flows, roadmap, featurescreen)
- **Next-step recommendation**: the `ios-spec` skill with `<feature-name>` for first feature
- **Final status recorded** in project directory

The `.project-docs-state.json` file ends in final state with all `gate_results.*` = "passed" and `completed_steps` containing all 8 stage numbers.
