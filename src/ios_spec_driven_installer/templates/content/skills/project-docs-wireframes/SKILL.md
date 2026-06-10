---
name: project-docs-wireframes
description: Create Wireframes.md with UI mockups and screen layouts. Use when designing screens, creating wireframes, defining UI components.
allowed-tools: Read, Write, Edit, Grep, Glob
skills: [project-docs-lifecycle, project-docs-contract, project-docs-quality-gates, ios-components, ios-ui-ux]
---

# Project Docs: Wireframes

## Objective

Create `Wireframes.md` that maps every functional requirement to a screen with layouts, component references, and state definitions. This document is the visual blueprint connecting FRs to UI.

**ALL components are custom-designed based on a chosen Design System.** No iOS default UI patterns (NavigationStack, TabView, List) are used. Every component — including navigation bars and tab bars — is custom-specified through the design token file.

---

## Step 0: Select Design System (MANDATORY — before reading any context)

Before writing a single screen, select the design system that will govern ALL visual decisions. The design system determines colors, typography, spacing, borders, shadows, animations, and every component spec — including custom navigation bars and tab bars.

### 0.1 Read Project Context

Read `Project_Overview.md` and `PRD.md`. Extract:
- **App type** (e-commerce, social, fitness, etc.) → maps to `bestFor` in token meta
- **Brand mood** (if described in Overview) → maps to `mood` in token meta
- **Target audience** (age, context) → influences visual weight preference
- **User goal** (productivity vs entertainment vs social) → maps to functional need

### 0.2 Choose from 10 Design Systems

Read the `meta` section of each design token file at `{{IDE_CONFIG_DIR}}shared/DESIGN_TOKEN_*.json`. Match app context to design system using this guide:

| Design System | Visual Character | Best For |
|--------------|-----------------|----------|
| `bento-grid` | Structured Apple-like cards with soft shadows | Dashboard, content discovery, productivity |
| `functional-minimalism` | Invisible UI, typography-driven, no shadows | Writing, reading, task management |
| `cards-layering` | Depth-rich stacked cards, 5 elevation levels | Finance, banking, file management |
| `soft-skeuomorphism` | Warm 3D highlights, paper texture, rounded | Wellness, journaling, meditation |
| `dark-mode-first` | True-black OLED, neon accents, no shadows | Media player, crypto, night-mode apps |
| `glassmorphism` | Frosted glass, blur, pastel gradients | Music, weather, creative showcase |
| `aurora-gradients` | Mesh gradients, colored shadows, glow | Meditation, mood tracking, creative tools |
| `neobrutalism` | Bold black borders, hard shadows, pop colors | Gen-Z social, gaming, edtech |
| `typographic-driven` | Serif + sans-serif, no cards, editorial | Reader, news, journal, documentation |
| `motion-first` | Spring animations, haptics, stagger effects | Social, fitness, onboarding, camera |

### 0.3 Confirm Selection

Present your recommendation to the user with reasoning:
```
Recommended: [Design System Name]
Because: [2-3 reasons matching app type, mood, audience]
Alternative: [One other option if this doesn't feel right]

Use this system? (or specify another)
```

Once confirmed, load the full design token file into context. ALL subsequent layout decisions reference this file.

---

## Step 1: Read Context

Gather all source documents before writing. Also load the chosen design token file at `{{IDE_CONFIG_DIR}}shared/DESIGN_TOKEN_[name].json`:

- **PRD** for product goals and scope
- **Use Cases (UC)** for user interactions and actors
- **Use_Cases.md §0.4 Screen Architecture Canvas** for the FULL screen hierarchy (tabs, subsections, modals) — use this to know which screens exist, not just PRD's flat inventory
- **Use_Cases.md §4 Screen-Context** for archetype + density + layers + zones per screen — archetype choice directly determines which template to use
- **Use_Cases.md §2 bis Feature Expression Matrix** for which UCs are expressed on which screens — informs component reuse and layout variants
- **Functional Requirements (FR)** for specific features each screen must satisfy
- **UC → Screen Mapping (Use_Cases.md §3)** for which UCs belong on which screens — REQUIRED input
- **Screen-Context Use Cases (Use_Cases.md §4)** for user intent and primary/secondary actions per screen — REQUIRED input
- **Task Flows (Use_Cases.md §5)** for cross-screen user journeys — REQUIRED input
- **Screen-Intent Summary (Use_Cases.md §9)** for quick-reference of what each screen must support — REQUIRED input
- Note every FR ID, every screen mentioned, every requirement

List all FRs and map each one to at least one screen. Validate against the UC → Screen Mapping from Use_Cases.md — every FR's parent UC must appear in the Screen → UC Coverage table.

## Step 2: Create Directory

Follow `project-docs-lifecycle` to create the project docs directory structure if it doesn't exist. Ensure the directory is ready before writing.

## Step 3: Write Wireframes.md

Use the template at `doc-templates/Wireframes.md` as the structural foundation. Fill it with project-specific content.

### Mandatory Screens

Regardless of app type, always include these screens:

- **Splash** (WF-001): App launch, branding, initialization check
- **Onboarding** (WF-002): First-run experience, permissions, feature introduction
- **IAP / Paywall** (WF-003): In-app purchase flow, subscription options, restore purchases

These three screens exist in every app. Add them even if the PRD doesn't explicitly mention them.

### Screen ID Format

Every screen gets an ID: `WF-XXX` (e.g., WF-001, WF-002, WF-010). Sequential numbering.

### Each Screen Section Must Have

Reference the template at `doc-templates/Wireframes.md` for the archetype-specific templates. **CRITICAL: Choose the template that matches the screen's archetype from Use_Cases.md §4 and §9.**

**Design System Reference**: Every screen starts with `**Design System**: [name]`. All visual decisions (color, spacing, typography, component specs) come from the loaded design token file.

1. **Screen Archetype & Density** (from Use_Cases.md §4/§9)
2. **Visual Hierarchy** — #1/#2/#3/#4 ordered by eye path. 
3. **Required Features** (from FR)
4. **UX Enhancements** — start with the chosen design system's `composition.[archetype]` defaults.
5. **Content Zones Map** — Zone A/B/C/D with sizes from design system's `component.navBar.height`, `spacing` scale.
6. **Layout** — ASCII wireframe using design system's component specs (nav bar style from `component.navBar`, tab bar from `component.tabBar`, cards from `component.card`, etc.). Reference token values by path: `${component.navBar.height}`, `${color.palette.background}`.
7. **Layout Variants** — ≥1 variant for key screens.
8. **Components** — reference `ios-components` skill for SwiftUI implementation patterns, but apply design system tokens for all visual properties.
9. **States** — minimum: Default, Loading, Empty, Error.
10. **User Flow** — entry/exit with WF-XXX references.

### Component Specification Protocol

Every component in the layout must reference the design system. Format:

```
Component: [Name from token] — [Brief description]
  Uses tokens: 
    height: ${component.[name].height}
    background: ${color.palette.[key]}
    radius: ${border.radius.[level]}
    font: ${typography.scale.[key]}
    shadow: ${shadow.elevation.[level]}
    animation: ${animation.spring.[preset]} + ${animation.duration.[key]}
```

**Custom navigation bar example (using bento-grid tokens):**
```
navBar:
  height: 44 (${component.navBar.height})
  background: rgba(244,245,247,0.85) (${component.navBar.background})
  hasDivider: true, color: #E2E8F0
  title in ${typography.scale.headline}
  back icon: chevron.left, 20pt, medium weight
```

**All navigation, tab bars, buttons, cards, inputs, chips, avatars, dividers, toasts, and sheets are custom-defined by the design system.** No default iOS component appearance is used.

### Archetype Assignment Check (before writing any screen)

Before writing a single screen wireframe, verify:
- Every screen has a Primary Archetype assigned in Use_Cases.md §9 Screen-Intent Summary
- Every screen's archetype matches its user intent (a "consumption" screen shouldn't have action-heavy UX)
- The chosen template matches the archetype (no using Discovery template for an Action screen)
- Density from Use_Cases.md matches the archetype expectations:
  - Discovery: Dense (6+ zones)
  - Action: Medium (3-5 zones)
  - Consumption: Light/Medium (1-4 zones)
  - Management: Dense/Medium (4-6 zones)
  - Social: Medium/Dense (3-6 zones)

### Visual Hierarchy Protocol (MANDATORY — before drawing layout)

For each screen, BEFORE drawing the ASCII layout, declare the visual hierarchy. AI must think about what the user's eyes see FIRST, SECOND, THIRD. Without this step, layouts become flat — every element competes for attention equally.

**Declare the hierarchy in this format:**

```
**Visual Hierarchy** (order the user's eye follows):
1. [Element] — [Why first: largest size, highest position, brightest color, or strongest contrast]
2. [Element] — [Why second: below/near #1, supports the primary message]
3. [Element] — [Why third: primary action, high contrast against background]
4. [Element] — [Why lower: smaller, secondary, supporting role]
```

**Hierarchy rules by archetype:**

| Archetype | #1 (Most Important) | #2 | #3 | #4+ |
|-----------|-------------------|-----|-----|-----|
| Discovery | Hero/featured content (full-width, image-driven) | Section headers (scannable labels) | Card actions (inline, non-intrusive) | Chrome (search, nav, tabs — utility) |
| Action | Form/input context (what is being acted on) | Input fields (largest tappable area) | CTA button (high contrast, fixed position) | Navigation (back/cancel — escape route) |
| Consumption | Media (full-bleed, edge-to-edge) | Key info (title, price, rating — sticky) | Primary action (FAB or sticky bar) | Secondary content (reviews, specs — below fold) |
| Management | List header (sort/filter, context) | List rows (scanning pattern top-down) | Swipe actions (revealed on demand) | Action bar (edit/select — appears on demand) |
| Social | Identity (avatar, name — who is this?) | Content (post, message — what did they say?) | Reactions (inline, lightweight) | Compose/input (only when user wants to respond) |

**Self-check questions for each screen (answer before finalizing):**

1. Is the #1 element genuinely the largest/most prominent thing on this screen? If not, adjust.
2. Can the user complete the #1 task on this screen within 3 seconds of opening it?
3. Is the CTA the highest-contrast element (after the hero)? If not, the user won't find it.
4. Are secondary elements at least 30% smaller/less prominent than the primary? If everything is the same size, nothing is important.
5. Does the layout match the archetype's hierarchy pattern above? A Discovery screen with CTA as #1 is an Action screen mislabeled.

### iOS Pattern Reference for Layout

When drawing the ASCII layout, map each zone to a real iOS UI pattern:

| iOS Pattern | Use When | Implementation Hint | Typical Size |
|-------------|----------|--------------------|--------------|
| **NavigationStack** | Push/pop navigation between screens | `NavigationLink` wraps tappable rows | 44pt nav bar |
| **TabView** | 3-5 top-level sections | `.tabItem` with SF Symbol + title | 49pt bar (83pt with safe area) |
| **.sheet** | Modal for focused tasks (create, filter, select) | `.sheet(isPresented:)` — partial or full | Default detent or custom |
| **.fullScreenCover** | Immersive full-screen task | `.fullScreenCover(isPresented:)` | Full screen |
| **.toolbar** | Top/bottom bar actions | `.toolbar { ToolbarItem(placement:) }` | 44pt |
| **.contextMenu** | Long-press secondary actions | `.contextMenu { Button(...) }` | Native size |
| **.refreshable** | Pull-to-refresh on scrollable content | `.refreshable { await load() }` | Native spinner |
| **.searchable** | Search bar integrated with navigation | `.searchable(text: $query)` | 44pt |
| **.confirmationDialog** | Destructive or choice confirmation | `.confirmationDialog(...)` | Native action sheet |
| **List + .swipeActions** | Leading/trailing swipe on rows | `.swipeActions(edge: .trailing) { ... }` | Row height |
| **ScrollView + LazyVStack** | Custom scrollable content (not List) | Manual layout with `ForEach` | Fill |
| **ZStack overlay** | Floating button, badge, toast | Content + overlay aligned to edge | Custom |
| **SafeArea** | Respect notch/home indicator | `.ignoresSafeArea()` for hero images only | ~44pt top / ~34pt bottom |
| **Dynamic Island** | Live activity on iPhone 14 Pro+ | `ActivityKit` if real-time info | Native |

**Rule for each screen's layout:** All sizing, colors, and component specs come from the chosen design token file. Reference token paths explicitly. Example using `bento-grid` tokens:

```
┌─────────────────────────────────────┐
│  custom navBar                      │ ← ${component.navBar.height}pt
│  background: ${component.navBar.background}
│  divider: ${component.navBar.dividerColor}
├─────────────────────────────────────┤
│  [Hero Image]                       │ ← ${spacing.xxl}pt height
├─────────────────────────────────────┤
│  ScrollView                         │ ← Zone B (fills remaining)
│  ┌─────────────────────────────┐   │
│  │ card: ${component.card.radius}px││ ← ${component.card.padding}px padding
│  │      ${component.card.shadow} │  │
│  │      ${component.card.border} │  │
│  └─────────────────────────────┘   │
├─────────────────────────────────────┤
│  custom tabBar                      │ ← ${component.tabBar.height}pt
│  background: ${component.tabBar.background}
└─────────────────────────────────────┘
```

### Design System Token Reference

All dimensional and visual values come from the selected design token file, never hardcoded. Key token paths:

| Visual Property | Token Path |
|----------------|-----------|
| Screen background | `${color.palette.background}` |
| Card surface | `${color.palette.surface}` |
| Primary text | `${color.palette.textPrimary}` |
| Accent color | `${color.palette.accent}` |
| Nav bar height | `${component.navBar.height}` |
| Nav bar background | `${component.navBar.background}` |
| Nav bar blur | `${component.navBar.blur}` |
| Tab bar height | `${component.tabBar.height}` |
| Tab bar background | `${component.tabBar.background}` |
| Button height/radius | `${component.button.primary.height}` / `${component.button.primary.radius}` |
| Card radius/padding | `${component.card.radius}` / `${component.card.padding}` |
| Border radius scale | `${border.radius.lg}` |
| Shadow levels | `${shadow.elevation.1}` through `${shadow.elevation.5}` |
| Spacing scale | `${spacing.xs}` through `${spacing.xxl}` |
| Typography | `${typography.scale.headline}` (font, size, weight, lineHeight) |
| Animation | `${animation.spring.bouncy}` + `${animation.duration.normal}` | |

---

### Cross-Screen Component Consistency Audit (AFTER writing all screens)

After completing all screen wireframes, audit component consistency. Same component → same visual treatment across all screens. Inconsistency makes apps feel broken and unprofessional.

**Audit Steps:**

**Step 1 — Identify shared components.** Scan all screens for components that appear on ≥2 screens. List them:

```
Component → Screen: Expression
  CartBadge → WF-004 (nav bar right) / WF-005 (nav bar right) / WF-006 (nav bar right) / WF-008 (inside page)
  ShareButton → WF-005 (nav bar) / WF-004 (context menu) / WF-020 (post-success sheet)
  SearchBar → WF-004 (top of scroll) / WF-010 (nav bar integrated) / WF-013 (filter bar)
```

**Step 2 — Verify consistency.** For each shared component, check:

| Check | Question | Fail = |
|-------|----------|--------|
| Size | Same height/width across all screens? | Adjust to match |
| Position | Same screen zone across all screens? (e.g., always nav bar, always bottom-right) | Justify difference or align |
| Icon | Same SF Symbol or image asset? | Use identical asset name |
| Label | Same text label? (if navigation element) | Keep label identical |
| Color | Same semantic color? (not same hex if context differs) | Use shared color token |
| Behavior | Same interaction pattern? (tap→same action, swipe→same result) | Document why different |
| State | Same loading/error/disabled appearance? | Match the state design |

**Step 3 — Document exceptions.** If a component deliberately looks different on different screens, document WHY:

```
CartBadge on WF-008 Cart page: SHOWS COUNT + "Items" label (larger, in-page)
  → Differs from nav bar CartBadge because user is managing cart, not navigating.
  → This is a DIFFERENT component: "CartSummaryBadge" not "CartNavBadge".
```

**Step 4 — Name distinction.** If two expressions are different enough, give them distinct component names. This prevents AI from treating them as the same component and getting confused later during implementation.

### Common Components Section

Reference the `ios-components` skill. Do NOT reproduce the full component catalog.

### Design System Section

Reference the `ios-ui-ux` skill. Do NOT hardcode iOS colors or font sizes.

### Scaling Guidelines

- **Small apps (<12 screens)**: 12-20 screens, cover all MVP FRs
- **Medium apps (12-25 screens)**: 20-35 screens, include secondary flows
- **Large apps (25+ screens)**: 35+ screens, exhaustive coverage

Screen count is driven by Use_Cases.md §0.4 Screen Architecture Canvas, not by PRD alone.

## Step 4: Quality Gate

Run the `project-docs-quality-gates` skill with gate `gate-wireframes`. Fix any failures.

Then follow `project-docs-lifecycle` for user confirmation before marking complete.

## Non-Negotiable Rules

1. **Step 0: Select Design System first.** No wireframe is drawn without a confirmed design token file.
2. **Every screen must have a Design System declaration.** `**Design System**: [token-name]` at the top.
3. **All components are custom-specified by the design system.** No iOS default UI patterns. Navigation bars, tab bars, buttons, cards, inputs — all sizes and colors from the token file.
4. **Every screen must have an Archetype from Use_Cases.md §9.**
5. **Use the archetype-specific template** (Discovery→A, Action→B, Consumption→C, Management→D, Social→E).
6. **Every screen must have Visual Hierarchy** — #1/#2/#3/#4 before the layout.
7. **Every screen must have a Content Zones Map** — Zone A/B/C/D with token-based sizes.
8. **Key screens must have Layout Variants** — ≥1 variant for ≥Medium density screens.
9. **Post-completion: Run Cross-Screen Component Consistency Audit.** Verify token consistency.
10. **Components reference ios-components skill for SwiftUI implementation patterns only. Visual properties come from the design system token file.**