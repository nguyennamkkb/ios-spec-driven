---
name: project-docs-wireframes
description: Generate the split Wireframes document set (master index + per-domain files). v2: reads Experience Model (EI) + UC, generates divergent composition concepts, runs UX Direction Gate, allocates WF-XXX IDs. NO Design System selection (moved to UI Design, Step 8). Structural design layer only.
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` — Wireframes master index template (read first)
2. `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_wireframes-skeleton.md` — 7-section per-screen reference
3. `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_common-components.md` — cross-screen component catalog
4. `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_app-wide-patterns.md` — a11y / responsive / dark mode / Figma
5. `{{IDE_CONFIG_DIR}}doc-templates/use-cases/_actions-catalog.md` — reaction vocabulary (for citing UI feedback)
6. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle (dir setup, file safety, user confirmation)
7. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (slug alignment + sub-spec rule + EI ownership)
8. `{{IDE_CONFIG_DIR}}skills/ios-components/SKILL.md` — SwiftUI component implementation patterns
9. `{{IDE_CONFIG_DIR}}skills/ios-ui-ux/SKILL.md` — UI/UX design principles
10. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master-skill/SKILL.md` — invoked with **`mode=ui`** for adversarial review (optional)

**v2 NEW required (Experience Model is upstream of Wireframes):**

11. `{{IDE_CONFIG_DIR}}doc-templates/Experience_Model.md` — Experience master index
12. `{{IDE_CONFIG_DIR}}doc-templates/experience-model/_experience-skeleton.md` — per-EI reference
13. `{{IDE_CONFIG_DIR}}doc-templates/experience-model/_uc-ei-coverage.md` — mandatory UC↔EI matrix
14. `{{IDE_CONFIG_DIR}}specs/[project-name]/Experience_Model.md` — Experience Model for this project (REQUIRED)
15. `{{IDE_CONFIG_DIR}}specs/[project-name]/experience-model/0N-*.md` — per-domain EI files (REQUIRED)

**Project docs (one per upstream step):**

16. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md`
17. `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md`
18. `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` + `use-cases/` (split format)

**Optional (if v1→v2 migration or FR exists from v1 mid-flight):**

19. `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md` + `functional-requirements/` (Layout Leakage Audit target)

## Non-Negotiable Rules

1. **Step 0 (v2 NEW): Restate Experience Intent.** Read EI from Experience Model. Restate First Glance + Scan Trace before drawing. NO Design System selection here.
2. **Design token/preset is NOT selected in Wireframes.** Visual style selection happens at UI Design (Step 8). Design token files are NOT loaded at this step.
3. **WF-XXX IDs allocated here ONLY.** No upstream (UC, Experience Model) or downstream (UI Design) skill allocates WF-XXX.
4. **Wireframes own STRUCTURAL DESIGN decisions.** Composition, interaction model, hierarchy, disclosure, content relationship, navigation, mental model.
5. **No silent override of EI First Glance.** If wireframe cannot realize the EI hypothesis, reopen Experience Gate — do NOT silently modify EI.
6. **Divergent concepts required:** Each EI gets ≥3 composition concepts (or inherit from Experience Model). Concepts differ in composition/interaction/hierarchy/disclosure/navigation/mental model — NOT just visual styling.
7. **UX Direction Gate must pass** before WF-XXX allocation (see Step 6).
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
├── _wireframes-skeleton.md                # Reference (copied from template)
├── _common-components.md                  # Cross-screen component catalog (copied from template)
├── _app-wide-patterns.md                  # App-wide patterns (copied from template)
├── 0N-[slug].md                           # Per-feature-group wireframes (slug 1:1 with use-cases/ + experience-model/)
└── ...
```

**v2 outputs:**
- `WF-XXX` IDs (allocated here, consumed by UX Flow and UI Design)
- Divergent composition concepts (per EI)
- Selected composition per EI (UX Direction Gate winner)
- Per-screen structural spec (composition + interaction + navigation + states)
- Cross-screen component consistency

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` exists and is approved
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` exists (split-by-domain format v2.0+) — UC provides Source UC refs
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Experience_Model.md` exists (split-by-domain, v2 NEW) — Experience Model provides EI + First Glance + Scan Trace + selected concept
- `{{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/0N-*.md` files all exist
- `{{IDE_CONFIG_DIR}}specs/[project-name]/experience-model/0N-*.md` files all exist
- (Optional) `functional-requirements/0N-*.md` files if FR exists from prior step or migration

---

## Workflow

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

4. **Verify EI can be realized structurally.** If NO (e.g., EI requires gesture-driven but no touch surface exists in current platform):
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
# Copy reference skeleton + cross-cutting catalogs (do not overwrite if exist)
cp -n {{IDE_CONFIG_DIR}}doc-templates/wireframes/_wireframes-skeleton.md \
      {{IDE_CONFIG_DIR}}specs/[project-name]/wireframes/_wireframes-skeleton.md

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

Read `wireframes/_wireframes-skeleton.md` for canonical structure. Every per-domain wireframe file MUST contain:

| Section | Required content |
|---------|------------------|
| **A. Domain Overview** | What / Source UC list + Source EI list / Entry-Exit summary / Composition thesis summary |
| **B. Divergent Composition Concepts** | Per EI: Concept A/B/C with structural axes (composition, interaction, hierarchy, disclosure, navigation, mental model) — NOT visual styling |
| **C. Selected Composition + WF Allocation** | Per EI: selected concept + UX Direction Gate result + WF-XXX allocation (one or more WF per EI) |
| **D. Per-Screen Wireframes** | Each WF-XXX: archetype + density + visual hierarchy + content zones + ASCII layout + layout variants + components (cite `_common-components.md`) + 7 states + a11y + entry/exit + cross-references |
| **E. Screen-Specific UX Enhancements** | Per-screen enhancements citing `_app-wide-patterns.md §X.Y` |
| **F. Component Bindings** | Which components from `_common-components.md` used in this domain |
| **G. Cross-Domain References** | Hands off TO / FROM / shared screens |

#### 5.3 Slug alignment check (mandatory)

Before writing:
- `use-cases/{NN}-{slug}.md` exists
- `experience-model/{NN}-{slug}.md` exists
- `wireframes/{NN}-{slug}.md` target uses the same `{NN}-{slug}`

Mismatched slug fails the gate.

#### 5.4 Per-screen minimum content

For each WF-XXX in §D, must include:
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

### Step 6: UX Direction Gate (MANDATORY before WF-XXX allocation)

After divergent concepts are generated (Step 1) and before allocating WF-XXX IDs, score each concept.

**v2.1 — Concepts MUST be rendered in Pencil Low-Fi BEFORE UX Direction Gate** (per pencil-mcp-clarifications §4):

UX Direction Gate must evaluate both:
- **Concept rationale** (text description)
- **Pencil Low-Fi render evidence** (visual composition)

A concept may read well in text but fail in actual composition (weak scan, high density, hidden CTA, broken hierarchy). Gate must score rendered evidence.

**Pencil Low-Fi rendering** (delegated to `/pencil-ui` pipeline):

For each EI in this domain, render divergent concepts in Pencil:

| EI Class | Concepts to render |
|---|---|
| **Core** | all 3 concepts (A/B/C) |
| **Supporting** | 2 structurally distinct concepts |
| **Commodity** | skip with justification (native convention, no meaningful structural alternative) |

**Pencil naming** for pre-selection Low-Fi (canonical from contract):
- `EI-XXX / Concept-A / lowfi`
- `EI-XXX / Concept-B / lowfi`
- `EI-XXX / Concept-C / lowfi`

**Do NOT allocate WF-XXX** until UX Direction Gate passes with rendered evidence.

UX Direction Gate rubric (per addendum §6, v2 NEW):

**UX Direction Gate rubric** (per addendum §6, v2 NEW):

| Criterion | Weight |
|---|---:|
| Use-case fidelity | 20 |
| First-glance clarity | 15 |
| Scan coherence | 10 |
| Task clarity | 15 |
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
- Task clarity ≥ 4/5
- Accessibility feasibility ≥ 4/5

**Direction điểm cao nhất = recommendation mặc định.**

**User override allowed** — phải ghi rõ:

```markdown
USER OVERRIDE
Selected: <Concept X>
Recommended: <Concept Y (highest score)>
Reason: <why user picked different>
Known trade-offs: <what's sacrificed>
```

Cannot silently override.

**Concept đẹp nhưng fidelity thấp phải bị loại.** Use-case fidelity is the floor.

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

Any deviation requires explicit documentation in §F.3 "Shared screens" or §G.

### Step 9: Rewrite Wireframes.md as Master Index

Overwrite with template content, filling:

- §1 Project Meta (project name, size, WF total count, EI coverage)
- §2 Domain Map (auto-fill from `wireframes/0N-*.md` filenames, paired with UC + EI)
- §3 WF Inventory Summary (compact table grouped by domain, citing Source EI + Source UC)
- §4 UX Direction Gate Results (per EI: winning concept + score)
- §5 Quality Check status (initial state: all unchecked)

Do NOT copy detailed wireframe content here — it lives in domain files.

### Step 10: Quality Check and Confirmation

1. **Run Quality Check sections** at end of:
   - `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` (master index)
   - `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_wireframes-skeleton.md` (per-domain file)
   Self-verify every item before declaring complete.
2. **Verify all WF-XXX have Source EI + Source UC** — no orphan WF.
3. **Verify UX Direction Gate passed for all EI** — no EI with <80 score advancing.
4. Fix any items that fail the check
5. Update state file: `gate_results.wireframes = "passed"`, `completed_steps` includes 5
6. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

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

## Cross-Screen Component Consistency Audit (run after Step 8)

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

Any inconsistency must be documented in §F.3 "Shared screens" or §G.

---

## Validation

Validation by:
- **UX Direction Gate** (Step 6) — all EI scored and passed
- **Quality Check sections** at end of:
  - `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` (master index)
  - `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_wireframes-skeleton.md` (per-domain file)

---

## Error Handling

- **No EI from Experience Model**: stop. Direct user to complete Step 4 (Experience Model) first.
- **Cannot realize EI structurally**: STOP. Reopen Experience Gate via project-docs-experience skill. Do NOT silently modify EI.
- **UX Direction Gate fail** (total <80 or any criterion <3): revise concepts, regenerate. Cannot proceed with failing gate.
- **Loaded `DESIGN_TOKEN_*` files**: STOP. Design token selection happens at UI Design (Step 8). Remove any visual styling from wireframes.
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
- UX Direction Gate passed for all EI
- No design tokens, no visual styling in this output (UI Design step concern)
- Every reaction cites `use-cases/_actions-catalog.md §X.Y`
- Every a11y / responsive / dark mode cites `_app-wide-patterns.md §X.Y`
