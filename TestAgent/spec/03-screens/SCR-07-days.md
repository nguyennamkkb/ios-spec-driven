---
spec: 03-screens/SCR-07-days
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-07 · Days
Trace: F-04
Kind: main
Surface: iphone
Status: active

## Goal

Move through past days and see how much of the period has an entry.
Success metric: the reader states how much of the chosen period has an entry (a labelled count, not a streak), reaches any listed day in 1 tap, and states what the period's trend shows after one sentence (F-04).
First Glance: how much of the period has an entry — the count in words — because that is this screen's question, and the days themselves follow as the record behind it (DD-06, DD-07).
Value contract: this is the record of days, how much of the period holds an entry, and what moved over it; nothing here breaks when days are missing.

## Usage context

- Persona: PER-01 (Sunday evening, wanting the last weeks back); PER-02 (the morning of a therapy session, looking for something concrete — PER-02, MKT-04).
- Moment and mood: unhurried and curious, or slightly braced for a hard period and looking for the truth of it rather than reassurance (MKT-05).
- Comes from: the week's row on Home, the days action on a day page, the drivers behind the weekly sentence, or a widget that opens the week.
- Surface context: iPhone in hand, read while moving through several days; the screen carries more text than Home, so it is read sitting rather than walking.

## Functional blocks

### SCR-07.B01 · How much of the period has an entry
Trace: F-04
Status: active

- Function: state continuity for the chosen period as a labelled count of days that hold an entry, with the recent week readable as a row of day marks; a day without an entry is simply unmarked and never becomes a failure state, and nothing here counts a streak that can break (DD-07, F-05).
- Data: the count with its period named ("26 of the last 30 days have an entry"), the week's marks each carrying its mood word when read aloud, the neutral state of a day without an entry, and the honest tier line naming the free window's span, with the full history stated as the premium depth (F-04's tier, NFR-10).
- Actions: open a day from its mark; continue into the full history, with the tier stated in words rather than a locked state.

### SCR-07.B02 · The days themselves
Trace: F-04
Status: active

- Function: keep the record at day resolution — each day readable as a unit with its mark, its word, the driver the week's sentence named when one applies to that day, and how many entries it holds — so a day with two or three check-ins is not flattened into one value, and a day with no entry is simply not present (F-04, MKT-05, DD-07).
- Data: per day — the day label ("Tue 13 Oct"), the mood word with its shape ("steady"), the energy as a labelled value ("energy 4 of 5"), the driver when known ("sleep over 7h"), the entry count ("3 entries"), the pending mark with "waiting to sync" when the day's entries have not synced (NFR-06).
- Actions: open a day; move further back through the period in successive readings of the same shape; read the entries through the day page rather than on this screen.

### SCR-07.B03 · The trend over the period
Trace: F-04
Status: active

- Function: show how the chosen reading moved over the period, always introduced by a sentence that states what it shows, at most 14 words, with the count of entries behind it; the movement itself is the sentence's optional disclosure rather than the screen's first word, and with too few entries the sentence says so instead of drawing anything (DD-04, the anti-goal no chart without a sentence).
- Data: the sentence ("your mood eased upward through the last three weeks"), the count behind it ("21 entries"), the period it covers, the movement of the one chosen reading, and the two readings as labelled choices ("mood", "energy") that are shown one at a time (DD-06).
- Actions: choose mood or energy as the reading; expand the sentence to the movement behind it; open the day behind a point in the reading; read the entries that produced the period (the same disclosure as the week insight, at period scale).

## Implementation options

### Pattern research

informed-by: references/visual-research/b5-pattern-history/ANALYSIS.md#Group-C
informed-by: references/visual-research/b5-pattern-history/ANALYSIS.md#Group-A

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b5_10_1118370519986162892.jpg | continuity stated as a fraction of days logged | a count instead of a streak | a streak that resets | yes — DD-07 |
| b5_27_Visual_Planner_for_Every_Neurotype_Tiimo.jpg | a row of day marks for the week plus a plain list of days | the marks standing in for a chart | a chart above the same days | yes — DD-06 |
| b5_08_A_tall_NERVA_mobile_interface_showing_a_.jpg | history grouped by day, each day carrying its own marks | days as the grouping unit | listing every entry flat | yes — DD-06, DD-07 |
| b5_02_Mood_Tracker.jpg | a period as a field of small marks, one per day | a mark field as a way to reach a distant day | a field used as the period's summary, which needs a legend (its own analysis names that) | partly — F-04's participants rejected the aggregated calendar as a summary shape (MKT-05) |
| b5_34_Task_Management_App_UI_Calendar_View_Dai.jpg | a wheel places the period's details around a ring | nothing taken | a shape that needs a legend to be read | no — a chart without a sentence, which DD-04 forbids |
| b3_06_449445237832778756.jpg | plain day labels over entries, each carrying a small mark | day labels as plain words with no divider | a coloured token per day, or mood carried by colour alone | yes — DD-05, DD-08 |

### Block SCR-07.B01

| Criterion | Option A: the count stated in words, the week as a row of day marks | Option B: the period as a field of day marks, the count read off the field |
|---|---|---|
| Steps for the main task | read the count, then open any day from the row — the answer is one sentence | read the field and count the marks, or trust a total that the field does not state |
| Fit with DD-07 | continuity is a stated record of days ("26 of the last 30"), with nothing that can break | a full field and a gap-filled field read as different states of the user rather than of the record |
| Fit with DD-05 | the count is a labelled value and each mark carries its word when read aloud | a mark level needs a legend to be legible, which the field's own analysis names as the thing to avoid |
| Informed by | b5_10, b5_27 | b5_02, b3_27 |
| Risk / build cost | the row must hold a day without an entry without turning it into a state to fix | F-04 records that participants rejected the aggregated calendar shape, so the field would fight the evidence already in the PRD (MKT-05) |
| Accessibility | one element announces the range and the count, and each day is a labelled action | a field of many small marks forces a mark-by-mark announcement, and the level of each needs a spoken legend |

**Choice:** A — because DD-07 wants continuity as a record of days and DD-05 wants the record in words, while F-04's own evidence rejects the aggregated period shape as a summary (MKT-05); the mark field survives only as the way to reach a distant day, never as the reading.

### Block SCR-07.B03

| Criterion | Option A: the sentence carries the finding, the movement is its optional disclosure | Option B: the movement leads, with a sentence beneath it as its caption |
|---|---|---|
| Steps for the main task | read one sentence, open the movement only when it is wanted — one step for the finding | read a shape first and a caption second, then decide whether the caption is the finding |
| Fit with DD-04 | the sentence is the product and the movement is disclosed behind it | the chart is the product, which is the anti-goal this direction forbids |
| Informed by | b5_05 (sentence first, its drivers behind), b3_09 (statistics kept apart from the record) | b5_18 (a period named in words above its data) |
| Risk / build cost | with too few entries the sentence must state that honestly and draw nothing, so the empty case costs copy rather than a placeholder shape | any chart needs a caption that repeats it, and a caption is not a finding |
| Accessibility | one element reads the finding, and the movement is a disclosure with its values reachable through the days | the shape must be described in words anyway, so the caption becomes the real content with extra steps |

**Choice:** A — because DD-04 arbitrates exactly this case ("when a chart and a sentence could carry the same finding, the sentence wins"), and because F-04's second review shape, the entries themselves, is already present as the days in B02; the movement therefore never has to carry the screen alone.

## Delight moments

- A gap costs nothing: a month with a hard stretch reads as "18 of the last 30 days have an entry", the missing days are simply not there, and the record stays intact, so the user can look at a bad period without being told they failed it (DD-07). Feeling: I can look at this honestly.
- Finding the day behind the change: the sentence names what moved, the movement opens over it, and two steps lead to the day itself — so a vague feeling arrives at a concrete Tuesday (DD-06, F-04). Feeling: the period has an explanation I could point at.

## Edge cases

- First launch: the period holds only the entries just made; the count names what exists ("1 of the last 30 days"), and B03's sentence states in words that there is not yet enough to show a movement — no placeholder shape and no promotion of premium.
- No data at all: one line says days will appear here once the first entry exists; the count is absent rather than shown as a zero, because an empty record is not a failure (DD-07).
- A lot of data (years of entries): the count always names its own period; the days arrive in successive readings from the local store (no server, F-04's platform limit); the trend stays within the computation bound of NFR-05 for three years of entries.
- Failed sync: days holding unsynced entries carry the pending mark, and the count states how many days are still waiting rather than hiding them (NFR-06).
- Empty day in the past: the day is absent from the record and carries no failure state; stepping further back costs nothing (DD-07).
- The tier boundary: the free window covers its span and the deeper period hands off with a plain statement of what is included, while every entry stays readable after a lapse (F-07, NFR-10).

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-06 | B01 answers the screen's question (how much of the period has an entry); B02 is the day-as-unit record; B03 shows one chosen reading at a time, so mood and energy never share the view (option A above). |
| DD-07 | B01 states continuity as a labelled count and never as a streak; B02 leaves days without an entry out of the record; nothing on the screen turns a missing day into a state to repair (option A above). |
| DD-01 | The three readings are separated by spacing; the week's marks carry the warm tint only for today (TOK-02); a hairline marks a selected day and nothing else (TOK-17). |
| DD-04 | B03's movement is never shown without the sentence that carries its finding, and the same reading exists without the movement at all (option A above); this also settles F-04's "trend line" under the direction's arbitration, so the chart is the disclosure and never the first thing read. |

- Anti-goals respected: no chart without a sentence — B03's movement always arrives with its sentence and with the count behind it, and this screen carries at most that one movement; at most 1 question per screen — the screen asks none; at most 2 type families — the serif carries B03's sentence alone and every label, value and day name stays in neutral system type; at most 1 accent colour per view — the accent belongs to a commit action, and this screen has none, so the only colour meaning is the today tint and the mood mark; no numeral without a label — the count of days, the entry count, the energy value and the count behind the sentence each stand beside their word; no gradient anywhere; mood never carried by colour alone — every mark is a word with its shape, and the days list carries the word beside the mark (TOK-24).
- Signature motifs used: the dot row for the week (B01), the today tint (today's mark in the row and in the days), the page-shaped day (B02's days open the day page), the serif sentence (B03), one weekly reveal (the sentence in B03 changes only when a new result arrives).
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric (a labelled count stated, any day reached in 1 tap, the trend stated in one sentence); First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` two finished batches); every pattern row states whether it fits the direction, including the rejected wheel (b5_34)
- ✅ Direction check cites DD-06, DD-07, DD-01 and DD-04, every anti-goal and the signature motifs; verdict "on direction"
- ✅ `Surface: iphone`, matching the Surface column in `_inventory.md`
- ✅ (Splash/onboarding only) not applicable — this is a main iPhone screen
- ✅ (Non-iPhone surfaces only) not applicable — this screen is on the iPhone surface
- ✅ Every block traces to F-04, the F the inventory assigns to this screen
- ✅ Blocks are ordered by value (the period's record, the days, the trend), each with data and actions
- ✅ Two comparisons of two viable options, each with a choice and a DD-based reason
- ✅ Delight moments traced to DD-07 and DD-06
- ✅ Edge cases cover the first time, the empty record and the error (failed sync), plus a lot of data, the tier boundary and an empty day
- ✅ No words for position, size, colour value or layout components; the mark comes from a token, not from a value
- ✅ No feature beyond the PRD: the record of days, the period's continuity and the trend are F-04; the tier line states the boundary already set by F-04 and NFR-10

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
