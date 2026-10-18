---
spec: 03-screens/SCR-06-day-page
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-06 · Day page
Trace: F-04, F-02
Kind: main
Surface: iphone
Status: active

## Goal

Read or amend one day in full.
Success metric: a reader states what the day held (every entry, its word and the context it carried) and amends a tag or the note in one editing pass; on a day with three entries nothing is averaged away (F-04).
First Glance: the day itself — its entries with their words — because the page answers one question, what this day held, and a reading of the day that hides a second entry answers a different question (DD-06).
Value contract: this is one day and everything the record holds for it; anything missing can be added here, and the week's other days are one step away.

## Usage context

- Persona: PER-01 (browsing back after a week of entries); PER-02 (the day before a therapy session, checking what a heavy week actually held — PER-02, MKT-04).
- Moment and mood: a quiet review minute, curious rather than hurried; occasionally correcting a day recorded in a rush from the evening reminder, when the user wants the tags to be correct (F-02, MKT-02).
- Comes from: today's reading or the week's row on Home, a day in the days view, the entries behind a driver in the week insight, or a notification that opens the day it mentions.
- Surface context: iPhone in hand; the page is read more than written, and the one editing moment (energy, tags, note) has to survive a keyboard raised at the largest Dynamic Type.

## Functional blocks

### SCR-06.B01 · The day's entries
Trace: F-04
Status: active

- Function: show everything the day holds as entries — each check-in with its mood word, its energy, the hour it was recorded, the tags it carried and its note — so several check-ins in one day read as several entries rather than one averaged mark (F-04, MKT-05); an entry written on another surface is the same record here (NFR-07).
- Data: per entry — the mood word with its shape ("steady"), the energy as a labelled value ("energy 3 of 5"), the hour ("08:20", "13:05", "22:40"), the tag names as words ("sleep", "work", "people", "exercise"), the note as up to 60 words of plain text, and the pending mark with "waiting to sync" when the entry has not synced yet (NFR-06).
- Actions: read an entry in full; amend an entry's energy, tags or note (F-02); remove an entry the user no longer wants recorded (NFR-03); retry a failed sync.

### SCR-06.B02 · The day's context: energy, tags and the note
Trace: F-02
Status: active

- Function: let the user add or change the day's context after the fact — the tag set that makes the weekly insight possible (F-03) and stays optional so no edit is ever forced; the ten free tags are the ones offered, and a custom tag hands off to the tag management in settings (F-02, NFR-10).
- Data: the tags already carried by the day, each as a plain word with its state; the available tag words; the note text as up to 200 characters; the day's energy as a labelled value ("energy 3 of 5") when the day's entries disagree; one line stating that a tag can be added later and that the record stays useful without a note (MKT-02).
- Actions: add or remove a tag; write, change or clear the note; change the day's energy; save the change with the accent carried by the commit alone (DD-02); abandon the edit without saving.

### SCR-06.B03 · Moving to another day
Trace: F-04
Status: active

- Function: let the user move to the neighbouring day while staying on the same kind of page, so a week can be felt by moving rather than by reading a list; the day's own label is the control, and the horizontal gesture over the page is a shortcut and never the only path (the direction's navigation bet).
- Data: the day's label ("Tuesday 13 October", "today", "yesterday"), how many entries the neighbouring days hold, and the position of this day inside its week.
- Actions: step to the day before or the day after; return to today; open the days view for the longer record.

## Implementation options

### Pattern research

informed-by: references/visual-research/b5-pattern-history/ANALYSIS.md#Group-A
informed-by: references/visual-research/b3-direction-light-ground/ANALYSIS.md#Group-A

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b5_28_729160995948143454.jpg | one day: its mood and the factors logged with it | the day as the unit of history | two days on one page | yes — DD-06 |
| b5_08_A_tall_NERVA_mobile_interface_showing_a_.jpg | history grouped by day, each day carrying its own marks | days as the grouping unit | listing every entry flat, with no day boundary | yes — DD-06, DD-07 |
| b3_06_449445237832778756.jpg | plain day labels over entries, each entry carrying a small mood mark | the day label as a plain word with no divider | a coloured token per entry, or mood carried by colour alone | yes — DD-05, DD-08 |
| b3_01_Digital_Minimalist.jpg | grouping by spacing alone on a white ground | no container anywhere on the page | a filled surface around the day | yes — DD-01 |
| b3_09_412079434658815808.jpg | the act of entering kept apart from the statistics | the record read as text with the analysis elsewhere | a chart on the page that holds the day's entries | yes — DD-06, DD-04 |

### Block SCR-06.B01

| Criterion | Option A: the day's entries, listed as entries | Option B: the day read as one passage in words, its entries behind the reading |
|---|---|---|
| Steps for the main task | read the entries and their words — the day's question is answered by the page itself | read the passage, then open it to see how many entries stand behind it |
| Fit with DD-06 | the page answers one question — what this day held — and every entry serves that question | the passage becomes a second reading beside the entries, and the count of entries hides until opened |
| Fit with DD-05 | every value is a labelled word (mood word, energy with its label, tag names, the hour) | the passage compresses tags into prose, so the words the user entered are paraphrased |
| Informed by | b5_28, b5_08 | b5_18 (a period named in words above its data) |
| Risk / build cost | a day with many entries makes a long page — answered by the day's label staying reachable while the page scrolls | a low second entry is invisible until asked for, which is the failure MKT-05 names: an average that hides a bad week |
| Accessibility | each entry is a labelled element read in the order it was recorded | the passage must be expanded to reach any value, and the count of entries must be announced separately |

**Choice:** A — because F-04's evidence is that the feed of entries is one of the two review shapes the study participants wanted, and MKT-05 is explicit that an average must not hide a bad week; DD-06 keeps the page's single reading (the day) and DD-05 keeps every value a labelled word rather than a paraphrase.

### Block SCR-06.B03

| Criterion | Option A: a visible day control on the page, the horizontal gesture as a shortcut | Option B: the days view is the only way to change day |
|---|---|---|
| Steps for the main task | one step to the neighbouring day | leave the day page, choose a day, arrive — two steps, and the day just read is lost from view |
| Fit with DD-05 | the control is the day's own label in words ("Tuesday 13 October"), not an unlabelled symbol | a return control carries no day word, so the next day is chosen by number rather than by name |
| Informed by | b5_28, b5_08 | b5_02 (a field of day marks as the month reading) |
| Risk / build cost | the gesture must never be the only path, so the labelled control keeps the accessibility path; the label must wrap at the largest Dynamic Type | one fewer control to build, at the cost of the direction's stated navigation bet |
| Accessibility | the day's label is one element that announces which day is shown and offers the neighbours as labelled actions | switching days means leaving the page and rebuilding the reading, so a longer reading cannot be compared with its neighbour |

**Choice:** A — because the direction's navigation bet is "a visible day stepper" with the horizontal gesture only as a shortcut, and DD-05 wants the day named in words rather than reached through an unlabelled control; B survives as the longer path through the days view.

## Delight moments

- Amending a day after the fact: adding the tag a rushed evening omitted quietly gives the day its word back, and the next computed week's sentence can change because of it — so editing feels rewarded rather than policed (DD-05, F-03). Feeling: the record is mine to correct.
- Moving through a week: the page keeps the same reading shape on every day, so stepping through seven days reads as one continuous week rather than seven separate screens (DD-06). Feeling: the week has a shape I can feel.

## Edge cases

- First launch: the page opens on today with no entry and states that the day holds nothing yet, offering the way into the check-in question rather than an empty page (the pre-sentence state belongs to Home).
- No data: a day reached by stepping with no entries shows the day's label and one plain line, with no placeholder values and no prompt to explain anything (DD-07).
- A lot of data: a day with many entries (six in a day of a busy week) reads as six entries; years of entries only affect the way the day was reached, and the page itself renders the last stored state (NFR-05).
- Failed sync: each unsynced entry carries its own pending mark and one line, the day stays readable, and a retry is offered per entry (NFR-06).
- Empty day in the past: the day is simply empty — no failure mark, no request to fill it in, and stepping onwards is one step away (DD-07).
- Lost access: no permission is needed to read or amend a day; the only gated edit is a custom tag, which hands off to settings with its reason stated there (NFR-03, F-02).

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-06 | B01 answers the page's one question, what this day held, and the page carries no trend line, no average and no second metric; the longer arc stays in the days view (option A above). |
| DD-05 | B01 lists the mood word, the energy with its label, the tag words and the hour as labelled values; B03 names the day in words instead of an unlabelled control, and option A's choice rests on it. |
| DD-01 | The page groups its parts by spacing; today is marked by the warm tint (TOK-02); a hairline appears only at an input boundary (TOK-17) and around the day the page is showing. |
| DD-08 | No surface is drawn only because a part exists: the entry list is text on the page ground, and the tonal material is used at most for the day's own reading (TOK-19). |

- Anti-goals respected: no chart without a sentence — the page carries no chart at all, and the day's reading is text; at most 1 question per screen — the page asks none, the check-in question lives on its own view and this page's edits are labelled fields; at most 2 type families — the serif is not used here (the daily question belongs to the check-in view), so the page stays in one neutral family plus its figures; at most 1 accent colour per view — the accent appears on the commit of an edit alone (DD-02); no numeral without a label — the energy value, the hours and the counts of entries each stand beside their word; no gradient anywhere; mood never carried by colour alone — each entry pairs its word with its shape (TOK-24).
- Signature motifs used: the page-shaped day (the whole screen), the today tint (the day the page is showing when it is today), a hairline only at input boundaries (B02's tagged inputs and the day's selected state).
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric (every entry readable, an amendment completed in one editing pass); First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` two finished batches); every pattern row states whether it fits the direction
- ✅ Direction check cites DD-06, DD-05, DD-01, DD-08, every anti-goal and the signature motifs; verdict "on direction"
- ✅ `Surface: iphone`, matching the Surface column in `_inventory.md`
- ✅ (Splash/onboarding only) not applicable — this is a main iPhone screen
- ✅ (Non-iPhone surfaces only) not applicable — this screen is on the iPhone surface
- ✅ Every block traces to F-04 or F-02, matching the F → SCR matrix in `_inventory.md`
- ✅ Blocks are ordered by value (read the day, amend the day, move to another day), each with data and actions
- ✅ Two comparisons of two viable options, each with a choice and a DD-based reason
- ✅ Delight moments traced to DD-05 and DD-06
- ✅ Edge cases cover the first time, the empty day and the error (failed sync), plus a lot of data and a lost access
- ✅ No words for position, size, colour value or layout components; depth is described through the tonal token only
- ✅ No feature beyond the PRD: the day is read (F-04), its context amended (F-02), and deletion follows the in-app deletion already required by NFR-03

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
