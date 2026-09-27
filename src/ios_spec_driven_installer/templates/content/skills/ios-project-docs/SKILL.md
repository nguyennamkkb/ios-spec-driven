---
name: ios-project-docs
description: Create project documentation (PRD, Use Cases, Prototype Concept + Wireframes, FR, UX Flows, Roadmap) — 6-step Concept-First pipeline v2.3
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch, Bash
---

# Create Project Documentation

> Entry-point skill. Delegates to `project-docs-workflow`; entry point only — no logic lives here.

Create full project documentation for `<project-name> [options]`.

## Options (parse from the skill input)

- `--size small`: skip the Product Overview section inside Step 1 after user confirmation, 14-source research target, 1–2 roadmap phases, relaxed sub-spec rule
- `--size medium` (default): full pipeline, 28-source research target, 2–4 roadmap phases, normal sub-spec rule
- `--size large`: full pipeline, 35+ source research target, 4+ roadmap phases, strict sub-spec rule
- `--strict`: fail on Major severity too (default: only Critical/Hard-Fail blocks progression)
- `--continue`: resume from `.project-docs-state.json`

### Deprecated / removed

- `--design-system [name]`: **DEPRECATED**. Design-system strategy is decided only at Step 3G UI Blueprint (Adopt / Blend / Derive).
- `--visual-direction [id]`: **REMOVED**. Visual Direction cannot be pre-declared because that bypasses Step 3G reasoning and violates **No Premature Styling**.

> Screen count is a planning heuristic only — never a pass/fail quality quota.

---

## Skills Used at Each Step

| Step | Skills invoked (in order) |
|---|---|
| 1 | `project-docs-prd` |
| 2 | `project-docs-uc` |
| 3 | `project-docs-experience` → `project-docs-wireframes` (+ `references/concept-sprint.md`) → `project-docs-ui` — with `mobile-ui-master` (mode=experience / review / ui) and `mobile-ui-pencil-renderer` (`--concept` / `--lowfi` / `--prototype` / `--highfi`) |
| 4 | `project-docs-fr` |
| 5 | `project-docs-flows` |
| 6 | `project-docs-roadmap` |

Supporting skills (all steps): `project-docs-lifecycle`, `project-docs-contract`.

---

## Quality Check Integration

- After each step, run the corresponding template `## Quality Check`.
- Step 3 runs, in order: **Experience Gate** (`mobile-ui-master §18.1`, at 3A), **Concept Gate** (`mobile-ui-master §18.6`, at 3B), **Low-Fi Evidence Gate + Functional Prototype Evidence + UX Direction Gate** (at 3C–3F), **UI Gate** (`mobile-ui-master §18.2`, at 3G), **Review Gate** (`mobile-ui-master §18.3`, at 3H).
- Critical / Hard-Fail blocks progression. Major warns unless `--strict`.

---

## State File (`.project-docs-state.json`)

Schema: `project-docs-state-v3`

Stores:

- `size`, `size_confirmed_at`
- `experience.{status, confirmed_at}`
- `visual_direction.{id, strategy, primary_preset, secondary_preset, secondary_scope, status, confirmed_at}`
- `pencil.{phase, handoff_step, review_target, concept_status, concept_review_status, concept_direction, lowfi_status, lowfi_review_status, prototype_status, prototype_review_status, highfi_status, highfi_review_status, review_status, manifest, approved_at}`
- `migration.{from_schema, legacy_design_system}`
- `current_step`, `completed_steps`, `gate_results`

`pencil.phase` enum: `idle | concept | lowfi | prototype | highfi | complete`.

### State ownership

**Per-doc skills own:**
- `status = "gate_passed"`
- `gate_results.<step> = "passed"`

**Orchestrator owns:**
- `status = "approved"`
- `confirmed_at`
- `completed_steps`
- Pencil handoff intent:
  - `phase`
  - `handoff_step`
  - `review_target`
  - `*_status = "requested"`
  - `concept_direction` after explicit user direction choice
- `pencil.approved_at` after explicit final High-Fi approval

**mobile-ui-pencil-renderer owns:**
- `concept_status: requested → rendered → reviewed`
- `concept_review_status`
- `lowfi_status: requested → rendered → reviewed`
- `lowfi_review_status`
- `prototype_status: requested → rendered → reviewed`
- `prototype_review_status`
- `highfi_status: requested → rendered → reviewed`
- `highfi_review_status`
- `review_status`
- Pencil Manifest evidence
- `UI_Design.md` Visual Status metadata only

Renderer never sets user-approved state.

After each render, the renderer auto-invokes `mobile-ui-master mode=review` for the active target:
- `target=concept` → Concept Gate §18.6 (sets `concept_review_status`)
- `target=lowfi` → Low-Fi Evidence Gate §18.4 (sets `lowfi_review_status`)
- `target=prototype` → Functional Prototype Evidence Check §18.5 (sets `prototype_review_status`)
- `target=highfi` → Review Gate §18.3 (sets `highfi_review_status`)

### v2 → v3 migration

In-flight v2 projects: extend the existing `pencil` block in place with `phase = "idle"`, null `concept_status`/`concept_review_status`/`concept_direction`, and keep all legacy statuses. Never treat legacy aggregate `review_status = "passed"` as High-Fi approval. Set `migration.from_schema = "project-docs-state-v2"`.

---

# Workflow: 6 Steps in Order

For each step:

1. Read only:
   - required template(s), and
   - explicitly required upstream artifacts.
2. Invoke the listed per-doc skill.
3. Run template Quality Check + relevant Gate.
4. Persist state.
5. Ask user: **Approve / Modify / Pause**.
6. Never bypass required Pencil evidence.

| Step | Document | Per-Doc Skill | Gate |
|---|---|---|---|
| 1 | `PRD.md` (incl. Product Overview section for medium/large) | `project-docs-prd` | PRD Quality Check |
| 2 | `Use_Cases.md` + `use-cases/` | `project-docs-uc` | UC Quality Check |
| **3** | **`Prototype_Concept.md` + `Experience_Model.md` + `experience-model/` + `Wireframes.md` + `wireframes/` + `UI_Design.md` + `ui-design/`** | **`project-docs-experience` → `project-docs-wireframes` → `project-docs-ui`** | **Experience Gate §18.1 + Concept Gate §18.6 + Low-Fi §18.4 + Prototype §18.5 + UX Direction Gate + UI Gate §18.2 + Review Gate §18.3** |
| 4 | `Functional_Requirements.md` + `functional-requirements/` | `project-docs-fr` | FR Gate + Layout Leakage Test |
| 5 | `UX_Flows.md` + `ux-flows/` | `project-docs-flows` | Flow Gate |
| 6 | `Project_Implementation_Roadmap.md` + `roadmap/` | `project-docs-roadmap` | Roadmap Gate |

---

## Step 1: PRD.md (+ Product Overview section)

1. Read `{{IDE_CONFIG_DIR}}doc-templates/PRD.md`
2. Invoke `project-docs-prd`
3. Confirm project size and persist `size + size_confirmed_at`
4. For `size = medium|large`: produce the **Product Overview & Technical Direction** section inside `PRD.md` (vision summary, architecture direction, tech stack, execution notes — absorbed from the retired Project_Overview). For `size = small`: skip this section after user confirmation.
5. Run Quality Check
6. Ask user: **Approve / Modify / Pause**

---

## Step 2: Use_Cases.md

After Step 1 approved.

1. Read `doc-templates/Use_Cases.md` + approved PRD (including its Product Overview section)
2. Invoke `project-docs-uc`
3. Produce master + per-domain + `GF-XXX` Goal Flows
4. UC owns **Product Truth**, not screen design
5. UC may contain **Experience Implications**, but MUST NOT allocate EI/WF/VD
6. Run Quality Check
7. Ask user: **Approve / Modify / Pause**

UC MUST NOT prescribe:
- grid/card layout
- screen composition
- content zones
- visual style
- design system

---

# Step 3: Prototype Concept + Wireframes (Creative Core)

Step 3 is the creative center of the pipeline. It runs 3A → 3H in order and ends only when High-Fi is Render-Validated. `mobile-ui-master` drives every creative judgment; `mobile-ui-pencil-renderer` produces every piece of visual evidence.

## 3A — Experience Foundations

1. Read:
   - `doc-templates/Experience_Model.md`
   - `experience-model/_experience-skeleton.md`
   - `_uc-ei-coverage.md`
   - approved Use Cases + relevant PRD constraints
2. Invoke `project-docs-experience`
   - internally calls `mobile-ui-master mode=experience`
3. Generate:
   - `EI-XXX`
   - **Experience / Perceptual Value Contract**
   - First Glance
   - Scan Trace
   - Attention Architecture
   - Interaction Gravity
   - Counter Hypothesis
   - divergent value carriers / mental models
   - `_uc-ei-coverage.md`
4. Run Experience Gate §18.1 + template Quality Check
5. Skill sets:
   - `experience.status = "gate_passed"`
   - `gate_results.experience = "passed"`
6. Ask user: **Approve / Modify / Pause**
7. After explicit Approve, orchestrator sets:
   - `experience.status = "approved"`
   - `experience.confirmed_at = now`

## 3B — Product Concept Sprint (NEW)

Follow `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/concept-sprint.md`.

1. Invoke `project-docs-wireframes` Phase A:
   - generate **≥3 product-level concept directions** with distinct interaction metaphors / navigation models / mental models — never reskins
   - run the anti-default-pattern checklist (no tab-bar/list-detail/template starting point without 2 documented rejected alternatives)
   - write the **Identity Statement** ("chất riêng"): one paragraph + 3 signature elements vs top-3 competitors from PRD research
   - persist everything in `Prototype_Concept.md` (from `doc-templates/Prototype_Concept.md`), including the rejected-directions archive with reasons
2. Seed concept board rows in `pencil/Pencil_Manifest.md`; orchestrator sets:
   - `phase = "concept"`
   - `handoff_step = 3`
   - `review_target = "concept"`
   - `concept_status = "requested"`
3. Pause and hand off:

```text
/pencil-ui <project> --concept
```

4. Renderer creates rough concept boards (one per direction; structure-level, throwaway visual quality is acceptable)
5. Renderer auto-invokes `mobile-ui-master mode=review target=concept` (Concept Gate §18.6). On pass:
   - `concept_status = "reviewed"`
   - `concept_review_status = "passed"`
6. Resume only when:
   - `concept_status = "reviewed"`
   - `concept_review_status = "passed"`
   - required manifest evidence is complete
7. Present scored directions; **user selects the direction**. Orchestrator records `concept_direction = "Concept-X"`.
8. Wireframes skill sets `gate_results.concept = "passed"`; ask user: **Approve / Modify / Pause**

## 3C — Divergent Structural Concepts + Pencil Low-Fi

1. Read Wireframes template + approved Prototype Concept + Experience Model + Use Cases
2. Invoke `project-docs-wireframes` (Steps 0–5): per-EI structural concepts constrained by the selected product direction:
   - Core EI: 3
   - Supporting EI: 2
   - Commodity EI: skip with justification when native convention leaves no meaningful structural alternative
3. Include: First Glance restatement, Scan intent, information budget, container/grouping justification
4. Use canonical local labels (per contract §Pencil Naming):
   - `EI-007 / Concept-A / lowfi`
   - `EI-007 / Concept-B / lowfi`
   - `EI-007 / Concept-C / lowfi`
5. **Do not allocate `WF-XXX` yet**
6. Seed/update `pencil/Pencil_Manifest.md`; orchestrator sets:
   - `phase = "lowfi"`
   - `handoff_step = 3`
   - `review_target = "lowfi"`
   - `lowfi_status = "requested"`
7. Pause and hand off:

```text
/pencil-ui <project> --lowfi
```

8. Renderer creates neutral Low-Fi only:
   - no VD tokens
   - no brand colors
   - no gradient/glass/final imagery
9. Renderer runs `mode=review target=lowfi`
10. Resume only when:
   - `lowfi_status = "reviewed"`
   - `lowfi_review_status = "passed"`
   - required manifest evidence is complete

## 3D — Functional Prototype Candidate Selection + Specification + Handoff

- Core EI: prototype top 2 directions — mandatory
- Supporting EI: prototype winner when interaction is non-trivial / contextual / state-heavy / progressive / gesture-based
- Commodity EI: may skip with justification

Persist in `wireframes/0N-[slug].md §D`:

- Function Visibility Matrix:
  - `IMMEDIATE`
  - `CONTEXTUAL`
  - `PROGRESSIVE`
  - `SECONDARY`
  - `RARE`
- state sequence
- function placement
- disclosure model
- task path
- contextual actions
- reachability
- screen economy
- recovery behavior

Prototype naming:

```text
EI-007 / Prototype-A / P0
EI-007 / Prototype-A / P1
EI-007 / Prototype-A / P2
```

No new ID prefix.

Then:

1. Seed prototype rows in Pencil Manifest
2. Orchestrator sets:
   - `phase = "prototype"`
   - `handoff_step = 3`
   - `review_target = "prototype"`
   - `prototype_status = "requested"`
3. Pause and hand off:

```text
/pencil-ui <project> --prototype
```

4. Renderer creates neutral sequential prototype states
5. Renderer auto-invokes `mobile-ui-master mode=review target=prototype` (Functional Prototype Evidence Check §18.5). On pass:
   - `prototype_status = "reviewed"`
   - `prototype_review_status = "passed"`
6. Resume only when:
   - `prototype_status = "reviewed"`
   - `prototype_review_status = "passed"`
   - all required prototype state manifest evidence is complete

> Note: Functional Prototype Evidence Check (§18.5) is **non-weighted** (does not allocate WF-XXX, does not select direction), but the renderer still sets `prototype_review_status` to record pass/fail.

## 3E — Prototype Critique + Stress Tests

Run:

- Function Placement Review
- Task Path Review
- Screen Economy Review
- contextual-action review
- disclosure review
- reachability review

### Remove 30%

Attempt to remove/defer ~30% of visible controls.

This is a creative pressure test, not a quota.

### Power User

Check whether a repeat user can still complete the task efficiently.

Together:

```text
Remove 30% → protects against clutter
Power User → protects against over-simplification
```

## 3F — UX Direction Gate + Commit WF

Run the existing 9-criterion UX Direction Gate using:

- concept rationale
- Pencil Low-Fi evidence
- Functional Prototype evidence
- Function Visibility Matrix
- Remove 30% result
- Power User result

Use criterion name:

```text
Task & Function Clarity
```

Do not select the prettiest concept.

Select the concept with the best balance of:
- use-case fidelity
- First Glance
- Scan
- function organization
- interaction efficiency
- disclosure
- accessibility
- distinctiveness
- complexity

Only after UX Direction Gate passes:

1. Allocate canonical `WF-XXX`
2. Complete Approved Wireframes
3. Archive rejected directions lightly
4. Skill sets:
   - `gate_results.wireframes = "passed"`
5. Orchestrator clears Pencil handoff fields:
   - `phase = "idle"` (reset between phases)
   - `handoff_step = null`
   - `review_target = null`

## 3G — UI Blueprint

`UI_Design.md` is an **Executable UI Design Blueprint**, not final rendered UI.

1. Read:
   - `doc-templates/UI_Design.md`
   - `_ui-skeleton.md`
   - `_visual-direction-contract.md`
   - relevant UC/EI/WF + approved `Prototype_Concept.md` (Identity Statement is binding input)
2. Invoke `project-docs-ui`
   - internally calls `mobile-ui-master mode=ui`
3. Choose Visual Direction strategy:
   - Adopt
   - Blend
   - Derive
4. Blend:
   - max 2 visual axes
   - must not alter COMPOSITION / NAVIGATION / IA / USER_FLOW / INTERACTION_MODEL / PRODUCT_BEHAVIOR
5. Produce candidate Visual Direction + 12-section contract
6. Generate per-WF:
   - creative information composition
   - value density
   - anti-boxing audit
   - **component specification**
   - motion spec
   - a11y mapping
   - adaptive behavior
7. Run UI Gate §18.2 + First Glance Preservation
8. After UI Gate pass:
   - allocate `VD-XXX`
   - `visual_direction.status = "gate_passed"`
   - `gate_results.ui = "passed"`
9. Ask user: **Approve / Modify / Pause**
10. After explicit Approve:
   - `visual_direction.status = "approved"`
   - `visual_direction.confirmed_at = now`
   - seed High-Fi Pencil rows
   - start High-Fi handoff

## 3H — Pencil High-Fi Handoff

Orchestrator sets:

```text
phase = "highfi"
handoff_step = 3
review_target = "highfi"
highfi_status = "requested"
```

Pause and hand off:

```text
/pencil-ui <project> --highfi
```

Renderer:
- executes approved UI Blueprint
- applies VD/tokens/components/states
- calls `mobile-ui-master mode=review target=highfi`
- applies revision loop when needed
- updates `UI_Design.md` **Visual Status metadata only**

Step 4 may start only when:

```text
highfi_status = "reviewed"
highfi_review_status = "passed"
review_status = "passed"
approved_at != null
UI_Design.md Visual Status = "Render-Validated"
manifest evidence complete
```

After final resume, orchestrator sets `gate_results.step3_complete = "passed"` and `completed_steps` includes 3.

---

## Step 4: Functional_Requirements.md

1. Read Functional Requirements template + approved UC + relevant EI + approved WF + UI Blueprint
2. Invoke `project-docs-fr`
3. **Derive FR from:**
   - UC Product Truth
   - business/system constraints
4. Use EI/WF/UI Blueprint only for:
   - rationale
   - traceability
   - contradiction detection
   - Layout Leakage review
5. Run mandatory Layout Leakage Test:

> If the entire layout changes, must this requirement still remain true?

6. New behavior discovered by design must follow:

```text
WF / Prototype
→ Design-Discovered Requirement Candidate
→ UC review/update
→ FR derive
```

Never `WF → FR` directly.

7. Run Quality Check
8. Ask user: **Approve / Modify / Pause**

---

## Step 5: UX_Flows.md

1. Read UX Flow template + UC + EI + WF + FR
2. Invoke `project-docs-flows`
3. Allocate detailed `TF-XXX` / `SF-XXX`
4. Cover:
   - loading
   - success
   - error
   - recovery
   - interruption
   - cancel/back
   - retry
   - permission
   - offline
5. Run Quality Check
6. Ask user: **Approve / Modify / Pause**

---

## Step 6: Project_Implementation_Roadmap.md

1. Verify High-Fi visual validation preflight
2. Read Roadmap template + all approved upstream doc-sets
3. Invoke `project-docs-roadmap`
4. Include implementation risks from EI/WF/UI/Pencil:
   - animation
   - custom interaction
   - image processing
   - complex state
   - custom components
   - design-system implementation
   - accessibility
   - adaptive complexity
5. Run Quality Check
6. Ask user: **Approve / Modify / Pause**

---

## Completion (after Step 6 approved)

Display:

- all 6 document sets
- ID inventory
- Concept Gate summary (selected direction + Identity Statement)
- Experience Gate summary
- Functional Prototype summary
- UX Direction Gate result
- VD + UI Gate
- Pencil High-Fi Review result
- `Render-Validated` status

Offer next step: the `ios-spec` skill on `<feature-name>`.

Completion is not Step 7 and must not alter `current_step` to 7.

---

# Rules

## File & path

- Write only under `{{IDE_CONFIG_DIR}}specs/<project-name>/`
- Never overwrite without user confirmation
- Master index files ≤200 lines
- Sub-spec depth ≤2
- Slug 1:1 alignment across domain folders

## Workflow

- Never skip mandatory segments
- Product Overview section may skip for Small only with approval
- 3A Experience Foundations is mandatory
- Never proceed past failing Quality Check/Gate
- Never bypass required Pencil Concept / Low-Fi / Prototype / High-Fi handoffs
- Screen count is never a quality quota

## ID ownership

- `EI-XXX`: only `project-docs-experience`
- `WF-XXX`: only `project-docs-wireframes`, after UX Direction Gate
- `VD-XXX`: only `project-docs-ui`, after UI Gate
- `TF-/SF-XXX`: only `project-docs-flows`
- UC never references canonical WF
- EI remains screen-agnostic

## Concern ownership

- UC → Product Truth
- EI → Perceptual Hypothesis
- Concept → Product-Level Creative Direction + Identity
- WF → Structural Decision
- FR → System Behavior Contract
- UX Flow → State + Transition
- UI/VD → Visual Expression
- Pencil → Visual Execution Evidence
- Roadmap → Implementation Order

## Functional Prototype

- Pre-FR
- May reorganize where/when/how functions appear
- MUST NOT invent required behavior, business rules, permissions, or outcomes

> A function does not automatically deserve permanent screen real estate.

> A function does not automatically deserve its own screen.

## Concept Sprint

- Direction selection is a user decision, recorded by the orchestrator as `concept_direction`
- Concepts compete on structure (navigation model, mental model, interaction metaphor), never on styling
- The Identity Statement binds every downstream artifact (WF composition, UI Blueprint, High-Fi)

## Pencil renderer MUST NOT

- allocate EI/WF/VD IDs
- select the product concept direction
- silently modify UC/EI/WF/FR/Flow/UI Blueprint/Prototype Concept
- call `mobile-ui-master mode=ui`
- skip manifest evidence
- reclassify Function Visibility Matrix (function visibility is owned by Step 3D specification, not the renderer)
- set `concept_review_status`/`prototype_review_status` to anything other than what the master-skill §18.6/§18.5 evidence check returns
- set `approved_at` without explicit user approval

## Content / evidence

- External/product factual claims require sources.
- Design hypotheses require traceable rationale from PRD/UC/EI, not external citations.
- Research-source target follows project size.
- Layout Leakage Rule is mandatory.
- Counter Hypothesis mandatory for Core EI.
- Core EI requires structurally distinct concepts.
- Concept Sprint requires ≥3 structurally distinct product directions + anti-default-pattern evidence.
- Blend mode max 2 visual axes.

---

## Resume Protocol

On `--continue`:

1. Read state
2. Verify actual artifacts
3. Verify Gate evidence
4. Verify Pencil Manifest when paused at handoff
5. Resume first incomplete phase

### Concept resume

Require:

```text
concept_status = reviewed
concept_review_status = passed
concept manifest evidence complete
```

If `concept_status = "rendered"` but not yet `"reviewed"`, the Concept Gate §18.6 has not passed yet — re-run `/pencil-ui <project> --concept` or `--review target=concept`.

### Low-Fi resume

Require:

```text
lowfi_status = reviewed
lowfi_review_status = passed
manifest evidence complete
```

### Prototype resume

Require:

```text
prototype_status = reviewed
prototype_review_status = passed
prototype manifest evidence complete
```

These are set by the RENDERER after Functional Prototype Evidence Check §18.5 passes. If `prototype_status = "rendered"` but not yet `"reviewed"`, the Functional Prototype Evidence Check has not passed yet — re-run `/pencil-ui <project> --prototype` or `--review target=prototype`.

### High-Fi resume

Require:

```text
highfi_status = reviewed
highfi_review_status = passed
review_status = passed
approved_at != null
Visual Status = Render-Validated
```

---

## Usage

Invoke the `ios-project-docs` skill with `<project-name> [options]`:

```text
MyProjectName
MyProjectName --size small
MyProjectName --size medium
MyProjectName --size large
MyProjectName --strict
MyProjectName --continue
```

Pencil pipeline:

```text
/pencil-ui MyProjectName --concept
/pencil-ui MyProjectName --lowfi
/pencil-ui MyProjectName --prototype
/pencil-ui MyProjectName --highfi
/pencil-ui MyProjectName --review
```

Removed/deprecated:

```text
/ios-project-docs MyProjectName --visual-direction VD-001
/ios-project-docs MyProjectName --design-system Glassmorphism
```
