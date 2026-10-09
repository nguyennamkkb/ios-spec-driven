# App-Wide Wireframe Patterns

> **Cross-cutting patterns** applied app-wide — accessibility, responsive design, dark mode, design assets, Figma integration.
> Read once. Every per-domain wireframe applies these standards automatically.

This file is the **single source of truth** for app-wide concerns that don't fit per-domain ownership. It documents standards that every screen must satisfy.

---

## §1 Accessibility Standards

Every screen MUST pass these accessibility checks. Cite this section when adding a11y notes to a screen.

### §1.1 VoiceOver

| Element type | Requirement |
|--------------|-------------|
| Interactive elements | All have `accessibilityLabel` (concise, describes action or state) |
| Buttons | Label describes action ("Add to cart", not "Button") |
| Images | Decorative: `accessibilityHidden(true)`; Informative: descriptive label |
| Form inputs | Label + hint; errors announced via `accessibilityAnnouncement` |
| Tab bar items | SF Symbol name auto-becomes label; verify clarity |
| Navigation order | Logical reading order, not visual order |
| Dynamic content | Changes announced via `UIAccessibility.post(notification: .announcement, ...)` |

**Audit rule:** Walk through every screen with VoiceOver on. Fix any unlabeled, mislabeled, or out-of-order element.

### §1.2 Dynamic Type

| Size category | Min scale |
|---------------|-----------|
| XS | 0.8x |
| S | 0.85x |
| M | 0.9x |
| L (default) | 1.0x |
| XL | 1.1x |
| XXL | 1.2x |
| XXXL | 1.3x |
| Accessibility M | 1.5x |
| Accessibility L | 1.8x |
| Accessibility XL | 2.2x |
| Accessibility XXL | 2.6x |
| Accessibility XXXL | 3.0x |

**Implementation rule:** Use **SF Pro Text** (body) and **SF Pro Display** (titles) with `.font(.body)` etc. — never hardcode point sizes. Set `adjustsFontForContentSizeCategory = true` on all labels.

**Research rule:** Dynamic Type scales to 200% (watchOS 140%); use system colors so text auto-adapts to Increase Contrast / Dark Mode (Apple HIG). Layout Variants for Medium/Dense screens MUST cover 200% — test XS → AX5 on sample text in every screen. Confirm no truncation, no overlap, no off-screen content.

### §1.3 Color Contrast

| Element | Minimum ratio |
|---------|---------------|
| Body text vs background | 4.5:1 (WCAG AA) |
| Large text (≥18pt bold or ≥24pt) vs background | 3:1 (WCAG AA Large) |
| UI components vs background | 3:1 (WCAG AA) |
| Focus indicators vs background | 3:1 |

**Token enforcement:** All colors must come from design tokens that have pre-verified contrast pairs. Never hardcode hex.

**Research rule:** Direct numbers (WCAG AA) — text ≤ 17pt → 4.5:1; ≥ 18pt or bold → 3:1. Never carry information by color alone — pair color with a label, icon, or text cue (Apple HIG).

**Audit rule:** Run contrast checker on every color combination used in any text or interactive element.

### §1.4 Reduce Motion

| Pattern | Behavior when `UIAccessibility.isReduceMotionEnabled` |
|---------|---------------------------------------------------|
| Spring animations | Replace with fade (no bounce) |
| Parallax scrolling | Disable |
| Auto-playing video | Pause and show static thumbnail |
| Animated transitions | Use cross-fade instead of slide/scale |

**Implementation:** Wrap all animations with `if !UIAccessibility.isReduceMotionEnabled` checks. Default to fade-based transitions.

### §1.5 Reduce Transparency

When `UIAccessibility.isReduceTransparencyEnabled`:
- Replace blur backgrounds with solid colors
- Use opaque overlays
- Remove alpha-based layering

### §1.6 Smart Invert

When `UIAccessibility.isInvertColorsEnabled`:
- Verify icons remain distinguishable (some images need explicit dark-mode variants)
- Verify focus rings remain visible after invert

### §1.7 Increase Contrast

When `UIAccessibility.isDarkerSystemColorsEnabled`:
- Boost border weights (1pt → 1.5pt)
- Increase text contrast (avoid light gray on white)

### §1.8 Touch Targets

| Constraint | Value |
|-----------|-------|
| Minimum tappable area | 44pt × 44pt (Apple HIG) |
| Minimum spacing between tappable elements | 8pt |
| Visual touch feedback | Scale 0.96 on press OR background tint |

**Audit rule:** Every interactive element's hit area is ≥44pt×44pt. If visual is smaller, expand hit area with `contentShape`.

**Research-backed touch ladder (apply the smallest applicable floor, then position):**
- Absolute floor: every tappable ≥ 24×24 CSS px; a smaller visual is legal ONLY with spacing equal to a Ø24px circle that does not intersect another target (WCAG 2.2 SC 2.5.8, Level AA; 5 exceptions: Spacing, Equivalent, Inline, User-Agent Control, Essential).
- Important/frequent controls: 44×44 CSS px (WCAG 2.2 SC 2.5.5, Level AAA) — keep a priority list, do not force it on everything.
- Cross-platform: Android ≥ 48×48dp (~9mm), elements 7–10mm, spacing ≥ 8dp, 36dp visual still 48dp target (Material Design); Windows/touch-laptop floor 7.5mm, dangerous controls (delete, pay) extra padding + separation (Microsoft Learn); independent sources converge on ≥ 1cm×1cm (Parhi et al., via NN/g; MIT finger-pad → 10×10mm minimum).
- Positional thresholds — LOWER CONFIDENCE (single-source lineage): top 11mm (31pt/42px), bottom 12mm (34pt/46px), middle minimum 7mm (20pt/27px) incl. width + padding; sticky menus 44–46px (Hoober, via Smashing Magazine).
- Quick-ref: 44–48 dp/pt, minimum 24px, ideal ~9–10mm.
- Reach: holds one-hand 49% / cradle 36% / two-hands 15% (n=1333), one-hand right thumb 67% / left 33%, 75% thumb interactions (Hoober); sticky bottom menu for few links, full-screen overlay for many, bottom tab bar ≤ 5 items, primary CTA lower-middle in thumb reach, top hamburger needs reachability fallback.

### §1.9 Keyboard Navigation

For iPad + external keyboard:
- All interactive elements reachable via Tab
- Visible focus indicator (3pt outline in `${color.palette.primary}`)
- Logical focus order matching visual order

### §1.10 Captions & Audio

- All video content has captions (manual or auto-generated + verified)
- Audio-only content has transcript
- No audio plays automatically without user action

---

## §2 Responsive Design Rules

### §2.1 iPhone Sizes

| Device | Class | Screen | Layout |
|--------|-------|--------|--------|
| iPhone SE (3rd gen) | Compact | 375×667 | Single column, no tab bar — back to nav stack |
| iPhone 14 | Compact | 390×844 | Standard layout |
| iPhone 14 Pro Max | Compact | 430×932 | Standard layout, larger safe areas |
| iPhone 14 Pro | Compact | 393×852 | Dynamic Island top safe area |

### §2.2 iPad Sizes

| Device | Class | Screen | Layout |
|--------|-------|--------|--------|
| iPad mini | Regular | 744×1133 | Single column w/ side margins, or 2-column |
| iPad 11" | Regular | 820×1180 | 2-column or 3-column |
| iPad 12.9" | Regular | 1024×1366 | 2-column or 3-column |

**iPad layout patterns:**
- **Compact width**: list-detail (NavigationSplitView)
- **Regular width**: 2-column or 3-column grid
- Use `.frame(maxWidth: .infinity)` and `LazyVGrid` with adaptive columns

### §2.3 Mac Catalyst

If supported:
- Resizable window (min 600×400)
- Native menu bar integration (Cmd shortcuts)
- Touch Bar support (if applicable)

### §2.4 Orientation

- Lock portrait by default; allow rotation only if explicitly designed
- When rotating, content reflows but maintains hierarchy
- Avoid landscape-only features unless justified

---

## §3 Dark Mode

### §3.1 Color Mapping

Every screen must define both light and dark variants. Tokens handle this automatically when properly configured.

| Semantic role | Light mode | Dark mode |
|---------------|-------------|-----------|
| Background | `${color.palette.background}` (light) | (dark) |
| Surface | `${color.palette.surface}` (light) | (dark) |
| Text primary | (high contrast) | (high contrast) |
| Text secondary | (medium contrast) | (medium contrast) |
| Primary action | (vibrant) | (slightly desaturated for OLED) |

### §3.2 Component Adjustments

| Component | Light | Dark |
|-----------|-------|------|
| Card shadow | `${shadow.elevation.2}` | `${shadow.elevation.1}` (reduced, OLED) |
| Divider | `${color.palette.divider}` 0.5pt | `${color.palette.divider}` 0.5pt (lighter shade) |
| Image overlays | 30% black | 30% black (still works) |
| Status bar | dark icons | light icons (auto with `.preferredColorScheme`) |

### §3.3 OLED Considerations

For true black backgrounds (e.g., `${color.palette.background}` is `#000000`):
- Saves battery on OLED displays
- Creates strong contrast for content
- Avoid pure black text (use off-white instead)

### §3.4 Implementation

- Define both light and dark color sets in the `Design_Direction.md` §5 token tables
- Use `.preferredColorScheme(.dark)` if forcing dark mode
- Avoid hardcoded colors; always use semantic tokens

---

## §4 Design Assets

### §4.1 Icons

- Use SF Symbols (Apple system icons) where possible
- For custom icons, use 24×24pt base size, scalable to 16/20/24/32/48
- Stroke width: 1.5pt for filled, 2pt for outlined (consistency)
- Always provide both light and dark variants

### §4.2 Illustrations

- Style: flat, simple, on-brand
- Empty state illustrations: monochrome with brand accent color
- Onboarding illustrations: full-color, larger (1:1 or 4:3)
- Source format: SVG (preferred) or PNG @2x/@3x

### §4.3 Photography

- 3:2 or 4:3 aspect ratio
- Optimized for both light and dark backgrounds (avoid pure white/black)
- Fallback: solid color placeholder + icon

### §4.4 Typography

- **Primary font**: SF Pro Display (titles) + SF Pro Text (body) — iOS system default
- **Editorial/serif** (if needed): New York (iOS 13+) or custom brand font
- **Monospace** (code/IDs): SF Mono
- Sizes: always use Dynamic Type categories, never hardcoded point sizes

### §4.5 Branding

- Logo placement: top-left of nav bar OR centered on splash
- Logo size: 32pt height default, 24pt in compact contexts
- Clear space: equal to logo height on all sides

---

## §5 Figma Integration (Optional)

If using Figma for wireframes:

### §5.1 File Structure

```
[Project] — Design System
├── 📐 Foundations
│   ├── Color tokens
│   ├── Typography scale
│   ├── Spacing scale
│   └── Component library
├── 📱 Screens by domain
│   ├── 01 — Auth & Account
│   │   ├── WF-001 Splash
│   │   ├── WF-002 Onboarding
│   │   └── ...
│   ├── 02 — Browse
│   │   ├── WF-004 Home
│   │   └── ...
│   └── ...
└── 🔄 Flows
    ├── Login flow
    ├── Purchase flow
    └── ...
```

### §5.2 Naming Convention

- Page names: match `wireframes/0N-[slug].md` slugs
- Frame names: `WF-XXX — [Screen Name]`
- Component instances: `[Component] / [Variant]` (e.g., `btnPrimary / default`)

### §5.3 Token Sync

- Figma Variables mirror the design tokens recorded in `Design_Direction.md` §5 VD Annex
- When tokens update, sync Figma Variables via [Tokens Studio](https://tokens.studio/) or manual export

### §5.4 Wireframe vs Hi-Fi

- **Wireframes** (this document): low-fi, focus on layout + flow, grayscale + placeholder content
- **Hi-Fi mockups**: optional separate file, full color + brand + photography, used for stakeholder review
- Implementation starts from wireframes, not hi-fi

---

## §6 Implementation Notes

### §6.1 SwiftUI Conventions

- Use custom components (no default iOS appearance) — per design system
- All nav bars / tab bars / buttons are token-driven
- Reactive state via `@State`, `@StateObject`, `@ObservedObject`, `@EnvironmentObject`
- Async work via `Task { ... }` with `@MainActor` for UI updates

### §6.2 iOS Patterns Reference

For SwiftUI implementation details, see `ios-components` skill. Common patterns:

| Pattern | When | Implementation hint |
|---------|------|----------------------|
| `NavigationStack` | Push/pop | `NavigationLink` wraps tappable rows |
| `TabView` | 3-5 top-level sections | `.tabItem` with SF Symbol + title |
| `.sheet` | Modal for focused tasks | `.sheet(isPresented:)` |
| `.fullScreenCover` | Immersive full-screen task | `.fullScreenCover(isPresented:)` |
| `.toolbar` | Top/bottom bar actions | `.toolbar { ToolbarItem(placement:) }` |
| `.contextMenu` | Long-press secondary actions | `.contextMenu { Button(...) }` |
| `.refreshable` | Pull-to-refresh | `.refreshable { await load() }` |
| `.searchable` | Search bar | `.searchable(text: $query)` |
| `.confirmationDialog` | Destructive confirmation | `.confirmationDialog(...)` |
| `.swipeActions` | Leading/trailing swipe | `.swipeActions(edge: .trailing) { ... }` |
| `ZStack` overlay | Floating button, badge, toast | Content + overlay aligned to edge |

### §6.3 Asset Catalogs

- `Assets.xcassets` organized by:
  - `AppIcon.appiconset/` — all required sizes
  - `AccentColor.colorset/` — brand accent (light + dark)
  - `Colors/` — semantic color tokens (background, surface, etc.)
  - `Images/` — illustration and photography assets

---

**File Version**: 1.0
**Last Updated**: 2026
**Maintainer**: Designer (cross-cutting standards)

---

## Catalog Extension Log

> Track every entry added beyond the template base. Required for audit + validator acceptance.

| Date | Author | New Entry ID | Section | Justification | Project |
|------|--------|--------------|---------|---------------|---------|

**Rule**: The `## Quality Check` section in `Wireframes.md` master (catalog discipline check) rejects any wireframe that cites `_app-wide-patterns.md §X.Y` not found in either the base file (this file's sections §1–§6) OR this Extension Log.

**Adding new entries**:
- DO NOT edit the base catalog (this template).
- Append a row here with: date, author name, new entry ID, target section, one-line justification, project name.
- The validator will then accept citations to extended entries.
- New patterns must apply app-wide (not per-domain) — per-domain concerns belong in `wireframes/0N-[slug].md §C`.