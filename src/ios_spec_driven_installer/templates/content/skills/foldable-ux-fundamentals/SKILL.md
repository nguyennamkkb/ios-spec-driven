---
name: foldable-ux-fundamentals
description: "Platform-agnostic foldable and dual-screen UX fundamentals for product designers and AI agents: postures (folded, flat, tabletop, book, cover, tent), hinge/fold awareness, continuity of state across displays, adaptive layouts across folds, reserved regions, and testing matrices. Use when designing, auditing, or reviewing an app for a foldable phone or dual-screen device. Complements apple-design-iphone-duo and tablet-ux-fundamentals."
compatibility: "Self-contained. No network or runtime access required."
metadata:
  author: "apple-ui-lab"
  version: "1.0"
  platform: "Cross-platform foldable / dual-screen"
  updated: "2026-09-25"
  sources: "research/05-iphone-duo/ + research/02-ipad/ + research/07-mobile-ux/"
---

# Foldable / Dual-screen UX Fundamentals — Senior Skill

> **References:** [POSTURES-AND-CONTINUITY](references/POSTURES-AND-CONTINUITY.md) · [FOLD-AWARE-LAYOUT](references/FOLD-AWARE-LAYOUT.md) · [EVIDENCE](references/EVIDENCE.md)
> Apple-specific (iPhone Duo): skill `apple-design-iphone-duo`.

## 1. Platform Mindset

- A **foldable** device = **multiple sizes in one machine** + **a crease/hinge** + **constantly changing posture**.
- Users switch **folded ↔ unfolded** mid-session (quick ↔ expansive), and may prop it on a table or fold it like a book.
- Goal: **continuity** — same app, same state, only the arrangement changes; **never** break the flow.
- Root constraints: **size class changes when folding/unfolding**; the fold/hinge region splits the space; the outer display may have a
  camera/notch; the app may **stop/restart** when switching displays.
- Consequences: **size-class-first**, **single source of state**, **displacement** around the crease, **no fixed widths**.

## 2. Design Principles

| DO | DON'T | BECAUSE |
|---|---|---|
| Design to **size class / breakpoint** | Hard-code "7.6-inch display" | The same app runs in many postures |
| **Preserve state** when folding/unfolding (text, scroll, media, selection) | Reset to home | The app may stop/restart when switching displays |
| **Add one layer** of context on the large display | Stuff in unrelated content | The large display adds context, it doesn't change the task |
| **Keep critical content/controls clear of the crease** | Place controls over the crease | The crease is hard to tap, curved glass is hard to read |
| **Scrollable content needs no crease avoidance** | Displace scrollable content | Scrolling preserves continuity on its own |
| Use **system containers** (split/adaptive) | Hand-build a layout per posture | Costs effort, drifts from system behavior |
| Make the two side-by-side layouts **complement each other** | Treat two layouts like two different apps | Users fold/unfold continuously |
| Test **every posture** | Test only folded + unfolded | Tabletop/book/cover each behave differently |

**Golden rule:** *Folding/unfolding is a single size change — not a "reload" of the experience.*

## 3. Information Architecture

| Structure | Folded (outer display) | Flat/Unfolded (inner display) |
|---|---|---|
| Navigation stack | ✓ single branch | ✓ add a column when wide |
| Bottom nav / tab bar | ✓ | May become **rail/drawer** |
| Split view / 2 pane | ✗ | ✓ (list-detail) |
| Supporting pane | ✗ | ✓ (alongside or below) |
| Modal/sheet | ✓ | ✓ (consider sizing) |
| Multi-window | ✗ | ✓ |

Principle: **same navigation tree, different presentation**; switching posture **never loses** the navigation path/selection.

## 4. Layout Rules

- **Size class follows posture, not the device:** folded ≈ compact; flat ≈ medium/expanded;
  tabletop/book split the region.
- **No fixed widths / no dependence on a specific display.**
- **Crease/hinge:** keep critical content & controls **clear of the fold region**; never place a touch target dead center.
- **Split content when half-opened:** tabletop ⇒ **top/bottom**; book ⇒ **left/right**.
- **Tabletop:** media/content on the top half, **controls on the bottom half** (the stable surface).
- **Book:** long-form reading; the crease is a natural divider.
- **Cover (flip):** edge-to-edge; avoid the camera cutout; focused use case.
- **Continuity:** preserve **typed text, keyboard, scroll, media, selection**; the two layouts **complement each other**.
- **Smooth resize:** no heavy relayout per frame; update heavy assets after the interaction.

## 5. Component Library

| Component | Foldable notes |
|---|---|
| **Adaptive container** | Size-class branch; light reflow on posture change |
| **Split view** | Folded ⇒ 1 pane; flat ⇒ 2 panes (keep selection) |
| **Supporting pane** | Below when narrow, alongside when wide |
| **Nav (bar/rail/drawer)** | Changes form with width; keep the selected item |
| **Media/PiP** | Top half in tabletop; never interrupt on fold |
| **Camera** | Correct preview in folded/unfolded; avoid the cutout |
| **Sheet/modal** | Avoid the crease; size by posture |
| **Empty/Loading/Error** | Unchanged across postures |

## 6. Screen Inventory

Lock/Home · Feed/List · Detail · Media/Reader · Editor · Camera/Call · Multi-window · Settings ·
Empty/Loading/Error (per posture).

## 7. UX Patterns

Continue · Expand · Split · Overlay · Displace · Reframe · Resume.

## 8. Interaction Model

| Input | Rule |
|---|---|
| **Touch** | ≥ 44 pt/48 dp on both displays; avoid the fold region |
| **Hinge/fold** | Treat fold/unfold as **resize** (relay out, don't restart); hinge APIs are for **effects**, not layout |
| **Gestures** | System gestures; don't invent your own |
| **Keyboard/pointer** | Support on the large display (like a tablet) |
| **Multi-window** | Support multi-instance/PiP where the platform allows |

## 9. Accessibility

- **Targets** ≥ 44 pt/48 dp on both displays; keep touch targets **clear of the fold**.
- **Screen reader:** focus/state preserved across posture changes; announce major layout changes.
- Large **text scaling** ⇒ reflow columns, never clip text.
- Honor **Reduce Motion** during reflow; mirror **RTL** correctly.
- **Checklist:** [ ] state across postures · [ ] targets · [ ] crease avoidance · [ ] text scale · [ ] reduce motion · [ ] RTL.

## 10. Performance Rules

- **No data reload** on posture change (cache + single source of state).
- Keep reflow **cheap**; avoid rebuilding the view tree.
- No heavy animation while folding/unfolding.
- No deep hierarchies; preserve the navigation stack.
- Two displays/multi-instance ⇒ manage memory.

## 11. Senior Review Checklist

- [ ] Continuity: folding/unfolding mid-session loses no state (text/scroll/media/selection/nav).
- [ ] Posture matrix: folded, flat, tabletop, book, cover (+ tent where applicable).
- [ ] No fixed widths / no display dependence.
- [ ] Crease avoided for critical content/controls; scrollable content not displaced.
- [ ] IA: 1 pane ↔ 2 panes; only **add one layer**; never lose the selected item.
- [ ] Tabletop: controls on the bottom half; media on the top half.
- [ ] The two layouts **complement each other**; no lost functionality.
- [ ] A11y + RTL + large text scale.
- [ ] Multi-window/PiP OK; state preserved.
- [ ] Test both displays + every posture.

## 12. Failure Modes

| Failure | Why it's wrong |
|---|---|
| Stretch phone UI wide | Wastes the large display; lines too long |
| Fixed widths / per-display metrics | Breaks in other postures |
| Reset on fold/unfold | Loses continuity |
| Hiding features on the outer display | Users think the feature is gone |
| Two separate states for two displays | Data diverges |
| Placing controls on the crease | Hard to tap, obscures content |
| Displacing scrollable content | Breaks continuity |
| Stopping media on posture change | Breaks the experience |
| Not testing tabletop/book/cover | Bugs only surface in that posture |
| Locking portrait on the large display | Letterboxes, wastes space |

## 13. Design System Rules

| Category | Rule |
|---|---|
| **Typography** | Text scale; cap reading width on large displays; never scale type with the display |
| **Spacing** | 4/8 rhythm; 16 margins; keep a safe zone around the crease |
| **Radius** | Per system; keep content clear of curved/crease zones |
| **Elevation** | System material; no heavy shadows |
| **Motion** | 200–300 ms reflow; honor Reduce Motion |
| **Color** | Semantic; dark mode; contrast passes on both displays |
| **Adaptivity** | **Size-class-first**; single source of state; no hard-coded displays |

## 14. AI Decision Framework

```
IF foldable / dual-screen
THEN
  Goal      = continuity across postures
  Layout    = size-class-first; 1 pane ↔ 2 pane
  Nav       = same tree; bar ↔ rail/drawer; NEVER reset on posture change
  State     = single source; preserve text/scroll/media/selection
  Regions   = keep critical content & controls clear of crease/hinge
  Priority  = 1) Seamlessness  2) Content  3) Actions
  Required  = no fixed widths · state preserved · layouts complement · test every posture
  Avoid     = hard-coded displays · 2 states · stopped media · controls on crease · portrait lock

IF folded/unfolded mid-session THEN preserve state + position (no restart)
IF tabletop                 THEN media/content on top half, controls on bottom half
IF book                     THEN split left/right; long-form reading; crease is the divider
IF flat & wide              THEN 2 panes (list-detail/supporting), nav rail/drawer
IF cover (flip)             THEN edge-to-edge, avoid cutout, focused use case
IF scrollable content       THEN do NOT displace
IF multi-window/PiP exists  THEN support + preserve state; no portrait lock
IF large text scale         THEN reflow columns (2→1) instead of clipping text
```

**Sources:** `research/05-iphone-duo/`, `research/02-ipad/`, `research/07-mobile-ux/` · [EVIDENCE.md](references/EVIDENCE.md).
