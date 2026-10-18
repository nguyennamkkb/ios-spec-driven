---
spec: 03-screens/SCR-03-today
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-03 · Today
Trace: F-03, F-05
Kind: main
Surface: iphone
Status: active

## Goal

See today's state, this week's sentence and the way to check in.
Success metric: a returning reader states today's state and this week's sentence after one pass, and records the day in one answer — the check-in question is reached in 1 tap and the rough-day answer saves in the same tap (F-05).
First Glance: whether today already has an entry, and the one answer that resolves it — the daily job is a single decision, so the unresolved state has to be readable before anything else (DD-06).
Value contract: one sentence says what moved my mood this week, one answer records today; the sentence opens into what stands behind it, and a day is opened only when I want the detail.

## Usage context

- Persona: PER-01 first (the 22:00 sofa moment); PER-02 has the same daily job in a shorter moment, between two meetings, tense (PER-02).
- Moment and mood: tired with the day still in the head, sometimes slightly guilty about a low day; a second, shorter morning moment in the metro — flat, wanting the morning mood on record too (PER-01, MKT-05).
- Comes from: first launch or the launch screen, the evening reminder (F-05), an answer recorded on a widget or through Siri/Shortcuts, or back from a day page.
- Surface context: iPhone in hand, one-handed, one answer expected; the same screen must still hold the morning moment, when the user reads the record and does not check in at all.

## Functional blocks

### SCR-03.B01 · Today's state and the one answer that records it
Trace: F-05
Status: active

- Function: state whether today already has an entry and offer the single answer that resolves it; when nothing is logged the same control carries the rough-day answer, which asks for no mood decision and no note at all (F-05); an entry written on another surface appears here as the same record, with a pending mark while it waits to sync (NFR-06, NFR-07).
- Data: today's mark as a word with its shape ("steady"), today's energy as a labelled value ("energy 3 of 5"), today's driver when known ("sleep over 7h"), or one plain line stating that today has no entry; the rough-day answer's own label; the pending mark with the line "waiting to sync" when the entry is written but not yet synced.
- Actions: start the check-in question; record a rough day in that single answer; open today's day page; retry a save that failed.

### SCR-03.B02 · This week's sentence
Trace: F-03
Status: active

- Function: say one thing about what moved the mood over the week, in at most 14 words, with the count behind it; when the entries are too few, state that condition in words instead of inventing a pattern (F-03, the pre-sentence state this screen owns, DD-04).
- Data: the sentence ("your better days were the 6 days you slept over 7h"), the count behind it ("6 of 7 days logged"), the period it covers and the day it last changed; in the pre-sentence state one line naming what is still missing and when a sentence can appear, with the single admitted empty-state image (TOK-23) and no promotion of premium.
- Actions: read the sentence and its count; expand the sentence into the drivers behind it; from a driver, open the entries that produced it — the third step of the same disclosure.

### SCR-03.B03 · How much of the week has an entry
Trace: F-05
Status: active

- Function: state continuity as a record rather than a counter that can break — how many recent days have an entry, with the week's days as a row of marks, each opening its day; a day with no entry is simply unmarked and never becomes a failure state (DD-07).
- Data: the count stated in words ("8 of the last 10 days have an entry"), the week's marks, each carrying its mood word when read aloud, the neutral state of a day with no entry; nothing here grows with history, because the longer record lives in the days view.
- Actions: open a day from its mark; open the days view for the longer record.

## Implementation options

### Pattern research

informed-by: references/visual-research/b5-pattern-history/ANALYSIS.md#Group-C
informed-by: references/visual-research/b3-direction-light-ground/ANALYSIS.md#Group-A

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b5_43_A_white_card_titled_Last_7_days_with_sev.jpg | the last seven days as marks in one row, the row opening the week | the row of day marks for the smallest reading | seven labels under seven marks | yes — DD-06: a count of days, not a chart |
| b5_35_1130966525272890821.jpg | a week strip with today marked, above a short reading | a strip as the week's shape | a monthly field on the home surface | yes — DD-06 and DD-01 |
| b5_25_Digital_Minimalist.jpg | a monochrome home with no accent and no surfaces | the quietest home as the lower bound of density | losing the check-in affordance | yes — DD-01, DD-08 as the floor |
| b3_01_Digital_Minimalist.jpg | grouping by spacing alone on a white ground | no container anywhere on the screen | a filled surface and an accent on anything but the primary action | yes — DD-01, DD-02 |
| b3_07_715931672058792037.jpg | a greeting, a row of mood dots, then one contained item | a row of dots standing in for a chart | a line in the same row as the dots | yes — DD-06 |

### Block SCR-03.B01

| Criterion | Option A: today as the week's last mark | Option B: today as its own reading, the week following |
|---|---|---|
| Steps for the main task | read the week's marks, find today, then answer — two readings before the answer | read today's state, then answer — the view's own question is answered immediately |
| Fit with DD-06 | the first view answers two questions at once (the week and today), so neither leads | one question leads (has today an entry) and the week follows as the second reading |
| Informed by | b5_35 | b5_43, b5_25 |
| Risk / build cost | the week's marks must compress at the largest Dynamic Type, where a mark per day loses its word | an empty home when nothing is logged and no sentence exists — answered by the rough-day answer sitting in the same control (F-05) |
| Accessibility | the row announces a range and the today mark inside it needs its own label and value, so two announcements compete | today is one labelled element (word plus value) and the row follows as a second, which keeps the spoken order trivial |

**Choice:** B — because DD-06 asks this view to answer one question (today, and whether it already has an entry), and DD-01 wants grouping carried by spacing rather than by an enclosing strip; the week keeps its shape as the following reading (b5_43) and the pre-sentence state stays honest.

### Block SCR-03.B02

| Criterion | Option A: the sentence is the home surface's own reading | Option B: a neutral one-line summary here, the sentence only in the week insight |
|---|---|---|
| Steps for the main task | read the sentence, expand to the drivers, open an entry — three steps, all from one starting point | open another screen first, then the same three steps |
| Fit with DD-04 | the sentence is the product and it is present where the user already is | the spine of the app is one step away from the surface the user opens daily |
| Informed by | b5_05, b5_13 | b5_18 |
| Risk / build cost | the sentence competing with today's reading for first attention — settled by DD-06 giving the order (today's state first) and DD-04 giving the sentence its form | a home surface with nothing to say on a week with a result, which the direction explicitly calls the product |
| Accessibility | one element reads the sentence and then the count behind it (DD-04) | the same element, one screen deeper, with a second screen title to pass through |

**Choice:** A — because the direction's mental model makes the sentence the spine and DD-04 makes it the product; only one sentence exists per week in the app, computed once, so the same words appear here and in the week insight with no second computation (TOK-10).

## Delight moments

- The rough-day answer: choosing it records the day with no mood word demanded and no explanation, and today's reading afterwards carries the same kind of mark as any other day, so a low day costs nothing and the record stays honest (DD-07). Feeling: relief — the day was taken without being examined.
- The weekly reveal, at most once a week: the sentence assembles when a new week's result arrives and the count settles under it, while nothing else on the screen moves (motion.reveal, DD-04). Feeling: the week has been read for me.

## Edge cases

- First launch: the pre-sentence state — today's reading stands with no mark, the one answer is the only thing to do, and one line says what the app will show once a week of entries exists; no permission is asked here, and nothing promotes premium.
- No data at all: identical to first launch, and the continuity record is absent rather than shown as a zero, because an empty record is not a failure (DD-07).
- A lot of data (years of entries): nothing here grows with history — the sentence covers one week, the continuity record names its own range, and the longer arc is the days view; the today reading renders the last stored state (NFR-05).
- Failed sync: the entry is written locally, today's reading carries the pending mark with one plain line, and the answer stays usable instead of blocking the user (NFR-06).
- Empty day (a past day with no entry): the day is simply absent from the week's row and never shows a failure state (DD-07).
- Lost permission (the evening reminder declined): the notification's one-tap actions are gone, while the answer on the page and the rough-day action remain — no state is locked behind a permission the user declined (F-05).

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-06 | B01 states today first and alone; B03 states how much of the week has an entry as words, with the days as marks; the trend line is deliberately not on this screen (it lives in history). |
| DD-07 | B03 states continuity as "8 of the last 10 days have an entry" and never as a streak; a day with no entry is unmarked and carries no red state; B01's rough-day answer asks for no explanation (F-05, MKT-06). |
| DD-04 | B02 carries the one sentence for the week, at most 14 words, with the count behind it, and it expands in place to its drivers (option A above); no chart stands beside it. |
| DD-01 | Grouping is done by spacing between the three readings; today is marked by the warm tint (TOK-02) rather than by an enclosing surface; no container is added without a reason (DD-08). |

- Anti-goals respected: no chart without a sentence — this screen shows no chart, only a count of days in words and a row of day marks; at most 1 question per screen — the screen asks none, the answer control starts the question on its own view (DD-03); at most 2 type families — the serif carries B02's sentence while every label and value stays in neutral system type; at most 1 accent colour per view — the accent sits on the check-in's commit alone and today is marked by the warm tint, which carries meaning rather than attention (DD-02); no numeral without a label — today's energy, the count behind the sentence and the continuity count each stand beside their word; no gradient anywhere; mood never carried by colour alone — every mark is a word with its shape (TOK-24).
- Signature motifs used: the serif sentence (B02), the today tint (B01's reading and the continuity row's current day), the dot row for the week (B03), one weekly reveal (delight moments), the page-shaped day (entered from B01 and B03).
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric (1 tap to the question, 1 answer for the rough day); First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` two finished batches); every pattern row states whether it fits the direction
- ✅ Direction check cites DD-06, DD-07, DD-04, DD-01, every anti-goal and the signature motifs; verdict "on direction"
- ✅ `Surface: iphone`, matching the Surface column in `_inventory.md`
- ✅ (Splash/onboarding only) not applicable — this is a main iPhone screen, so no Kind of splash/onboarding, no terms, no rating prompt
- ✅ (Non-iPhone surfaces only) not applicable — this screen is on the iPhone surface and names no hand-off to another target
- ✅ Every block traces to F-03 or F-05, matching the F → SCR matrix in `_inventory.md`
- ✅ Blocks are ordered by value (today's answer, then the week's sentence, then the continuity record), each with data and actions
- ✅ Two comparisons of two viable options, each with a choice and a DD-based reason
- ✅ Delight moments traced to DD-04 and DD-07
- ✅ Edge cases cover the first time, the empty record and the error (failed sync), plus a lot of data and a lost permission
- ✅ No words for position, size, colour value or layout components; the serif is named only as a type role and the tint only as a token
- ✅ No feature beyond the PRD: the rough-day answer is F-05, the sentence is F-03, the continuity record is F-05; the pre-sentence state is a state of this screen, not a new screen

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
