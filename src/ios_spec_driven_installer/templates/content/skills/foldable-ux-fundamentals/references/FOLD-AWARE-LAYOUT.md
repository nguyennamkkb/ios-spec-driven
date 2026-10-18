# Fold-aware layout

> Sources: Android foldables (WindowManager/FoldingFeature), Apple iPhone Duo (reserved regions,
> arrangement, displacement).

## 1. Principles

- **Size-class-first:** decide layout from **available space**, not from device/posture names.
- **No fixed widths**; use margins + safe area; **single source of state**.
- **Displacement** (instead of redrawing): adjust the *frame* of existing elements to avoid the fold region.

## 2. Fold regions (fold/hinge)

| Type | Behavior |
|---|---|
| **Occlusion** (camera, cutout) | Only **obscures** a small region |
| **Division** (fold crease) | **Splits** the space into multiple usable regions |

- Read the region's **active/inactive** state (the crease is inactive when opened flat, width = 0) — use even inactive state for
  structural decisions (e.g. an **even column count** when a division region exists).
- Keep critical content/controls **clear of the fold**; scrollable content **may** span across it.

## 3. Displacement patterns

- Self-adapting elements → **move alone**; related elements → **move together** (preserve relationships).
- **Don't** displace scrollable content (articles/feeds/lists/documents).
- Book fold → alerts/menus gather on the **trailing half** (near where the user continues on the outer display).
- Tabletop → **top** = distant-viewed content; **bottom** = touch controls (the stable surface).
- Context priority: a focused search field stays **above the keyboard**, only its width/position changes.
- The system usually handles it: alerts, context menus, sheets, action sheets, menus, popovers; buttons/menus/toolbars
  may be "nudged" off the crease.

## 4. Region-based layouts

- **Split/2 pane:** when a crease is present → rebalance panes (e.g. 50/50) so both stay legible.
- **Grid:** keep outer margins, **widen spacing around the crease**; each cell stays in its own region; even column count.
- **Media:** reframe to the display ratio; tabletop ⇒ top half; never crop the subject.
- **Nav:** folded → bar; flat → rail/drawer.

## 5. Reference sizes (iPhone Duo)
- Inner display **669 × 951 pt** (1878 × 2670 px @3x); outer display **466 × 678 pt** (1398 × 2034 px @3x).
- The inner display is typically used in **landscape** (a wide slab); the outer display is **wider–shorter** than a regular iPhone.

## 6. Checklist

- [ ] Crease avoided for critical content/controls; scrolling content exempt.
- [ ] Read active/inactive regions; even column count when divided.
- [ ] Correct displacement scope; no displacement of scrollable content.
- [ ] Tabletop: controls on the bottom half; book: split left/right.
- [ ] Split panes rebalanced around the crease; nav changes form with width.
- [ ] Media reframed to ratio; subject never cropped.
