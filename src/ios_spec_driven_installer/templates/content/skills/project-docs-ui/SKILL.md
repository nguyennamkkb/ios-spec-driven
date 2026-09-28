---
name: project-docs-ui
description: Generate the split UI Design document set (master index + per-domain files + Visual Direction Contract). Step 3G of the Concept-First pipeline: Visual Expression layer. Allocates VD-XXX IDs (records live in the Design_Direction §5 VD annex; ID scheme unchanged). Derives Visual Direction from Design Direction + WF (+ the approved Design_Direction Identity Statement §§1–3). Design tokens via Adopt / Blend (max 2 axes) / Derive strategy. Calls `mobile-ui-master` with `mode=ui`. Runs UI Gate (Perceptual Fidelity + Product/Behavior Fidelity). NO silent modification of Product Truth / WF / EI.
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/UI_Design.md` — UI Design master index template (read first)
2. `{{IDE_CONFIG_DIR}}doc-templates/ui-design/_ui-skeleton.md` — per-domain 6-section skeleton
3. `{{IDE_CONFIG_DIR}}doc-templates/ui-design/_visual-direction-contract.md` — Visual Direction Contract template
4. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle
5. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (Loop-back Rules, VD ownership, Blend scope taxonomy)
6. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/SKILL.md` — invoked with **`mode=ui`** for UI Realization + Design Critic + Adversarial Review
7. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/references/12-creative-information-composition.md` — value density, anti-boxing, container justification
8. `{{IDE_CONFIG_DIR}}shared/DESIGN_TOKEN_*.json` — 10 design token preset files (loaded AFTER Adopt/Blend/Derive strategy chosen)

**v2 upstream (all REQUIRED):**

9. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md`
10. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` §5 Product Truth (REQUIRED)
11. `{{IDE_CONFIG_DIR}}specs/[project-name]/Design_Direction.md` §§1–3 (REQUIRED; selected direction + First Glance/Counter Hypothesis + Identity)
12. `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md` + `wireframes/` (structural design)
13. `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md` + `functional-requirements/` (behavioral contract)
14. `{{IDE_CONFIG_DIR}}specs/[project-name]/UX_Flows.md` + `ux-flows/` (state + transition contract)

## Non-Negotiable Rules

- **UI Design owns VISUAL EXPRESSION** — typography, color, spacing, radius, imagery, surface, depth, iconography, motion, component styling, design tokens.
- **VD-XXX IDs allocated here ONLY** (records live in `Design_Direction.md` §5 VD annex). Stable across minor refinements. New VD only on fundamental visual thesis change.
- **WF / FR / UX Flow / FS IDs NOT allocated here.** Read-only.
- **No silent modification of:**
  - Product Truth (PRD §5 behavior, business rules, recovery paths)
  - WF structure (composition, navigation, interaction model)
  - Direction hypothesis (First Glance / Scan / Attention / Counter Hypothesis from Design_Direction)
- **Visual style does NOT change structural decision.** If UI style needs layout change → loop back to Wireframes (NOT silently modify).
- **Visual style does NOT introduce new business behavior.** E.g., adding a paywall teaser where FR doesn't require it = fail.
- **Blend mode restrictions:**
  - Max 2 visual axes for secondary preset (out of 9 allowed: COLOR, TYPOGRAPHY, SPACING, SHAPE, SURFACE_DEPTH, IMAGERY, ICONOGRAPHY, MOTION, COMPONENT_STYLING)
  - Forbidden as secondary scope: COMPOSITION, NAVIGATION, INFORMATION_ARCHITECTURE, USER_FLOW, INTERACTION_MODEL, PRODUCT_BEHAVIOR (these belong to EI/WF/FR/UX Flow)
  - If secondary needs >2 axes → must Derive new VD instead of Blend
- **First Glance Preservation hard check:** typography/color/imagery/surface/motion must NOT invert the direction's attention order. If secondary object becomes more prominent than primary task → fail.
- **Mandatory: invoke `mobile-ui-master` with `mode=ui`** for UI Realization + Design Critic.
- **UI Gate (mobile-ui-master §18.2) must pass** before the 3H design validation sign-off. FR (Step 4) remains blocked until final High-Fi review + explicit approval.
- **State-sensitive attention:** error state must dominate to make recovery clear (per Design_Direction First Glance/Counter Hypothesis state rules). Visual treatment cannot override the approved attention shifts.
- **No design tokens loaded until strategy chosen.** Choose Adopt/Blend/Derive FIRST, then load relevant tokens.
- **Creative information composition is mandatory.** Preserve each WF Screen Value Contract; use type, scale, alignment, proximity, imagery, motion, and whitespace before adding surfaces.
- **Every visible container needs semantic/interaction justification.** Decorative card-in-card and identical boxed treatment for unrelated groups fail UI Gate.
- **Normal, empty, and high-density states must express value intentionally.** Do not fill blank space with decorative information or hide required evidence to make a crowded screen look clean.
- **Stable IDs.** VD-XXX sequential, never renumbered.
- **No placeholders.** TBD, TODO, blank sections fail Quality Check.
- **File safety.** Write only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.

**v2.1 additions:**

- **UI Design Blueprint is a specification, not visual proof.** Do NOT claim rendered visual fidelity — validation is the 3H design validation sign-off. `UI_Design.md` is the executable design specification, not the final rendered UI.
- **Local labels follow contract.** Component / frame / state / variant names in this skill use canonical patterns from contract §Local Labels Convention (e.g., `WF-013 / selected`, `COMP / PrimaryButton`).
- **No new ID prefixes.** Concept labels use local labels (`Concept-A/B/C`) within direction scope — do NOT allocate new ID types like `LF-XXX` or `WC-XXX`.

---

# Create UI Design Document Set

## When to Use

- The `project-docs-design-direction` skill has approved `Design_Direction.md` §§1–3 (concept + Identity Statement binding) and calls this skill for 3G direction production. FR and UX Flows are downstream (optional inputs only).
- Need to apply visual expression (typography, color, motion, etc.) without altering upstream
- Ready to allocate VD-XXX IDs and run UI Gate

## Objective

Generate the **split UI Design document set** at `{{IDE_CONFIG_DIR}}specs/[project-name]/`:

```
UI_Design.md                                # Master index (≤200 dòng)
ui-design/
├── _ui-skeleton.md                         # Reference skeleton (copied for traceability)
├── _visual-direction-contract.md           # Visual Direction Contract template (copied)
├── 0N-[slug].md                            # Per-feature-group UI files (slug 1:1 with wireframes/)
└── ...
```

**v2.1 — This skill produces an executable UI design specification.**

It does NOT produce the final rendered interface. There is no render pipeline — validation is the 3H design validation sign-off against the approved direction + VD annex.

**v2 outputs (delivered to next step):**
- `VD-XXX` IDs (product-level visual language, recorded in `Design_Direction.md` §5 VD annex; consumed by Roadmap for risk detection)
- Visual Direction Contract (12 sections per addendum §7)
- Design tokens (Adopt/Blend/Derive strategy)
- Component specification (states, variants, properties, token references)
- Per-WF UI specification (composition + token mapping + adaptive + a11y + motion intent)
- Motion behavior
- Accessibility mapping
- Adaptive behavior
- Creative information composition: per-screen value contract, information budget, container inventory, purposeful whitespace, empty/overload strategy
- UI Gate score

**Status metadata** (set in `UI_Design.md` master template):
- After this skill: `Visual Status: Not Render-Validated` (stays — no render pipeline; validation is the 3H design validation sign-off)

## Prerequisites

- All 6 upstream doc-sets approved (PRD + UC + EI + WF + FR + UX Flow)
- `mobile-ui-master` v1.5+ available for `mode=ui` invocation
- `shared/DESIGN_TOKEN_*.json` available (10 files)
- v1 mid-flight: `state.migration.legacy_design_system` reviewed (user must choose Adopt / Inspiration / Ignore)

---

## Workflow

### Step 0: Detect v1 Legacy Visual Direction (if applicable)

**v1 mid-flight case:**

If `state.migration.legacy_design_system` is not null, present user with:

```markdown
Legacy visual preset detected: <preset-name>

Options:
A. Adopt  — use as primary preset
B. Inspiration only — load for vocabulary but don't enforce
C. Ignore and derive new direction
```

Do NOT auto-confirm. Wait for user decision.

### Step 1: Invoke `mobile-ui-master` with `mode=ui`

Mandatory. The master skill in `mode=ui` performs:

- UI Realization (typography, color, spacing, surface, imagery, motion)
- Design-system mapping (Adopt/Blend/Derive)
- Platform critique (iOS/Android conventions)
- Accessibility (target size, contrast, VoiceOver, Dynamic Type, reduced motion)
- Motion (continuity between states, reduced-motion variants)
- Adversarial review (vs direction First Glance, vs FR behavior, vs WF structure)
- Value-density and anti-boxing audit using `references/12-creative-information-composition.md`

**Invocation:**

```text
Read {{IDE_CONFIG_DIR}}skills/mobile-ui-master/SKILL.md §0.2
Invoke with: mode=ui
Inputs:
  - PRD §5 (product truth reference)
  - Design Direction §§1–3 (concept + perceptual contracts)
  - WF (structural design)
  - FR (behavioral contract)
  - brand references (optional)
  - platform constraints
Output expected: Visual Direction Contract + Design tokens + Component realization + UI spec + Motion behavior + A11y mapping + Adaptive behavior + UI Gate score
```

### Step 2: Choose Design Token Strategy

Three modes (per addendum §8):

#### Mode A — Adopt

Use one preset as primary:

```json
{
  "id": "VD-001",
  "strategy": "adopt",
  "primary_preset": "TYPOGRAPHIC_DRIVEN"
}
```

#### Mode B — Blend

Max 2 visual axes for secondary influence:

```json
{
  "id": "VD-002",
  "strategy": "blend",
  "primary_preset": "FUNCTIONAL_MINIMALISM",
  "secondary_preset": "MOTION_FIRST",
  "secondary_scope": ["MOTION", "COMPONENT_STYLING"]
}
```

**Blend scope restrictions:**

- Allowed axes: `COLOR`, `TYPOGRAPHY`, `SPACING`, `SHAPE`, `SURFACE_DEPTH`, `IMAGERY`, `ICONOGRAPHY`, `MOTION`, `COMPONENT_STYLING` (9 total)
- Max 2 items in `secondary_scope`
- Forbidden axes: `COMPOSITION`, `NAVIGATION`, `INFORMATION_ARCHITECTURE`, `USER_FLOW`, `INTERACTION_MODEL`, `PRODUCT_BEHAVIOR` (those are EI/WF/FR/UX Flow territory)

If secondary needs >2 axes → must Derive new VD instead.

#### Mode C — Derive

Generate new visual direction from scratch:

```json
{
  "id": "VD-003",
  "strategy": "derive",
  "primary_preset": null,
  "secondary_preset": null
}
```

Must export:
- Primitive tokens (color, type, space, radius, shadow, motion-duration, motion-easing)
- Semantic tokens (color.primary, surface.elevated, text.heading, etc.)
- Component tokens (button.primary.bg, card.shadow, etc.)
- Motion tokens (duration, easing, spring)
- Light/dark mapping
- Accessibility constraints (contrast ratios, min target size)

**Quality bar of `derive` must NOT be lower than `adopt` preset.**

### Step 3: Visual Direction Contract

Create `_visual-direction-contract.md` with 12 mandatory sections (per addendum §7):

1. **Typography** — type hierarchy, display/body/caption role, weight strategy, Dynamic Type behavior
2. **Color** — semantic roles, primary action role, surface hierarchy, error/success roles, light/dark behavior
3. **Spacing** — spacing scale, screen gutter, component rhythm
4. **Shape** — radius language, border language, geometry character
5. **Surface** — flat / layered / material / translucent, elevation strategy, depth hierarchy
6. **Imagery** — photography / illustration / generated imagery, crop behavior, content treatment, image hierarchy
7. **Iconography** — icon style, weight, filled/outlined rules
8. **Motion** — duration, easing/spring, direct manipulation, reduced motion
9. **Component States** — default, pressed, selected, loading, disabled, success, error
10. **Accessibility** — contrast, target size, Dynamic Type, VoiceOver semantics
11. **Adaptive Behavior** — compact phone, reference phone, large phone, tablet, landscape
12. **First Glance Preservation** — verification that typography/color/imagery/surface/motion do NOT invert the direction attention order

### Step 4: Per-Screen UI Specification

**v2.1 rename**: "UI Realization" → "UI Specification" (this skill produces executable specification, not final rendered UI).

For each WF-XXX (from Wireframes Step 3F):

- Restate and preserve the Screen Value Contract, information budget, dominant carrier, and grouping/container justifications
- Apply Visual Direction Contract tokens (use `${token.path}` references)
- Specify component variants + states (cite `_visual-direction-contract.md §9`)
- Specify motion intent (trigger + duration + reduced-motion variant)
- Specify accessibility (target size ≥44pt, contrast ≥4.5:1, VoiceOver order, Dynamic Type behavior)
- Specify adaptive behavior (compact / reference / large / tablet / landscape)
- Reference Source UC + Source EI + Source WF + Source FR (when FR exists)
- Use canonical local labels: frame `WF-XXX / Screen Name`, state `WF-XXX / state-name`, variant `WF-XXX / variant-name`, component `COMP / Name`
- Define how normal, empty, long-content, returning, and power-user states avoid meaningless emptiness or overload

**Important**: Do NOT prescribe exact pixel coordinates (`x=24, y=162, ...`) unless technical constraint. Exact placement, visual balancing, and optical alignment are implementation concerns, not spec content.

### Step 5: Verify First Glance Preservation

For each EI in Experience Model:

```text
Direction First Glance: <perceptual anchor from Design_Direction>
UI realization: <how typography/color/imagery/surface realize this>
Verification: secondary object is NOT more prominent than primary task
```

If verification fails → adjust Visual Direction OR loop back to EI.

### Step 6: Run UI Gate

Apply UI Gate rubric (mobile-ui-master §18.2):

| Dimension | Weight |
|---|---:|
| Product / Behavior Fidelity | 20 |
| Perceptual Fidelity | 20 |
| Visual Hierarchy & Readability | 15 |
| Accessibility | 15 |
| Platform Fit | 10 |
| Design-System Coherence | 10 |
| Adaptive + State Completeness | 5 |
| Motion Appropriateness | 5 |

**Pass:**
- Total ≥ 80/100
- No dim < 3/5
- Product/Behavior ≥ 4/5
- Perceptual ≥ 4/5
- Accessibility ≥ 4/5

**Hard Fail:**
- **A. Attention inversion** — EI says X wins first glance, but UI has Y dominating
- **B. Required decision becomes undiscoverable** — selection/comparison/confirmation/recovery not perceived
- **C. Suppressed element becomes focal** — peripheral (e.g. upgrade prompt) becomes focal
- **D. State attention contradicts Experience Intent** — error state must dominate for recovery, but visual keeps hero content winning
- **E. Container-driven hierarchy obscures value** — repeated/nested decorative boxes flatten unrelated information into equal visual weight
- **F. Value-density failure** — blank/empty state lacks meaningful value/next action, or overload hides evidence, recovery, or the primary decision

### Step 7: Create UI Domain Files

For each PRD feature group (1:1 with WF/UC/EI/FR/UX Flow), create `ui-design/0N-[slug].md` using 6-section skeleton:

| Section | Required content |
|---------|------------------|
| **A. Domain Overview** | What / Source WF + Source EI + Source UC list / Visual Direction reference (VD-XXX) / Entry-Exit summary |
| **B. Component Realization** | Each WF-XXX: Screen Value Contract + information budget/container audit + full UI spec with token mapping + states + variants + a11y + adaptive |
| **C. Motion Spec** | Each motion: trigger + duration + easing + reduced-motion variant |
| **D. Accessibility Mapping** | Contrast ratios, target sizes, VoiceOver order, Dynamic Type behavior, keyboard alternatives |
| **E. Adaptive Behavior** | Per-screen: compact / reference / large / tablet / landscape variants |
| **F. Cross-Domain References** | Hands off TO / FROM / shared components (cite Visual Direction Contract §9) |

### Step 8: Create UI_Design.md (Master Index)

- §1 Project Meta (project name, size, VD ID + strategy + presets)
- §2 Visual Direction Summary (Visual Direction Contract link + key decisions)
- §3 Domain Map (auto-fill from `ui-design/0N-*.md` filenames, paired with WF + EI + UC + FR)
- §4 Component Realization Summary
- §5 Motion + Accessibility Highlights
- §6 UI Gate Result (total score + per-dimension breakdown)
- §7 Quality Check status

Do NOT copy detailed UI content here — it lives in domain files.

### Step 9: Update State File

Update `.project-docs-state.json` (skill only sets `gate_passed`; orchestrator sets `approved` after user Approve):

```json
{
  "visual_direction": {
    "id": "VD-001",
    "strategy": "adopt",
    "primary_preset": "TYPOGRAPHIC_DRIVEN",
    "secondary_preset": null,
    "secondary_scope": [],
    "status": "gate_passed",
    "confirmed_at": null
  },
  "gate_results": {
    "ui": "passed"
  },
  "completed_steps": [1, 2, 3, 4, 5, 6, 7, 8]
}
```

**DO NOT set `status = "approved"` or `confirmed_at`** — those are set by the orchestrator only after the user explicitly says "Approve".

### Step 10: Quality Check + Confirmation

1. Run UI Gate (mobile-ui-master §18.2) on full UI Design
2. Verify First Glance Preservation for every Core screen
3. Run Quality Check sections at end of:
   - `{{IDE_CONFIG_DIR}}doc-templates/UI_Design.md` (master index)
   - `{{IDE_CONFIG_DIR}}doc-templates/ui-design/_ui-skeleton.md` (per-domain)
   - `{{IDE_CONFIG_DIR}}doc-templates/ui-design/_visual-direction-contract.md` (contract)
4. Self-verify every item
5. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Validation

Validation by:
- **UI Gate rubric** (mobile-ui-master §18.2) — full scoring
- **First Glance Preservation hard checks** — every Core screen verified
- **Cross-screen visual consistency** (moved from wireframes audit — ui concern): Size (same height/width?) · Icon (same SF Symbol or asset?) · Label (same text?) · Color (same semantic color?)
- **Quality Check sections** at end of templates

---

## Error Handling

- **Missing any upstream doc-set**: stop. Direct user to complete upstream steps first.
- **UI Gate fail**: revise Visual Direction + per-WF UI spec. Cannot proceed to Roadmap.
- **Hard fail (attention inversion / decision undiscoverable / suppressed→focal / state attention)**: STOP. Loop back to Wireframes (Step 3F) if structural change needed. Loop back to Experience Model (Step 3A) if EI hypothesis wrong. Do NOT silently override.
- **Blend mode scope violation** (secondary_scope >2 items or forbidden axis): STOP. Convert to Derive mode instead of violating scope rules.
- **Loaded `DESIGN_TOKEN_*` before choosing strategy**: STOP. Choose Adopt/Blend/Derive FIRST.
- **Visual style requires layout change** (e.g., Glassmorphism needs more negative space): STOP. Loop back to Wireframes Gate — do NOT silently modify WF.
- **Visual style introduces new business behavior**: STOP. Reverse the change. If the behavior is needed, follow Design-Discovered Requirement Protocol (WF → UC → FR).
- **Tempted to modify UC/WF/EI/FR for visual reasons**: STOP. UI is read-only on upstream. Use loop-back.
- **Tempted to write monolithic UI_Design.md**: STOP. Always split format — master index + N domain files.

---

## Output Contract

**v2.1 — This output is an executable UI Design Blueprint (specification), NOT final UI.**

- File set: `{{IDE_CONFIG_DIR}}specs/[project-name]/UI_Design.md` (master index, ≤200 lines) + `{{IDE_CONFIG_DIR}}specs/[project-name]/ui-design/0N-*.md` (per-domain, slug-aligned) + 2 reference files
- **Always split format** — never monolithic
- **1:1 slug alignment** with `wireframes/`, `functional-requirements/`, `ux-flows/`
- IDs: `VD-XXX` (sequential, globally unique, never renumbered)
- Visual Direction Contract: 12 sections, all populated
- Design tokens: Adopt / Blend (max 2 axes) / Derive (all primitive+semantic+component+motion tokens)
- UI Gate passed (rubric §18.2)
- First Glance Preservation verified for every Core screen
- State file updated: `visual_direction.status = "gate_passed"`, `gate_results.ui = "passed"` (orchestrator will set `status = "approved"` + `confirmed_at` after user Approve)
- No silent modification of upstream (UC/WF/EI/FR/UX Flow)
- **Visual Status** in `UI_Design.md` master stays `Not Render-Validated` (no render pipeline exists; validation is the 3H design validation sign-off — the metadata line remains as historical record until the template is retired)

**After UI Design Blueprint is approved, next step:**
```text
Orchestrator records VD-XXX in Design_Direction.md §5 VD annex, then proceeds to the 3H design validation sign-off.
```
