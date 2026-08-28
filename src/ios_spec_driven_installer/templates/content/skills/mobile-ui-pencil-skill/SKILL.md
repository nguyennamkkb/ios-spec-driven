---
name: mobile-ui-pencil
description: Design, build, inspect, and repair production-quality mobile UI in Pencil/pen.dev using semantic layout, frames, auto-layout relationships, safe-area-aware screen structure, geometry linting, and screenshot-based visual review.
---

# Mobile UI Pencil

Use this skill when an agent must create, redesign, review, or repair a mobile screen in Pencil/pen.dev.

The skill optimizes for iOS-quality layout but remains applicable to Android mobile UI unless a platform-specific rule conflicts.

## Non-negotiable principles

1. **Structure before styling.**
2. **Relationships before coordinates.**
3. **Frames before groups for UI layout.**
4. **Auto layout before manual `x/y`.**
5. **Semantic grouping before decorative containers.**
6. **FIXED / FIT / FILL must be decided for every important dimension.**
7. **Safe-area behavior must be intentional.**
8. **Geometry review and visual review are separate phases.**
9. **Do not declare completion while any P0 or P1 issue remains.**
10. **Screenshot evidence is required for final visual judgment when screenshot capability exists.**
11. **Use real icon elements for interface symbols.** When a visual represents an action, navigation destination, state, mood, or other UI symbol, use the project's icon component/asset or the available icon-library element. Never use a Unicode character, emoji, or `text` node as a quick fixture substitute. The only exception is when that character is the actual product content or an explicitly specified typographic mark.

## Required workflow

Execute these phases in order.

### Phase 1 — Inspect

Read the current document before editing.

Inspect:

- screen frames
- existing components
- reusable symbols
- variables/tokens
- naming conventions
- current visual language
- relevant neighboring screens

Never redesign a project in isolation if a local design system already exists.

Load `references/pencil-runtime.md`.

### Phase 2 — Understand the screen

Write a short internal screen model:

```text
Purpose:
Primary user action:
Primary information:
Secondary information:
Persistent controls:
Scrollable region:
Possible empty/loading/error states:
```

Do not start drawing until the primary action and information hierarchy are understood.

### Phase 3 — Build screen anatomy

Choose an anatomy before individual elements.

Typical:

```text
DeviceFrame
└── ScreenRoot [vertical]
    ├── NavigationRegion [fit]
    ├── MainContent [fill]
    └── PersistentBottomRegion [fit]
```

Load:

- `references/screen-frame.md`
- `references/layout-grammar.md`

### Phase 4 — Group semantically

Identify semantic sections before surface styling.

Load:

- `references/grouping.md`
- `references/visual-hierarchy.md`

Prefer:

```text
ProfileSection
SubscriptionSection
SettingsSection
```

over an unstructured flat list of children.

### Phase 5 — Assign layout relationships

For every container decide:

```text
direction: vertical | horizontal | overlay
width: fixed | fit | fill
height: fixed | fit | fill
alignment:
distribution:
gap:
padding:
scroll behavior:
```

Do not use absolute positioning for ordinary flow UI.

Absolute positioning is permitted only for intentional overlays such as:

- badges
- notification dots
- floating controls
- artwork overlays
- image annotations
- decorative elements

Load:

- `references/alignment.md`
- `references/spacing.md`
- `references/layout-tokens.md`

### Phase 6 — Apply components and style

Reuse existing project components first.

If no component exists, create reusable components for repeated patterns such as:

- primary button
- secondary button
- setting row
- list row
- card
- input
- segmented control
- tab item
- chips
- navigation actions

For icons and symbolic UI:

- inspect the existing design system, assets, and supported icon libraries before drawing a substitute;
- create an `icon` element with a semantic name (for example, `Calendar Icon`), and keep its visual size separate from its enclosing touch target;
- use a generated/custom asset only when the needed symbol is branded or unavailable in the approved icon source;
- do not use text content such as `+`, `✦`, `☼`, arrows, or emoji to stand in for an interface icon, including in static fixtures.

Load:

- `references/components.md`
- `references/typography.md`
- `references/navigation.md`
- `references/accessibility.md`

### Phase 7 — Model states

At minimum consider:

```text
default
pressed/selected
disabled
loading
empty
error
long content
keyboard visible where relevant
```

Load `references/states.md`.

### Phase 8 — Geometry review

Inspect layout structure and measurable geometry.

Check:

- overflow
- clipping
- overlap
- unsafe-area violations
- incorrect fill/fit behavior
- fragile absolute coordinates
- small touch regions
- inconsistent root padding
- inconsistent gaps
- broken text wrapping
- unintentional off-screen nodes
- poor trailing/leading relationships
- bottom controls that are not structurally anchored

Load:

- `references/design-review.md`
- `evals/layout-evals.md`

Repair all P0 and P1 issues before proceeding.

### Phase 9 — Screenshot review

Capture the screen and judge visual composition.

Evaluate:

- first focal point
- second focal point
- clarity of primary action
- grouping
- rhythm
- density
- edge alignment
- whitespace
- typography hierarchy
- icon/source correctness: symbols are icon or asset elements, not text-glyph stand-ins
- excessive cards
- generic AI-dashboard appearance
- balance
- platform plausibility

Load:

- `evals/visual-evals.md`
- `evals/scoring-rubric.md`

### Phase 10 — Repair and re-review

Do not stop after listing problems.

Apply fixes, then repeat:

```text
geometry review
→ screenshot
→ visual review
```

until no P0/P1 remains and the overall score reaches the completion threshold.

## Completion threshold

Minimum:

```text
No P0
No P1
Overall score >= 85/100
Layout Structure >= 17/20
Accessibility >= 8/10
```

If the project intentionally violates a default rule, record the reason.

## Recipe selection

Load the closest recipe when applicable:

- `recipes/screen-with-bottom-cta.md`
- `recipes/screen-with-tabbar.md`
- `recipes/form-screen.md`
- `recipes/list-screen.md`
- `recipes/detail-screen.md`
- `recipes/onboarding-screen.md`
- `recipes/bottom-sheet.md`

## Hard anti-patterns

Fail review when found without intentional justification:

```text
Primary CTA positioned by screenHeight - constant
Ordinary rows positioned with x/y
Every semantic group wrapped in a card
Nested cards without hierarchy reason
Text width hard-coded where fill/wrap is required
Icon tap target equal only to visual icon bounds
Unicode, emoji, or text glyph used as a stand-in for an interface icon
Footer visually placed at bottom but not structurally anchored
Unequal spacing with no visual rationale
Mixing unrelated alignment axes inside one container
Using Group where layout relationships are required
Ignoring long/localized content
```

## Final response behavior

When reporting completion, state only meaningful information:

```text
- what was created or changed
- key structural decisions
- issues found and repaired
- remaining intentional tradeoffs
- final review score
```

Do not claim a visual check if no screenshot or equivalent visual inspection was performed.
