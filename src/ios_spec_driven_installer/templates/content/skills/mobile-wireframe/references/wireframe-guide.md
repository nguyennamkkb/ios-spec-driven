# Semantic wireframe guide

## 1. What a semantic wireframe is

A description good enough that three different drawing agents produce three layouts that **differ in form but agree on priority, content and behaviour**. If all three come out identical, the wireframe drew too much for them. If the three disagree on what matters most, the wireframe was too vague.

## 2. Forbidden list

The script reports these as `[wireframe-forbidden]` errors with the labels in brackets.

| Forbidden | Why | Use instead |
|---|---|---|
| ASCII art, frames of `+---+`, box-drawing characters, `[ Button ]` (`ASCII frame`, `box-drawing character`) | Gets copied literally, locks the layout | Named region + priority + relation |
| Coordinates, `x: 16`, `frame(width: 120)` (`coordinate`, `numeric size`) | Depends on screen size | Relations: "always visible without scrolling", "takes most of the space when empty" |
| px, dp, numeric sizes (`px size`) | Belongs to tokens | `TOK-xx` spacing / radius |
| Color codes `#A1B2C3`, `rgb()` (`hex color`, `rgb color`) | Belongs to tokens | `TOK-xx` semantic color |
| Font names, numeric type sizes | Belongs to `text-scaling` + tokens | `TOK-xx` typography |
| "Like app X", "like Instagram" | Borrows a layout implicitly | Describe the concrete behaviour you want |
| Absolute positions when not needed: "top right corner" | Chooses the layout for the drawing agent | "secondary control, does not compete with R2" |

Justified exception: system conventions users already know on the selected platform (a sheet's close button, the navigation Back button, the tab bar, a widget family, an `ongoing-activity` presentation, the Digital Crown) may be named as **conventions**, because they are behaviour, not a self-chosen layout.

## 3. How to write a region

``markdown
### R2 · Log mood
- Blocks: SCR-02.B01
- Priority: primary — the main task, must be completable without scrolling at the default text size
- Relation: draws the most attention; R3 only appears once R2 has a value
- Principle: DD-01 (fewer taps beats more information)
``

Widget regions carry the family in the title (`### R1 · Today's mood (small)`); `ongoing-activity` regions carry the presentation (`### R1 · Timer (compact leading)`).

## 4. How to write a slot

``markdown
- **mood-level** · level picker control · source: user input · 5 levels, default unselected
  · label type TOK-11 · color by TOK-04…TOK-08 · overflow: not applicable
- **note** · free text · source: user input · 0–500 characters, usually 0–80
  · type TOK-12 · overflow: scrolls inside the region, never pushes R2 off screen
``

## 5. Good and bad examples

**Bad (blocked by the script and by review):** a code block with a box drawn from `+`, `-` and `|` characters, a question line with `[x]`, five circled numbers in a row, a `[ Save ]` button, and an annotation such as "color hex 6C8EBF, size 16 points". Every one of those fixes a layout or a value that belongs to the drawing step or to tokens.

**Good:**

> R1 · Context question — tertiary, one line, changes with the time of day (morning/evening), type TOK-10.
> R2 · Log mood — primary, holds SCR-02.B01; picking a level is enough to save (DD-01), no extra confirm step.
> R3 · Optional details — secondary, holds SCR-02.B02; expands only when the user wants it, never blocks saving.
> `screen-reader` order: R1 → R2 → R3; R2 reads the selected level as text, not only as color.

**Good (widget, small family):**

> R1 · Today's mood (small) — primary, holds SCR-09.B01; shows the last logged level as a word and its color TOK-05; the whole widget is the tap target and opens SCR-02 in `S-default` ready to log.
> S-placeholder: R1 keeps its shape with the level word redacted.

## 6. States

Each state is a sub-heading:

``markdown
### WF-SCR-04.S-empty · No data yet
- R2 is replaced by an invitation to log the first entry, leading to SCR-02
- No empty chart is shown (DD-03: never make the user feel they have "failed")
``

Write one state per row of the screen's `## States` table: a shared state from section 3.2 of the conventions, or a screen-specific state that table declares (`S-placeholder` is for widget placeholder / redacted content).
