# Evidence & sources — widget-ux-fundamentals

Accessed 2026-09-25. Notes: `research/04-widget/notes/web-widget-glanceable.md`,
`research/04-widget/transcripts/` (5 lectures from 2025–2026), `research/03-watchos/`.

## Apple
- **HIG Widgets / Live Activities / Controls / Snippets:** 1 idea; type ≥ 11 pt; 16 pt margin (min 11);
  tinted; placeholder; hide sensitive data.
- **WWDC25 278 — What's new in widgets:** interactive widgets, controls, Smart Stack on watchOS,
  `widgetAccentedRenderingMode`, push updates.
- **WWDC25 334 — watchOS 26:** controls (Control Center/Smart Stack/Action button), configurable widgets,
  RelevanceKit, relevant widgets, APNs push.
- **WWDC26 277 — WidgetKit foundations / 223 — Live Activities essentials** (API sources).
- **WWDC24 10098 — Design Live Activities for Apple Watch:** suggested widgets, interactive widgets,
  designing Live Activities for watch.
- Figures: Live Activity margin on Lock Screen 14 pt; Dynamic Island radius 44 pt; custom views ≤ 400 pt;
  widget templates 75–125%; watch-face budget ~15–20 minutes.

## Android / Material
- **Widgets on Android (design):** 1 primary use case; no scrolling; responsive to size;
  color tokens + dynamic color; light/dark; system corner radius; type scale with 5 roles;
  widget picker quality.
- **App Widget Design Guidelines:** cell grid; 1 cell ≈ 40 dp; n cells ≈ 70n−30 dp; cautious `minWidth/minHeight`;
  `minResize`; nine-patch/radius.
- **App widgets overview:** responsive + exact-size layouts; no restricted gestures; resize mode.

## General principles
- Never communicate with color alone; WCAG contrast (text 4.5:1, UI 3:1) — see `mobile-ux-fundamentals`.
