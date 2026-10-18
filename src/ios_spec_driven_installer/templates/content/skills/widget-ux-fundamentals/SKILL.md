---
name: widget-ux-fundamentals
description: "Platform-agnostic glanceable-surface UX fundamentals for product designers and AI agents: choosing between widget, live activity, control, complication and notification; freshness strategies (timeline, push, relevance); sizing, legibility, tinted/dynamic color, margins; and the limits of interaction outside the app. Use when designing, auditing, or reviewing a widget, Live Activity, complication, tile, control, or any at-a-glance surface. Complements apple-design-widget, apple-design-watch and mobile-ux-fundamentals."
compatibility: "Self-contained. No network or runtime access required."
metadata:
  author: "apple-ui-lab"
  version: "1.0"
  platform: "Cross-platform glanceable surfaces"
  updated: "2026-09-25"
  sources: "research/04-widget/ + research/03-watchos/ + research/07-mobile-ux/"
---

# Widget / Glanceable Surfaces — Senior Skill

> **References:** [SURFACE-SELECTION](references/SURFACE-SELECTION.md) · [FRESHNESS-AND-LEGIBILITY](references/FRESHNESS-AND-LEGIBILITY.md) · [EVIDENCE](references/EVIDENCE.md)
> Apple-specific (WidgetKit/ActivityKit API): skill `apple-design-widget`.

## 1. Platform Mindset

- Glanceable surfaces live **outside the app**: Home Screen, Lock Screen, watch face, Control Center, StandBy.
- Users **glance**, they don't linger; no scrolling, no text input.
- Goal: **one valuable piece of information + a path into action**; not a "mini app".
- Root constraints: small space, **budgeted** updates, limited interaction, data may be **stale**.
- Consequence: **1 surface = 1 idea**; large type; timely updates; **deep link to the right screen**; tinted/theme-aware.

## 2. Design Principles

| DO | DON'T | BECAUSE |
|---|---|---|
| **One** primary use case per surface | Cram in multiple goals | Users only glance |
| Pick the **right surface type** (see §3) | Use a widget for work that needs action | Each type has a primary purpose |
| Large type, weight ≥ medium, ≥ 11 pt | Small/thin type | Readable in sunlight, at a glance |
| Update **at the right moment** (timeline/push/relevance) | Update continuously | Budget + battery |
| **Deep link** to the right screen | Open the app on a generic home | Loses context |
| Theme/tinted-aware; never color alone | Hard-code colors | Lock screen/tinted/dark mode |
| Hide sensitive data when locked | Show balances/private messages | Privacy |
| Simple actions via App Intent | Force opening the app for a toggle | Adds value in place |

**Golden rule:** *If a widget needs an explanation to be understood, it isn't finished.*

## 3. Information Architecture

| Surface | Primary purpose | Lifetime |
|---|---|---|
| **Widget / Tile** | **Information** by schedule/context | Persistent |
| **Live Activity** | **Progress** with start–end | Temporary |
| **Control** | **Action** in one tap | Persistent |
| **Complication** | 1 data point on the watch face | Persistent |
| **Notification** | Update/invitation to act | Temporary |

Selection details: [SURFACE-SELECTION.md](references/SURFACE-SELECTION.md).

## 4. Layout Rules

- **Size/family** determines how much information fits: small ⇒ 1 idea; larger ⇒ **add context along the axis**.
- **Margin:** 16 pt standard (Apple); 11 pt when grouping is needed; **concentric** with the corner radius; on Android use the **system corner radius**.
- **Type ≥ 11 pt**; hierarchy via size/weight; the primary value is **largest**.
- **No scrolling, no text input**; everything fits inside the frame.
- **Scaling:** design to survive **75%–125%** (Apple) / multiple cell sizes (Android, `minResize`).
- **Tint/dim:** readable when color is stripped; dim secondary content on Always-On.

## 5. Component Library

| Component | Purpose | Notes |
|---|---|---|
| **Widget layout** | 1 idea + primary value | Text/list/grid canonical (Android); family (Apple) |
| **Interactive button/toggle** | Simple action | App Intent; status feedback |
| **Gauge/Progress** | Progress | Determinate when known |
| **Relevance entries** | Multiple cards by context | watchOS RelevanceKit |
| **Live Activity view** | compact/minimal/expanded | Don't alert on every change |
| **Placeholder/Empty** | No data yet | Keep layout stable |

## 6. Screen Inventory

Home widget · Lock screen accessory · StandBy · Control Center · Smart Stack · Watch face ·
Live Activity (compact/expanded).

## 7. UX Patterns

Glance · Live-progress · Quick-toggle · Deep-link · Context-rotate (Smart Stack) · Selective alerting.

## 8. Interaction Model

| Input | Rule |
|---|---|
| **Tap** | Deep link to the right screen |
| **Button/toggle** | Simple, safe, easy-to-understand action |
| **Scroll** | ❌ none |
| **Keyboard/Voice** | ❌ inside widgets |
| **Focus (watchOS/macOS)** | Focus navigation for interactive elements |
| **A11y** | Every value has a label; state is announced |

## 9. Accessibility

- Every element has a label/value; **never color alone**.
- Type ≥ 11 pt; survives 75–125% scaling.
- Contrast holds in **tinted** and **Always-On dim**.
- Hide sensitive data when locked.
- **Checklist:** [ ] label · [ ] type ≥ 11 pt · [ ] tinted/dim · [ ] contrast ·
  [ ] never color alone · [ ] privacy · [ ] stable placeholder.

## 10. Performance Rules

- Respect the **update budget**; never update continuously.
- Avoid large/poorly compressed images; prefer text/vector.
- No heavy animation; no flashing.
- Never leave data **silently stale** — show timestamp/last-connected when needed.
- Live Activity: **end on time**, never leave an orphaned state.

## 11. Senior Review Checklist

- [ ] Understood in ≤ 1–2 seconds; 1 main idea.
- [ ] Right surface type chosen (information/progress/action).
- [ ] Timely updates + stale/placeholder state.
- [ ] Readable in tinted/dark/Always-On; never color alone.
- [ ] Type ≥ 11 pt; standard concentric margins; survives 75–125%.
- [ ] Deep link to the right screen; simple actions with feedback.
- [ ] Private when locked; reasonable budget.
- [ ] Every family/size checked.

## 12. Failure Modes

| Mistake | Why it fails |
|---|---|
| Widget as a mini app | No scroll/input ⇒ useless |
| Small type (< 11 pt) | Unreadable in sunlight |
| Cramming in many metrics | Can't be glanced |
| Updating continuously | Exceeds budget, drains battery |
| Showing sensitive data when locked | Privacy leak |
| Tap opens the app on a generic home | Extra step, loses context |
| Live Activity for static content | Wrong purpose, creates noise |
| Not testing tinted/dim | Broken color on lock/dim |
| No placeholder | Layout jumps when data arrives |
| Wrong surface chosen | Using a widget for action, a control for information |

## 13. Design System Rules

| Category | Rule |
|---|---|
| **Typography** | ≥ 11 pt; weight ≥ medium for primary information; hierarchy via size/weight |
| **Spacing** | 16 pt margin (min 11); concentric; padding inside the frame |
| **Radius** | Per system (corner radius); content fits concentrically |
| **Elevation** | No shadow; system contrast/material |
| **Motion** | Minimal; no flashing |
| **Color** | Token/dynamic color; light/dark/tinted; never color alone |
| **Adaptivity** | Survives 75–125% scaling / multiple cell sizes; no scrolling |

## 14. AI Decision Framework

```
IF glanceable surface
THEN
  Goal      = 1 idea + deep link (or 1 action)
  Type      = widget (information) / live activity (start–end) / control (action) / complication
  Layout    = type ≥11pt; 16pt concentric margin; no scrolling; survives 75–125%
  Update    = timeline / push / relevance — respect budget
  Priority  = 1) Information  2) Quick action  3) Open app
  Required  = tinted/dim OK · hide sensitive data · stable placeholder · all sizes
  Avoid     = scrolling · text input · small type · multiple goals · continuous updates

IF content is "in progress"      THEN Live Activity, clear ending, selective alerts
IF simple action (on/off)        THEN Control/App Intent, don't open the app
IF more than 1 goal needed       THEN split surfaces or use relevant widgets (multiple cards)
IF data changes instantly        THEN push (APNs / watch connectivity)
IF data is contextual            THEN relevance (time/place/activity)
IF data is private               THEN hide when locked/dimmed
IF content needs long reading    THEN open the app — surfaces are for glancing only
```

**Sources:** `research/04-widget/`, `research/03-watchos/`, `research/07-mobile-ux/` · [EVIDENCE.md](references/EVIDENCE.md).
