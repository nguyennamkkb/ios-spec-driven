# Wireframes Per-Domain File Skeleton

> **Reference template** — `project-docs-wireframes` agent generates one `wireframes/0N-[slug].md` per PRD feature group using this skeleton.
> Read first, then fill with project-specific content.
> Slug rule: feature group name → lowercase, hyphenated (e.g., "Authentication & Account" → `auth-account`). **Must match `use-cases/0N-[slug].md` and `functional-requirements/0N-[slug].md` slug 1:1**.

---

## File naming convention

```
wireframes/
├── 0N-[slug-from-prd-§2.N].md    # MUST match use-cases/0N-[slug].md + functional-requirements/0N-[slug].md
├── ...
├── _wireframes-skeleton.md        # this file (reference)
├── _common-components.md          # cross-screen component catalog (shared)
└── _app-wide-patterns.md          # a11y / responsive / dark mode / assets (shared)
```

---

## Per-domain file structure (sections A→G)

```markdown
# [NN] — [Domain Name]

> Part of: Wireframes (master: ../Wireframes.md)
> Design system: [token-name] — values from `{{IDE_CONFIG_DIR}}shared/DESIGN_TOKEN_[name].json`
> Source UC file: ../../use-cases/0N-[slug].md      ← 1:1 match (mandatory)
> Source FR file: ../../functional-requirements/0N-[slug].md  ← 1:1 match (mandatory)
> Screens owned: WF-XXX → WF-YYY | Owner: [Designer]

## A. Domain Overview

### A.1 What this domain covers
[1 paragraph: which screens, design language, archetype distribution]

### A.2 Screen list with archetype + density

| Screen (WF-XXX) | Name | Archetype | Density | Source UC | Source FR |
|------------------|------|-----------|---------|-----------|-----------|
| WF-XXX | [name] | [archetype] | [density] | UC-XXX (use-cases/0N-[slug].md §B) | FR-XXX (functional-requirements/0N-[slug].md §B) |
| ... | ... | ... | ... | ... | ... |

### A.3 Design system tokens used in this domain
List the `${token.path}` paths referenced by screens in this domain (full catalog in `_common-components.md`).

### A.4 Entry / Exit summary
- Entry: [where users come from when entering this domain's screens]
- Exit: [where users go when leaving]

---

## B. Per-Screen Wireframes

> One subsection per screen. Each screen has full spec: archetype, density, visual hierarchy, content zones, ASCII layout, layout variants, components, states, user flow.

### B.1 [Screen Name] (WF-XXX)

**Design System**: `[token-name]`
**Screen Archetype**: Discovery / Action / Consumption / Management / Social
**Interaction Density**: Dense (6+) / Medium (3-5) / Light (1-2)

**Source UCs** (from `use-cases/0N-[slug].md §B`):
- UC-XXX — [name]
- UC-YYY — [name]

**Source FRs** (from `functional-requirements/0N-[slug].md §B`):
- FR-XXX — [name]
- FR-YYY — [name]

**User Intent**: "[First-person statement: why am I on this screen?]"

**Visual Hierarchy** (order the user's eye follows):
1. [Element] — [Why first: largest, highest, brightest, strongest contrast]
2. [Element] — [Why second]
3. [Element] — [Why third: primary action, high contrast]
4. [Element] — [Why lower: smaller, secondary, supporting]

**Primary Action**: [The ONE main thing the user does here]

**Secondary Actions by Layer** (from `use-cases/0N-[slug].md §C`):
- **Layer 2 — Contextual**: [actions related to current content]
- **Layer 3 — Discovery**: [actions leading to new content]
- **Layer 4 — Personal**: [actions related to user identity/preferences]

**Content Zones** (semantics depend on archetype — see `_app-wide-patterns.md` for override table):

| Zone | Semantics | Content |
|------|-----------|---------|
| Zone A | [archetype-specific] | [what goes here] |
| Zone B | [archetype-specific] | [what goes here] |
| Zone C | [archetype-specific] | [what goes here] |
| Zone D | [archetype-specific] | [what goes here] |

**Component Specification** (cite `_common-components.md`):
- navBar — see `_common-components.md §Nav Bar` (height: `${component.navBar.height}`, bg: `${component.navBar.background}`)
- btnPrimary — see `_common-components.md §Primary Button`
- card — see `_common-components.md §Card`
- ...

**ASCII Layout** (use design system's component specs):

```
┌─────────────────────────────────────┐
│  custom navBar (${component.navBar.height}pt) │
│  bg: ${component.navBar.background}  │
├─────────────────────────────────────┤
│  [Hero]                             │ ← Zone A
│  ${spacing.xxl}pt height             │
├─────────────────────────────────────┤
│  ScrollView                         │ ← Zone B
│  ┌─────────────────────────────┐   │
│  │ card: ${component.card.radius}px │
│  └─────────────────────────────┘   │
├─────────────────────────────────────┤
│  custom tabBar (${component.tabBar.height}pt) │
└─────────────────────────────────────┘
```

**Layout Variants** (≥1 variant for Medium/Dense screens):
- **Default**: as above
- **Empty state**: [what changes when no data — illustration + CTA]
- **Loading state**: skeleton pattern (cite `_app-wide-patterns.md §Loading`)
- ...

**States** (7 states minimum):

**User-Context States** (inherited from `use-cases/0N-[slug].md §C`):
- **First Visit** (no data): [layout/behavior difference]
- **Returning** (has data): [layout/behavior difference]
- **Power User / Error**: [layout/behavior difference]

**Data States** (universal):
- **Default**: [normal]
- **Loading**: [skeleton / spinner — cite `_app-wide-patterns.md §Loading`]
- **Empty**: [empty illustration + CTA — cite `_app-wide-patterns.md §Empty State`]
- **Error**: [error illustration + retry — cite `_app-wide-patterns.md §Error+Retry`]

**Accessibility** (cite `_app-wide-patterns.md §Accessibility`):
- VoiceOver labels for interactive elements
- Dynamic Type scaling (XS → AX5)
- Color contrast verification
- Reduce Motion handling

**User Flow** (entry/exit):
- **Entry**: From [screen/trigger — cite `use-cases/0N-[slug].md §C` entry points]
- **Exit**: To [next screens — cite `use-cases/0N-[slug].md §C` exit points]

**Cross-Reference**:
- `use-cases/0N-[slug].md §B` UC-XXX (primary)
- `functional-requirements/0N-[slug].md §B` FR-XXX (FR coverage)

---

### B.2 [Next Screen] (WF-XXX)
[Repeat structure for every screen in this domain]

---

## C. Screen-Specific UX Enhancements

> Per-screen UX enhancements specific to this domain (pull-to-refresh, swipe actions, skeleton loading, empty state, etc.). Reference `_app-wide-patterns.md` for full pattern specs — don't reproduce.

### C.1 [Screen WF-XXX] — [Enhancement]
- **Pattern**: [Pull-to-refresh / Skeleton / Swipe Action / etc.] — cite `_app-wide-patterns.md §X.Y`
- **Trigger**: [user action]
- **Behavior**: [visual + interaction spec]

### C.2 [Screen WF-XXX] — [Enhancement]
[Repeat per screen]

---

## D. Component Bindings

> Which `_common-components.md` components are used in this domain, with token references.

| Component | Screens | Token references |
|-----------|---------|-------------------|
| navBar | WF-004, WF-005, WF-006 | `${component.navBar.height}`, `${component.navBar.background}` |
| btnPrimary | WF-004, WF-008 | `${component.button.primary.height}`, `${component.button.primary.radius}` |
| card | WF-004, WF-007 | `${component.card.radius}`, `${component.card.padding}` |

---

## E. Layout Variants Summary

> Compact summary of all layout variants across the domain.

| Screen | Variants defined | Variant rationale |
|--------|------------------|---------------------|
| WF-004 | Default, Empty, Loading | Empty when no data, Loading during fetch |
| WF-005 | Default, Compact | Compact on smaller screens |

---

## F. Cross-Domain References

> Mirror `use-cases/0N-[slug].md §G Cross-Domain References` — wireframes follow UC handoffs.

### F.1 Hands off TO (this domain → other)
- After WF-XXX → user lands on `wireframes/0M-[slug].md` (WF-YYY)

### F.2 Hands off FROM (other → this domain)
- After `wireframes/0M-[slug].md` WF-XXX → user enters this domain's WF-XXX

### F.3 Shared screens (this domain owns WF-XXX, other domains reference)
- WF-XXX — also referenced by `wireframes/0M-[slug].md`

---

## G. Wireframe Implications from UC + FR

> Constraints and requirements derived from the upstream UC + FR files. This section ensures wireframes stay faithful to the source.

### G.1 Constraints from UC
- [from `use-cases/0N-[slug].md §C` per-screen requirements: archetype, density, content zones, 4 action layers, ≥3 state variations]

### G.2 Constraints from FR
- [from `functional-requirements/0N-[slug].md §B bis` Component Behavior Matrix: multi-screen expressions]
- [from `functional-requirements/0N-[slug].md §B ter` Context-Dependent Behaviors: per-context UI changes]
- [from `functional-requirements/0N-[slug].md §C` Validation Rules: input constraints reflected in UI]
- [from `functional-requirements/0N-[slug].md §F` NFR Mapping: performance / accessibility constraints]

### G.3 Cross-Reference Verification
- [ ] Every screen's User Intent matches UC's "User Intent" field
- [ ] Every screen's archetype matches UC's archetype
- [ ] Every screen's density matches UC's density
- [ ] Every screen's secondary actions by Layer match UC's 4 action layers
- [ ] Every screen's entry/exit match UC's entry/exit points
- [ ] Every screen's component expressions match FR's Component Behavior Matrix

---

**Domain Version**: 1.0
**Last Updated**: 2026
**Owner**: [Designer name]

---

## Quality Check

> Self-verify AFTER writing this domain file. Unchecked item = incomplete. The user reviews and approves before next step.

### 🔴 MAJOR (must pass — blocks user review)

#### Structural (all 7 sections required)
- [ ] §A Domain Overview — A.1 What (1 paragraph), A.2 Screen list (archetype + density + Source UC + Source FR table), A.3 Design tokens used, A.4 Entry/Exit
- [ ] §B Per-Screen Wireframes — each screen has ALL: Design System, Archetype, Density, Source UCs, Source FRs, User Intent, Visual Hierarchy #1-#4, Primary Action, Secondary Actions by Layer, Content Zones (A/B/C/D with archetype semantics), Component Specification (cite `_common-components.md`), ASCII Layout (with `${token.path}`), Layout Variants (≥ 1 per Medium/Dense), 7 States, Accessibility, User Flow (entry/exit), Cross-Reference
- [ ] §C Screen-Specific UX Enhancements — per-screen enhancements cite `_app-wide-patterns.md §X.Y` (don't reproduce full patterns)
- [ ] §D Component Bindings — table of components used in this domain with token references
- [ ] §E Layout Variants Summary — compact summary table of all variants
- [ ] §F Cross-Domain References — Hands off TO + Hands off FROM + Shared screens
- [ ] §G Wireframe Implications from UC + FR — constraints + verification checklist

#### Counts (verify by grep)
- [ ] Total screens owned: __ (every screen has WF-XXX)
- [ ] Mandatory system screens present: WF-001 Splash, WF-002 Onboarding, WF-003 IAP/Paywall
- [ ] Total Layout Variants: __ (≥ 1 per Medium/Dense screen)
- [ ] Total States per screen: __ (must include 3 user-context + 4 data = 7 minimum)

#### IDs & Sequence
- [ ] WF-XXX sequential within this file
- [ ] WF-XXX globally unique across ALL wireframe domain files (no reuse, no overlap)
- [ ] WF IDs match those assigned in `use-cases/0N-*.md §C` (binding contract — no renumbering)

#### Design System Declarations (per screen — strict)
- [ ] Every screen has `**Design System**: [token-name]` (matches `.project-docs-state.json`)
- [ ] Token file exists at `{{IDE_CONFIG_DIR}}shared/DESIGN_TOKEN_[name].json`
- [ ] Every screen has Archetype (one of 5: Discovery / Action / Consumption / Management / Social)
- [ ] Every screen has Density (one of 3: Dense 6+ / Medium 3-5 / Light 1-2)
- [ ] Every screen has Visual Hierarchy #1 / #2 / #3 / #4 (4 items, ordered)
- [ ] Every screen has Content Zones Map (Zone A/B/C/D — semantics per archetype override table)

#### Token & Component References (catalog discipline)
- [ ] Every component reference uses `${token.path}` from chosen design system (NO hardcoded hex/rgb like `#87CEEB`)
- [ ] Every component cites `_common-components.md §X.Y`
- [ ] Every a11y note cites `_app-wide-patterns.md §X.Y`
- [ ] NO invented patterns (only base catalog or Extension Log entries)

#### Source Trace (must match upstream exactly)
- [ ] Every screen's `Source UC` cite exists in `use-cases/0N-[slug].md §B`
- [ ] Every screen's `Source FR` cite exists in `functional-requirements/0N-[slug].md §B`
- [ ] Every screen's User Intent matches UC's User Intent field
- [ ] Every screen's archetype matches UC's archetype
- [ ] Every screen's density matches UC's density
- [ ] Every screen's secondary actions by Layer match UC's 4 action layers
- [ ] Every screen's entry/exit match UC's entry/exit points
- [ ] Every component expression matches FR's Component Behavior Matrix (§B bis)

### 🟡 MINOR (should pass — warn if fail)

- [ ] Cross-Screen Component Consistency Audit run
- [ ] Same component (e.g., `btnPrimary`) uses identical token path across all screens
- [ ] Same component has identical height/width/icon/label/color/behavior/state
- [ ] Deviations documented in §F.3 or §G with rationale
- [ ] Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs OR >500 lines

### Cross-Document (downstream)
- [ ] Slug 1:1 with `use-cases/0N-[slug].md` AND `functional-requirements/0N-[slug].md` (3-way alignment)
- [ ] Will be picked up by `ux-flows/` (Step 6) with same slug
- [ ] Will be picked up by `roadmap/` (Step 7) with same slug
- [ ] Every WF-XXX will be referenced in `_screen-uc-coverage.md §2`