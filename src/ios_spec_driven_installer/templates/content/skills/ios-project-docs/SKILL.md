---
name: ios-project-docs
description: Create project documentation (PRD, Overview, Design Direction, screenFeature, function, wireframe, UX Flow, Roadmap) — 8-stage Concept-First pipeline v2.3
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch, Bash
---

# Create Project Documentation

> Entry-point skill. Delegates to `project-docs-workflow`; entry point only — no logic lives here.

Create full project documentation for `<project-name> [options]`.

## Options (parse from the skill input)

- `--size small`: skip `overview.md` inside Step 2 after user confirmation, 14-source research target, 1–2 roadmap phases, relaxed sub-spec rule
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
| 2 | `project-docs-prd` (Overview production) |
| 3 | `project-docs-wireframes` (+ `references/concept-sprint.md`) → `project-docs-ui` — with `mobile-ui-master` (mode=review / ui) |
| 4 | `project-docs-wireframes` (Feature Screens) |
| 5 | `project-docs-fr` |
| 6 | `project-docs-wireframes` (Step 6 section owns wireframe bodies since D3; D6 wires WF ownership + FS back-fill) |
| 7 | `project-docs-flows` |
| 8 | `project-docs-roadmap` |

Supporting skills (all steps): `project-docs-lifecycle`, `project-docs-contract`.

---

## Quality Check Integration

- After each step, run the corresponding template `## Quality Check`.
- Step 3 runs: **Concept Gate rubric** (`mobile-ui-master §18.6`, at 3B, applied to `Design_Direction.md` §§1–3) + **UI Gate** (`mobile-ui-master §18.2`, at 3G). Wireframe gates (Low-Fi §18.4, Prototype §18.5, UX Direction) run at Step 6.
- Critical / Hard-Fail blocks progression. Major warns unless `--strict`.

---

## State File (`.project-docs-state.json`)

Schema: `project-docs-state-v4`

Stores:

- `size`, `size_confirmed_at`
- `design_direction.{concept_direction, ui_strategy, status, confirmed_at}`
- `featurescreen.{status, confirmed_at, screens}`
- `migration.{from_schema, legacy_design_system}`
- `current_step`, `completed_steps`, `gate_results`

### State ownership

**Per-doc skills own:**
- `status = "gate_passed"`
- `gate_results.<step> = "passed"`

**Orchestrator owns:**
- `status = "approved"`
- `confirmed_at`
- `completed_steps`
- `design_direction.concept_direction` after explicit user direction choice

### v3 → v4 migration

In-flight v3 projects: replace retired state blocks per the v4 Stores list above (carry `concept_direction` into `design_direction` when present, else null); set `migration.from_schema = "project-docs-state-v3"` and `$schema_version = "project-docs-state-v4"`.

---

# Workflow: 8 Stages in Order

For each step:

1. Read only:
   - required template(s), and
   - explicitly required upstream artifacts.
2. Invoke the listed per-doc skill.
3. Run template Quality Check + relevant Gate.
4. Persist state.
5. Ask user: **Approve / Modify / Pause**.
6. Never bypass required Concept / Low-Fi / Prototype evidence or UI validation.

| Step | Document | Per-Doc Skill | Gate |
|---|---|---|---|
| 1 | `PRD.md` (incl. Product Truth, §5) | `project-docs-prd` | PRD Quality Check |
| 2 | `Overview.md` (medium/large; skipped when small) | `project-docs-prd` | Overview Quality Check |
| **3** | **`Design_Direction.md` (3B concept + 3G UI direction + 3H sign-off)** | **`project-docs-wireframes` (Phase A) → `project-docs-ui`** | **Concept Gate §18.6 + UI Gate §18.2** |
| 4 | `Feature_Screen.md` per screen (`FS-XXX`) | `project-docs-wireframes` | FS Quality Check (trace + states + error cover) |
| 5 | `Functional_Requirements.md` + `functional-requirements/` | `project-docs-fr` | FR Gate + Layout Leakage Test |
| 6 | `Wireframes.md` + `wireframes/` + WF allocation (moved from Step 3 in D3) | `project-docs-wireframes` | Low-Fi §18.4 + Prototype §18.5 + UX Direction Gate |
| 7 | `UX_Flows.md` + `ux-flows/` | `project-docs-flows` | Flow Gate |
| 8 | `Project_Implementation_Roadmap.md` + `roadmap/` | `project-docs-roadmap` | Roadmap Gate |

---

## Step 1: PRD.md (incl. Product Truth, §5)

1. Read `{{IDE_CONFIG_DIR}}doc-templates/PRD.md`
2. Invoke `project-docs-prd`
3. Confirm project size and persist `size + size_confirmed_at`
4. Run Quality Check
5. Ask user: **Approve / Modify / Pause**

---

## Step 2: Overview.md

After Step 1 approved. Owner: `project-docs-prd`.

1. Read `{{IDE_CONFIG_DIR}}doc-templates/Overview.md`
2. For `size = medium|large`: produce the standalone `Overview.md` (vision summary, architecture direction, tech stack, execution notes — split out of PRD). For `size = small`: skip `overview.md` after user confirmation.
3. Run Quality Check
4. Ask user: **Approve / Modify / Pause**

---

# Step 3: Design Direction (Concept + UI Direction)

Step 3 produces the design-direction stage: 3B concept directions + 3G UI direction, both persisted in `Design_Direction.md`, closed by the 3H validation sign-off. `mobile-ui-master` drives creative judgment (review / ui modes); all evidence is doc-artifacts. (Wireframe concept/prototype content lives at Step 6; EI allocation is retired — perceptual contracts are folded per-direction below.)

## 3B — Product Concept Sprint (NEW)

Follow `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/concept-sprint.md`.

1. Invoke `project-docs-wireframes` Phase A:
   - generate **≥3 product-level concept directions** with distinct interaction metaphors / navigation models / mental models — never reskins
   - run the anti-default-pattern checklist (no tab-bar/list-detail/template starting point without 2 documented rejected alternatives)
   - write the **Identity Statement** ("chất riêng"): one paragraph + 3 signature elements vs top-3 competitors from PRD research
   - capture folded perceptual contracts per direction: **First Glance** (what dominates at first sight + why) + **Counter Hypothesis** (one genuinely different attention anchor, its impact, why the chosen thesis wins) — EI allocation is retired; these live with the direction, not in a separate model
   - persist everything in `Design_Direction.md` §§1–3 (from `doc-templates/Design_Direction.md`): concept directions + Identity Statement + First Glance/Counter Hypothesis + rejected-directions archive with reasons (template gains explicit fields for these in a follow-up; record them as labeled subsections meanwhile)
2. Apply the Concept Gate rubric (`mobile-ui-master §18.6`) to `Design_Direction.md` §§1–3: per-direction scoring (Concept-Metaphor Fit, UC Coverage, Distinctiveness, Live-Product Potential, Feasibility, Coherence) plus hard-fails (reskin without rejected alternatives, incomplete anti-default checklist, missing/generic Identity Statement, absent rejected archive, fabricated research anchors). No rendered boards, no manifest rows — the rubric runs on doc-artifacts.
3. Present scored directions; **user selects the direction**. Orchestrator records `concept_direction = "Concept-X"`.
4. Wireframes skill sets `gate_results.concept = "passed"`; ask user: **Approve / Modify / Pause**

## 3G — UI Blueprint

`Design_Direction.md` §§4–5 are the committable UI Blueprint output (no separate UI template exists — do not require one).

1. Read:
   - `doc-templates/Design_Direction.md`
   - `Design_Direction.md` §§1–3 (approved concept + Identity Statement — binding input)
   - relevant PRD (Product Truth §5)
2. Invoke `project-docs-ui`
   - internally calls `mobile-ui-master mode=ui`
3. Choose Visual Direction strategy:
   - Adopt
   - Blend
   - Derive
4. Blend:
   - max 2 visual axes
   - must not alter COMPOSITION / NAVIGATION / IA / USER_FLOW / INTERACTION_MODEL / PRODUCT_BEHAVIOR
5. Produce candidate Visual Direction + 12-section contract; record the chosen direction in `Design_Direction.md` §4 + token tables (hex light/dark, typography scale, spacing grid, motion spring params, haptics per action class) in §5 VD annex
6. Generate per-WF:
   - creative information composition
   - value density
   - anti-boxing audit
   - **component specification**
   - motion spec
   - a11y mapping (must satisfy `Design_Direction.md` §6 contrast numbers: 4.5:1 text, 3:1 non-text, dark-mode luminosity re-measured)
   - adaptive behavior
7. Run UI Gate §18.2 + First Glance Preservation
8. After UI Gate pass:
   - allocate `VD-XXX` (ID scheme unchanged; records live in `Design_Direction.md` §5 VD annex)
   - `design_direction.status = "gate_passed"`
   - `gate_results.ui = "passed"`
9. Ask user: **Approve / Modify / Pause**
10. After explicit Approve:
   - `design_direction.status = "approved"`
   - `design_direction.confirmed_at = now`
   - proceed to 3H design validation sign-off

## 3H — Design Validation Sign-off (doc-artifacts, no renders)

There is no render handoff. The orchestrator verifies the design is committable:

1. `Design_Direction.md` §§4–5 complete: chosen UI direction recorded, every `VD-XXX` in the annex allocated by `project-docs-ui` after UI Gate
2. UI Gate §18.2 passed + First Glance Preservation holds
3. Explicit user approval of the UI direction + VD annex recorded (`design_direction.status = "approved"`, `design_direction.confirmed_at = now`)

Step 4 may start only when:

```text
gate_results.ui = "passed"
design_direction.status = "approved"
design_direction.confirmed_at != null
Design_Direction.md §§4–5 approved
```

Then orchestrator sets `gate_results.step3_complete = "passed"` and `completed_steps` includes 3.

---

## Step 4: Feature_Screen.md per screen (`FS-XXX`)

After Step 3 approved, before Step 5. Owner: `project-docs-wireframes`.

1. Read `doc-templates/Feature_Screen.md` + approved PRD (incl. Product Truth §5) + approved `Design_Direction.md`
2. Invoke `project-docs-wireframes` — one `Feature_Screen.md` (`FS-XXX`) per screen:
   - id + UC trace (`UC-XXX` from PRD §5 Product Truth)
   - entry / exit + back behavior
   - sections + components (composition only, no styling) + touch-target + safe-area notes per section
   - typed fields (type + required + validation + error key)
   - actions (trigger + enabled-condition + loading/success/failure) WITHOUT `WF-XXX`/`FR-XXX` links
   - 6 screen states (`loading` / `content` / `empty` / `error` / `offline` / `permission-denied`)
   - error mapping (every function failure → message + recovery)
   - per-screen Function Visibility Matrix (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`)
   - 3–5 Given/When/Then acceptance
3. Rules: NO VD tokens (colors/fonts/spacing/motion stay in `Design_Direction.md` §§4–5); two-phase trace — phase 1 (here): screens + functions recorded with UC trace only, NO `WF-XXX`/`FR-XXX` links (no forward reads); phase 2: function stage derives FR from FS (FS→FR forward), wireframe stage allocates `WF-XXX` and back-fills FS↔WF links; the `WF → FR` direct path stays banned (Step 5 rule)
4. Run Quality Check
5. Ask user: **Approve / Modify / Pause**

---

## Step 5: Functional_Requirements.md

After Step 4 approved.

1. Read Functional Requirements template + approved PRD (incl. Product Truth §5) + approved Overview + approved Design_Direction + approved FS-XXX screens relevant to the FR set
2. Invoke `project-docs-fr`
3. **Derive FR from:**
   - PRD Product Truth (§5: feature groups + GF flows + ACs)
   - business/system constraints
4. Use Design_Direction / FS only for:
   - rationale
   - traceability
   - contradiction detection
   - Layout Leakage review
5. Run mandatory Layout Leakage Test:

> If the entire layout changes, must this requirement still remain true?

6. New behavior discovered by design must follow:

```text
FS / Design_Direction
→ Design-Discovered Requirement Candidate
→ PRD §5 review/update
→ FR derive
```

Never `WF → FR` directly.

7. Dark-pattern screen — flag any FR exhibiting manipulation; every flagged FR requires an explicit exit path or consent record:
   - nagging (repeated prompts pushing an action the user declined) → flag + add decline-persistence (no re-prompt window or user setting to disable)
   - streak anxiety (loss-framed streaks punishing breaks) → flag + add pause/repair path with no penalty
   - toxic-positivity / forced positivity (blocking progress behind upbeat coercion) → flag + neutral path with identical outcome
   - false-hierarchy (visual prominence implying importance the FR doesn't grant) → flag + prominence must match FR priority
   - record per flagged FR: pattern name + exit path or consent record + reviewer sign-off
8. Run Quality Check
9. Ask user: **Approve / Modify / Pause**

## Step 6: Wireframe

Ownership: `WF-XXX` allocates ONLY here, by `project-docs-wireframes`, after the 6D UX Direction Gate passes — never in FS, FR, or flows. Back-fill rule (two-phase trace, phase 2): after allocation, write each `WF-XXX` into the corresponding `FS-XXX` §1 trace; FS screens recorded at Step 4 carry UC trace only until this back-fill lands.

## 6A — Divergent Structural Concepts (doc-artifacts, no renders)

1. Read Wireframes template + approved `Design_Direction.md` §§1–3 + approved PRD (incl. Product Truth §5)
2. Invoke `project-docs-wireframes` (Steps 0–5): per-screen structural concepts constrained by the selected product direction:
   - Core screens: 3
   - Supporting screens: 2
   - Commodity screens: skip with justification when native convention leaves no meaningful structural alternative
3. Include: First Glance restatement, Scan intent, information budget, container/grouping justification
4. Use canonical local labels:
   - `FS-001 / Concept-A / lowfi`
   - `FS-001 / Concept-B / lowfi`
   - `FS-001 / Concept-C / lowfi`
5. **Do not allocate `WF-XXX` yet**
6. Apply the Low-Fi substance check (§18.4 criteria) to the doc concepts: required distinctness per importance tier (Core 3 / Supporting 2 / Commodity skip with justification), neutral foundation (no VD tokens, no brand colors, no gradient/glass/final imagery), faithful PRD/DD realization without invented behavior, legible scan/density/hierarchy/reachability. Record pass/fail per concept; failures loop back to revision, never forward.

## 6B — Functional Prototype Candidate Selection + Specification (doc-artifacts, no renders)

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
```

No new ID prefix.

Apply the Functional Prototype substance check (§18.5 criteria) to the doc state sequences: every required state present, progression reaches the primary outcome or recovery without dead ends, function visibility matches the persisted matrix (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`), no invented behavior. Record pass/fail; failures loop back to revision, never forward.

> Note: Functional Prototype Evidence Check (§18.5) is **non-weighted** (does not allocate WF-XXX, does not select direction).

## 6C — Prototype Critique + Stress Tests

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

## 6D — UX Direction Gate + Commit WF

Run the existing 9-criterion UX Direction Gate using:

- concept rationale
- Low-Fi structural evidence (6A doc concepts)
- Functional Prototype state evidence (6B doc sequences)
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
- ethics (no dark patterns: nagging / streak-anxiety / toxic-positivity / false-hierarchy screened at Step 5)

Mobile ergonomics (must pass all 3 — scored alongside the 9 criteria above):
- touch targets ≥44pt — every tappable element measures ≥44×44pt (iOS HIG minimum); exceptions documented with rationale
- primary CTA inside the thumb zone — recorded per screen (bottom two-thirds, one-handed reach, no stretch)
- no layout overflow at 390pt width — no horizontal scroll, clipped controls, or overlapping touch targets at 390×844 logical px

Only after UX Direction Gate passes:

1. Allocate canonical `WF-XXX` (ONLY here — ownership, never in FS/FR/flows)
2. Complete Approved Wireframes
3. Archive rejected directions lightly
4. Back-fill: write each allocated `WF-XXX` into the corresponding `FS-XXX` §1 trace (two-phase trace, phase 2)
5. Skill sets:
   - `gate_results.wireframes = "passed"`

---

## Step 7: UX_Flows.md

1. Read UX Flow template + PRD (Product Truth §5) + WF + FR + approved `Feature_Screen.md` (`FS-XXX` §6 states + §7 error mapping — TF/SF error cover must cite the FS mapping)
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

## Step 8: Project_Implementation_Roadmap.md

1. Verify 3H design validation sign-off (approved `Design_Direction.md` §§4–5 + VD annex)
2. Read Roadmap template + all approved upstream doc-sets
3. Invoke `project-docs-roadmap`
4. Include implementation risks from FS/VD/WF/Design-Direction:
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

## Completion (after Step 8 approved)

Display:

- all approved document sets
- ID inventory
- Concept Gate summary (selected direction + Identity Statement)
- Functional Prototype summary
- UX Direction Gate result
- VD + UI Gate
- 3H design validation sign-off (approved direction + VD annex)

Offer next step: the `ios-spec` skill on `<feature-name>`.

Completion is not Step 9 and must not alter `current_step` to 9.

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
- `Overview.md` may skip for Small only with approval
- Never proceed past failing Quality Check/Gate
- Never bypass required Concept / Low-Fi / Prototype evidence or UI validation
- Screen count is never a quality quota

## ID ownership

- `WF-XXX`: only `project-docs-wireframes`, after UX Direction Gate
- `VD-XXX`: only `project-docs-ui`, after UI Gate
- `FS-XXX`: only `project-docs-wireframes`, at Step 4, before FR/WF (WF links back-filled at Step 6)
- `FR-XXX`: only `project-docs-fr`, at Step 5
- `TF-/SF-XXX`: only `project-docs-flows`
- PRD Product Truth never references canonical WF
- EI allocation is retired — no new EI-XXX; perceptual contracts live per-direction in Design_Direction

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

- Runs at 6B post-FR, pre-WF-allocation
- May reorganize where/when/how functions appear
- MUST NOT invent required behavior, business rules, permissions, or outcomes

> A function does not automatically deserve permanent screen real estate.

> A function does not automatically deserve its own screen.

## Concept Sprint

- Direction selection is a user decision, recorded by the orchestrator as `concept_direction`
- Concepts compete on structure (navigation model, mental model, interaction metaphor), never on styling
- The Identity Statement binds every downstream artifact (WF composition, UI Blueprint, design validation)

## Content / evidence

- External/product factual claims require sources.
- Design hypotheses require traceable rationale from PRD/DD/FS, not external citations.
- Research-source target follows project size.
- Layout Leakage Rule is mandatory.
- Counter Hypothesis mandatory for Core screens.
- Core screens require structurally distinct concepts.
- Concept Sprint requires ≥3 structurally distinct product directions + anti-default-pattern evidence.
- Blend mode max 2 visual axes.

---

## Resume Protocol

On `--continue`:

1. Read state
2. Verify actual artifacts
3. Verify Gate evidence
4. Resume first incomplete phase

### Concept resume

Require:

```text
Design_Direction.md §§1–3 approved
Concept Gate rubric (§18.6) recorded per direction
concept_direction = "Concept-X" (user-selected)
gate_results.concept = "passed"
```

### Low-Fi resume

Require:

```text
6A doc concepts complete per importance tier
Low-Fi substance check (§18.4 criteria) recorded
```

### Prototype resume

Require:

```text
§D state sequences complete per importance tier
Functional Prototype substance check (§18.5 criteria) recorded
```

### Feature Screen resume (Step 4)

Require:

```text
FS-XXX per screen complete (§§1–9 + QC)
UC ↔ WF ↔ FR trace holds both directions
TF/SF error cover cites FS §7 mapping
```

### Design validation resume (3H)

Require:

```text
gate_results.ui = "passed"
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

Removed/deprecated (kept as removal record — S7 decision: these flags document their own removal, do not resurrect):

```text
/ios-project-docs MyProjectName --visual-direction VD-001
/ios-project-docs MyProjectName --design-system Glassmorphism
```
