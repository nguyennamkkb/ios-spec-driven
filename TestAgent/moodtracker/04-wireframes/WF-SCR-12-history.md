---
spec: 04-wireframes/WF-SCR-12-history
version: 0.5
status: approved
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-12-history@0.6
updated: 2026-10-23
---

# WF-SCR-12 · Wireframe History
Trace: SCR-12, DD-01, DD-03, DD-06, DD-07
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-12` wins (Figma is the source of truth).

## References

- Screen: SCR-12 — read a month or a whole year as a field of day colours and open any past day, without scrolling through a list
- Surface: iphone · Kind: main
- Governing principles: DD-01 (one mark per day, one ring for today, the share action stays quiet) · DD-03 (the period and the counts lead, and the field never appears without its numbers) · DD-06 (every level has a word, a count and its own face) · DD-07 (the record is never paywalled and the goal never becomes a streak) — the screen also has to live by DD-02, checked below
- Option chosen in step 3: A — one month field with the year one tap away, not a scrolling list of days
- Screen chrome: the system tab bar (Today · History · Tools) is the only chrome on this screen; it persists with History selected, its icons are icon.action (TOK-54), and it is named here as a convention, not drawn as a region

## Layout regions

### R1 · The period and its range
- Blocks: SCR-12.B02
- Priority: primary — the period is the screen's title and the range control is the only way to change what the field shows
- Surface: L0 none — the period is the largest word on the screen (TOK-26) and the range control is a chip row (TOK-41) on the ground (elevation.flat TOK-44, screen margin space.m TOK-35); a card around a title would give the chrome the weight of content (DD-05)
- Relation: reads before R2 and stays visible while the field scrolls, so the user always knows which period the days below belong to; changing the range replaces the field in place, never through a new screen
- Principle: DD-03

### R2 · The field of days
- Blocks: SCR-12.B01
- Priority: primary — the question the user came with is the shape of the month, and the whole month must be visible without scrolling
- Surface: L0 none — the days sit directly on the ground; the field is a drawn shape, and a card around a grid of days would add a container to a subject that is already complete (DD-05)
- Relation: fills the screen under R1; R3's counts belong to these days and stay with them, one section gap below (space.xl TOK-37), and every cell in R2 is a door into SCR-17
- Principle: DD-06

### R3 · Counts per level
- Blocks: SCR-12.B03
- Priority: secondary — the numbers that make the field legible, one level below the field itself
- Surface: L0 none — four counts and the days recorded, as type on the ground; a card here would box a single reading group with no action of its own (DD-05)
- Relation: directly under R2, so the numbers and the field are read as one thing; tapping a count highlights the matching days in R2 without moving the field
- Principle: DD-03

### R4 · This week's goal
- Blocks: SCR-12.B04
- Priority: secondary — the user's own target, one step below the record
- Surface: L1 tonal — a soft tinted strip (TOK-10) with small filled day marks; progress is not a subject, so it gets no card of its own (DD-05)
- Relation: under R3; it is absent when no goal is set — an absent goal is not a goal of zero — and it never speaks of a streak
- Principle: DD-07

### R5 · Share the field
- Blocks: SCR-12.B05
- Priority: tertiary — the one action that leaves the phone, and it must never compete with the field
- Surface: L0 none — a quiet text action; sharing is deliberately unfilled, so the field keeps the screen's only accent (DD-01)
- Relation: the last thing in the scroll, after the goal; the preview it opens states exactly what will be shared, and nothing leaves the phone until the user confirms. No SCR-12 frame draws the trigger on the month, so it is spec-level and undrawn, and it borrows the sheet's verb rather than inventing a label
- Principle: DD-07

## Content slots

- **period-name** · text · source: the period shown · one line, "March 2026" or "2026" · type TOK-26 · color TOK-04 · overflow: never truncates
- **range-control** · control · source: the two ranges · two states, Month and Year, the chosen one filled with the accent and the other as plain type · type TOK-30 · color TOK-09 on the chosen chip, TOK-04 on the other · overflow: not applicable
- **day-cell** · data mark · source: each day of the period · one cell per day — 28 to 31 in a month, 365 in a year; a cell carries the blended colour of that day's mean mood and its day number, which is drawn in every SCR-12 frame including Empty and Loading; a day with no entry is an empty slot and never reads as Heavy, and today is ringed rather than filled · color TOK-14…TOK-17 · overflow: the day number never truncates; the word and the value are read on demand, never inside the cell
- **day-face** · icon · source: the TOK-66 face of the day's nearest level, drawn at the day's own size · one of four, tinted at runtime · color TOK-14…TOK-17 · overflow: not applicable; decorative for VoiceOver
- **day-weekday** · text · source: the weekday names of the period's columns · seven short names, one per column · type TOK-31 · color TOK-05 · overflow: one per column, never truncated
- **level-count** · text · source: the number of days sitting at each level in the period · four counts in the PRD's order, one line, "Steady 11 · Light 6 · Unsettled 4 · Heavy 4" · type TOK-29 · color TOK-04 · overflow: wraps to two lines under the field at the largest text size
- **days-recorded** · text · source: the number of days with an entry in the period · one line, "25 of 31 days recorded" · type TOK-31 · color TOK-05 · overflow: never truncates
- **goal-target** · text · source: the user's weekly target · one line, "5 days a week" · type TOK-31 · color TOK-05 · overflow: never truncates
- **goal-count** · text · source: the days recorded this week against the target · one line, "This week 3 of 5" · type TOK-30 · color TOK-04 · overflow: never truncates
- **goal-marks** · data mark · source: the days of this week already recorded · up to seven small filled marks on the accent-soft track (TOK-10) · color TOK-07 · overflow: not applicable
- **share-label** · control label · source: the action that leaves the phone · spec-level, undrawn: no SCR-12 frame prints a share label on the month, so the drawn copy starts inside the sheet ("Share your month", … "Share image") and the on-screen trigger carries the sheet's verb · type TOK-30 · color TOK-04 · overflow: never truncates
- **share-preview** · preview · source: a rendering of the period exactly as it will be shared — the period and the field across the image's full width, no counts line (CR-69), with notes and tags off by default · one preview frame, as tall as the field it shows · overflow: the preview opens in its own sheet, so it never shares the screen with the field

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| range-control | tap | switches the field between the month and the year, in place | haptic.select TOK-51 | the year is one tap away, and the screen the user is on does not change (F-02) |
| range-control | swipe | steps to the previous or next period | haptic.select TOK-51 | the range control is the one place a swipe belongs in this app's gesture vocabulary |
| day-cell | tap | opens SCR-17 for that day | haptic.select TOK-51 | a past day is two taps away, and the field is a map rather than a report (DD-02) |
| day-cell | press and hold | raises a day popover over the field: the day and its word, then its value with the entry count ("Sun 18 Oct · Light", "3.5 · 2 entries") | haptic.select TOK-51 | touching the data is the interaction signature; the user inspects the month instead of leaving it (DD-03) |
| level-count | tap | highlights the days of that level in R2 | haptic.select TOK-51 | the counts and the field are one reading, and the colour is never the only encoding (DD-06) |
| goal-count | tap | opens SCR-18 to change the target | haptic.select TOK-51 | the target is the user's own and is changed where it is set (F-21) |
| share-label | tap | opens the share preview | haptic.select TOK-51 | the user sees exactly what would leave the phone before anything does (DD-07) |
| share-preview | confirm | shares through the system sheet | haptic.success TOK-52 | the share is confirmed by the user, never automatic (DD-07) |
| share-preview | toggle notes or tags | turns the notes and the tags on or off in the preview | haptic.select TOK-51 | both are off by default, because the field is the user's own and the rest is theirs to reveal (F-19) |

## States

### WF-SCR-12.S-default · A month with entries
- R1 names the period and the range; R2 shows the whole month at the default text size, each cell carrying its day number and colour, today ringed in the accent
- R3 counts the days at each level and states how many days were recorded
- R4 is present only when a goal is set, and R5 is a quiet action at the end of the scroll

### WF-SCR-12.S-empty · Fewer than three days
- R1 names the period and the range exactly as the default; nothing above the field changes
- R2 keeps the whole field: the grid of day cells and its day numbers stay, with the days recorded so far carrying their colour and the rest staying empty slots
- A banner sits above the grid — the start-here line, the three-day rule and one "Check in now" action into SCR-10 — and is the only thing added to the screen
- R3 keeps its line, the days recorded above the four level counts, and R4 keeps the week goal; neither is dropped for a small number of days, and no count is invented
- The recap link named in CR-08 is not shown in this state, and no picture is drawn: the field stays a field
- The banner holds until three days are recorded, so a first-run month is never a wall of empty cells
- The user does one thing: taps "Check in now"

### WF-SCR-12.S-loading · The store opens
- R1 and R2 keep their shape while the store opens, with the field showing empty cells rather than a spinner and "Opening your entries…" standing where the field's reading goes
- R3 prints its counts as drawn and R4 prints the week goal; neither goes blank while the store opens
- Nothing animates in: the days appear when the data is there

### WF-SCR-12.S-error · The entries could not be read
- R2 states "Your entries couldn’t be read" above the grid in the failure colour (TOK-12) with one action to try again; the grid, R3's counts and R4's goal stay as they are
- R5 is disabled rather than exporting an empty field, and no day's colour is guessed
- The recap link named in CR-08 is not shown in this state
- R1 stays usable, so the user can still move to another period and try again

## Adaptivity

- Largest Dynamic Type: R3's four counts wrap under the field, one count per line, and a list of recent days appears above the field, one per row with its date and its word, with "Show all 22 days ›" to reach the rest, so no day is lost at the largest size; the field keeps its grid below the list, and every day keeps the full touch target
- Smallest supported screen: R1, R2 and R3 are kept first; R4 and R5 move below the fold
- Dark mode: the day colours use the dark mood values and today keeps the accent's dark ring (TOK-07); the field stays on the ground, so no card shadow appears in either appearance
- VoiceOver: reading order R1 → R2 → R3 → R4 → R5; the field is read as a grid, each cell announcing its date, its word and its value, and a day with no entry announcing "no entry"; R3 is read as four numbers with their words, and R4 as "3 of 5 days this week"
- Reduce Motion: the field never animates; switching the range cross-fades the cells (TOK-49 fallback) and the press-and-hold read changes nothing but the words

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One accent per day mark and one ring on today; R5 is an unfilled text action, and no block on the screen is filled orange |
| DD-02 | The field is the subject; the counts and the goal sit under it in that order, and the share action comes last |
| DD-03 | The period is the largest word and the four counts are type; the field never appears without them, and every cell's value is read on demand rather than hidden |
| DD-06 | Every level has its word, its count and its face (TOK-66); an empty day is an absence and never reads as Heavy |
| DD-07 | The whole record is on the free tier, the goal is a count of days and never a streak, and the share shows its content before anything leaves the phone |

- Anti-goals respected: one accent family plus the four mood colours, and the mood colours sit only on the day marks; no filled block at all; no gradient and no glow; one tinted strip and no card, so no nesting; no orange text below large size; two type families; the field is a chart and it never appears without its numbers.
- Signature motifs used: the mood colour field with blended day means (R2); today ringed in the accent (R2); the period as the screen's largest word (R1); the full-round chip for the range (R1); the deep-orange pill is not used because this screen has no single verb.
- Vocabulary: PRD §8 words only — Heavy · Unsettled · Steady · Light in their order · "no entry" for an empty day · the weekly goal as a number of days.
- Anti-slop scan (style vocabulary section 5): none found — one field, one line of counts, one tinted strip, no decorative icons, no badges, no gradients and no second shadow layer.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER and no HIGH finding; the field is the largest thing on the screen, the counts belong to it, and the empty state offers one way forward instead of a wall of blanks.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-12 and DD-01, DD-03, DD-06, DD-07
- ✅ Every SCR-12.Bxx block sits in exactly one region — B01 in R2, B02 in R1, B03 in R3, B04 in R4, B05 in R5; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ No image slot: the build draws the empty state as a banner over the field, so AST-04 is kept in SCR-12 as spec-only and no picture is placed on this screen
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, loading, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | History · Month (Retro Dark) | WF-SCR-12.S-default | baseline: R1 period, R2 field of days, R3 counts, R4 week |
| 2 | History · Empty (fewer than 3 days) (Retro Dark) | WF-SCR-12.S-empty | R2 keeps the whole grid and its day numbers; a start-here banner sits above it while R3's counts and R4's goal stay; no recap link |
| 3 | History · Loading (skeleton) (Retro Dark) | WF-SCR-12.S-loading | R2 holds cells with no mark and "Opening your entries…" where the field's reading goes; R3's counts and R4's goal stay; no recap link |
| 4 | History · Error (store unreadable) (Retro Dark) | WF-SCR-12.S-error | R2 keeps the grid under a retry line; R3's counts and R4's goal stay; the recap link drops |
| 5 | History · Month · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | R2 gains a recent-day list above the field; R5 below the fold |
| 6 | History · Year (Retro Dark) | — (not drawn) | R2 becomes twelve month tiles in place of the day grid; no R4 week goal |
| 7 | History · Share preview (Retro Dark) | — (not drawn) | R5 opens as a sheet over the month; R1 to R4 stay put |
| 8 | History · Month (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |
| 9 | History · Year (Retro Light) | — (not drawn) | year tiles, light theme — no region change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-12, SCR-12.B01…B05, AST-04 |
| 0.2 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-12 supersede conflicting slots | WF-SCR-12 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-12, WF-SCR-12.S-default, WF-SCR-12.S-empty, WF-SCR-12.S-loading, WF-SCR-12.S-error |
| 0.3 | 2026-10-23 | CR-13 review pass 2: empty state is a banner over the whole field with counts and goal kept; no empty-state picture; share trigger marked spec-level; hold-a-day popover lines; day numbers in the cells; loading counts stay | WF-SCR-12, WF-SCR-12.S-empty, WF-SCR-12.S-loading, WF-SCR-12.S-error |
| 0.4 | 2026-10-27 | CR-69: the share preview carries no counts line; the field spans the image | WF-SCR-12 |
| 0.5 | 2026-10-27 | CR-70: on Free the year field is blurred under the Plus pill and the share control opens the paywall | WF-SCR-12 |
