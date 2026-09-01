---
name: project-docs-workflow
description: Orchestrate the 6-step Concept-First project documentation chain (PRD → Use Cases → Prototype Concept + Wireframes → Functional Requirements → UX Flows → Roadmap). Invokes per-doc skills, allocates EI-XXX/VD-XXX IDs, runs Quality Gates, handles resume and mode switching. v2.3 pipeline: Step 3 is the creative core (3A Experience Foundations → 3B Concept Sprint → 3C-3F Wireframes/Prototype → 3G UI Blueprint → 3H High-Fi) driven by mobile-ui-master; UI runs before FR.
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch
---

# PREREQUISITES (read in order before starting)

Before executing this workflow, you MUST read these files:

**Templates (one per step):**

1. `{{IDE_CONFIG_DIR}}doc-templates/PRD.md`
2. `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md` + `{{IDE_CONFIG_DIR}}doc-templates/use-cases/` folder (split format)
3. `{{IDE_CONFIG_DIR}}doc-templates/Experience_Model.md` + `{{IDE_CONFIG_DIR}}doc-templates/experience-model/` folder (split format) **[v2 NEW]**
4. `{{IDE_CONFIG_DIR}}doc-templates/Prototype_Concept.md` **[v2.3 NEW]**
5. `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` + `{{IDE_CONFIG_DIR}}doc-templates/wireframes/` folder (split format)
6. `{{IDE_CONFIG_DIR}}doc-templates/UI_Design.md` + `{{IDE_CONFIG_DIR}}doc-templates/ui-design/` folder (split format) **[v2 NEW]**
7. `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` + `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/` folder (split format)
8. `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md` + `{{IDE_CONFIG_DIR}}doc-templates/ux-flows/` folder (split format)
9. `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` + `{{IDE_CONFIG_DIR}}doc-templates/roadmap/` folder (split format)

**Per-doc skills (one per step):**

10. `{{IDE_CONFIG_DIR}}skills/project-docs-prd/SKILL.md`
11. `{{IDE_CONFIG_DIR}}skills/project-docs-uc/SKILL.md`
12. `{{IDE_CONFIG_DIR}}skills/project-docs-experience/SKILL.md` **[v2 NEW]**
13. `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/SKILL.md`
14. `{{IDE_CONFIG_DIR}}skills/project-docs-fr/SKILL.md`
15. `{{IDE_CONFIG_DIR}}skills/project-docs-flows/SKILL.md`
16. `{{IDE_CONFIG_DIR}}skills/project-docs-ui/SKILL.md` **[v2 NEW]**
17. `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/SKILL.md`
18. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` (sub-spec rule + slug alignment + EI/VD ownership)
19. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` (4-phase process chung)
20. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/SKILL.md` (v1.7+, invoked with `mode=experience` at 3A, `mode=review` targets concept/lowfi/prototype/highfi, and `mode=ui` at 3G)
21. `{{IDE_CONFIG_DIR}}skills/mobile-ui-pencil-renderer/SKILL.md` (separate rendering pipeline used at the 3B/3C/3D/3H handoffs)
22. `{{IDE_CONFIG_DIR}}skills/mobile-ui-pencil-renderer/templates/pencil-manifest.md` (persistent render/review evidence template)

Only after reading all prerequisites, proceed with the workflow below.

## Non-Negotiable Rules

- MUST write files only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`
- MUST NOT skip a step in the chain without explicit user confirmation (v2.3: Step 3A Experience Foundations and 3B Concept Sprint are mandatory — no skip)
- MUST NOT proceed past a failing Quality Check
- MUST NOT overwrite an existing file without user confirmation
- MUST NOT fabricate prerequisite content for missing upstream documents
- MUST invoke per-doc skills for document creation, never inline the content here
- MUST read the `## Quality Check` section at end of each template for validation, never inline the checks here
- MUST pause for user confirmation between steps
- MUST keep section IDs and naming stable across all documents for traceability (EI-XXX and VD-XXX included)
- MUST run the `## Quality Check` section on existing documents before skipping on resume
- **MUST NOT let UC allocate WF-XXX** — UC owns Goal Flow only; WF-XXX allocated only at Step 3F Wireframes
- **MUST NOT let UC, Experience Model, Concept Sprint, or Wireframes choose design token/preset** — Design System selection only at Step 3G UI Blueprint
- **MUST apply Layout Leakage Test** to every FR before accepting it (FR must survive layout swap)
- **MUST NOT let Wireframe silently create FR** — use Design-Discovered Requirement Protocol (WF → candidate → user → UC → FR)
- **MUST require Counter Hypothesis** for Core EI (Supporting mandatory; Commodity allows N/A + justification)
- **MUST enforce loop-back rules** when downstream detects upstream issues (see contract §Loop-back Rules)
- **MUST pause at the 3B Concept handoff** after product directions are persisted and before per-EI composition
- **MUST pause at the 3C Low-Fi handoff** after concept rationale is persisted and before UX Direction Gate / WF allocation
- **MUST pause at the 3H High-Fi handoff** after UI Blueprint approval and block FR until rendered evidence is reviewed and explicitly approved

### State file management

Every project MUST have `.project-docs-state.json` at root, mirroring the template at `{{IDE_CONFIG_DIR}}doc-templates/project-docs-state.json.template` (v2 schema).

**v2 state fields:**
- `project-docs-prd` creates it on first run (after Q6 Size confirmation in Phase 1.5). Schema = `project-docs-state-v2`.
- `project-docs-prd` writes `size` (small/medium/large) + `size_confirmed_at` (ISO timestamp) immediately after user picks.
- `project-docs-experience` writes `experience.status = "gate_passed"` after Experience Gate passes (NOT `confirmed_at` — that's reserved for User Approval).
- `project-docs-wireframes` writes `gate_results.wireframes` after UX Direction Gate passes.
- `project-docs-ui` writes `visual_direction` block (`id`, `strategy`, `primary_preset`, `secondary_preset`, `secondary_scope`, `status = "gate_passed"`) after UI Gate passes (NOT `confirmed_at` — User Approval).
- **Orchestrator** writes `status = "approved"` + `confirmed_at = <ISO>` for `experience` and `visual_direction` AFTER user explicitly says "Approve". Skills never set User Approved state.
- Each subsequent skill updates `current_step`, `completed_steps`, and `gate_results` field for its gate.
- Validator runs append a record to `validator_runs`.
- Resume protocol reads this file FIRST before scanning files.
- Pencil handoffs use `pencil.phase`, `handoff_step`, and `review_target`; Low-Fi and High-Fi use separate status + review-status fields. The aggregate `pencil.review_status` and `approved_at` are final High-Fi approval only.
- `pencil.manifest` points to `pencil/Pencil_Manifest.md`, the persistent per-EI/per-WF evidence index.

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

**v1 → v2 migration:**
- v1 projects: copy `design_system` value to `migration.legacy_design_system`, set `migration.from_schema = "project-docs-state-v1"`, leave `visual_direction.*` as null. Step 3G UI will ask user: Adopt / Inspiration / Ignore.
- Fresh v2 projects: `design_system` field absent, `migration` block present with `from_schema = null`.
- Existing v2.1 Pencil blocks that lack target-specific fields are extended in place with `phase = "idle"`, null `handoff_step`/`review_target`, separate Low-Fi/High-Fi review statuses, and the manifest path. Never treat a legacy aggregate `review_status = "passed"` as High-Fi approval; reconstruct manifest evidence and obtain explicit High-Fi approval first.

If the state file is missing on resume, default `size = "medium"` (backward compat for old projects).

# Project Docs Workflow

## When to Use

- User invokes `/ios-project-docs [project-name]` to start a new project doc set
- User invokes `/ios-project-docs [project-name] --continue` to resume an interrupted set
- All six project documents need to be created or updated end-to-end (the Product Overview section inside PRD may be skipped if `size=small` with user confirmation)

## Objective

Orchestrate the full v2.3 documentation chain (6 steps). Delegate document creation to per-doc skills, validation to the `## Quality Check` section at the end of each template, and lifecycle steps to `project-docs-lifecycle`. Allocate `EI-XXX` IDs in Experience Foundations (3A) and `VD-XXX` IDs in UI Blueprint (3G). Enforce v2.3 non-negotiables: UC owns Goal Flow only (no WF-XXX); Experience Model owns EI only (no WF-XXX, no design tokens); Wireframes owns WF-XXX (no design tokens); UI Design owns VD-XXX + design tokens; Concept Sprint direction selection is a user decision.

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/` does not exist OR only contains files for completed stages
- All v2.3 templates exist in `{{IDE_CONFIG_DIR}}doc-templates/` (incl. Prototype_Concept.md; Project_Overview.md retired)
- All ten per-doc skills loaded (6 step skills + project-docs-contract + project-docs-lifecycle + supporting)
- `mobile-ui-master` v1.7+ and `mobile-ui-pencil-renderer` available for Screen Value, creative information composition, Concept Gate, and target-specific Concept/Low-Fi/High-Fi review handoffs
- User has confirmed project scope and naming
- For v1 projects resuming, see contract §v1 → v2 Migration Rules

---

## Document Chain

Each step produces a **master index** + **per-domain files** (split format from Step 2 onward). Steps must run in order because downstream docs depend on upstream ones.

**v2.3 6-step Concept-First pipeline:**

| Step | Document | Per-doc skill | Quality gate | Depends on | Template + folder |
|------|----------|--------------|-------------|-----------|---------------------|
| 1 | PRD.md (incl. Product Overview section + §7.2.1 for medium/large) | project-docs-prd | gate-prd | none | PRD.md |
| 2 | Use_Cases.md + use-cases/ | project-docs-uc | gate-uc | PRD | Use_Cases.md + use-cases/ folder |
| **3** | **Prototype_Concept.md + Experience_Model.md + experience-model/ + Wireframes.md + wireframes/ + UI_Design.md + ui-design/ (3A→3H)** | **project-docs-experience → project-docs-wireframes → project-docs-ui** | **gate-experience, gate-concept, gate-wireframes, gate-ui** | **PRD, UC** | **Prototype_Concept.md + Experience_Model.md/ + Wireframes.md/ + UI_Design.md/ folders** |
| 4 | Functional_Requirements.md + functional-requirements/ | project-docs-fr | gate-fr | PRD, UC, EI, WF, UI Blueprint | Functional_Requirements.md + functional-requirements/ folder |
| 5 | UX_Flows.md + ux-flows/ | project-docs-flows | gate-flows | PRD, UC, WF, FR, EI | UX_Flows.md + ux-flows/ folder |
| 6 | Project_Implementation_Roadmap.md + roadmap/ | project-docs-roadmap | gate-roadmap | all above + High-Fi Render-Validated | Project_Implementation_Roadmap.md + roadmap/ folder |

**Step 3 internal segments:** 3A Experience Foundations (project-docs-experience) → 3B Product Concept Sprint (concept-sprint.md, `/pencil-ui --concept`) → 3C Divergent Concepts + Low-Fi → 3D Prototype Sprint → 3E Critique/Stress → 3F UX Direction Gate + WF allocation → 3G UI Blueprint (project-docs-ui) → 3H High-Fi (`/pencil-ui --highfi`).

**Slug alignment** (Steps 2-6): per-domain files share the same `{NN}-{slug}.md` filename across `use-cases/`, `experience-model/`, `wireframes/`, `functional-requirements/`, `ux-flows/`, `ui-design/`, `roadmap/`. Index `{NN}` matches PRD feature-group order.

**Sub-spec rule**: per-doc triggers (see `project-docs-contract` §Sub-Spec Splitting):
- UC / WF / FR / UX Flow / Roadmap: >5 High-priority items OR >15 total items OR >~500 dòng.
- **Experience Model: >8 EI/domain OR >~500 dòng** (effective: selected concepts + rejected archive + matrices + reasoning).
- **UI Design: >8 WF designs/domain OR >~500 dòng** (split theo sub-feature, không theo technical layer).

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

### Pencil handoff checkpoints

The renderer is a separate pipeline. This orchestrator prepares durable inputs, records the handoff in state, and pauses; it does not manipulate the Pencil canvas itself.

**3B — Concept boards before per-EI composition:**

1. Persist every product-level direction in `Prototype_Concept.md` (directions + rejected archive + Identity Statement).
2. Create/update `pencil/Pencil_Manifest.md` from the installed template.
3. Set `pencil.phase = "concept"`, `handoff_step = 3`, `review_target = "concept"`, and `concept_status = "requested"`.
4. Pause with `/pencil-ui <project> --concept`.
5. Resume only when Concept Gate §18.6 passes (`concept_review_status = "passed"`), present scored directions, and record the user-selected `concept_direction`.

**3C — Low-Fi before UX Direction Gate:**

1. Persist every concept rationale in the canonical `wireframes/0N-[slug].md §B` before pausing.
2. Set `pencil.phase = "lowfi"`, `handoff_step = 3`, `review_target = "lowfi"`, and `lowfi_status = "requested"`.
3. Pause with `/pencil-ui <project> --lowfi`.
4. Resume only when Low-Fi is `reviewed`, `lowfi_review_status = "passed"`, and the manifest contains evidence for every required concept. Then run UX Direction Gate and allocate WF-XXX.

**3H — High-Fi before FR:**

1. After the UI Blueprint passes its gate and the user approves it, create/update manifest rows for every approved WF state/variant.
2. Set `pencil.phase = "highfi"`, `handoff_step = 3`, `review_target = "highfi"`, and `highfi_status = "requested"`.
3. Pause with `/pencil-ui <project> --highfi`.
4. FR (Step 4) remains blocked until High-Fi is `reviewed`, `highfi_review_status = "passed"`, aggregate `review_status = "passed"`, `approved_at` is non-null, manifest evidence is complete, and `UI_Design.md` says `Render-Validated`.

### Step 10: Completion

After Roadmap (Step 6) is approved:
- Display completion summary listing all files created (master + per-domain for Steps 2-6)
- For each doc set show: master file path, per-domain folder, # of per-domain files, total IDs across all files
- ID inventory: UC count, EI count, WF count, FR count, NFR count, BR/AC/AF/TF/SF/ERR/VR counts, VD count
- Concept Sprint summary: selected direction (`concept_direction`), Identity Statement signature elements, Concept Gate score
- For Experience Model: number of Core EI vs Supporting EI vs Commodity EI; Experience Gate score
- For UI Design: VD ID, strategy (adopt/blend/derive), primary/secondary preset (if any), UI Gate score
- Offer next step: `/ios-spec <feature-name>` to begin feature-level spec creation
- Record final status in the project directory

> **Note:** `project-docs-review` is available as a standalone tool (invoke directly when needed) but is not part of the standard pipeline. Each per-doc skill's Quality Check already covers traceability, orphan IDs, and placeholders.

---

## Validation

Validation is performed per-step by reading the `## Quality Check` section at end of each template file. The check is self-verified by the agent — there is no external skill to invoke.

**v2.3 6-step validation sources:**

| Step | Validation Source |
|------|-------------------|
| 1 PRD | `Quality Check` in `doc-templates/PRD.md` |
| 2 Use Cases | `Quality Check` in `Use_Cases.md` master + `use-cases/_domain-skeleton.md` per-domain + `use-cases/_screen-uc-coverage.md` cross-cutting |
| **3A Experience** [v2 NEW] | `Quality Check` in `Experience_Model.md` master + `experience-model/_experience-skeleton.md` per-domain + `experience-model/_uc-ei-coverage.md` mandatory matrix. **Plus Experience Gate rubric** (mobile-ui-master §18.1) called by `project-docs-experience`. |
| **3B Concept Sprint** [v2.3 NEW] | Concept Gate §18.6 (mobile-ui-master) via `/pencil-ui --concept` auto-review; `Prototype_Concept.md` completeness (directions, rejected archive, Identity Statement); user-recorded `concept_direction`. |
| 3C Wireframes | `Quality Check` in `Wireframes.md` master (covers per-domain Quality Check; per-domain §A-G structure defined inline in `project-docs-wireframes/SKILL.md §5.2`). **Plus UX Direction Gate rubric** (see contract §Scaling Guidance or wireframe skill) for divergent concepts + Functional Prototype evidence. |
| 4 Functional Reqs | `Quality Check` in `Functional_Requirements.md` master + `functional-requirements/_fr-skeleton.md` per-domain + `functional-requirements/_fr-uc-traceability.md` cross-cutting. **Plus Layout Leakage Test** (contract §Layout Leakage Rule). |
| 5 UX Flows | `Quality Check` in `UX_Flows.md` master + `ux-flows/_ux-flows-skeleton.md` per-domain + `ux-flows/_cross-cutting-flows.md` cross-cutting |
| **3G UI Design** [v2 NEW] | `Quality Check` in `UI_Design.md` master + `ui-design/_ui-skeleton.md` per-domain + `ui-design/_visual-direction-contract.md`. **Plus UI Gate rubric** (mobile-ui-master §18.2) called by `project-docs-ui`. First Glance Preservation hard checks. |
| 6 Roadmap | `Quality Check` in `Project_Implementation_Roadmap.md` master + `roadmap/_roadmap-skeleton.md` per-domain + `roadmap/_dependency-graph.md` + `roadmap/_phase-summary.md` |

---

## Error Handling / Resume

### Resume protocol

When resuming an interrupted workflow:
1. Read `.project-docs-state.json` first. If `pencil.handoff_step` is 3, validate the corresponding target-specific review state (`concept_*` / `lowfi_*` / `prototype_*` / `highfi_*`) and manifest before scanning for the next document.
2. If handoff evidence is incomplete, remain paused and report the exact `/pencil-ui` action required. Never infer completion from screenshots or document presence alone.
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

After Roadmap (Step 6) is approved, present:

- **Completion summary** listing all files created (master + per-domain for Steps 2-6, single file for Step 1)
- **ID inventory** per prefix: UC, EI, WF, FR, NFR, AC, AF, TF, SF, BR, ERR, VR, VD
- **Concept Sprint summary**: selected direction + Identity Statement + Concept Gate score
- **Experience Model summary**: Core/Supporting/Commodity EI counts, Experience Gate score
- **UI Design summary**: VD ID + strategy + presets + UI Gate score
- **Gate results map**: status of all gates (prd, uc, concept, experience, wireframes, ui, fr, flows, roadmap)
- **Next-step recommendation**: `/ios-spec <feature-name>` for first feature
- **Final status recorded** in project directory

The `.project-docs-state.json` file ends in final state with all `gate_results.*` = "passed" and `completed_steps` containing all 6 step numbers.
