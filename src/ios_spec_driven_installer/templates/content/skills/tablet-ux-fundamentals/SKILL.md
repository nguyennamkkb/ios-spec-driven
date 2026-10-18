---
name: tablet-ux-fundamentals
description: "Platform-agnostic tablet/large-screen UX fundamentals for product designers and AI agents: breakpoints and panes, canonical layouts (feed, list-detail, supporting pane), adaptive navigation (bar/rail/drawer), multitasking and window resizing, pointer/keyboard/stylus input, ergonomics and accessibility for large screens. Use when designing, auditing, or reviewing a tablet app or a large-screen/resizable layout, or when converting a phone layout to tablet — beyond Apple's iPad specifics. Complements apple-design-ipad and mobile-ux-fundamentals."
compatibility: "Self-contained. No network or runtime access required."
metadata:
  author: "apple-ui-lab"
  version: "1.0"
  platform: "Cross-platform tablet / large screen"
  updated: "2026-09-25"
  sources: "research/02-ipad/ + research/07-mobile-ux/"
---

# Tablet UX Fundamentals — Senior Skill

> **References:** [ADAPTIVE-LAYOUT](references/ADAPTIVE-LAYOUT.md) · [INPUT-AND-ERGONOMICS](references/INPUT-AND-ERGONOMICS.md) · [EVIDENCE](references/EVIDENCE.md)
> General foundation; for Apple specifics see the `apple-design-ipad` skill.

## 1. Platform Mindset

- A tablet is not a "big phone": it is a **large surface, multitasking, with keyboard/mouse/stylus**, used with **two hands**
  and often **resting on a desk**.
- Goal: **get real work done** (read, compose, draw, manage) + **keep the directness** of touch.
- Root constraint: windows **resize continuously**; users may be at *any* size.
- Consequence: design by **breakpoint + pane**, not by device; exploit **horizontal space**;
  treat pointer/keyboard/stylus as first-class citizens.

## 2. Design Principles

| DO | DON'T | BECAUSE |
|---|---|---|
| Design by **breakpoint & pane** | Hard-code "11-inch screen" | Windows resize continuously |
| Add a **second pane** when space allows | Stretch 1 column on a wide screen | Reading lines get too long; space wasted |
| Switch **navigation by space** (bar→rail→drawer) | Keep bottom bar on wide screens | Reachability & edge usage |
| Support **pointer + keyboard + stylus** | Depend on hover for actions | Hover is for prediction only |
| Preserve **state when pane count changes** | Reset on layout change | Users lose context |
| Allow **multiple windows/instances** when sensible | Lock to a single window | Multitasking is the tablet's advantage |
| Keep important content **inside margins/safe area** | Pull text flush to edges | Bars/system chrome cover it |

**Golden rule:** *If the app is still good with the keyboard/mouse removed, and even better with them added — that's correct tablet design.*

## 3. Information Architecture

| Structure | Use when |
|---|---|
| **List-detail (2 pane)** | Browsing a list + viewing details |
| **Supporting pane** | Secondary content only meaningful **alongside** primary content (properties, "up next") |
| **Feed** | Card grid, large content volumes |
| **Rail / Drawer** | Many top-level destinations, wide screen |
| **Inspector** | Properties of the selected item (collapse ⇒ sheet) |
| **Modal / sheet** | Separated task; always has Close |

Switching single↔two-pane: **show both panes when there is room**, keep **selection + scroll**, and when returning to one pane
go back to the **exact previous view**.

## 4. Layout Rules

- **Breakpoints (dp, Material reference):** Compact 0–599 (1 pane) · Medium 600–839 (1–2) · Expanded 840+ (2) ·
  Large 1200+ (2) · XL 1600+ (2). **Always flex between breakpoints**, never lock hard sizes.
- **Panes are the layout unit**; panes may be fixed/flexible/floating/semi-permanent.
- **Adaptive strategies:** *show & hide* · *levitate* (floating layer) · *reflow*.
- **Margins & grid:** wider margins than phone; use column grids inside panes; cap **reading line width**.
- **No letterboxing:** layout must work at every aspect ratio; **never lock orientation** except for special reasons.
- **Smooth resize:** no heavy relayout every frame; update heavy assets only **after** the interaction.
- **Asymmetric safe area** when a sidebar/rail is present.

## 5. Component Library

| Component | Purpose | Tablet notes |
|---|---|---|
| **Navigation rail/drawer** | Top-level navigation | Replaces bottom bar when wide; supports collapsing |
| **Split view / columns** | Master–detail | Allow column resize; remember ratio; smooth collapse |
| **Inspector** | Item properties | Collapse ⇒ sheet; doesn't take space when narrow |
| **Multi-column table/list** | Structured data | Sort/resize columns; multi-select + action bar |
| **Popover** | Short item-anchored choice | Long forms ⇒ sheet |
| **Context menu** | Secondary actions | Has a visible alternative (menu button) |
| **Toolbar + window controls** | Actions + window management | Avoid window controls; group actions |
| **Menu bar (if any)** | Discovery + shortcuts | Order by frequency; **never hide items**; unavailable items ⇒ dim |
| **Canvas/Pencil** | Draw/annotate | Instant strokes; hover preview; double-tap that's easy to undo |
| **Empty/Loading/Error** | States | Must have a placeholder **in each pane** |

## 6. Screen Inventory

Launch/Home · Library/Browser · Detail/Reader · Editor/Canvas · Search · Settings · Export/Share ·
Multi-window management · Empty/Loading/Error (per pane).

## 7. UX Patterns

Browse · Create · Edit · **Compare** (2 panes/2 windows) · Multi-task · Drag & drop · Handoff/Continuity.

## 8. Interaction Model

| Input | Rule |
|---|---|
| **Touch** | ≥ 44×44 pt/48 dp; edge controls avoid grip zones |
| **Pointer** | Hover **predicts** (shape changes by context), never activates; precise 1:1 cursor |
| **Keyboard** | Full keyboard access; standard shortcuts; equivalent menu bar/menu; logical Tab focus |
| **Stylus** | Instant strokes; pressure/azimuth/altitude; hover preview; handwriting via Scribble |
| **Drag & drop** | Drag between apps; spring-loading; **always an alternative** (menu/button) |
| **Gesture** | Standard gestures; avoid mixing vertical + horizontal scroll (except media) |

## 9. Accessibility

- **Touch target** ≥ 44 pt/48 dp; same for table items.
- **VoiceOver/screen reader:** pane/column structure is announced; no focus traps when switching panes.
- **Dynamic Type/text scaling:** multi-column tables must re-lay out.
- **Pointer a11y:** never require high precision; cursor size follows the system.
- **Keyboard-only:** **all** functionality operable; visible focus ring.
- **RTL:** mirror panes/nav correctly; never hard-code left/right.
- **Checklist:** [ ] targets · [ ] reader · [ ] text scale · [ ] keyboard-only · [ ] RTL · [ ] reduce motion/transparency.

## 10. Performance Rules

- Smooth resize (60 fps) — cheap relayout, debounce heavy assets.
- No cognitive overload: each pane has **one role**; ≤ 3 columns.
- No deep hierarchies; no tangled navigation on window changes.
- No jank from many shadow/blur layers.
- Load content per pane (never block the whole app for one pane).

## 11. Senior Review Checklist

- [ ] Works well from **Compact → XL** and every window aspect ratio.
- [ ] Navigation changes form correctly per breakpoint; preserves selection/scroll.
- [ ] One role per pane; placeholder when a pane is empty.
- [ ] Keyboard-only + pointer + stylus all operable.
- [ ] Menus/items are **never hidden** by context (dim instead of hide).
- [ ] No letterboxing/groundless orientation lock.
- [ ] Empty/Loading/Error present in every pane.
- [ ] RTL + large text scale + reduce motion.

## 12. Failure Modes

| Mistake | Why it's wrong |
|---|---|
| Upscaled phone UI | Wastes space, lines too long |
| Hard-coded "tablet" sizes | Windows change continuously (split/multi-window) |
| Bottom bar on wide screens | Poor reachability, wastes edges |
| Hover as the only way | Poor a11y, touch/keyboard can't do it |
| Hiding menu items by context | Breaks spatial memory |
| Resetting on pane-count change | Loses context |
| No multi-instance support | Users open 2 windows ⇒ state breaks |
| Dense desktop-style tables | Text breaks at large text scale |

## 13. Design System Rules

| Area | Rule |
|---|---|
| **Breakpoints** | Compact <600 · Medium 600–839 · Expanded 840–1199 · Large 1200–1599 · XL 1600+ (dp) |
| **Spacing** | 4/8 rhythm; wider margins than phone; pane padding 16–24 |
| **Pane** | 2 panes at ≥ Expanded; supporting pane beside (wide ~360 dp) or below |
| **Radius/Material** | Concentric; material for bars/panels; no heavy shadows |
| **Motion** | 150–300 ms; smooth collapse/expand; respect Reduce Motion |
| **Color** | Semantic; first-class dark mode; contrast passes |
| **Adaptivity** | Every layout defined by **breakpoint**, not by device |

## 14. AI Decision Framework

```
IF tablet / large screen
THEN
  Layout    = breakpoint + pane; NEVER hard-code sizes
  IA        = list-detail / supporting pane / feed / rail
  Nav       = bar (compact) → rail (medium) → drawer/rail (expanded)
  Input     = touch + pointer (predictive hover) + keyboard + stylus
  Priorities= 1) Content  2) Actions  3) Horizontal navigation
  Required  = resize OK · keep selection/scroll · placeholder per pane · keyboard-only
  Avoid     = upscaled phone · hover-only · hidden menu items · letterbox · bottom bar on wide screens

IF window ≥ Expanded                  THEN 2 panes (list + detail)
IF secondary content exists           THEN supporting pane (beside when wide, below/bottom sheet when narrow)
IF pane is empty                      THEN guiding placeholder
IF user has a keyboard                THEN standard shortcuts + menu + Tab focus
IF stylus present                     THEN hover preview + pressure/azimuth; double-tap that's easy to undo
IF item only has hover/context menu   THEN ADD a visible button/menu
IF pane count changes                 THEN keep selection + scroll, return to correct view
```

**Sources:** `research/02-ipad/`, `research/07-mobile-ux/` · details: [EVIDENCE.md](references/EVIDENCE.md).
