---
spec: 04-wireframes/WF-SCR-24-pixels-widget
version: 0.3
status: approved
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-24-pixels-widget@0.5
updated: 2026-10-23
---

# WF-SCR-24 · Wireframe Pixels widget
Trace: SCR-24, DD-01, DD-03, DD-06, DD-07
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-24` wins (Figma is the source of truth).

## References

- Screen: SCR-24 — keep the month of day colours visible on the Home Screen and Lock Screen, with today's slot open and one tap to check in
- Surface: widget (from the screen file)
- Families carried by this widget: systemSmall, systemMedium, systemLarge, accessoryRectangular, accessoryInline
- Governing principles: DD-01 (one accent per filled day, one ring on today) · DD-03 (the counts line states the days per level, so the field is never a chart without numbers) · DD-06 (every level has a word; an empty day is absence, never Heavy) · DD-07 (no streak, no points, no pressure — the widget only shows what happened)
- Target overrides in §7 of the direction: DD-02 is overridden — one reading per widget · DD-05 is overridden — the widget's own container is the only surface
- Option chosen in step 3: A — the days as coloured cells with the empty cells visible, rather than a heatmap with a neutral tint

## Layout regions

Each region below belongs to one family. A block is placed once per family; where a family cannot carry it, the reason is written on the line.

### R1 · The field of days (systemSmall)
- Blocks: SCR-24.B01, SCR-24.B04
- Priority: primary — the small family holds the record itself: the days of the month as cells, with today ringed
- Surface: L0 none — the widget's own container is the only surface on this target (DD-05 is overridden)
- Relation: R2 sits under R1 with the single number; the field keeps every cell, including the empty ones, so the month reads whole
- The month is what this family shows: there is no period control and no second period, so every cell belongs to the current month
- Principle: DD-06

### R2 · The counts (systemSmall)
- Blocks: SCR-24.B03
- Priority: secondary — at this size only the count of days recorded survives, and it rides under the field
- Surface: L0 none — a line on the widget's ground, not a card
- Relation: R2 states the number that R1 shows, so the field is never a chart without a number (DD-03)
- Principle: DD-03

### R3 · The field of days (systemMedium)
- Blocks: SCR-24.B01, SCR-24.B04
- Priority: primary — the medium family keeps the month as a field of cells with today ringed
- Surface: L0 none — the widget's own container is the only surface on this target
- Relation: R3 reads as R1 with the weeks separated; R4 states the days per level underneath, and the month is fixed, so no control sits between them
- Principle: DD-06

### R4 · The counts (systemMedium)
- Blocks: SCR-24.B03
- Priority: secondary — it explains the field, it does not compete with it
- Surface: L0 none — a line on the widget's ground
- Relation: R4 names each level in the PRD §8 order with its count, so no day cell is left to be read as a level on its own (DD-06)
- Principle: DD-03

### R6 · The field of days (systemLarge)
- Blocks: SCR-24.B01, SCR-24.B04
- Priority: primary — the large family holds the month as one field, with the day letters over it
- Surface: L0 none — the widget's own container is the only surface on this target
- Relation: R6 keeps the same reading as R3 and adds the day letters; R7 sits under it, and nothing else follows, because the widget carries the month and no other period
- Principle: DD-06

### R7 · The counts (systemLarge)
- Blocks: SCR-24.B03
- Priority: secondary — it explains the field beneath it
- Surface: L0 none — a line on the widget's ground
- Relation: R7 states the days per level for the month that R6 draws
- Principle: DD-03

### R9 · The field of days (accessoryRectangular)
- Blocks: SCR-24.B01, SCR-24.B04
- Priority: primary — the rectangular Lock Screen accessory carries the days of the week as one row of cells
- Surface: L0 none — a Lock Screen accessory is rendered in the system tint
- Relation: R9 is the field reduced to one row; R10 states the count under it
- Not shown in accessoryRectangular: no period control exists anywhere in the widget — the Home Screen families carry the month and this accessory carries the week, both fixed
- Principle: DD-06

### R10 · The counts (accessoryRectangular)
- Blocks: SCR-24.B03
- Priority: secondary — one line naming how many days are recorded
- Surface: L0 none — a line in the system tint
- Relation: R10 states the number that R9 shows; the level names do not fit here, so only the count is stated
- Principle: DD-03

### R11 · One line (accessoryInline)
- Blocks: SCR-24.B03
- Priority: primary — the inline accessory is a single line of text, so the count is the whole reading
- Surface: L0 none — a Lock Screen accessory is rendered in the system tint
- Relation: the line states how many days are recorded and carries the tap that opens the check-in
- Not shown in accessoryInline: SCR-24.B01 — one line of text cannot hold a grid of days; the field belongs to the rectangular accessory and the Home Screen families
- Not shown in accessoryInline: SCR-24.B04 — there is no cell to tap; the line's own tap opens the check-in, which is named in Interactions
- Principle: DD-03

## Content slots

- **day-cell** · mark · source: one day of the month, coloured by the mean of that day's entries — the accessoryRectangular draws the seven days of the week instead · one cell per day; a cell with no entry stays empty and today's cell carries the ring · overflow: a cell is never dropped to make room — the field's shape stays whole
- **today-ring** · mark · source: the current day · one ring on today's cell, in the single accent (TOK-07) · overflow: never truncated; it is the last thing dropped when a cell is too small to carry it
- **counts-line** · text · source: the days per level, in the PRD §8 order · one line, "Steady 11 · Light 6" · type TOK-31 · color TOK-05 · overflow: the level names are dropped one at a time from the end of the line; the count itself is never shortened
- **days-recorded** · count · source: the days with at least one entry · one number with a smaller unit, from 0 to the length of the month · type TOK-58 · color TOK-04 · overflow: never truncated
- **last-update** · time · source: the last refresh of the field · one time value, shown when the month is the current one · type TOK-31 · color TOK-05 · overflow: never truncated

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| day-cell (R1, R3, R6, R9) | tap | opens SCR-10 in S-default with the mood question ready, carrying today's date so a day cannot be mis-attributed | none | the field is the record, and one tap from it starts today's check-in (F-20) |
| a recorded day cell (R3, R6, R9) | tap | opens SCR-17 in S-default for that day | none | a day the user reaches for is a day they want to read; an empty cell has no tap target |
| counts-line (R2, R4, R7, R10, R11) | tap | nothing — it is a reading, not a control | none | the numbers explain the field and do not open anything (DD-03) |

## States

### WF-SCR-24.S-default · The record is in view
- The field shows the month, every day cell visible, today's cell ringed, and the counts line naming the days per level
- The last update time is shown when the month on screen is the current one, so a stale field is visible as stale
- The field is refreshed after a save, a watch merge and the day's rollover — never on a timer (NFR-07)

### WF-SCR-24.S-empty · No entries yet
- The counts line says "0 days recorded" and the field is all empty cells
- The cells stay visible so the field is not blank, and today's cell still carries its ring
- The month of `SCR-12` behaves the same way here: empty days are absence, never Heavy (PRD §8)

### WF-SCR-24.S-placeholder · Before the app has been opened
- In the widget gallery and before the first launch, the field keeps the shape of an empty month — the cells are visible and empty — and the counts line is redacted in TOK-59
- No invented month is drawn: the placeholder states what will appear there
- The month's name keeps its shape, so the gallery shows the widget's structure and no reading

### WF-SCR-24.S-error · The store cannot be read
- The widget falls back to the placeholder state and states that the app must be opened once
- It never shows a wrong value and never shows a partially filled field as if it were the truth

## Adaptivity

- Tinted rendering on the Lock Screen: the day marks collapse to one accent and today's ring uses the same accent; the counts line still names each level in words, so the levels survive the loss of colour (DD-06)
- Accented rendering on the Home Screen: each filled day keeps its blended mood colour (TOK-14 to TOK-17) and today's ring is TOK-07; empty cells carry no colour at all
- Always-On and luminance-reduced display: the Lock Screen accessories dim with the system; today's ring and the counts line stay legible, and the field's cell grid never loses its shape
- Smallest family: the small family keeps a matrix of the month's days and one number; the inline accessory keeps only "16 days recorded", because one line of text cannot hold a grid
- Largest Dynamic Type: the counts line wraps to two lines before any level name is shortened; the month's name stays whole and the cell grid keeps its shape rather than growing into the text
- VoiceOver: reading order R1 → R2, R3 → R4, R6 → R7, R9 → R10, then R11 alone; the widget announces the month, the days per level and that today is ringed; an empty cell is announced as "no entry" and a day is never announced as a level

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One accent per filled day and one ring on today; nothing else in the widget takes colour, and nothing in the widget is a control except the day cells themselves |
| DD-03 | The counts line states the days per level and is never absent from a family that shows the field, so the field is never a chart without numbers |
| DD-06 | Every level has a word in the counts line; an empty day is an empty cell and is announced as "no entry", never as Heavy |
| DD-07 | No streak, no points, no count of days in a row; the widget only shows what happened and never reacts to it |

- Anti-goals respected: one accent family plus the four mood colours on the day cells only — no other hue and no per-metric colour · one ring, not a second filled block · no gradient and no glow · no card inside the widget, so no nested cards and no card holding a single label · two type families at most (TOK-58 with TOK-31 as its unit) · the field never appears without the numbers that explain it · no orange text below large size.
- Signature motifs used: the mood colour field with blended day means (the field in every family) · today ringed (the today ring) · the number with a smaller unit (the count of days recorded).
- Vocabulary: PRD §8 words only — the four mood words in the counts line (Heavy, Unsettled, Steady, Light), "no entry" for an empty day.
- Anti-slop scan (style vocabulary section 5): none found — no card soup, no decorative icon, no gradient, no centred-everything, no token explosion; the widget is one field and one number.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the field keeps its shape in every family, and every tap target states where it leads.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-24 and to DD-01, DD-03, DD-06, DD-07
- ✅ Every SCR-24.Bxx block sits in exactly one region within each family — B01 and B04 in the field regions, B03 in the counts regions, and B01 and B04 marked "not shown" in the families that cannot carry them, each with a reason
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ One region group per supported family: systemSmall, systemMedium, systemLarge, accessoryRectangular, accessoryInline
- ✅ Slots sized to real data at the smallest family, with what is dropped first and what is never truncated
- ✅ WF-SCR-24.S-placeholder present: the redacted slots and the slots that keep their shape are named
- ✅ Every tap target names its deep-link intent and the state it lands in
- ✅ Adaptivity covers tinted and accented rendering, always-on, the smallest family, the largest Dynamic Type and VoiceOver
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Pixels widget · board (Retro Dark) | — (board of sub-states) | one board; three sizes plus two Lock Screen families, nine regions |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-24, SCR-24.B01…B04 |
| 0.2 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-24 supersede conflicting slots | WF-SCR-24 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-24 |
| 0.3 | 2026-10-23 | CR-13 review pass 2: the range regions and interaction are removed (the month is fixed), and the year leaves the large family | WF-SCR-24, SCR-24.B01 |
