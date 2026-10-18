# Evidence & sources — tablet-ux-fundamentals

Accessed 2026-09-25; full notes: `research/02-ipad/notes/web-tablet-adaptive.md`, `research/07-mobile-ux/notes/`.

## Adaptive layout
- **Material 3 — Adaptive design / canonical layouts:** breakpoints Compact 0–599 · Medium 600–839 ·
  Expanded 840–1199 · Large 1200–1599 · XL 1600+; panes (fixed/flexible/floating/semi-permanent);
  adaptive strategies *show & hide / levitate / reflow*; co-planar / floating / docked.
- **Material — List-detail:** 1 pane (compact) → 2 panes (medium/expanded); keep selection & scroll on change.
- **Material — Supporting pane:** primary ~⅔; secondary below (compact/medium, may be a bottom sheet) or beside
  (expanded, ~360 dp wide).
- **Android navigation:** bar (compact) → rail (medium+) → drawer; rail is good for reachability.

## Apple iPadOS
- **WWDC25 208 — Elevate the design of your iPad app:** new windowing, window controls on the leading edge,
  toolbar wraps window controls; additive windows (one window per document) + window names; new
  1:1 pointer, no magnetize, liquid-glass highlight; per-app **menu bar** (ordered by frequency,
  **never hide items**).
- **WWDC25 282 — Make your UIKit app more flexible:** scene life cycle (required after iOS 26);
  UISplitViewController (column resize, min/max/preferred, inspector); UITabBarController (tab↔sidebar);
  `UISceneSizeRestrictions`; asymmetric safe area; `isInteractivelyResizing`;
  `UIRequiresFullscreen` deprecated; no scale/letterbox with SDK 26.
- **WWDC24 10147 — tab & sidebar:** top tab bar (iPadOS 18+), tab↔sidebar morph, pinned search,
  customization (fixed/customizable/pinned), outline/filled icons.

## A11y & ergonomics
- **WCAG 2.2:** 2.5.8 target ≥ 24×24 px; 2.5.5 ≥ 44×44; 2.5.1/2.5.7 gesture/drag alternatives
  (see `mobile-ux-fundamentals`).
- **Hoober:** users are more precise near the screen center; they slow down at corners/edges.
