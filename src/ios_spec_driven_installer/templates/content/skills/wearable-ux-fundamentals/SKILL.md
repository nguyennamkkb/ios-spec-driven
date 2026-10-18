---
name: wearable-ux-fundamentals
description: "Platform-agnostic wearable/smartwatch UX fundamentals for product designers and AI agents: glanceability, one-to-two-task focus, micro-interactions, haptics, wrist ergonomics, complications/tiles as entry points, offline and battery constraints, and phone↔watch continuity. Use when designing, auditing, or reviewing a watch app, complication/tile, watch notification, or wearable interaction flow. Complements apple-design-watch and mobile-ux-fundamentals."
compatibility: "Self-contained. No network or runtime access required."
metadata:
  author: "apple-ui-lab"
  version: "1.0"
  platform: "Cross-platform wearable (watchOS / Wear OS)"
  updated: "2026-09-25"
  sources: "research/03-watchos/ + research/07-mobile-ux/"
---

# Wearable UX Fundamentals — Senior Skill

> **References:** [GLANCEABILITY](references/GLANCEABILITY.md) · [MICRO-INTERACTION](references/MICRO-INTERACTION.md) · [EVIDENCE](references/EVIDENCE.md)
> Shared foundation; Apple-specific: skill `apple-design-watch`.

## 1. Platform Mindset

- The watch is a **body-worn** device, **glanced at in 1–3 seconds**, often while hands are busy.
- Context: walking, exercising, meetings, cooking; outdoors; **frequently hands-free**; sometimes **offline**.
- Goal: **glanceable interaction** — information first, action second, exit immediately.
- Root constraints: very small (rounded) screen, tight battery/runtime budgets, no keyboard, poor text entry.
- Consequences: **1 screen = 1 idea**; ≤ 2 levels; minimal text; **haptics** as a primary channel; design for **offline**.

## 2. Design Principles

| DO | DON'T | BECAUSE |
|---|---|---|
| Focus on **1–2 tasks** | Shrink a phone app down | Arm fatigue, can't glance |
| Finish in **seconds** | Multi-step forms/wizards | Interactions are extremely short |
| **≤ 2 levels** of navigation; prefer inline | Deep trees | Users can't find their way back |
| Large type, **little text**, short labels | Paragraphs, dense tables | Skim-reading on a tiny screen |
| **Semantically correct haptics** | Gratuitous/continuous vibration | Destroys signal value |
| Gesture/crown input **with touch alternatives** | A single mandatory input method | A11y & differing abilities |
| **Contextual** content (time/place/activity) | Static content | The watch is always on the person |
| Design **offline-first** | Assume always online | Hiking/sailing trips |
| Start from **complications/tiles** | Force users to open the app then search | The watch face is the home screen |

**Golden rule:** *If describing a watch screen takes more than one sentence, it is too complex.*

## 3. Information Architecture

| Structure | Use when |
|---|---|
| **Complication / Tile** | 1 glanceable datum; primary entry point |
| **Notification** | Out-of-app updates, quick actions |
| **Vertical page / scroll** | A few short blocks, vertical scroll |
| **Hierarchy ≤ 2 levels** | Short details |
| **Modal/full-screen** | Short, focused task |

No phone-style tab bar; navigation = **surface → app → ≤ 2 levels**.

## 4. Layout Rules

- **One scroll direction** (vertical) — avoid mixing vertical + horizontal (except media).
- **Show the time** at the top of the app (never inside dialogs/pickers).
- **Primary action on top/floating** for visibility; **entry points get icon + label**.
- **Labels ≤ 3 words**; secondary text at least ~**11 pt**.
- **Bezel safe area**: keep text/glyphs away from curved edges.
- **Always-On/dim:** keep primary content, dim secondary content, avoid distracting changes.
- **Scrollbar/position indicator** when the whole screen scrolls (Wear) — helps orientation.

## 5. Component Library

| Component | Purpose | Notes |
|---|---|---|
| **Complication/Tile** | Glanceable data | 1 idea; support every family/tile size; tinted |
| **Notification** | Updates + actions | short look → long look; selective alerts |
| **List (short)** | Quick selection | ≤ 5–7 items; clear grouping |
| **Gauge/Ring** | Progress/data | Closed = ratio; open + range = interval |
| **Button** | Action | ≤ 2–3 controls/row; large enough targets |
| **Crown/Rotary** | Scroll/adjust | With haptics + touch alternative |
| **Haptics** | Feedback | Right type, right moment |
| **Empty/Loading/Error** | States | Short, with an exit, with an offline variant |

## 6. Screen Inventory

Surface (complication/tile) · App home · List/picker · Detail · Active session (workout/timer) ·
Notification · Settings (thin) · Permission · Offline/Empty/Error.

## 7. UX Patterns

Glance · Notify · Quick-action · Track · Timer · Remote · Confirm · Suggest (relevance).

## 8. Interaction Model

| Input | Rule |
|---|---|
| **Touch** | Targets ≥ 44 pt (Wear: ~48 dp); avoid curved edges |
| **Crown/Rotary** | Primary axis for scrolling/adjusting; light haptic at detents; **always provide a touch alternative** |
| **Secondary button (Action/Side)** | Core function; label ≤ 3 words |
| **Gestures** | System gestures only; never invent hidden gestures |
| **Voice** | Dictation/Siri instead of keyboard |
| **Haptics** | Primary feedback channel; distinct vibration types per meaning |
| **Keyboard** | Avoid; if forced ⇒ dictation/Scribble |

## 9. Accessibility

- **VoiceOver/screen reader:** every element has a label/value; complications read their value aloud.
- Large **text scaling** ⇒ reduce content volume, never clip text.
- **Contrast** passes; **never color alone** to convey information.
- **Reduce Motion/Transparency**; Always-On stays non-distracting.
- **Haptics** as a supplement, never the only channel.
- **Checklist:** [ ] label · [ ] text scale · [ ] contrast · [ ] reduce motion ·
  [ ] no crown required · [ ] every action has an alternative.

## 10. Performance Rules

- **Battery & runtime:** light background work; never hold sessions open idly; respect the watchdog.
- **Update budget:** widgets/complications ~15–20 minutes while in use; Live Activities have their own budget.
- **No jank** with realtime data (workouts).
- **No cognitive overload:** 1 screen = 1 idea; ≤ 3 lines.
- **No deep hierarchy**; **no heavy animation**.
- **First launch/offline:** content immediately; the rest loads in the background; offline state is explicit.

## 11. Senior Review Checklist

- [ ] Screen understood in **≤ 3 seconds**.
- [ ] From surface to action in **≤ 2 steps**; always escapable.
- [ ] 1–2 tasks; no forms/keyboards.
- [ ] Semantically correct haptics; with a visual representation.
- [ ] All screen sizes & multiple device generations.
- [ ] Always-On dims correctly.
- [ ] Offline has content; loading/empty/error states are short, with an exit.
- [ ] Contextual content (time/place/activity).
- [ ] A11y: labels, text scale, contrast, no crown required.

## 12. Failure Modes

| Mistake | Why it fails |
|---|---|
| Porting a phone app to the watch | Can't glance, arm fatigue |
| Forms/text entry/keyboards | The watch is not an input device |
| Deep navigation | Users give up |
| Dense content, long text | Can't be read in time |
| Meaningless haptics | Annoying, signal loss |
| Depending on crown/rotary | Unusable with a11y needs |
| Assuming connectivity | Blank screens/hung spinners outside coverage |
| Not using surfaces (complications/tiles) | Loses the primary entry point |
| Continuous updates | Drains battery, exceeds budgets |

## 13. Design System Rules

| Category | Rule |
|---|---|
| **Typography** | Large type; secondary text ≥ 11 pt; labels ≤ 3 words |
| **Spacing** | 4/8 rhythm; 2–3 controls/row; generous spacing |
| **Target** | ≥ 44 pt (Apple) / ~48 dp (Wear) |
| **Shape** | Respect the round screen + bezel |
| **Elevation** | Almost no shadows; contrast + material |
| **Motion** | Very short; respect Reduce Motion |
| **Color** | Semantic; legible in dim/tinted; never color alone |
| **Adaptivity** | All screen sizes (40–49 mm / many generations) |

## 14. AI Decision Framework

```
IF wearable
THEN
  Goal      = glanceable interaction (1–3 seconds)
  Layout    = 1 idea/screen; large type; 1 scroll direction; ≤ 3 lines
  Nav       = surface → app → ≤ 2 levels
  Priority  = 1) Information  2) Action  3) Exit
  Input     = touch + crown/rotary (+touch alternative) + dictation + haptics
  Required  = offline OK · meaningful haptics · correct dim/Always-On · all screen sizes
  Avoid     = forms · keyboards · multi-step flows · dense text · deep navigation

IF task needs heavy text entry   THEN push to phone (or minimal dictation)
IF long session (workout)        THEN metrics + dim + clear ending
IF glanceable info needed        THEN surface (complication/tile), don't open app
IF context matters               THEN relevance (time/place/activity)
IF quick action wanted           THEN 1 tap on surface/notification + haptics
IF flow > 2 steps                THEN shorten or move to phone
```

**Sources:** `research/03-watchos/`, `research/07-mobile-ux/` · [EVIDENCE.md](references/EVIDENCE.md).
