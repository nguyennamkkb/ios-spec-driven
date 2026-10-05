---
name: project-docs-wireframes
description: Generate split Wireframes with divergent Low-Fi concepts, a Functional Prototype Sprint, the existing UX Direction Gate decision, and post-decision WF allocation. Use after Design Direction approval when function placement, progressive disclosure, contextual actions, screen economy, and structural interaction must be proven before UI styling. Use when defining structural design, composition, interaction, and navigation before UI styling.
---

# Required Skills & Files

Before executing this skill, you MUST read these files and invoke these skills:

1. `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` — Wireframes master index template (read first)
2. `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_common-components.md` — cross-screen component catalog
3. `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_app-wide-patterns.md` — a11y / responsive / dark mode / Figma
4. Per-screen structure reference: inline §A-G in §5.2 below (skeleton merged into this skill).
5. `{{IDE_CONFIG_DIR}}doc-templates/_actions-catalog.md` — reaction vocabulary (for citing UI feedback)
6. Invoke the `project-docs-lifecycle` skill for Lifecycle (dir setup, file safety, user confirmation) (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` instead).
7. Invoke the `project-docs-contract` skill for Workflow contract (slug alignment + sub-spec rule + ID ownership).
8. Invoke the `ios-components` skill for SwiftUI component implementation patterns.
9. Invoke the `ios-ui-ux` skill for UI/UX design principles.
10. Invoke the `mobile-ui-master` skill for creative composition principles and target-specific `mode=review` evidence checks.
11. `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/concept-sprint.md` — Product Concept Sprint protocol (Phase A reference; production owned by `project-docs-design-direction`)
12. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/references/12-creative-information-composition.md` — Screen Value Contract, information budget, container justification

**Stage 3–4 inputs (chain-native):**

13. `{{IDE_CONFIG_DIR}}doc-templates/Design_Direction.md` — Design Direction template (§§1–3: concept directions + Identity Statement + First Glance/Counter Hypothesis + rejected archive)
14. `specs/[project-name]/Design_Direction.md` §§1–3 — approved concept direction + Identity Statement (REQUIRED from Phase A onward; persist target)
15. `specs/[project-name]/PRD.md` — PRD (REQUIRED; Product Truth §5 + Overview context)
16. `specs/[project-name]/Feature_Screen.md` (`FS-XXX`) — screens + functions with UC trace (REQUIRED from stage 4 onward)

**Optional (if FR exists from a prior step):**

17. `specs/[project-name]/Functional_Requirements.md` + `functional-requirements/` (Layout Leakage Audit target)

---

1. **Restate direction intent.** Read the selected direction + First Glance + Counter Hypothesis from `Design_Direction.md` §§1–3. Restate First Glance + Scan Trace before drawing. NO Design System selection here.
2. **Design token/preset is NOT selected in Wireframes.** Visual style selection happens at stage 3 UI direction. Design token files are NOT loaded at this step.
3. **WF-XXX IDs allocated here ONLY.** No other skill allocates WF-XXX — not upstream (PRD, Design Direction), not downstream (UI Design).
4. **Wireframes own STRUCTURAL DESIGN decisions.** Composition, interaction model, hierarchy, disclosure, content relationship, navigation, mental model.
5. **No silent override of the selected direction's First Glance.** If wireframe cannot realize the perceptual thesis, record the conflict in the Design Direction record and ask the user — do NOT silently modify the direction.
6. **Divergent concepts required:** Each screen gets ≥3 composition concepts (or inherit directions from Design_Direction). Concepts differ in composition/interaction/hierarchy/disclosure/navigation/mental model — NOT just visual styling.
7. **Functional Prototype evidence + UX Direction Gate decision must be recorded** before WF-XXX allocation (see P6).
8. **Every screen references Source EI + Source UC.** Optional Source FR (when FR exists).
9. **Every screen must have an Archetype.** Discovery / Action / Consumption / Management / Social.
10. **Visual Hierarchy #1-#4 required** before layout.
11. **Layout Variants** — ≥1 for Medium/Dense screens.
12. **7 States per screen** — 3 user-context (First Visit / Returning / Error) + 4 data (Loading / Empty / Success / Disabled-or-Pressured).
13. **Components reference `_common-components.md`** — don't redefine inline.
14. **a11y / responsive / dark mode cite `_app-wide-patterns.md`** — don't redefine inline.
15. **Write files only under `specs/[project-name]/`.**
16. **Slug 1:1 alignment**: `wireframes/0N-[slug].md` slug MUST match `functional-requirements/0N-[slug].md` slug.
17. **Always create split format** — master + N domain files in one pass. Never produce monolithic intermediate.
18. **Sub-spec rule**: >5 High-priority FRs OR >15 total FRs OR >500 lines → split into sub-spec folder.
19. **Persist before review**: every divergent concept MUST be written to the matching `wireframes/0N-[slug].md §B` before the Low-Fi substance check. That section is the canonical evidence; do not create a duplicate concept document.
20. **No WF allocation before complete evidence**: Low-Fi and every required Functional Prototype state must be checked before Prototype Comparison, UX Direction Gate, and §G Approved Wireframes.
21. **Screen Value Contract must survive structural realization.** Every WF records primary value/action, minimum evidence, supporting/deferred information, and its dominant information carrier.
22. **Containers require justification.** Cards/surfaces are allowed only for semantic or interaction boundaries; repeated decorative wrappers and card-in-card composition require justification (per-domain §B checklist).
23. **Density is state-aware.** Specify normal, empty, long-content, returning, and power-user distribution so the screen is neither meaninglessly empty nor overloaded.
24. **Function is not control.** Classify every function as `IMMEDIATE`, `CONTEXTUAL`, `PROGRESSIVE`, `SECONDARY`, or `RARE`; do not give every function permanent screen real estate.
25. **Prototype by screen importance.** Core screens prototype the top two checked Low-Fi directions; Supporting screens prototype the winner only when interaction is non-trivial/contextual/state-heavy/progressive/gesture-based; Commodity screens normally skip with justification.
26. **Prototype remains neutral and pre-FR.** It may reorganize where/when/how functions appear but must not invent required behavior, business rules, permissions, or outcomes.
27. **Phase A Concept Sprint is owned by `project-docs-design-direction`.** This skill consumes its approved output (`Design_Direction.md` §§1–3 + `concept_direction`), never produces it. Per-screen composition must not contradict the selected direction.

---

# Create Wireframes Document Set

## When to Use

- PRD Product Truth (§5) is approved
- Need to define structural design: composition, interaction, navigation
- Need to allocate WF-XXX IDs (after Design Direction is approved)
- (Optional) Functional Requirements exist from a prior step

## Objective

Generate the **split Wireframes document set** at `specs/[project-name]/`:

```
Wireframes.md                              # Master index (≤200 dòng)
wireframes/
├── _common-components.md                  # Cross-screen component catalog (copied from template)
├── _app-wide-patterns.md                  # App-wide patterns (copied from template)
├── 0N-[slug].md                           # Per-feature-group wireframes (slug 1:1 with functional-requirements/, follows inline §A-G from this skill §5.2)
└── ...
```

**Outputs:**
- `WF-XXX` IDs (allocated here, consumed by UX Flow and UI Design)
- Divergent composition concepts (per screen)
- Functional Prototype candidates, Function Visibility Matrix, ordered state sequences, and evidence
- Remove 30% + Power User stress-test results and Prototype Comparison
- Selected composition per screen (UX Direction Gate winner)
- Per-screen structural spec (composition + interaction + navigation + states)
- Per-screen information budget, grouping map, container inventory/justification, open-space role, and empty/overload strategy
- Cross-screen component consistency

## Prerequisites

- `specs/[project-name]/PRD.md` exists and is approved (Product Truth §5 provides Source UC refs + feature groups)
- `specs/[project-name]/Design_Direction.md` §§1–3 exist (approved direction + First Glance + Counter Hypothesis)
- `specs/[project-name]/Feature_Screen.md` exists — produced by `project-docs-feature-screens` (Step 4): screen inventory with UC + EI trace (+ frozen `feature-screens/_function-map.md` from that skill's P0; every FS §5 action cites its `F-XXX`)
- (Optional) `functional-requirements/0N-*.md` files if FR exists from a prior step

---

## Workflow

### Step 4 lives elsewhere — NOT in this skill

Step-4 Feature Screens (function map, `FS-XXX` / `F-XXX`, per-screen files, handoff gate) are owned by `project-docs-feature-screens`. This skill consumes its frozen output and never mints `FS-XXX` / `F-XXX`.

### P0: Restate Direction Intent — MANDATORY before drawing

**Do NOT load `DESIGN_TOKEN_*` files. Do NOT select design system.**

For each FS screen in Feature_Screen.md:

1. **Read direction intent from `Design_Direction.md` §§1–3** — get selected direction, First Glance, Counter Hypothesis, Identity Statement, rejected archive.

2. **Restate First Glance** in structural terms:

```markdown
**Selected direction First Glance (from Design_Direction)**: <verbatim §2 First Glance>
**Wireframe structural interpretation**: <how composition will realize this perceptual thesis — zones, focal point, suppression>
```

3. **Restate Scan Trace** in compositional terms:

```markdown
**EI-007 Scan Trace**: 1. Focal → 2. Supporting → 3. Decision → 4. Primary action → 5. Peripheral
**Wireframe compositional mapping**: <which zones/regions realize each scan step>
```

4. **Restate Screen Value Contract**: primary value/action, minimum evidence, supporting/deferred information, and memorable carrier. Treat it as a structural invariant alongside First Glance.

5. **Verify the direction can be realized structurally.** If NO (e.g., direction requires gesture-driven but no touch surface exists in current platform):
   - STOP
   - Record the conflict in the Design Direction record and ask the user
   - Do NOT silently modify the approved direction

### P1: Generate Divergent Composition Concepts

For each screen, generate divergent composition concepts. Concepts differ in **structure**, not just style:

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

**Concept count by screen importance**:

| Importance | Min concepts |
|---|---|
| Core | 3 |
| Supporting | 2 |
| Commodity | 1 (with justification for lack of divergence) |

**Reuse from Design Direction:** If concept work already captured divergent directions, reuse them as starting point but **focus them on composition** (vs direction-level metaphor focus).

### P2: Read Context (Selective per Domain)

**Selective-read rule**: for each per-domain wireframe file you generate, read **only** the matching files:

1. `Feature_Screen.md` (`FS-XXX` screens in this domain: sections, fields, actions, states) + frozen `feature-screens/_function-map.md` (frozen `F-XXX` behind every §5 action — minted by `project-docs-feature-screens` P0, never here)
2. `Design_Direction.md` §§1–3 (selected direction, First Glance, Counter Hypothesis, Identity)
3. `PRD.md` §5 Product Truth (feature groups, GF flows, ACs)

**Cache once** (do not re-read for every domain):

- `wireframes/_common-components.md`
- `wireframes/_app-wide-patterns.md`
- `doc-templates/_actions-catalog.md`

**Do NOT load `DESIGN_TOKEN_*` files.** Visual style is P8 concern.

### P3: Create Directory Structure

```bash
mkdir -p specs/[project-name]/wireframes
```

### P4: Seed Cross-Cutting Files

```bash
# Copy cross-cutting catalogs (do not overwrite if exist)
cp -n {{IDE_CONFIG_DIR}}doc-templates/wireframes/_common-components.md \
      specs/[project-name]/wireframes/_common-components.md

cp -n {{IDE_CONFIG_DIR}}doc-templates/wireframes/_app-wide-patterns.md \
      specs/[project-name]/wireframes/_app-wide-patterns.md
```

If any file already exists (extended by Designer), do NOT overwrite.

### P5: Generate Per-Domain Wireframe Files

For each PRD feature group (in PRD order, mirroring `functional-requirements/0N-*.md` order):

#### 5.1 Determine file path

```
slug = lowercase(feature_group_name).replace(" & ", "-").replace(" ", "-")
file_path = wireframes/{counter:02d}-{slug}.md
# MUST match functional-requirements/{counter:02d}-{slug}.md
```

#### 5.2 Generate the file using the 7-section skeleton

Every per-domain wireframe file MUST follow the canonical §A-G structure defined inline below:

| Section | Required content |
|---------|------------------|
| **A. Domain + Sources** | Domain scope, Source UC (PRD §5) + Source FS, First Glance, Scan Trace, Screen Value Contract, entry/exit |
| **B. Divergent Composition Concepts** | Per screen: Concept A/B/C with structural axes (composition, interaction, hierarchy, disclosure, navigation, mental model) — NOT visual styling |
| **C. Low-Fi Structural Evidence** | Per-concept substance check results (distinctness, neutrality, EI/UC fidelity) + candidate selection input; no WF allocation |
| **D. Functional Prototype Sprint** | Candidates, Function Visibility Matrix, state sequences, function placement/disclosure/task path/risks, and prototype evidence |
| **E. Prototype Comparison** | Per-candidate critique, Remove 30%, Power User, comparison table, recommendation |
| **F. UX Direction Gate** | Existing judgment gate using rationale + Low-Fi + Functional Prototype evidence (no weighted rubric); user override if applicable |
| **G. Approved Wireframes** | Post-decision WF allocation, full per-screen specs, enhancements, component bindings, variants, cross-domain/source constraints |

#### 5.3 Slug alignment check (mandatory)

Before writing:
- `functional-requirements/{NN}-{slug}.md` exists
- `wireframes/{NN}-{slug}.md` target uses the same `{NN}-{slug}`

Mismatched slug fails the Checklist.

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

### P6: Low-Fi → Functional Prototype Sprint → UX Direction Gate

Do **not** score the final direction after static Low-Fi. P5 first gathers visual composition evidence, then interaction evidence, then records the UX Direction Gate decision (judgment, no weighted rubric).

#### 6.1 Low-Fi substance review (doc-artifacts, no renders)

Finish and save §B for every domain, then apply the Low-Fi substance checklist (wireframes-local, doc concepts only) to the doc concepts:

| Importance | Low-Fi coverage |
|---|---|
| **Core** | all 3 concepts (A/B/C) |
| **Supporting** | 2 structurally distinct concepts |
| **Commodity** | skip with justification when native convention leaves no meaningful structural alternative |

Canonical Low-Fi names remain `FS-XXX / Concept-A / lowfi`, `Concept-B`, and `Concept-C`. Record check results in §C; failures loop back to §B revision, never forward.

#### 6.2 Functional Prototype candidate selection

Use checked Low-Fi concepts to select candidates, without allocating `WF-XXX`:

| Importance | Prototype coverage |
|---|---|
| **Core** | top 2 Low-Fi directions — mandatory |
| **Supporting** | winner only when interaction is non-trivial, contextual, state-heavy, progressive, or gesture-based |
| **Commodity** | usually skip; write the native-convention/simple-interaction justification |

For every prototype candidate, persist in §D:

1. **Function Visibility Matrix** — every function classified as `IMMEDIATE`, `CONTEXTUAL`, `PROGRESSIVE`, `SECONDARY`, or `RARE`, with frequency, importance, context, and reason.
2. **State Sequence** — `P0/P1/...` from entry through primary outcome or recovery; every transition names the trigger, function visibility change, progress preservation, and next state.
3. **Task Path** — decisions, taps/gestures, navigation, mode switches, repeated decisions, dead ends, and recovery.
4. **Function Placement + Disclosure Model** — what remains visible, appears contextually, defers, moves inline/sheet, or no longer needs a separate screen.
5. **Risks** — discoverability, density, power-user cost, accessibility, platform fit, and implementation complexity.

These decisions are final once the prototype substance check passes; no actor may classify or move functions outside §D.

#### 6.3 Functional Prototype substance review (doc-artifacts, no renders)

After §D is complete, apply the Functional Prototype substance checklist (wireframes-local, doc state sequences only) to the doc state sequences named `EI-XXX / Prototype-A / P0`, `P1`, and so on.

Incomplete substance holds comparison and WF allocation until the checklist is complete.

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
- Low-Fi structural evidence (stage-6 doc concepts).
- Functional Prototype state evidence.
- Function Visibility Matrix.
- Remove 30% result.
- Power User result.

**UX Direction Gate decision (judgment, no weighted rubric):**

The gate reviews all required evidence (§331–339 above). Record one decision per screen set:

- **Approve**: evidence complete (rationale + Low-Fi + Prototype + matrices + stress tests); allocate WF-XXX.
- **Revise**: evidence incomplete or fidelity floor missed (see below); rework concepts, regenerate. Cannot proceed without a recorded approve decision.
- **User override allowed** — phải ghi rõ:

```markdown
USER OVERRIDE
Selected: <Concept X>
Reason: <why user picked different>
Known trade-offs: <what's sacrificed>
```

Cannot silently override.

An attractive concept with weak fidelity or function composition must be rejected. Use-case fidelity is the floor.

**Reject and revise when:** a concept's value cannot be stated, several primary decisions compete without sequence, required evidence is deferred past the decision, repeated/nested decorative containers replace hierarchy, the normal/empty state has no meaningful value or next action, density hides the focal task/recovery, required prototype evidence is missing, Core screens have fewer than two candidates, a function appears outside its required context without justification, a required task becomes unreachable, progress/recovery breaks, product behavior is invented, Remove 30% or Power User test is absent, or function-placement decisions were made outside §D.

**Do NOT allocate WF-XXX** until every required Prototype checklist is complete and the UX Direction Gate decision is recorded.

### P7: Allocate WF-XXX IDs

After the UX Direction Gate decision is recorded, allocate WF-XXX IDs:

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

**Back-fill into FS §1 (SOLE exception to feature-screens file ownership).** After allocation, write each `WF-XXX` into the corresponding `FS-XXX` §1 trace (two-phase trace, phase 2). `FS-XXX` files are owned by `project-docs-feature-screens` — this back-fill write is the ONLY write this skill ever makes into `feature-screens/`. FS screens recorded at Step 4 carry UC trace only until this back-fill lands.

### P8: Run Cross-Screen Component Consistency Audit

After all screens are drafted:

```
Component → Screen: Expression
  btnPrimary → WF-004 (default), WF-005 (default), WF-008 (default) — consistent
  navBar → WF-004 / WF-005 / WF-006 / WF-008 — all standard variant
  card → WF-004 / WF-006 / WF-007 — all standard card
```

Any deviation requires explicit documentation in §G Approved Wireframes.

### P9: Rewrite Wireframes.md as Master Index

Overwrite with template content, filling:

- §1 Project Meta (project name, size, WF total count, EI coverage)
- §2 Domain Map (auto-fill from `wireframes/0N-*.md` filenames, paired with UC + EI)
- §3 WF Inventory Summary (compact table grouped by domain, citing Source EI + Source UC)
- §4 UX Direction Gate Results (per screen: prototype coverage, evidence status, winning concept)
- §5 Checklist status (initial state: all unchecked)

Do NOT copy detailed wireframe content here — it lives in domain files.

### P10: Checklist and Confirmation

1. **Run Checklist sections** at end of:
   - `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` (master index — also covers per-domain Checklist)
   Self-verify every item before declaring complete.
2. **Verify all WF-XXX have Source EI + Source UC** — no orphan WF.
3. **Verify Functional Prototype coverage** — Core has two checked candidates; conditional Supporting/Commodity decisions have evidence or justification.
4. **Verify Prototype stress tests complete + UX Direction Gate decision recorded** — no required screen advances without evidence.
5. Fix any items that fail the check
6. Update state file: `checklists.wireframes = "complete"`, `completed_steps` includes 6.
7. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Archetype Zone Override Table

(From `_app-wide-patterns.md §X`.)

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
- Archetype derives from the approved direction's perceptual thesis (First Glance / Counter Hypothesis in Design_Direction).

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

## Cross-Screen Component Consistency Audit (run after UI direction)

After completing all screen wireframes, audit component consistency:

| Check | Question |
|-------|----------|
| Position | Same screen zone? |
| Behavior | Same interaction pattern? |
| State | Same loading/error/disabled appearance? |

(Size / Icon / Label / Color live in ui Validation — visual-expression concern.)

Any inconsistency must be documented in §G Approved Wireframes.

---

## Validation

Validation by:
- **Machine handoff gate (Stage 4 → Stage 5) is owned by `project-docs-feature-screens`** — it runs BARE (pre-backfill) at Stage 4 and blocks Stage 5 on non-zero exit. This skill consumes its passing output; re-runs AFTER this skill's Step-6 WF back-fill must pass `--allow-backfill`.
- **Low-Fi + Functional Prototype evidence review** — target-specific evidence complete and reviewed
- **UX Direction Gate** (P6) — all EI reviewed and decided
- **Checklist sections** at end of:
  - `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` (master index — also covers per-domain Checklist)

---

## Error Handling

- **No direction intent from Design_Direction**: stop. Direct user to complete concept + Identity + First Glance/Counter Hypothesis first.
- **Cannot realize direction structurally**: STOP. Record the conflict in the Design Direction record and ask the user. Do NOT silently modify the approved direction.
- **UX Direction Gate decision is revise**: rework concepts, regenerate. Cannot proceed without a recorded approve decision.
- **Prototype substance missing/fails**: preserve P3 state, revise §D, re-run the substance check; do not allocate WF-XXX.
- **Prototype discovers product behavior change**: record a Design-Discovered Requirement and reopen UC review; do not silently alter Product Truth.
- **Loaded `DESIGN_TOKEN_*` files**: STOP. Design token selection happens at stage 3 UI direction. Remove any visual styling from wireframes.
- **Screen missing archetype**: derive from EI perceptual thesis.
- **Slug mismatch**: STOP. Align slugs 1:1 across wireframes/, functional-requirements/.
- **Loaded multiple domain files**: re-do with selective-read rule.
- **WF-XXX ID reused**: STOP. WF IDs are globally unique. Renumber.
- **Checklist incomplete**: revise, re-run checklist.

---

## Output Contract

- File set: `specs/[project-name]/Wireframes.md` (master, ≤200 lines) + `specs/[project-name]/wireframes/0N-*.md` (per-domain, slug-aligned) + 3 cross-cutting files
- **Always split format** — never monolithic
- **1:1 slug alignment** with `functional-requirements/`
- IDs: `WF-XXX` (sequential, globally unique, never renumbered)
- Every WF references Source EI + Source UC
- Required Functional Prototype candidates, state evidence, Function Visibility Matrix, Remove 30%, and Power User results are persisted before allocation
- UX Direction Gate decision recorded for all EI
- No design tokens, no visual styling in this output (UI Design step concern)
- Every reaction cites `doc-templates/_actions-catalog.md §X.Y`
- Every a11y / responsive / dark mode cites `_app-wide-patterns.md §X.Y`
