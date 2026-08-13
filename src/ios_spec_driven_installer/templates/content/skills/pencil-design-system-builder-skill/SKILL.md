---
name: pencil-design-system-builder
description: Build a complete mobile design system in Pencil/pen.dev from one or more visual reference images, including tokens, typography, color, spacing, sizing, reusable components, variants, states, documentation boards, and consistency audits. Requires at least 60 unique reusable components when building a full system.
---

# Pencil Design System Builder

Use this skill when the task is to create, extend, normalize, or audit a reusable mobile design system in Pencil.

This is a **system-building task**, not a screen-design task.

The output must establish rules that future screens can reuse.

# Core contract

When asked to create a full design system:

1. Analyze references before styling.
2. Extract visual DNA instead of blindly copying pixels.
3. Create foundations before components.
4. Separate primitive tokens from semantic tokens.
5. Create typography as semantic roles, not arbitrary font sizes.
6. Use a coherent spacing/sizing/radius system.
7. Build at least **60 unique reusable components**.
8. Variants do not count as unique components.
9. Every interactive component needs meaningful states.
10. Components must use tokens rather than local arbitrary values.
11. Build documentation/spec boards in Pencil.
12. Audit completeness, consistency, accessibility, and reference fidelity.
13. Do not report completion with unresolved P0/P1 findings.

# Phase 0 — Inspect runtime and project

Before creating anything:

- inspect the active Pencil document
- inspect existing variables/tokens
- inspect existing components
- identify whether this is a fresh system or migration
- inspect all supplied reference images
- preserve useful project conventions unless the task explicitly requests replacement

If no system exists, create one from scratch.

# Phase 1 — Analyze visual references

Load:

```text
references/reference-analysis.md
references/visual-dna.md
```

Extract:

```text
personality
visual density
surface language
color behavior
typographic personality
corner language
border language
shadow language
icon style
control height tendencies
spacing rhythm
selection behavior
navigation treatment
data visualization style
```

Do not overfit to screenshot compression, scaling artifacts, or one-off page-specific values.

If the bundled MoodTracker image is the intended reference, also load:

```text
examples/moodtracker-seed.md
```

# Phase 2 — Define design principles

Create 3–6 principles.

Example:

```text
Calm, not sterile
Compact, not cramped
Soft surfaces, restrained decoration
Clear semantic color
Content hierarchy before containers
Native-mobile interaction density
```

Every future decision should be explainable through these principles.

# Phase 3 — Create foundation tokens

Build foundations in this order:

```text
Color primitives
→ Semantic colors
→ Typography
→ Spacing
→ Sizing
→ Radius
→ Border
→ Elevation
→ Icon sizing
→ Motion/state tokens if relevant
```

Load:

```text
references/color-system.md
references/typography.md
references/spacing-sizing.md
references/radius-border-shadow.md
references/iconography.md
references/tokens.md
```

# Phase 4 — Build theme architecture

Create a semantic layer so components do not depend directly on raw palette values.

Example:

```text
blue.500
    ↓
action.primary.background
    ↓
Button/Primary
```

Not:

```text
Button/Primary.fill = #287CFF
```

unless the tool lacks token support; if so, document the intended token mapping.

Load:

```text
references/theming.md
```

# Phase 5 — Define component architecture

Use semantic categories and predictable naming.

Load:

```text
references/component-architecture.md
references/naming.md
catalog/component-catalog.md
catalog/component-priority.md
```

The full system must contain **at least 60 unique reusable components**.

The canonical catalog contains more than 60. Build the relevant system from it rather than inventing ad-hoc components.

# Phase 6 — Author components

For each component define:

```text
Purpose
Anatomy
Layout
Tokens
Sizes
Variants
States
Content behavior
Accessibility
Do / Don't
```

Load:

```text
references/component-authoring.md
references/state-model.md
references/accessibility.md
templates/component-spec.md
```

## Component authoring rules

- use Frame/Auto Layout for ordinary component structure
- use tokens for spacing, color, radius, text, border
- keep internal naming semantic
- avoid hard-coded text widths
- define content growth behavior
- define long-text behavior
- define disabled behavior
- define selected behavior where applicable
- define error behavior where applicable
- ensure interactive targets are comfortably tappable
- do not create "components" that are merely arbitrary wrapper frames

# Phase 7 — Build documentation boards

Create clearly separated Pencil sections/pages/frames:

```text
00 Cover
01 Principles
02 Colors
03 Typography
04 Spacing & Grid
05 Radius / Border / Elevation
06 Icons
10 Actions
11 Inputs
12 Selection
13 Navigation
14 Lists & Content
15 Feedback
16 Overlays
17 Date & Time
18 Data Visualization
19 Progress
20 Media
21 Utility
30 Patterns
90 Audit
```

Each component board should show:

```text
name
anatomy
sizes
variants
states
usage notes
```

Do not scatter components randomly across an infinite canvas.

# Phase 8 — Create pattern compositions

Components alone are insufficient.

Use them in small realistic compositions such as:

```text
form group
settings group
filter toolbar
list with swipe/action accessory
empty state
chart summary
date picker flow
bottom sheet action flow
```

Load:

```text
catalog/patterns.md
```

# Phase 9 — Completeness audit

Load:

```text
evals/completeness-eval.md
```

Must verify:

- >= 60 unique components
- all required categories represented
- tokens exist
- typography roles exist
- states exist
- component documentation exists
- no major category is represented only by one generic component

# Phase 10 — Consistency audit

Load:

```text
evals/consistency-eval.md
```

Check:

```text
same semantic role → same token
same control family → coherent heights
same container family → coherent radius
same state → coherent semantic color
same typography role → same style
equivalent internal relationships → equivalent spacing
```

Repair inconsistent local values.

# Phase 11 — Reference-fidelity audit

Take screenshots of foundation and representative component boards.

Load:

```text
evals/reference-fidelity-eval.md
```

Compare against the reference's **visual DNA**, not exact copied pixels.

Ask:

```text
Does this feel derived from the same design language?
Is the color personality similar?
Is density similar?
Are surfaces similarly restrained?
Are controls similarly soft/compact?
Does typography feel related?
Did the system accidentally become generic Material/SaaS UI?
```

# Phase 12 — Final repair

Repair all P0/P1.

Then rerun:

```text
completeness
→ consistency
→ accessibility
→ reference fidelity
```

# Completion requirements

A full design system cannot be marked complete unless:

```text
Unique reusable components >= 60
P0 = 0
P1 = 0
Foundation completeness >= 90%
Component consistency >= 90%
Accessibility pass >= 90%
Reference fidelity >= 80%
```

# Required component categories

At minimum include meaningful coverage for:

```text
Typography
Buttons
Icon buttons
Chips/tags
Inputs
Selection controls
Lists
Cards/content
Navigation
Tabs/segments
Feedback
Progress
Bottom sheets/overlays
Date/time
Charts/data visualization
Media
Empty/loading/error
Utility/layout helpers
```

# Anti-patterns

Fail review when found without justification:

```text
60 "components" created by counting color/size variants
raw colors embedded directly in every component
random font sizes
random spacing values
every component uses a different radius
all controls are pills
all content is cards
components designed only for one sample string
tiny icon-only tap targets
states communicated by color alone
charts with visual language unrelated to the rest of the system
one-off page UI mislabeled as reusable component
```

# Final report

Report:

```text
Design principles
Token families created
Typography roles created
Unique component count
Component categories
Theme support
Audit scores
P0/P1 resolved
Known intentional exceptions
```
