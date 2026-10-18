# Adaptive layout for tablets / large screens

> Sources: Material 3 adaptive design + canonical layouts; Apple iPad windowing/split view.

## 1. Breakpoints & panes

| Breakpoint | dp | Panes |
|---|---|---|
| Compact | 0–599 | **1 pane** |
| Medium | 600–839 | 1 (recommended) or 2 |
| Expanded | 840–1199 | **2 panes** |
| Large | 1200–1599 | 2 |
| Extra-large | 1600+ | 2 |

- **Panes** are the layout unit: fixed / flexible / floating / semi-permanent.
- **Never lock a rigid layout** — it must flex *between* breakpoints.

## 2. Canonical layouts

| Layout | Structure | Notes |
|---|---|---|
| **Feed** | Flexible card grid | Large content volumes; cards may be featured |
| **List-detail** | 2 panes: list + detail | Compact ⇒ 1 pane (usually detail when a selection exists) |
| **Supporting pane** | Primary pane (~⅔) + secondary | Compact/Medium: secondary **below** (may be a bottom sheet); Expanded: **beside**, ~**360 dp** wide |

**Distinction:** *parent–child* ⇒ list-detail; *secondary only meaningful alongside primary* ⇒ supporting pane.

## 3. Adaptive strategies

- **Show & hide** — components appear/disappear based on space.
- **Levitate** — pane floats above content (task-focused: cart, form).
- **Reflow** — rearranges placement (column↔row, rail↔bar).

Pane relationships at large sizes: **co-planar** (side by side) · **floating** (above) · **docked** (edge-anchored).

## 4. Switching single ↔ two-pane

- When there is room ⇒ show **both panes**; selection is kept.
- Back to single pane: usually show **detail** (with an app bar) — unless the product is multi-select, then keep the **list** with its selection.
- **Consistency:** if it was list before, return to list.
- Keep the detail's **scroll position** when switching items; keep read/unread state.

## 5. Navigation by space

| Space | Nav |
|---|---|
| Compact | Bottom navigation bar |
| Medium | **Navigation rail** |
| Expanded | Expanded rail / **drawer** |

Rail is good for reachability (large devices held on both sides, not at the bottom).

## 6. Checklist

- [ ] Layout by breakpoint + pane, not by device.
- [ ] Correct canonical layout chosen.
- [ ] Keep selection/scroll when pane count changes; return to the correct view.
- [ ] Nav changes form per breakpoint.
- [ ] No letterboxing; multi-window supported; no groundless orientation lock.
