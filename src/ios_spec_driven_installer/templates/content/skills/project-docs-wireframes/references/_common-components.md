# Common Components Catalog

> **Cross-screen component library** — read once, used everywhere.
> Every per-domain wireframe file references components here via `${token.path}` instead of redefining.
> Same component → same visual treatment across all screens. Drift is a Quality Check failure.

This file is the **single source of truth** for visual components. All visual properties come from the design tokens recorded in `Design_Direction.md` §5 VD Annex.

## Sizing Discipline (fixed vs fluid)

Every component below is either **`fixed`** (intrinsic size — system chrome, icons, controls whose dimensions are the contract) or **`fluid`** (stretches with content, locale, and viewport — cards, sheets, rows). **No component hard-codes a height or a line count**: counter-example — a Card fixed at 120pt tall with a 1-line title breaks the moment a longer locale needs two lines; declare `fluid` with min/max bounds instead. The verdict table below is the record — a component missing from it has unspecified sizing and fails review.

| Component | Sizing | Rule |
|-----------|--------|------|
| Nav Bar, Tab Bar, Buttons, Icon Button, Inputs, Search Bar, Switch, Checkbox, Radio, Stepper, Tag, Breadcrumb, Page Indicator, Activity Indicator, Progress Bar/Ring, Avatar | `fixed` (height `fixed`, width `fluid` where the table says so — never stretched beyond the stated value) | Chrome and controls keep contractual dimensions on every screen and locale |
| Cards, Bottom Sheet, List Row | `fluid` (min/max bounds, never a fixed height or line count) | Content and locale decide the size; the component adapts instead of clipping |

---

## §1 Nav Bar

| Property | Token path | Default value |
|----------|-------------|----------------|
| Height | `${component.navBar.height}` | 44pt (compact), 96pt (large title) |
| Background | `${component.navBar.background}` | per token file |
| Blur | `${component.navBar.blur}` | per token file |
| Divider color | `${component.navBar.dividerColor}` | per token file |
| Title font | `${typography.scale.headline}` | per token file |
| Back icon | `chevron.left`, 20pt, medium weight | SF Symbol |
| Trailing actions | 24x24pt icons, 16pt right padding | SF Symbols from design system |

**Usage:** Every screen has a custom nav bar (no default NavigationStack appearance).

**Variants by screen:**
- Standard (back + title)
- Large title (expanded title → compact on scroll)
- Modal (close button + title, no back)
- Tab host (no nav bar — tab bar only)

---

## §2 Tab Bar

| Property | Token path | Default value |
|----------|-------------|----------------|
| Height | `${component.tabBar.height}` | 49pt (+34pt safe area = 83pt total) |
| Background | `${component.tabBar.background}` | per token file |
| Active color | `${color.palette.tabBar.active}` | per token file |
| Inactive color | `${color.palette.tabBar.inactive}` | per token file |
| Item icon size | 24pt | SF Symbols |
| Item label font | `${typography.scale.caption}` | per token file |

**Usage:** App-level navigation. 3-5 tabs. Custom tab bar (no default TabView appearance).

---

## §3 Buttons

### §3.1 Primary Button

| Property | Token path | Default |
|----------|-------------|---------|
| Height | `${component.button.primary.height}` | 48pt |
| Horizontal padding | `${component.button.primary.paddingX}` | 24pt |
| Radius | `${component.button.primary.radius}` | per token file |
| Background | `${color.palette.primary}` | per token file |
| Text color | `${color.palette.onPrimary}` | per token file |
| Font | `${typography.scale.button}` | semibold 16pt |
| Haptic on tap | [Haptic §3.1 Light] from UC actions catalog | — |

**States:** default, pressed (scale 0.96), disabled (50% opacity), loading (spinner replaces text).

### §3.2 Secondary Button

| Property | Token path |
|----------|-------------|
| Same as primary but | bordered, transparent background |
| Border | `${color.palette.primary}` 1.5pt |

### §3.3 Destructive Button

| Property | Token path |
|----------|-------------|
| Same as primary but | red/destructive color background |
| Background | `${color.palette.destructive}` |
| Confirmation pattern | [Destructive Confirm §1.3] from UC actions catalog |

### §3.4 Icon Button

| Property | Token path |
|----------|-------------|
| Size | 44x44pt (Apple HIG minimum touch target) |
| Icon | 24pt, centered |
| Background | transparent (default), `${color.palette.surfaceVariant}` (pressed) |

---

## §4 Cards

### §4.1 Standard Card

| Property | Token path |
|----------|-------------|
| Padding | `${component.card.padding}` (16pt default) |
| Radius | `${component.card.radius}` (12pt typical) |
| Background | `${color.palette.surface}` |
| Shadow | `${shadow.elevation.2}` (default), `${shadow.elevation.4}` (raised) |
| Border | optional 1pt `${color.palette.outline}` |

### §4.2 Elevated Card

Same as §4.1 but with `${shadow.elevation.4}` always.

### §4.3 Outlined Card

Same as §4.1 but with `${color.palette.outline}` 1pt border, no shadow.

---

## §5 Inputs

### §5.1 Text Field

| Property | Token path |
|----------|-------------|
| Height | `${component.input.height}` (48pt default) |
| Padding | 12pt horizontal |
| Radius | `${component.input.radius}` (8pt typical) |
| Border | 1pt `${color.palette.outline}` (default), `${color.palette.primary}` (focused), `${color.palette.error}` (error) |
| Background | `${color.palette.surface}` |
| Label position | floating (above when filled/focused) |
| Validation pattern | inline error [Inline Error §2.3] from UC actions catalog |

### §5.2 Secure Field

Same as §5.1 but with secure entry + visibility toggle icon.

### §5.3 Picker

| Property | Token path |
|----------|-------------|
| Trigger | chevron-down icon at trailing edge |
| Tap pattern | bottom sheet [Bottom Sheet §1.5] from UC actions catalog |
| Selection haptic | [Selection §3.0] from UC actions catalog |

### §5.4 Search Bar

| Property | Token path |
|----------|-------------|
| Height | 44pt |
| Placeholder | `${color.palette.textTertiary}` |
| Clear button | x-circle.fill icon, 16pt |
| Search haptic | [Light §3.1] on submit from UC actions catalog |

---

## §6 Sheets & Modals

### §6.1 Bottom Sheet

Cite [Bottom Sheet §1.5] from UC actions catalog. Component specs:

| Property | Token path |
|----------|-------------|
| Detent default | 50% screen height |
| Drag handle | 36x4pt, `${color.palette.outline}` |
| Top corners | `${border.radius.xl}` (20pt typical) |
| Backdrop | `${color.palette.scrim}` 30% opacity |

### §6.2 Action Sheet

Cite [Action Sheet §1.4] from UC actions catalog.

### §6.3 Full-screen Modal

Cite [Full-screen Modal §1.6] from UC actions catalog.

### §6.4 Popover (iPad)

Cite [Popover §1.7] from UC actions catalog.

---

## §7 Lists & Rows

### §7.1 List Row

| Property | Token path |
|----------|-------------|
| Height | 60pt default (auto-adjusts for content) |
| Padding | 16pt horizontal, 12pt vertical |
| Divider | 0.5pt `${color.palette.divider}` |
| Trailing accessory | chevron-right (default) or custom icon |
| Tap area | entire row |

### §7.2 Swipe Actions

Cite `use-cases/_actions-catalog.md §2.x` (project copy, seeded by FR P2) (Inline Reactions) for revealed action buttons.

### §7.3 Pull-to-Refresh

| Property | Token path |
|----------|-------------|
| Indicator | platform spinner + design system accent color |
| Trigger distance | 80pt pull |

---

## §8 Feedback Components

### §8.1 Toast

Cite [Toast §2.1] from UC actions catalog.

### §8.2 Snackbar

Cite [Snackbar §2.2] from UC actions catalog.

### §8.3 Inline Error

Cite [Inline Error §2.3] from UC actions catalog.

### §8.4 Inline Success

Cite [Inline Success §2.4] from UC actions catalog.

### §8.5 Banner

Cite [Banner §2.5] from UC actions catalog.

### §8.6 Badge

Cite [Badge §2.6] from UC actions catalog.

### §8.7 Progress Inline

Cite [Progress Inline §2.7] from UC actions catalog.

---

## §9 Selection Controls

### §9.1 Switch / Toggle

| Property | Token path |
|----------|-------------|
| Width | 51pt |
| Height | 31pt |
| Track on | `${color.palette.primary}` |
| Track off | `${color.palette.surfaceVariant}` |
| Thumb | white, 27x27pt circle |

Cite [Switch] haptic pattern from UC actions catalog if applicable.

### §9.2 Checkbox

| Property | Token path |
|----------|-------------|
| Size | 22x22pt |
| Border | 2pt `${color.palette.outline}` |
| Checked | `${color.palette.primary}` background + white check |

### §9.3 Radio

| Property | Token path |
|----------|-------------|
| Outer ring | 22pt diameter, 2pt border |
| Selected | inner dot 10pt `${color.palette.primary}` |

### §9.4 Stepper

Cite UC `§2.5` (Inline Success) when validation passes; §2.3 (Inline Error) when validation fails.

| Property | Token path |
|----------|-------------|
| Width | auto, height 32pt |
| +/- buttons | 32x32pt |
| Value display | 40pt width, centered |

---

## §10 Data Display

### §10.1 Avatar

| Property | Token path |
|----------|-------------|
| Sizes | xs=24, sm=32, md=40, lg=56, xl=80 |
| Shape | circle (default), rounded square (24% radius) |
| Fallback | initials on `${color.palette.surfaceVariant}` background |

### §10.2 Image

| Property | Token path |
|----------|-------------|
| Aspect ratio | maintain source |
| Corner radius | `${border.radius.md}` (8pt default) |
| Loading state | shimmer placeholder (cite `_app-wide-patterns.md §Loading`) |

### §10.3 Tag / Chip

| Property | Token path |
|----------|-------------|
| Height | 28pt |
| Padding | 12pt horizontal |
| Radius | full (14pt) |
| Variants | filled (default), outlined (border only) |
| Colors | primary / success / warning / error / info (semantic) |

---

## §11 Navigation Components

### §11.1 Breadcrumb

| Property | Token path |
|----------|-------------|
| Height | 32pt |
| Separator | chevron-right, 12pt |
| Truncation | ellipsis after 4 items |

### §11.2 Page Indicator

| Property | Token path |
|----------|-------------|
| Dots | 8pt diameter, 12pt spacing |
| Active | `${color.palette.primary}` |
| Inactive | `${color.palette.surfaceVariant}` |

---

## §12 Loading & Progress

### §12.1 Activity Indicator

| Property | Token path |
|----------|-------------|
| Size | sm=20, md=24, lg=32 |
| Color | `${color.palette.primary}` |

### §12.2 Progress Bar (Linear)

| Property | Token path |
|----------|-------------|
| Height | 4pt |
| Track | `${color.palette.surfaceVariant}` |
| Fill | `${color.palette.primary}` |

### §12.3 Progress Ring

| Property | Token path |
|----------|-------------|
| Diameter | 40pt (default), 80pt (large) |
| Stroke | 4pt `${color.palette.primary}` |
| Track | 4pt `${color.palette.surfaceVariant}` |

### §12.4 Skeleton

| Property | Token path |
|----------|-------------|
| Background | `${color.palette.surfaceVariant}` |
| Animation | shimmer (left → right, 1.5s loop) |
| Shape | matches component it replaces |

---

## §13 Overlays & Menus

### §13.1 Context Menu

Long-press to reveal. Cite `ios-ui-ux` skill for full pattern.

### §13.2 Dropdown Menu

Tap to reveal vertical list anchored to trigger.

### §13.3 Tooltip

Long-press on icon → small popup with hint text. Cite `_app-wide-patterns.md §Accessibility` for tooltips on icons.

---

## §14 Avatars & Identity

(See §10.1 above)

---

## §15 Charts & Data Viz

| Type | Component | Token references |
|------|-----------|-------------------|
| Line chart | LineChart | `${color.palette.chart.line}`, `${color.palette.chart.grid}` |
| Bar chart | BarChart | `${color.palette.chart.bar}`, `${color.palette.chart.axis}` |
| Pie chart | PieChart | `${color.palette.chart.slice1}`, `...slice2`, etc. |

For full chart component specs, see `ios-components` skill.

---

## §16 Link / CTA Color Discipline

> Research rule (NN/g, Gestalt similarity): color is the strongest grouping cue — stronger than layout. One undisciplined link color teaches users that color means nothing.

| Rule | Requirement |
|------|-------------|
| Single link color | Exactly ONE link/CTA color for the whole app, from the design tokens in `Design_Direction.md` §5 VD Annex |
| Same color, same behavior | Everything rendered in that color does the same thing (navigates / triggers) |
| Never decorative | NEVER use the link color for keywords, headings, body text, or decorative icons |
| State pairing | Selected/unselected and enabled/disabled states MUST differ in an obvious similarity cue (color + shape/label, never color alone) |

**Audit rule:** The P8 Cross-Screen Component Consistency Audit fails any screen that uses the link color outside interactive elements.

---

## Cross-Screen Consistency Audit

After all screens are drafted, run the audit:

```
Component → Screen: Expression
  btnPrimary → WF-004 / WF-005 / WF-008 / ... (consistent height + radius + bg)
  card → WF-004 / WF-006 / WF-007 / ... (consistent padding + shadow)
  navBar → WF-004 / WF-005 / WF-008 / ... (consistent height + bg)
```

Any deviation requires explicit documentation in the per-domain file §F.3 "Shared screens" or §G.

---

**Catalog Version**: 1.0
**Last Updated**: 2026
**Maintainer**: Designer (project-wide consistency)

---

## Catalog Extension Log

> Track every component added beyond the template base. Required for audit + validator acceptance.

| Date | Author | New Component | Section | Justification | Project |
|------|--------|---------------|---------|---------------|---------|

**Rule**: The `## Quality Check` section in `Wireframes.md` master (catalog discipline check) verifies any custom component reference (e.g., `CustomButton`) is either in this base file's sections §1–§16 OR in this Extension Log.

**Adding new components**:
- DO NOT edit the base catalog (this template).
- Append a row here with: date, author name, new component name, target section, one-line justification, project name.
- New components MUST specify token references (`${token.path}`) — no hardcoded hex.
- New components MUST follow same visual treatment as base components (consistent sizing, spacing, color).