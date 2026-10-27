---
spec: 03-screens/SCR-23-checkin-widget
version: 1.0
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-23 · Check-in widget

Trace: F-01
Kind: main
Surface: widget
Status: active

## Goal

Let the user log today's mood from the Lock Screen or Home Screen without opening the app.
Success metric: a widget tap opens the check-in in ≤ 1 tap; ≥ 25 % of first-time check-ins come from the widget; the Lock Screen variant is readable in one glance.
First Glance: today's reading and the time of the last entry, because the widget answers "have I logged today" before it offers to log.
Value contract: one idea per family, and a tap always opens the check-in with the mood question ready.

## Usage context

- Persona: PER-02 (phone on the desk all day) and PER-01 (phone face down at night)
- Moment and mood: glancing, one-handed, often while the phone is locked
- Comes from: the Home Screen or the Lock Screen
- Surface context: families systemSmall, systemMedium, accessoryCircular, accessoryRectangular, accessoryInline; the Lock Screen families must work in tinted mode and hide nothing private — a level word is not private, a note never appears here

## Functional blocks

### SCR-23.B01 · Today's reading
Trace: F-01
Status: active

- Function: show today's level and when it was last recorded.
- Data: the day's level with its word ("Steady · last at 09:12"), or "Not recorded" with the date; in systemSmall only the word and the time survive.
- Actions: none; this is the glance.

### SCR-23.B02 · The commit control
Trace: F-01
Status: active

- Function: log today's mood from the widget itself, without opening the app.
- Data: one interactive control that saves the current mood and states what it saved ("Steady · saved 21:10"); the four faces that choose the mood exist only in the systemMedium family, and systemSmall is a deep link only — it carries the "Check in" line that opens `SCR-10`, never a commit.
- Actions: run the intent in place; the widget updates itself with the new value and the commit line states what it saved. No haptic: a widget has no API to play one (FR-136, CR-15).

### SCR-23.B03 · The deep link
Trace: F-01
Status: active

- Function: open the app exactly where the user was going.
- Data: the destination is `SCR-10` with the mood question ready, carrying the widget's date so a day cannot be mis-attributed.
- Actions: tapping systemSmall, the accessoryCircular "+" or any other accessory opens `SCR-10`; only the systemMedium commit logs in place.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b9_16 (G2) | One idea per family; a month of day marks; the smallest family reduced to a small matrix | One idea per family; the small family drops to one fact | A widget that repeats the app's dashboard | Yes — DD-02 at surface scale |
| b9_12 (G2) | A day grid of dots, filled where something is recorded, with the date as the largest value | Empty cells stay visible so the field reads whole | A dot matrix encoding two variables | Yes — DD-01 and DD-06 |
| b7_11 (G2) | One idea per widget; a control inside the widget rather than a deep link | An in-place control beside a deep link | Decoration competing with the value | Yes — DD-02 |

### Block SCR-23.B02

| Criterion | Option A: an in-place commit that saves today's mood | Option B: the widget only deep-links into the app |
|---|---|---|
| Steps to log | 1 tap, no app opened | 1 tap to open, then 1–2 taps inside |
| Fit with DD-01 | The commit is the single accent; the reading stays quiet | The reading needs an accent to be noticed, competing with the day's mark |
| Informed by | b7 G2 (11, 12) | b9 G2 (16) |
| Risk / build cost | One App Intent, one stored entry, one refresh | A deep link only |
| Accessibility | The control announces what it will save and confirms the result | Every log needs the app open |

**Choice:** A — because MKT-01 records that quick logging outside the app is the most requested missing surface, and a widget that can only be a signpost would not fix it; the commit carries one accent and stays legible in tinted mode.

## Delight moments

- The commit's own line updates to the level that was saved, so the Lock Screen shows the check-in landed without opening anything (DD-03).

## Image need

- none — the widget is type and marks; an image would not survive tinted mode or the smallest family.

## Edge cases

- First launch: the widget shows "Not recorded" and its first commit is available as soon as the widget is added.
- No data: "Not recorded" plus the commit; the month field of `SCR-24` shows empty days rather than hiding them.
- A lot of data: the widget shows today's value only; history is not repeated here.
- Error / lost permission: a failed commit states "Couldn't save — tap to open" in place, and the tap opens `SCR-10` so the check-in is never lost.
- Stale data: the time of the last entry is always shown, so a stale value is visible as stale.
- App never opened: the widget shows the placeholder and states what will appear there.
- Privacy on the Lock Screen: only the level word and the time are shown; notes, tags and photos never appear on the Lock Screen (NFR-07).

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent: the commit; the day's mark stays a level mark, and no second colour appears |
| DD-02 | One idea per family — today's reading, plus the one control |
| DD-03 | The word and the time are the reading; the commit states what it saved |
| DD-06 | The level is a word; the mark never carries it alone |
| DD-07 | Nothing is pushy: the widget updates only after a save, a watch merge or the day's rollover |

- Anti-goals respected: one accent family plus the level marks; no gradient or glow; no chart; type at 11 pt or larger; nothing below the margins.
- Signature motifs used: the level's mark sized by level; the word beside the value; the time as the smaller unit.
- Vocabulary: PRD §8 words only — the four levels, "Not recorded", and "Couldn't save — tap to open".
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); level words from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` widget, a declared target, matching `_inventory.md`
- ✅ The served F (F-01) has `Target: iphone, watch, widget`; blocks are few, glanceable, and the deep link is named
- ✅ Every block traces to F-01
- ✅ Blocks ordered by value: the reading, the commit, the deep link
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first launch, empty, error, stale data, app never opened, privacy
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- systemSmall **opens the app** at `SCR-10` ("+ Check in"); logging in place without opening the app is the **systemMedium** row of four faces (#18).

## States drawn or dropped (CR-09, 2026-10-23)

- States row: placeholder (neutral, redacted) and systemMedium "Couldn't save — tap to open".
- The board draws the recorded and not-recorded systemSmall pair ("Today" · "Steady" · "last at 09:12" · "Check in" beside "Thu 22 Oct" · "Not recorded" · "Check in"), the systemMedium quick log ("Today" · "Steady" · "2 entries" · "Log how you feel" with the four faces), and the three Lock Screen families.
- Nothing is dropped: every family the spec declares is drawn.

## Copy as built (CR-13, 2026-10-23)

- systemSmall, recorded: "Today" · "Steady" · "last at 09:12" · "Check in".
- systemSmall, not recorded: "Thu 22 Oct" · "Not recorded" · "Check in".
- systemMedium, quick log: "Today" · "Steady" · "2 entries" · "Log how you feel" · "Heavy · Unsettled · Steady · Light" · after a tap "Steady · saved 21:10".
- Lock Screen: accessoryCircular the level's face over "+"; accessoryRectangular "DUOMOOD" · "Steady · 09:12" · "Tap to check in"; accessoryInline "Steady · last at 09:12".
- Couldn't save: "Couldn't save — tap to open" in the systemMedium family.

## States drawn (columns, left→right)

CR-13 (2026-10-23): the board draws every family and state of the widget side by side; the column below is the one board frame for `SCR-23`, its items left→right, and the build wins on every conflict.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | SCR-23 · Check-in widget · board (Retro Dark) | Board of every family plus the states row | The board reads left→right as: the HOME SCREEN group, then the LOCK SCREEN group (rendered monochrome by iOS), then STATES. Under HOME SCREEN: systemSmall, recorded ("Today" · "Steady" · "last at 09:12" · "Check in") · systemSmall, not recorded ("Thu 22 Oct" · "Not recorded" · "Check in") · systemMedium, quick log ("Today" · "Steady" · "2 entries" · "Log how you feel", the four faces, "Steady · saved 21:10"). Under LOCK SCREEN: accessoryCircular ("+") · accessoryRectangular ("DUOMOOD" · "Steady · 09:12" · "Tap to check in") · accessoryInline ("Steady · last at 09:12"). Under STATES: placeholder at first render · systemMedium "Couldn't save — tap to open". |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-23, SCR-23.B01…B03 |
| 0.2 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-23 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-23 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-23, SCR-23.B01…B03 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: the commit control is systemMedium only, systemSmall deep-links, the board names "Today" · "Steady" · "2 entries" and "Couldn't save — tap to open" | SCR-23, SCR-23.B02, SCR-23.B03 |
| 0.6 | 2026-10-23 | CR-15: widget haptic removed | SCR-23.B02 |
| 1.0 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
