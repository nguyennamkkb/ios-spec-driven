# Input & ergonomics on tablets

> Sources: Apple (new pointer, Pencil, keyboard, menu bar), Material large screens, WCAG 2.5.x.

## 1. Why tablets differ from phones

- Tablets are typically **held on both sides** or **resting on a desk** ⇒ reachability is **different** from phones (not the screen bottom).
- Users may use **several inputs at once**: fingers + mouse/trackpad + keyboard + stylus.

## 2. Pointer

- Cursor is **precise 1:1**, with **no magnetize/rubber-band** (Apple iPadOS 26).
- **Hover is for prediction only** — shape changes by context (link, resize, drop, text…).
- **Highlight** changes per control (e.g. liquid-glass platter) to show which button is about to be pressed.
- ⚠️ **Never use hover as the only way** to reveal functionality.

## 3. Keyboard

- **Full keyboard access:** Tab reaches every element; visible focus ring.
- **Standard shortcuts** + an equivalent **menu** for every primary action.
- Menus (menu bar): ordered by **frequency**, grouped, with submenus; **never hide items** (dim when unavailable).
- The on-screen keyboard **must not cover** the field being edited.

## 4. Stylus

- **Instant strokes**, no lag; supports **pressure** (width/weight), **azimuth** (direction), **altitude** (angle).
- **Hover preview** to preview (never activates).
- **Double-tap** for an action that's **easy to undo**.
- Handwriting (Scribble) for input; every stylus action has a finger/keyboard alternative.

## 5. Drag & drop

- Allow dragging **between apps**; clear drop zones; spring-loading to open.
- **Always an alternative:** "Move to…" menu, arrow buttons, multi-select + batch actions (WCAG 2.5.7).

## 6. Ergonomics & a11y

- **Targets** ≥ 44×44 pt / 48 dp — including table cells and sidebar items.
- Large **text scaling** ⇒ tables/columns re-lay out.
- **RTL** mirrors panes/nav correctly.
- **Reduce Motion/Transparency** is respected (bars stay legible).

## 7. Checklist

- [ ] Hover is not required for any function.
- [ ] Everything is operable by keyboard; shortcuts + menus exist.
- [ ] Stylus: pressure/azimuth/altitude/hover/double-tap; an alternative exists.
- [ ] Drag & drop has a non-drag alternative.
- [ ] Targets ≥ 44/48; large text scale doesn't break; RTL correct.
