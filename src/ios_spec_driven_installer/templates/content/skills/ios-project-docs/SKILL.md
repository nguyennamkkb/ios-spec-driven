---
name: ios-project-docs
description: Create project documentation (PRD, Overview, Design Direction, screenFeature, wireframe, function, UX Flow, Roadmap) — 8-stage Concept-First pipeline. Use when creating full project documentation for a new project or resuming an interrupted set.
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch, Bash
---

# Create Project Documentation

> Entry-point skill. Delegates to `project-docs-workflow`; entry point only — no logic lives here.

Create full project documentation for `<project-name> [options]`.

## Options (parse from the skill input)

- `--size small`: skip `overview.md` inside Step 2 after user confirmation, 14-source research target, 1–2 roadmap phases, relaxed sub-spec rule
- `--size medium` (default): full pipeline, 28-source research target, 2–4 roadmap phases, normal sub-spec rule
- `--size large`: full pipeline, 35+ source research target, 4+ roadmap phases, strict sub-spec rule
- `--strict`: verify Suggested (OPTIONAL) checks too (default: REQUIRED only; unchecked REQUIRED holds progression)
- `--continue`: resume from `.project-docs-state.json`

### Unsupported options

- `--design-system [name]`: not accepted — design-system strategy is decided only at stage 3 UI direction (Adopt / Blend / Derive).
- `--visual-direction [id]`: not accepted — Visual Direction cannot be pre-declared because that bypasses stage 3 UI-direction reasoning and violates **No Premature Styling**.

> Screen count is a planning heuristic only — never a pass/fail quality quota.

---

## Step → Skill → Template map (canonical; the step sections below follow it verbatim)

| Step | Owner skill | Template(s) to read | Output | IDs allocated | Gate |
|---|---|---|---|---|---|
| 1 | `project-docs-prd` | `{{IDE_CONFIG_DIR}}doc-templates/PRD.md` | `PRD.md` incl. Product Truth §5 + state init | UC/GF/AC/AF/BR-XXX (in §5) | PRD Checklist + size confirmed |
| 2 | `project-docs-prd` | `{{IDE_CONFIG_DIR}}doc-templates/Overview.md` | `Overview.md` (skip iff small + user confirm) | none | Overview Checklist |
| 3 | `project-docs-design-direction` | `{{IDE_CONFIG_DIR}}doc-templates/Design_Direction.md` | `Design_Direction.md` §§1–5 + VD annex | VD-XXX + EI-XXX (only here) | Collection + VD-annex checklists + user Approve + `validate_design_direction.py` |
| 4 | `project-docs-feature-screens` | `{{IDE_CONFIG_DIR}}doc-templates/Feature_Screen.md` | `Feature_Screen.md` index + `feature-screens/` | FS-XXX + F-XXX (only here) | FS Checklist + `validate_handoff.py` |
| 5 | `project-docs-wireframes` | `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` + `wireframes/` | `Wireframes.md` + `wireframes/` + WF allocation | WF-XXX (only here, post-Gate) | Low-Fi + Prototype checklists + UX Direction Gate + `validate_wireframe.py` |
| 6 | `project-docs-fr` | `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` + `functional-requirements/` | master + `functional-requirements/` | FR/NFR/ERR/VR-XXX (only here) | FR Checklist + Layout Leakage Test |
| 7 | `project-docs-flows` | `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md` + `ux-flows/` | `UX_Flows.md` + `ux-flows/` | TF/SF-XXX (only here) | Flow Checklist |
| 8 | `project-docs-roadmap` | `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` + `roadmap/` | master + `roadmap/` | Spec-XXX + Phase-N (only here) | Roadmap Checklist |

Supporting skills (all steps): `project-docs-lifecycle`, `project-docs-contract`.

---

## Checklist Integration

- After each step, run the corresponding template `## Checklist`.
- Step 3 runs: **concept collection checklist** (concept-sprint.md, at stage 3, applied to `Design_Direction.md` §§1–3) + **VD-annex checklist** (at stage 3 UI direction). Wireframe checklists (Low-Fi, Prototype, UX Direction decision) run at Step 5.
- Unchecked **[REQUIRED]** holds progression; **[OPTIONAL]** items verify unless `--strict` (with `--strict`, unchecked OPTIONAL also holds).

---

## State File (`.project-docs-state.json`)

Schema: `project-docs-state-v5`

Stores:

- `size`, `size_confirmed_at`
- `design_direction.{concept_direction, status, confirmed_at}`
- `featurescreen.{status, confirmed_at}`
- `current_step`, `completed_steps`, `checklists`

### State ownership

**Per-doc skills own:**
- `status = "complete"` via `checklists.<doc>`
- `checklists.<step> = "complete"`

**Orchestrator owns:**
- `status = "approved"`
- `confirmed_at`
- `completed_steps`
- `design_direction.concept_direction` after explicit user direction choice

---

# Workflow: 8 Stages in Order

For each step:

1. Read only:
   - required template(s), and
   - explicitly required upstream artifacts.
2. Invoke the listed per-doc skill.
3. Run template Checklist.
4. Persist state.
5. Ask user: **Approve / Modify / Pause**.
6. Never bypass required Concept / Low-Fi / Prototype evidence or UI validation.

| Step | Document | Per-Doc Skill | Checklist |
|---|---|---|---|
| 1 | `PRD.md` (incl. Product Truth, §5) | `project-docs-prd` | PRD Checklist |
| 2 | `Overview.md` (medium/large; skipped when small) | `project-docs-prd` | Overview Checklist |
| **3** | **`Design_Direction.md` (concept collection + stage 3 UI direction + approval)** | **`project-docs-design-direction` (concept collection + VD production)** | **Collection checklist + VD-annex checklist + `validate_design_direction.py` (non-zero blocks Stage 4)** |
| 4 | `Feature_Screen.md` per screen (`FS-XXX`) | `project-docs-feature-screens` | FS Checklist (trace + states + error cover) |
| 5 | `Wireframes.md` + `wireframes/` + WF allocation | `project-docs-wireframes` | Low-Fi + Prototype checklists + UX Direction Gate decision + `validate_wireframe.py` (non-zero blocks Stage 6) |
| 6 | `Functional_Requirements.md` + `functional-requirements/` | `project-docs-fr` | FR Checklist + Layout Leakage items |
| 7 | `UX_Flows.md` + `ux-flows/` | `project-docs-flows` | Flow Checklist |
| 8 | `Project_Implementation_Roadmap.md` + `roadmap/` | `project-docs-roadmap` | Roadmap Checklist |

---

## Step 1: PRD.md (incl. Product Truth, §5)

1. Read `{{IDE_CONFIG_DIR}}doc-templates/PRD.md`
2. Invoke `project-docs-prd`
3. Confirm project size and persist `size + size_confirmed_at`
4. Run Checklist
5. Ask user: **Approve / Modify / Pause**

---

## Step 2: Overview.md

After Step 1 approved. Owner: `project-docs-prd`.

1. Read `{{IDE_CONFIG_DIR}}doc-templates/Overview.md`
2. For `size = medium|large`: produce the standalone `Overview.md` (vision summary, architecture direction, tech stack, execution notes — split out of PRD). For `size = small`: skip `overview.md` after user confirmation.
3. Run Checklist
4. Ask user: **Approve / Modify / Pause**

---

# Step 3: Design Direction (Concept + UI Direction)

Step 3 produces the design-direction stage via the `project-docs-design-direction` skill (concept collection + stage 3 UI direction + approval), persisted in `Design_Direction.md`. Concept protocol: `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/concept-sprint.md` (read by the design-direction skill).

1. Read `{{IDE_CONFIG_DIR}}doc-templates/Design_Direction.md` (persist target; concept protocol above is read by the skill)
2. Invoke `project-docs-design-direction`
3. Run Checklist (`Design_Direction.md` §§1–7 + approval records: `checklists.design_direction = "complete"`, `design_direction.status = "approved"`, `design_direction.confirmed_at != null`, §6 contrast numbers enforced at stage 3 UI direction: 4.5:1 text, 3:1 non-text, dark-mode luminosity re-measured; orchestrator records `"approved"` after user Approve)
4. Run the machine design-direction gate BARE: `python {{IDE_CONFIG_DIR}}scripts/validate_design_direction.py <spec-dir>` — non-zero blocks Stage 4, and the run is appended to `state.validator_runs`. A checklist ticked in prose is not a gate; this is.
5. Ask user: **Approve / Modify / Pause**

---

## Step 4: Feature_Screen.md (master index) + `feature-screens/` (one file per screen)

After Step 3 approved, before Step 5. Owner: `project-docs-feature-screens`.

**Layout — exactly this, nothing else:**

```
Feature_Screen.md                       # master index: one row per screen, nothing inline
feature-screens/FS-NNN-[slug].md        # one file per screen (`FS-XXX`)
```

A single `Feature_Screen.md` containing every screen inline is a monolithic document — no downstream stage can address one screen, and the machine gate refuses to pass it.

1. Read `{{IDE_CONFIG_DIR}}doc-templates/Feature_Screen.md` + approved PRD (incl. Product Truth §5) + approved `Design_Direction.md`
2. Invoke `project-docs-feature-screens` — one file per screen under `feature-screens/`:
   - function map FIRST: build `feature-screens/_function-map.md` from `{{IDE_CONFIG_DIR}}doc-templates/feature-screens/_function-map.md` and mint `F-XXX` there (P0 in `project-docs-feature-screens`) BEFORE writing any per-screen file
   - id + UC trace (`UC-XXX` from PRD §5 Product Truth)
   - entry / exit + back behavior
   - sections + components (composition only, no styling) + touch-target + safe-area notes per section
   - typed fields (type + required + validation + error key)
   - actions (trigger + enabled-condition + loading/success/failure) WITHOUT `WF-XXX`/`FR-XXX` links
   - 6 screen states (`loading` / `content` / `empty` / `error` / `offline` / `permission-denied`)
   - per-screen Function Visibility Matrix (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`)
   - 3–5 Given/When/Then acceptance
3. Rules: NO VD tokens (colors/fonts/spacing/motion stay in `Design_Direction.md` §§4–5); two-phase trace — phase 1 (here): screens + functions recorded with UC trace only, NO `WF-XXX`/`FR-XXX` links (no forward reads); phase 2: wireframe stage allocates `WF-XXX` and back-fills FS↔WF links, function stage derives FR from FS (FS→FR forward, plus WF design evidence); the `WF → FR` direct path stays banned (Step 6 rule: NEVER derive FR from layout)
4. **Per-screen specificity is the whole point of this stage.** §2 entry/exit, §4 fields, §5 actions, §7 error mapping and §9 acceptance are the sections that differ from screen to screen. A §4/§5/§7/§9 block that would read identically on another screen is boilerplate, not a build contract — a splash screen has no `entry_id` to edit, and a paywall is the only screen that can raise `purchase_failed`. §8 is **one row per element**, each row's Visibility cell holding exactly one class token; a single row packing the classes into the element cell is not a matrix. The machine gate fails any section identical across three or more screens, so writing one screen and copying it to fifteen is a guaranteed loop-back.
5. Run Checklist
6. Ask user: **Approve / Modify / Pause**

---

## Step 5: Wireframe

Ownership: `WF-XXX` allocates ONLY here, by `project-docs-wireframes`, after the 5D UX Direction Gate decision is recorded — never in FS, FR, or flows. Back-fill rule (two-phase trace, phase 2): after allocation, write each `WF-XXX` into the corresponding `FS-XXX` §1 trace; FS screens recorded at Step 4 by `project-docs-feature-screens` carry UC trace only until this back-fill lands. The FS files stay owned by `project-docs-feature-screens` — this back-fill is the sole exception.

## 5A — Divergent Structural Concepts (doc-artifacts, no renders)

1. Read `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` + `{{IDE_CONFIG_DIR}}doc-templates/wireframes/` + approved `Design_Direction.md` §§1–3 + approved PRD (incl. Product Truth §5) + approved `Feature_Screen.md` (`FS-XXX` + frozen `F-XXX` function map)
2. Invoke `project-docs-wireframes` (P0–P5): per-screen structural concepts constrained by the selected product direction:
   - Core screens: 3
   - Supporting screens: 2
   - Commodity screens: skip with justification when native convention leaves no meaningful structural alternative
3. Include: First Glance restatement, Scan intent, information budget, container/grouping justification
4. Use canonical local labels:
   - `FS-001 / Concept-B / lowfi`
   - `FS-001 / Concept-C / lowfi`
5. **Do not allocate `WF-XXX` yet**
6. Apply the Low-Fi substance checklist (wireframes-local, doc concepts only) to the doc concepts: required distinctness per importance tier (Core 3 / Supporting 2 / Commodity skip with justification), neutral foundation (no VD tokens, no brand colors, no gradient/glass/final imagery), faithful PRD/DD realization without invented behavior, legible scan/density/hierarchy/reachability. Record complete/revise per concept; incomplete loops back to revision, never forward.

## 5B — Functional Prototype Candidate Selection + Specification (doc-artifacts, no renders)

- Core screens: prototype top 2 directions — mandatory
- Supporting screens: prototype winner when interaction is non-trivial / contextual / state-heavy / progressive / gesture-based
- Commodity screens: may skip with justification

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
FS-001 / Prototype-A / P0
FS-001 / Prototype-A / P1
FS-001 / Prototype-A / P2

> Note: Functional Prototype evidence review is **non-weighted** (does not allocate WF-XXX, does not select direction).

Apply the Functional Prototype substance checklist (wireframes-local, doc state sequences only) to the doc state sequences: every required state present, progression reaches the primary outcome or recovery without dead ends, function visibility matches the persisted matrix (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`), no invented behavior. Record complete/revise; incomplete loops back to revision, never forward.


## 5C — Prototype Critique + Stress Tests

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
## 5D — UX Direction Gate Decision + Commit WF

Record the UX Direction Gate decision (judgment, no weighted rubric) using:

- concept rationale
- Low-Fi structural evidence (5A doc concepts)
- Functional Prototype state evidence (5B doc sequences)
- Function Visibility Matrix
- Remove 30% result
- Power User result

Review dimensions (no weights, no scores):

- use-case fidelity
- First Glance
- Scan
- function organization
- interaction efficiency
- disclosure
- accessibility
- distinctiveness
- complexity
- ethics (no dark patterns: nagging / streak-anxiety / toxic-positivity / false-hierarchy screened at Step 6)

Mobile ergonomics (all 3 recorded alongside the dimensions above):
- touch targets ≥44pt — every tappable element measures ≥44×44pt (iOS HIG minimum); exceptions documented with rationale
- primary CTA inside the thumb zone — recorded per screen (bottom two-thirds, one-handed reach, no stretch)
- no layout overflow at 390pt width — no horizontal scroll, clipped controls, or overlapping touch targets at 390×844 logical px

Only after the UX Direction Gate approve decision is recorded:

1. Allocate canonical `WF-XXX` (ONLY here — ownership, never in FS/FR/flows)
2. Complete Approved Wireframes
3. Archive rejected directions lightly
4. Back-fill: write each allocated `WF-XXX` into the corresponding `FS-XXX` §1 trace (two-phase trace, phase 2)
5. Skill sets:
   - `checklists.wireframes = "complete"`
6. Run the machine wireframe gate BARE (pre-FR-backfill): `python {{IDE_CONFIG_DIR}}scripts/validate_wireframe.py <spec-dir>` — non-zero blocks Stage 6, and the run is appended to `state.validator_runs`. A checklist ticked in prose is not a gate; this is.

---

## Step 6: Functional_Requirements.md

After Step 5 approved.

1. Read `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` + `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/` + approved PRD (incl. Product Truth §5) + approved Overview + approved Design_Direction + approved FS-XXX screens relevant to the FR set + approved Wireframes (`WF-XXX` design evidence ONLY — behavior source stays PRD/FS)
2. Invoke `project-docs-fr`
3. **Derive FR from:**
   - PRD Product Truth (§5: feature groups + GF flows + ACs)
   - business/system constraints
4. Use Design_Direction / FS / Wireframes only for:
   - rationale
   - traceability
   - contradiction detection
   - Layout Leakage review (WF design evidence — behavior source stays PRD/FS)
5. Run mandatory Layout Leakage Test:

> If the entire layout changes, must this requirement still remain true?

6. New behavior discovered by design must follow:

```text
FS / Design_Direction / Wireframes
→ Design-Discovered Requirement Candidate
→ PRD §5 review/update
→ FR derive
```

Never `WF → FR` directly.

7. Dark-pattern screen — flag any FR exhibiting manipulation; every flagged FR requires an explicit exit path or consent record:
   - nagging (repeated prompts pushing an action the user declined) → flag + add decline-persistence (no re-prompt window or user setting to disable)
   - toxic-positivity / forced positivity (blocking progress behind upbeat coercion) → flag + neutral path with identical outcome
   - false-hierarchy (visual prominence implying importance the FR doesn't grant) → flag + prominence must match FR priority
   - record per flagged FR: pattern name + exit path or consent record + reviewer sign-off
8. Run Checklist

---

## Step 7: UX_Flows.md

1. Read `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md` + `{{IDE_CONFIG_DIR}}doc-templates/ux-flows/` + PRD (Product Truth §5) + WF + FR + approved `Feature_Screen.md` (`FS-XXX` §6 states + §7 error mapping — TF/SF error cover must cite the FS mapping)
2. Invoke `project-docs-flows`
3. Allocate detailed `TF-XXX` / `SF-XXX`
4. Cover:
   - loading
   - success
   - error
   - recovery
   - interruption
   - retry
   - permission
   - offline
5. Run Checklist
6. Ask user: **Approve / Modify / Pause**


## Step 8: Project_Implementation_Roadmap.md

1. Verify UI-direction approval (approved `Design_Direction.md` §§4–5 + VD annex)
2. Read `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` + `{{IDE_CONFIG_DIR}}doc-templates/roadmap/` + all approved upstream doc-sets
3. Invoke `project-docs-roadmap`
4. Include implementation risks from FS/VD/WF/Design-Direction:
   - animation
   - custom interaction
   - image processing
   - complex state
   - design-system implementation
   - accessibility
   - adaptive complexity
5. Run Checklist
6. Ask user: **Approve / Modify / Pause**

---

## Completion (after Step 8 approved)

- Concept summary (selected direction + Identity Statement)
- Functional Prototype summary
- UX Direction Gate decision
- VD + UI checklist
- UI-direction approval (approved direction + VD annex)

Offer next step: the `ios-spec` skill on `<feature-name>`.

Completion is not Step 9 and must not alter `current_step` to 9.

---

# Rules

## File & path

- Write only under `specs/<project-name>/`
- Never overwrite without user confirmation
- Master index files ≤200 lines
- Sub-spec depth ≤2
- Slug 1:1 alignment across domain folders

- Never proceed past unchecked **[REQUIRED]** items

- Never skip mandatory segments
- `Overview.md` may skip for Small only with approval
- Never bypass required Concept / Low-Fi / Prototype evidence or UI validation
- `WF-XXX`: only `project-docs-wireframes`, after UX Direction Gate decision is recorded
- `VD-XXX`: only `project-docs-design-direction`, after VD-annex checklist
## ID ownership

- `WF-XXX`: only `project-docs-wireframes`, after UX Direction Gate
- `VD-XXX`: only `project-docs-design-direction`, after VD-annex checklist
- `FS-XXX`: only `project-docs-feature-screens`, at Step 4, before WF/FR (WF links back-filled at Step 5 by `project-docs-wireframes` — the sole exception to feature-screens file ownership)
- `FR-XXX`: only `project-docs-fr`, at Step 6
- `TF-/SF-XXX`: only `project-docs-flows`
- PRD Product Truth never references canonical WF
- EI-XXX: only `project-docs-design-direction`, at Stage 3 (`Design_Direction.md` §2 EI Annex) — the `UC- → EI- → WF- → VD-` bridge. Stage 4 cites the EI it serves; Stage 5 cites `Source EI`; no stage after 3 mints one.

## Concern ownership

- PRD → Product Truth
- Design Direction → Creative Direction + Perceptual Contracts
- Concept → Product-Level Creative Direction + Identity
- WF → Structural Decision
- FR → System Behavior Contract
- FS → Screen Map (per-screen build contract: trace + states + error cover)
- UX Flow → State + Transition
- UI/VD → Visual Expression
- Roadmap → Implementation Order

## Functional Prototype

- Runs at 5B pre-FR, pre-WF-allocation
- May reorganize where/when/how functions appear
- MUST NOT invent required behavior, business rules, permissions, or outcomes

> A function does not automatically deserve permanent screen real estate.

> A function does not automatically deserve its own screen.

## Concept Sprint

- Direction selection is a user decision, recorded by the orchestrator as `concept_direction`
- Concepts compete on structure (navigation model, mental model, interaction metaphor), never on styling
- The Identity Statement binds every downstream artifact (WF composition, UI direction, design validation)

## Content / evidence

- External/product factual claims require sources.
- **English only** — every artifact in the set is written in English (contract §Non-Negotiable Rules 21). The product's own name and proper nouns keep their spelling; quoted user-facing copy stays in the product's UI language and is marked as UI copy. The templates ship English skeletons — mirror their language.
- Design hypotheses require traceable rationale from PRD/DD/FS, not external citations.
- Research-source target follows project size.
- Layout Leakage Rule is mandatory.
- Counter Hypothesis mandatory for Core screens.
- Core screens require structurally distinct concepts.
- Concept Sprint requires ≥3 structurally distinct product directions + anti-default-pattern evidence.
- Blend mode max 2 visual axes.

---

## Resume Protocol


1. Read state
2. Verify actual artifacts
3. Verify checklist evidence
4. Resume first incomplete phase

```text
Design_Direction.md §§1–3 approved
Collection checklist recorded per direction
concept_direction = "Concept-X" (user-selected)
checklists.design_direction = "complete"
```

### Low-Fi resume


```text
5A doc concepts complete per importance tier
Low-Fi substance checklist (wireframes-local) recorded
```

### Prototype resume


```text
§D state sequences complete per importance tier
Functional Prototype substance checklist (wireframes-local) recorded
```

### Feature Screen resume (Step 4)
Require:

```text
FS-XXX per screen complete (§§1–9 + Checklist)
UC ↔ WF ↔ FR trace holds both directions
TF/SF error cover cites FS §7 mapping
```
### UI-direction approval resume

Require:

```text
checklists.design_direction = "complete"
design_direction.status = "approved"
design_direction.confirmed_at != null
Design_Direction.md §§4–5 approved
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

Unsupported options (never supported here):

```text
/ios-project-docs MyProjectName --visual-direction VD-001
/ios-project-docs MyProjectName --design-system Glassmorphism
```
