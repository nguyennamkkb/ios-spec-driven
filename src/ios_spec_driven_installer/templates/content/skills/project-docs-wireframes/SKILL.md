---
name: project-docs-wireframes
description: Generate split Wireframes with a product-level Concept Sprint (v2.3 Phase A), divergent Low-Fi concepts, a Functional Prototype Sprint, the existing UX Direction Gate, and post-gate WF allocation. Use after Experience Model approval when function placement, progressive disclosure, contextual actions, screen economy, and structural interaction must be proven before UI styling.
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` — Wireframes master index template (read first)
2. `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_common-components.md` — cross-screen component catalog
3. `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_app-wide-patterns.md` — a11y / responsive / dark mode / Figma
4. Per-screen structure reference: inline §A-G in §5.2 below (skeleton merged into this skill).
5. `{{IDE_CONFIG_DIR}}doc-templates/use-cases/_actions-catalog.md` — reaction vocabulary (for citing UI feedback)
6. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle (dir setup, file safety, user confirmation)
7. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (slug alignment + sub-spec rule + EI ownership)
8. `{{IDE_CONFIG_DIR}}skills/ios-components/SKILL.md` — SwiftUI component implementation patterns
9. `{{IDE_CONFIG_DIR}}skills/ios-ui-ux/SKILL.md` — UI/UX design principles
10. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/SKILL.md` — creative composition principles and target-specific `mode=review` evidence checks
11. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/SKILL.md §18.6` — Concept Gate rubric (Phase A)
12. `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/concept-sprint.md` — Product Concept Sprint protocol (Phase A; anti-boxing + Identity Statement)
13. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/references/12-creative-information-composition.md` — Screen Value Contract, information budget, container justification
14. `{{IDE_CONFIG_DIR}}skills/mobile-ui-pencil-renderer/references/prototype-rendering.md` — prototype evidence boundary and canonical state-sequence contract

**v2 NEW required (Experience Model is upstream of Wireframes):**

15. `{{IDE_CONFIG_DIR}}doc-templates/Experience_Model.md` — Experience master index
16. `{{IDE_CONFIG_DIR}}doc-templates/experience-model/_experience-skeleton.md` — per-EI reference
17. `{{IDE_CONFIG_DIR}}doc-templates/experience-model/_uc-ei-coverage.md` — mandatory UC↔EI matrix
18. `{{IDE_CONFIG_DIR}}specs/[project-name]/Experience_Model.md` — Experience Model for this project (REQUIRED)
19. `{{IDE_CONFIG_DIR}}specs/[project-name]/experience-model/0N-*.md` — per-domain EI files (REQUIRED)

**v2.3 NEW required (Concept Sprint output):**

20. `{{IDE_CONFIG_DIR}}doc-templates/Prototype_Concept.md` — product-level Concept Sprint output template
21. `{{IDE_CONFIG_DIR}}specs/[project-name]/Prototype_Concept.md` — approved concept direction + Identity Statement (REQUIRED from Phase A onward)

**Project docs (one per upstream step):**

22. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` (including its Product Overview section)
23. `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` + `use-cases/` (split format)

**Optional (if v1→v2 migration or FR exists from v1 mid-flight):**

24. `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md` + `functional-requirements/` (Layout Leakage Audit target)

## Non-Negotiable Rules

1. **Step 0 (v2 NEW): Restate Experience Intent.** Read EI from Experience Model. Restate First Glance + Scan Trace before drawing. NO Design System selection here.
2. **Design token/preset is NOT selected in Wireframes.** Visual style selection happens at UI Blueprint (Step 3G). Design token files are NOT loaded at this step.
3. **WF-XXX IDs allocated here ONLY.** No upstream (UC, Experience Model) or downstream (UI Design) skill allocates WF-XXX.
4. **Wireframes own STRUCTURAL DESIGN decisions.** Composition, interaction model, hierarchy, disclosure, content relationship, navigation, mental model.
5. **No silent override of EI First Glance.** If wireframe cannot realize the EI hypothesis, reopen Experience Gate — do NOT silently modify EI.
6. **Divergent concepts required:** Each EI gets ≥3 composition concepts (or inherit from Experience Model). Concepts differ in composition/interaction/hierarchy/disclosure/navigation/mental model — NOT just visual styling.
7. **Functional Prototype evidence + UX Direction Gate must pass** before WF-XXX allocation (see Step 6).
8. **Every screen references Source EI + Source UC.** Optional Source FR (when FR exists).
9. **Every screen must have an Archetype.** Discovery / Action / Consumption / Management / Social.
10. **Visual Hierarchy #1-#4 required** before layout.
11. **Layout Variants** — ≥1 for Medium/Dense screens.
12. **7 States per screen** — 3 user-context (First Visit / Returning / Error) + 4 data (Loading / Empty / Success / Disabled-or-Pressured).
13. **Components reference `_common-components.md`** — don't redefine inline.
14. **a11y / responsive / dark mode cite `_app-wide-patterns.md`** — don't redefine inline.
15. **Write files only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.**
16. **Slug 1:1 alignment**: `wireframes/0N-[slug].md` slug MUST match `use-cases/0N-[slug].md` AND `experience-model/0N-[slug].md` slug.
17. **Always create split format** — master + N domain files in one pass. Never produce monolithic intermediate.
18. **Sub-spec rule**: >5 High-priority FRs OR >15 total FRs OR >500 lines → split into sub-spec folder.
19. **Persist before handoff**: every divergent concept MUST be written to the matching `wireframes/0N-[slug].md §B` before requesting Pencil Low-Fi. That section is the canonical handoff; do not create a duplicate concept document.
20. **No WF allocation before complete evidence**: Low-Fi and every required Functional Prototype state must be rendered/reviewed before Prototype Comparison, UX Direction Gate, and §G Approved Wireframes.
21. **Screen Value Contract must survive structural realization.** Every WF records primary value/action, minimum evidence, supporting/deferred information, and its dominant information carrier.
22. **Containers require justification.** Cards/surfaces are allowed only for semantic or interaction boundaries; repeated decorative wrappers and card-in-card composition fail the gate.
23. **Density is state-aware.** Specify normal, empty, long-content, returning, and power-user distribution so the screen is neither meaninglessly empty nor overloaded.
24. **Function is not control.** Classify every function as `IMMEDIATE`, `CONTEXTUAL`, `PROGRESSIVE`, `SECONDARY`, or `RARE`; do not give every function permanent screen real estate.
25. **Prototype by EI value.** Core EI prototypes the top two reviewed Low-Fi directions; Supporting EI prototypes the winner only when interaction is non-trivial/contextual/state-heavy/progressive/gesture-based; Commodity EI normally skips with justification.
26. **Prototype remains neutral and pre-FR.** It may reorganize where/when/how functions appear but must not invent required behavior, business rules, permissions, or outcomes.
27. **Phase A Concept Sprint runs before any composition (v2.3 NEW).** ≥3 structurally distinct product directions + anti-default-pattern checklist + Identity Statement persisted in `Prototype_Concept.md`, rendered as concept boards, gated by Concept Gate §18.6, direction selected by the user. Per-EI composition must not contradict the selected direction.

---

# Create Wireframes Document Set

## When to Use

- Use_Cases.md (split) AND Experience_Model.md (split, v2 NEW) are approved
- Need to define structural design: composition, interaction, navigation
- Need to allocate WF-XXX IDs (after EI is approved)
- (Optional) Functional Requirements exist (v1 mid-flight or pre-existing)

## Objective

Generate the **split Wireframes document set** at `{{IDE_CONFIG_DIR}}specs/[project-name]/`:

```
Wireframes.md                              # Master index (≤200 dòng)
wireframes/
├── _common-components.md                  # Cross-screen component catalog (copied from template)
├── _app-wide-patterns.md                  # App-wide patterns (copied from template)
├── 0N-[slug].md                           # Per-feature-group wireframes (slug 1:1 with use-cases/ + experience-model/, follows inline §A-G from this skill §5.2)
└── ...
```

**v2 outputs:**
- `WF-XXX` IDs (allocated here, consumed by UX Flow and UI Design)
- Divergent composition concepts (per EI)
- Functional Prototype candidates, Function Visibility Matrix, ordered state sequences, and evidence
- Remove 30% + Power User stress-test results and Prototype Comparison
- Selected composition per EI (UX Direction Gate winner)
- Per-screen structural spec (composition + interaction + navigation + states)
- Per-screen information budget, grouping map, container inventory/justification, open-space role, and empty/overload strategy
- Cross-screen component consistency

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` exists and is approved (including its Product Overview section for medium/large)
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` exists (split-by-domain format v2.0+) — UC provides Source UC refs
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Experience_Model.md` exists (split-by-domain, v2 NEW) — Experience Model provides EI + First Glance + Scan Trace + selected concept
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Prototype_Concept.md` exists with the user-selected direction recorded in state (`concept_direction`, v2.3)
- `{{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/0N-*.md` files all exist
- `{{IDE_CONFIG_DIR}}specs/[project-name]/experience-model/0N-*.md` files all exist
- (Optional) `functional-requirements/0N-*.md` files if FR exists from prior step or migration

---

## Workflow

### Phase A (v2.3 NEW): Product Concept Sprint — MANDATORY before Step 0

Follow `references/concept-sprint.md`. Summary:

1. Generate ≥3 product-level concept directions (navigation model + mental model + interaction metaphor + motion personality — structurally distinct, never reskins)
2. Run the anti-default-pattern checklist and trace every direction to PRD research anchors + UC coverage
3. Write the Identity Statement ("chất riêng") per direction: one paragraph + 3 signature elements vs top-3 competitors
4. Persist everything in `Prototype_Concept.md` (directions + rejected archive with reasons)
5. Hand off concept boards via `/pencil-ui <project> --concept` (`phase = "concept"`, `handoff_step = 3`, `review_target = "concept"`)
6. Concept Gate §18.6 scores directions; the USER selects the winner; orchestrator records `concept_direction`
7. Skill sets `gate_results.concept = "passed"`

Do NOT proceed to Step 0 until `concept_direction` is recorded and `Prototype_Concept.md` is approved.

### Step 0 (v2 NEW): Restate Experience Intent — MANDATORY before drawing

**Do NOT load `DESIGN_TOKEN_*` files. Do NOT select design system.**

For each EI in Experience Model:

1. **Read EI from `experience-model/0N-[slug].md §B`** — get EI-ID, Class (Core/Supporting/Commodity), Source UCs, First Glance (5 fields), Scan Trace, Attention Architecture, Interaction Gravity, Counter Hypothesis.

2. **Restate First Glance** in structural terms:

```markdown
**EI-007 First Glance (from Experience Model)**: <verbatim from EI file §B>
**Wireframe structural interpretation**: <how composition will realize this perceptual thesis — zones, focal point, suppression>
```

3. **Restate Scan Trace** in compositional terms:

```markdown
**EI-007 Scan Trace**: 1. Focal → 2. Supporting → 3. Decision → 4. Primary action → 5. Peripheral
**Wireframe compositional mapping**: <which zones/regions realize each scan step>
```

4. **Restate Screen Value Contract**: primary value/action, minimum evidence, supporting/deferred information, and memorable carrier. Treat it as a structural invariant alongside First Glance.

5. **Verify EI can be realized structurally.** If NO (e.g., EI requires gesture-driven but no touch surface exists in current platform):
   - STOP
   - Reopen Experience Gate via project-docs-experience skill
   - Do NOT silently modify EI hypothesis

### Step 1: Generate Divergent Composition Concepts

For each EI, generate divergent composition concepts. Concepts differ in **structure**, not just style:

**Allowed divergent axes (structural):**
- composition (vertical stack vs horizontal split vs spatial canvas)
- interaction model (tap vs swipe vs gesture vs voice)
- hierarchy (single focal vs comparison vs progressive)
- disclosure (immediate vs progressive vs contextual)
- content relationship (linear vs parallel vs branching)
- information carrier (object/preview/comparison/timeline/visualization/editorial flow)
- value pacing (context-first vs outcome-first; simultaneous vs progressive evidence)
- navigation (tab vs drill vs modal vs spatial)
- mental model (object-centric vs outcome-centric vs guided)

**Forbidden divergent axes (style-only, NOT for v2 wireframe divergent):**
- "blue vs glass vs gradient"
- "card vs list vs grid" as the only difference
- "rounded vs sharp corners"

**Concept count by EI class** (per addendum §2):

| EI Class | Min concepts |
|---|---|
| Core | 3 |
| Supporting | 2 |
| Commodity | 1 (with justification for lack of divergence) |

**Reuse from Experience Model:** If Experience Model already produced divergent concepts in §C, reuse them as starting point but **focus them on composition** (vs Experience's mental-model focus).

### Step 2: Read Context (Selective per Domain)

**Selective-read rule**: for each per-domain wireframe file you generate, read **only** the matching files:

1. `use-cases/0N-[slug].md` §A, §B, §C (Goal Flows), §F (Cross-Domain References)
2. `experience-model/0N-[slug].md` §A, §B (EI), §C (Selected Direction), §F
3. `experience-model/_uc-ei-coverage.md` (relevant rows)

**Cache once** (do not re-read for every domain):

- `wireframes/_common-components.md`
- `wireframes/_app-wide-patterns.md`
- `use-cases/_actions-catalog.md`

**Do NOT load `DESIGN_TOKEN_*` files.** Visual style is Step 8 concern.

### Step 3: Create Directory Structure

```bash
mkdir -p {{IDE_CONFIG_DIR}}specs/[project-name]/wireframes
```

### Step 4: Seed Cross-Cutting Files

```bash
# Copy cross-cutting catalogs (do not overwrite if exist)
cp -n {{IDE_CONFIG_DIR}}doc-templates/wireframes/_common-components.md \
      {{IDE_CONFIG_DIR}}specs/[project-name]/wireframes/_common-components.md

cp -n {{IDE_CONFIG_DIR}}doc-templates/wireframes/_app-wide-patterns.md \
      {{IDE_CONFIG_DIR}}specs/[project-name]/wireframes/_app-wide-patterns.md
```

If any file already exists (extended by Designer), do NOT overwrite.

### Step 5: Generate Per-Domain Wireframe Files

For each PRD feature group (in PRD order, mirroring `use-cases/0N-*.md` order):

#### 5.1 Determine file path

```
slug = lowercase(feature_group_name).replace(" & ", "-").replace(" ", "-")
file_path = wireframes/{counter:02d}-{slug}.md
# MUST match use-cases/{counter:02d}-{slug}.md AND experience-model/{counter:02d}-{slug}.md
```

#### 5.2 Generate the file using the 7-section skeleton

Every per-domain wireframe file MUST follow the canonical §A-G structure defined inline below:

| Section | Required content |
|---------|------------------|
| **A. Domain + Source EI** | Domain scope, Source UC/EI, First Glance, Scan Trace, Screen Value Contract, entry/exit |
| **B. Divergent Composition Concepts** | Per EI: Concept A/B/C with structural axes (composition, interaction, hierarchy, disclosure, navigation, mental model) — NOT visual styling |
| **C. Pencil Low-Fi Evidence** | Manifest rows, screenshots, review result, and candidate selection input; no WF allocation |
| **D. Functional Prototype Sprint** | Candidates, Function Visibility Matrix, state sequences, function placement/disclosure/task path/risks, and prototype evidence |
| **E. Prototype Comparison** | Per-candidate critique, Remove 30%, Power User, comparison table, recommendation |
| **F. UX Direction Gate** | Existing weighted gate using rationale + Low-Fi + Functional Prototype evidence; user override if applicable |
| **G. Approved Wireframes** | Post-gate WF allocation, full per-screen specs, enhancements, component bindings, variants, cross-domain/source constraints |

#### 5.3 Slug alignment check (mandatory)

Before writing:
- `use-cases/{NN}-{slug}.md` exists
- `experience-model/{NN}-{slug}.md` exists
- `wireframes/{NN}-{slug}.md` target uses the same `{NN}-{slug}`

Mismatched slug fails the gate.

#### 5.4 Per-screen minimum content

For each WF-XXX in §G, must include:
- Screen Value Contract: value sentence, primary meaning/action, minimum evidence, supporting/deferred information, dominant carrier
- Grouping map + visible container inventory; every container has a semantic/interaction reason
- Open-space role and overload/long-content strategy
- Archetype + Density
- Visual Hierarchy #1-#4
- Content Zones Map (A/B/C/D per archetype semantics — see `_app-wide-patterns.md`)
- ASCII layout with component references (e.g. `[Component:btnPrimary §X.Y]`)
- Component list citing `_common-components.md §X.Y`
- Layout Variants (≥1 for Medium/Dense)
- 7 States (3 user-context + 4 data)
- a11y notes citing `_app-wide-patterns.md §1.X`
- Entry / Exit points (from UC §A.5)
- Cross-references: Source UC + Source EI + (optional Source FR)

**No design token paths** — wireframe does not specify `${token.color.primary}`. That comes at UI Design.

#### 5.5 Sub-spec rule check

After generating the file, count:
- High-priority FRs covered (when FR exists)
- Total FRs covered
- Total lines

If High > 5 OR Total > 15 OR >500 lines → split into sub-spec folder:

```
wireframes/0N-[slug]/
├── 00-index.md
├── 01-[sub-feature-1].md    # WF-XXX to WF-YYY
├── 02-[sub-feature-2].md
└── ...
```

### Step 6: Low-Fi → Functional Prototype Sprint → UX Direction Gate

Do **not** score the final direction immediately after static Low-Fi. Step 5 first gathers visual composition evidence, then interaction evidence, then runs the existing weighted gate.

#### 6.1 Pencil Low-Fi handoff

Before invoking Pencil, finish and save §B for every domain, create/update `pencil/Pencil_Manifest.md`, then request:

```json
{
  "pencil": {
    "phase": "lowfi",
    "handoff_step": 3,
    "review_target": "lowfi",
    "lowfi_status": "requested",
    "lowfi_review_status": "pending"
  }
}
```

Pause and run `/pencil-ui <project> --lowfi`. On resume, require `lowfi_status = "reviewed"`, `lowfi_review_status = "passed"`, plus one manifest evidence row per required concept. Persist those rows in §C.

| EI Class | Low-Fi coverage |
|---|---|
| **Core** | all 3 concepts (A/B/C) |
| **Supporting** | 2 structurally distinct concepts |
| **Commodity** | skip with justification when native convention leaves no meaningful structural alternative |

Canonical Low-Fi names remain `EI-XXX / Concept-A / lowfi`, `Concept-B`, and `Concept-C`.

#### 6.2 Functional Prototype candidate selection

Use reviewed Low-Fi evidence to select candidates, without allocating `WF-XXX`:

| EI Class | Prototype coverage |
|---|---|
| **Core** | top 2 Low-Fi directions — mandatory |
| **Supporting** | winner only when interaction is non-trivial, contextual, state-heavy, progressive, or gesture-based |
| **Commodity** | usually skip; write the native-convention/simple-interaction justification |

For every prototype candidate, persist in §D before Pencil handoff:

1. **Function Visibility Matrix** — every function classified as `IMMEDIATE`, `CONTEXTUAL`, `PROGRESSIVE`, `SECONDARY`, or `RARE`, with frequency, importance, context, and reason.
2. **State Sequence** — `P0/P1/...` from entry through primary outcome or recovery; every transition names the trigger, function visibility change, progress preservation, and next state.
3. **Task Path** — decisions, taps/gestures, navigation, mode switches, repeated decisions, dead ends, and recovery.
4. **Function Placement + Disclosure Model** — what remains visible, appears contextually, defers, moves inline/sheet, or no longer needs a separate screen.
5. **Risks** — discoverability, density, power-user cost, accessibility, platform fit, and implementation complexity.

The renderer executes these decisions; it must not classify or move functions independently.

#### 6.3 Functional Prototype Pencil handoff

After §D is complete, request:

```json
{
  "pencil": {
    "phase": "prototype",
    "handoff_step": 3,
    "review_target": "prototype",
    "prototype_status": "requested",
    "prototype_review_status": "pending"
  }
}
```

Pause and run `/pencil-ui <project> --prototype`. Use neutral sequential frames (or clickable links when reliable) named `EI-XXX / Prototype-A / P0`, `P1`, and so on.

On resume require `prototype_status = "reviewed"`, `prototype_review_status = "passed"`, plus a manifest row for every required candidate state. Missing evidence blocks comparison and WF allocation.

#### 6.4 Prototype Critique + stress tests

For each candidate, persist in §E:

- strengths and weaknesses;
- function-placement and discoverability issues;
- density, accessibility, platform, power-user, and implementation risks;
- task decisions/taps and recovery cost.

Run **Remove 30% Stress Test**: attempt to remove or defer roughly 30% of visible controls, then record what improves and what task/power-user cost regresses. The final design need not remove exactly 30%.

Run **Power User Stress Test**: verify repeated/high-frequency actions are not buried behind excessive disclosure, repeated sheets, or unnecessary mode switches.

#### 6.5 Prototype Comparison + existing UX Direction Gate

UX Direction Gate evaluates all required evidence:

- Concept rationale.
- Pencil Low-Fi render evidence.
- Functional Prototype state evidence.
- Function Visibility Matrix.
- Remove 30% result.
- Power User result.

Rename `Task clarity` to `Task & Function Clarity` without changing its weight. It includes function visibility, disclosure, contextual relevance, screen economy, and task completion. `Interaction efficiency` includes first-time and repeat-user path cost.

**UX Direction Gate rubric:**

| Criterion | Weight |
|---|---:|
| Use-case fidelity | 20 |
| First-glance clarity | 15 |
| Scan coherence | 10 |
| Task & Function Clarity | 15 |
| Interaction efficiency | 10 |
| Accessibility feasibility | 10 |
| Platform feasibility | 5 |
| Distinctiveness | 10 |
| Complexity cost | 5 |

Total: 100 points.

**Pass:**
- Total ≥ 80/100
- No criterion < 3/5
- Use-case fidelity ≥ 4/5
- Task & Function Clarity ≥ 4/5
- Accessibility feasibility ≥ 4/5

The highest-scoring direction is the default recommendation, but score never replaces rationale, product truth, or prototype evidence.

**User override allowed** — phải ghi rõ:

```markdown
USER OVERRIDE
Selected: <Concept X>
Recommended: <Concept Y (highest score)>
Reason: <why user picked different>
Known trade-offs: <what's sacrificed>
```

Cannot silently override.

An attractive concept with weak fidelity or function composition must be rejected. Use-case fidelity is the floor.

**Creative information hard fails:** reject a concept regardless of score when its value cannot be stated, several primary decisions compete without sequence, required evidence is deferred past the decision, repeated/nested decorative containers replace hierarchy, the normal/empty state has no meaningful value or next action, or density hides the focal task/recovery.

**Functional Prototype hard fails:** reject when required prototype evidence is missing, Core EI has fewer than two candidates, a function appears outside its required context without justification, a required task becomes unreachable, progress/recovery breaks, product behavior is invented, Remove 30% or Power User test is absent, or the renderer made function-placement decisions.

**Do NOT allocate WF-XXX** until every required Prototype target passes and the UX Direction Gate passes.

### Step 7: Allocate WF-XXX IDs

After UX Direction Gate, allocate WF-XXX IDs:

```text
EI-007 (selected direction) → WF-013, WF-014
```

Rules:
- Sequential
- Globally unique
- Never renumbered
- One EI can map to one or more WF (1:1 not required)
- Optional: WF can be omitted if EI realization needs no dedicated screen (e.g., gesture-only, inline-only)

**Cross-reference format:**
- `WF-013` lists `Source EI: EI-007`, `Source UC: UC-012`
- UC `UC-012` does NOT list `WF-013` (UC has no WF refs in v2)
- EI `EI-007` does NOT list `WF-013` (EI has no WF refs in v2 — EI is screen-agnostic)

### Step 8: Run Cross-Screen Component Consistency Audit

After all screens are drafted:

```
Component → Screen: Expression
  btnPrimary → WF-004 (default), WF-005 (default), WF-008 (default) — consistent
  navBar → WF-004 / WF-005 / WF-006 / WF-008 — all standard variant
  card → WF-004 / WF-006 / WF-007 — all standard card
```

Any deviation requires explicit documentation in §G Approved Wireframes.

### Step 9: Rewrite Wireframes.md as Master Index

Overwrite with template content, filling:

- §1 Project Meta (project name, size, WF total count, EI coverage)
- §2 Domain Map (auto-fill from `wireframes/0N-*.md` filenames, paired with UC + EI)
- §3 WF Inventory Summary (compact table grouped by domain, citing Source EI + Source UC)
- §4 UX Direction Gate Results (per EI: prototype coverage, evidence status, winning concept + score)
- §5 Quality Check status (initial state: all unchecked)

Do NOT copy detailed wireframe content here — it lives in domain files.

### Step 10: Quality Check and Confirmation

1. **Run Quality Check sections** at end of:
   - `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` (master index — also covers per-domain Quality Check)
   Self-verify every item before declaring complete.
2. **Verify all WF-XXX have Source EI + Source UC** — no orphan WF.
3. **Verify Functional Prototype coverage** — Core has two reviewed candidates; conditional Supporting/Commodity decisions have evidence or justification.
4. **Verify Prototype stress tests + UX Direction Gate passed** — no required EI advances without evidence; no EI with <80 score advances.
5. Fix any items that fail the check
6. Update state file: `gate_results.wireframes = "passed"`, `completed_steps` includes 3 (with `gate_results.step3_complete = "passed"` after 3H High-Fi validation)
7. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Archetype Zone Override Table

(From `_app-wide-patterns.md §X` and `experience-model/_screen-uc-coverage.md §3`.)

| Archetype | Zone A | Zone B | Zone C | Zone D |
|---|---|---|---|---|
| **Discovery** (default) | Hero | Engagement | Discovery | Utility |
| **Discovery** (feed variant) | Hero / Featured | Main Feed / Grid | Discovery Sections | Navigation + Tab Bar |
| **Action** | Context / Summary | Input Area + Primary CTA | — | Navigation |
| **Consumption** | Hero Media (full-bleed) | Key Info + CTA (sticky) | Detailed Content | — |
| **Management** | — | Actionable List | — | Navigation + Filter Bar + Edit Bar |
| **Social** | — | Content / Activity + Compose | — | Profile Header |

**Rules:**
- Zone assignment MUST match archetype.
- "—" means that archetype does not require that zone.
- Archetype derives from EI perceptual thesis, not from prior UC §C (UC no longer has §C in v2).

---

## iOS Pattern Reference for Layout

(Reference — also in `_app-wide-patterns.md §6` for canonical SwiftUI patterns.)

When drawing ASCII layout, use iOS UI patterns (will be customized via design tokens at UI Design step):

| Pattern | Use When |
|---------|----------|
| `NavigationStack` | Push/pop |
| `TabView` | 3-5 top-level sections |
| `.sheet` | Modal for focused tasks |
| `.fullScreenCover` | Immersive full-screen |
| `.toolbar` | Top/bottom bar actions |
| `.contextMenu` | Long-press secondary actions |
| `.refreshable` | Pull-to-refresh |
| `.searchable` | Search bar |
| `.confirmationDialog` | Destructive confirmation |
| `.swipeActions` | Leading/trailing swipe |
| `ZStack` overlay | Floating button, badge, toast |

---

## Cross-Screen Component Consistency Audit (run after Step 3G)

After completing all screen wireframes, audit component consistency:

| Check | Question |
|-------|----------|
| Size | Same height/width across all screens? |
| Position | Same screen zone? |
| Icon | Same SF Symbol or asset? |
| Label | Same text? |
| Color | Same semantic color? |
| Behavior | Same interaction pattern? |
| State | Same loading/error/disabled appearance? |

Any inconsistency must be documented in §G Approved Wireframes.

---

## Validation

Validation by:
- **Low-Fi Evidence Gate + Functional Prototype Evidence Check** — target-specific evidence complete and reviewed
- **UX Direction Gate** (Step 6) — all EI scored and passed
- **Quality Check sections** at end of:
  - `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` (master index — also covers per-domain Quality Check)

---

## Error Handling

- **No EI from Experience Model**: stop. Direct user to complete Step 3A (Experience Foundations) first.
- **Cannot realize EI structurally**: STOP. Reopen Experience Gate via project-docs-experience skill. Do NOT silently modify EI.
- **UX Direction Gate fail** (total <80 or any criterion <3): revise concepts, regenerate. Cannot proceed with failing gate.
- **Prototype evidence missing/fails**: preserve Step 3 state, revise §D or Pencil evidence, and rerun `/pencil-ui --prototype`; do not allocate WF-XXX.
- **Prototype discovers product behavior change**: record a Design-Discovered Requirement and reopen UC review; do not silently alter Product Truth.
- **Loaded `DESIGN_TOKEN_*` files**: STOP. Design token selection happens at UI Blueprint (Step 3G). Remove any visual styling from wireframes.
- **Screen missing archetype**: derive from EI perceptual thesis (not from prior UC §C, which no longer exists).
- **Slug mismatch**: STOP. Align slugs 1:1 across use-cases/, experience-model/, wireframes/.
- **Loaded multiple domain files**: re-do with selective-read rule.
- **WF-XXX ID reused**: STOP. WF IDs are globally unique. Renumber.
- **Quality gate failure**: revise, re-run gate.

---

## Output Contract

- File set: `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md` (master, ≤200 lines) + `{{IDE_CONFIG_DIR}}specs/[project-name]/wireframes/0N-*.md` (per-domain, slug-aligned) + 3 cross-cutting files
- **Always split format** — never monolithic
- **1:1 slug alignment** with `use-cases/` AND `experience-model/`
- IDs: `WF-XXX` (sequential, globally unique, never renumbered)
- Every WF references Source EI + Source UC
- Required Functional Prototype candidates, state evidence, Function Visibility Matrix, Remove 30%, and Power User results are persisted before allocation
- UX Direction Gate passed for all EI
- No design tokens, no visual styling in this output (UI Design step concern)
- Every reaction cites `use-cases/_actions-catalog.md §X.Y`
- Every a11y / responsive / dark mode cites `_app-wide-patterns.md §X.Y`
