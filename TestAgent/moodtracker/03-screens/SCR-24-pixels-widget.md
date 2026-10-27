---
spec: 03-screens/SCR-24-pixels-widget
version: 0.7
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-24 · Pixels widget

Trace: F-20
Kind: main
Surface: widget
Status: active

## Goal

Keep the month of day colours visible on the Home Screen and Lock Screen, with today's slot open and one tap to check in.
Success metric: the month is readable in one glance; a tap opens the check-in in 1 step; the widget is never more than one day stale.
First Glance: the field of days, because the widget's job is to keep the record in view without opening the app.
Value contract: one idea per family — a field of days — and the empty slots stay empty rather than showing a level.

## Usage context

- Persona: PER-02 (the phone sits on the desk between meetings) and PER-03 (wants the record visible, not remembered)
- Moment and mood: glancing at the phone face-up; often while the phone is locked
- Comes from: the Home Screen or the Lock Screen
- Surface context: families systemSmall, systemMedium, systemLarge, accessoryRectangular, accessoryInline; the Lock Screen families must survive tinted mode, where the day marks become one accent

## Functional blocks

### SCR-24.B01 · The field of days
Trace: F-20
Status: active

- Function: show the month as day cells, each coloured by the mean of that day's entries.
- Data: the month's days in the Home Screen families, and the week as seven days in the accessoryRectangular; each cell carries the level's colour, today's cell is ringed, and a cell with no entry stays empty.
- Actions: none; the field is the glance.

### SCR-24.B02 · The range control
Trace: F-20
Status: deprecated

- Removed on 2026-10-23 (CR-13): the build draws the month only — no week, no year and no range control on the widget. The row stays so older references resolve; the configuration an instance may carry is the family size alone.

### SCR-24.B03 · The counts
Trace: F-16
Status: active

- Function: keep the levels readable without opening the app.
- Data: the days per level in the vocabulary's order ("Steady 11 · Light 6"), shown as one line; in the smallest family only the count of days recorded survives.
- Actions: none.

### SCR-24.B04 · The tap
Trace: F-20
Status: active

- Function: start the check-in from the widget, and open the day that was tapped.
- Data: the destination is `SCR-10` with the mood question ready; tapping a specific day opens `SCR-17` for that day.
- Actions: tap the field to check in, tap a day to open it.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b9_15 (G2) | A family set where a month is a grid of day cells and a week is seven labelled columns | A month as day cells at a legible size; a week as seven columns; a row title states what the field means | Four saturated hues that make the field unreadable | Partly: the structure fits; the saturated palette does not (DD-01) |
| b9_13 (G2) | A day grid where filled dots state the day's state and empty dots stay visible | Empty cells stay visible so the field reads as a whole | A matrix encoding two variables at once | Yes — DD-01 and DD-06 |
| b9_16 (G2) | One idea per family; the smallest family reduced to a small matrix | One idea per family; the small family drops to one fact | A widget that repeats the app's whole dashboard | Yes — DD-02 at surface scale |

### Block SCR-24.B01

| Criterion | Option A: the days as coloured cells with empty cells visible | Option B: a heatmap where empty days get a neutral tint |
|---|---|---|
| Steps to read the month | 1 glance | 1 glance, but absences have to be told apart from light days |
| Fit with DD-01 | One accent per filled day; empty cells carry no colour | A neutral tint competes with the level colours in tinted mode |
| Informed by | b9 G2 (13, 15) | b9 G2 (15)'s filled-grid variants |
| Risk / build cost | Day cells with a mean colour and a ring for today | A tint ramp that needs a legend to be read |
| Accessibility | An empty cell is announced as "no entry"; a day is never read as a level | A tinted cell reads as a weak level to a screen reader |

**Choice:** A — because PRD §8 says a day with no mood entry has no colour and is shown as an empty slot, never as Heavy; a neutral tint would make absence look like a level and break DD-06.

## Delight moments

- The widget's field is the same object as the month in the app, so the user's own colours are the first thing they see when they pick the phone up (DD-06).

## Image need

- none — the field is drawn natively from the user's own data; it must scale, tint and stay legible in every family.

## Edge cases

- First launch: the widget shows an empty month and a line naming what will appear there; the day cells stay visible so the field is not blank.
- No data: the counts line says "0 days recorded" and the field is all empty cells.
- A lot of data: a full month of daily entries renders as one month of day cells; the widget does not slow down or re-render differently.
- Error / lost permission: if the store cannot be read, the widget shows the placeholder state and states that the app must be opened once; it never shows a wrong value.
- Stale data: the field is refreshed after a save, a watch merge and the day's rollover; the time of the last update is shown when the month includes today.
- App never opened: the placeholder explains what the widget will show and does not show an invented month.
- Privacy on the Lock Screen: day colours and counts only; no notes, tags or photos (NFR-07).

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent per filled day, one ring on today; no other colour in the widget |
| DD-02 | One idea per family: a field of days with its counts |
| DD-03 | The counts line states the days per level; the field is the chart and never appears without it in the larger families |
| DD-06 | Every level has a word in the counts; empty days are absence, never Heavy |
| DD-07 | No streak, no points, no pressure; the widget only shows what happened |

- Anti-goals respected: one accent family plus the four level marks on day cells only; no gradient or glow; no chart without numbers; type at 11 pt or larger; nothing outside the margins.
- Signature motifs used: the mood colour field with blended day means; today ringed; the number with a smaller unit in the counts.
- Vocabulary: PRD §8 words only — the four levels in order, "no entry" for an empty day.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); level words from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` widget, a declared target, matching `_inventory.md`
- ✅ The served F (F-20) has `Target: iphone, widget`; blocks are few, glanceable, and the deep link is named
- ✅ Every block traces to F-20 or F-16
- ✅ Blocks ordered by value: the field, the counts, the tap
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-06
- ✅ Edge cases cover first launch, empty, error, stale data, app never opened, privacy
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- The widget always shows the **month**; there is no Week/Month/Year configuration. The week lives in the accessoryRectangular Lock Screen widget (#12).

## States drawn or dropped (CR-09, 2026-10-23)

- States row: systemSmall 0 days (all empty), systemMedium placeholder (redacted), systemSmall couldn't load.
- The board draws all four families — systemSmall ("Oct" · "19 of 22"), systemMedium ("October" · "19 of 22 days recorded" with the counts), systemLarge (the month with its faces and the day letters), and the two Lock Screen families.
- The week family lives only on the Lock Screen; the Home Screen widget is always the month.

## Copy as built (CR-13, 2026-10-23)

- systemSmall: "Oct" · "19 of 22".
- systemMedium: "October" · "19 of 22 days recorded" · "Steady 9 · Light 4 · Unsettled 4 · Heavy 2".
- systemLarge: "October" · "19 of 22 days" · the day letters "M T W T F S S" over the field · "Steady 9 · Light 4 · Unsettled 4 · Heavy 2".
- Lock Screen: accessoryRectangular "This week" · "4 of 7 days"; accessoryInline "Oct · 19 of 22 days recorded".
- States: "Oct" · "0 of 22"; "Oct" · "Couldn't load".
- Not drawn in Figma, built (CR-53): medium and large with 0 days read "0 days recorded"; "Couldn’t load" replaces the count line in medium, large and the Lock Screen families, with no day colours; VoiceOver reads an empty day as "<date>, no entry".

## States drawn (columns, left→right)

CR-13 (2026-10-23): the board draws every family and state of the widget side by side; the column below is the one board frame for `SCR-24`, its items left→right, and the build wins on every conflict.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | SCR-24 · Pixels widget · board (Retro Dark) | Board of every family plus the states row | The board reads left→right as: Home Screen systemSmall, month ("Oct" · "19 of 22") · systemMedium, month with counts ("October" · "19 of 22 days recorded" · the four counts) · systemLarge, the month with its faces and day letters · Lock Screen accessoryRectangular, week ("This week" · "4 of 7 days") · accessoryInline, month ("Oct · 19 of 22 days recorded") · STATES: systemSmall 0 days ("Oct" · "0 of 22") · systemMedium placeholder · systemSmall "Oct" · "Couldn't load". |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-24, SCR-24.B01…B04 |
| 0.2 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-24 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-24 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-24, SCR-24.B01, SCR-24.B03 |
| 0.6 | 2026-10-27 | CR-53: Pixels widget built; undrawn states recorded | SCR-24.B03 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: the range block is removed (the month is fixed), and the year leaves the field of days | SCR-24, SCR-24.B01 |
| 0.7 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
