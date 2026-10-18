---
spec: 03-screens/SCR-08-week-insight
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-08 · Week insight
Trace: F-03
Kind: main
Surface: iphone
Status: active

## Goal

Understand what moved the mood over a week.
Success metric: the reader states the week's finding and the count behind it after reading one sentence (at most 14 words), and reaches the days that produced it in two steps — the drivers, then the entries (F-03).
First Glance: the sentence — one thing about what moved the mood, with its count — because it is the product of the screen and the only reading that leads it (DD-04).
Value contract: the week is answered in one sentence, the number of days behind it is stated, and the named drivers show what did the moving; the entries are there to check the claim against my own week.

## Usage context

- Persona: PER-02 first (the Sunday review and the morning before a therapy session — MKT-04); PER-01 arrives from the sentence on Home, wanting to know what the app noticed (PER-01, MKT-02).
- Moment and mood: attentive and slightly sceptical — the user wants to check the claim against the week rather than be told a nice story; a second moment is calm curiosity on a Sunday evening.
- Comes from: the weekly sentence on Home, the trend sentence in the days view, a widget that opens the week's reading, or Siri answering with the week's short form.
- Surface context: iPhone in hand, read rather than written; the screen holds one argument and its evidence, so reading is sequential — sentence, then drivers, then entries.

## Functional blocks

### SCR-08.B01 · The sentence for the period and the count behind it
Trace: F-03
Status: active

- Function: state one thing about what moved the mood in the chosen period, computed on the device from the user's own check-ins, naming the tag most associated with the user's better or worse days, with the count behind it; when the entries are too few, or when no single driver separates from the rest, say so in words instead of inventing a pattern (F-03, DD-04, NFR-02).
- Data: the sentence ("your better days were the 6 days you slept over 7h"), the count behind it ("6 of 7 days logged"), the period it covers ("this week", "5–11 October"), how many check-ins the computation read ("computed from 27 check-ins"), and the day the sentence last changed; in the pre-sentence state, one line naming the period, the number of entries it holds and what is still missing, with no invented finding and no promotion of premium.
- Actions: read the sentence and its count (one element when spoken, sentence then count — DD-04); expand the sentence into the drivers behind it; when the state is pre-sentence, go to the check-in question to add an entry.

### SCR-08.B02 · The drivers behind the sentence
Trace: F-03
Status: active

- Function: name the drivers behind the sentence as labelled words with their counts, each stating in words which direction it moved the mood, so the claim can be checked rather than trusted; the free tier sees one driver per week and premium sees every driver, with the boundary stated in words rather than as a locked surface (F-03's tier, NFR-10).
- Data: per driver — the tag as a plain word ("sleep over 7h"), the count it stands on ("6 of 7 better days"), the direction in words ("on better days"), and whether the driver is inside or beyond the tier; the whole list stays short, so the screen never becomes a page of metrics (DD-06).
- Actions: open a driver to see the entries behind it; from an entry, open its day; read the tier's honest line where the free window stops.

### SCR-08.B03 · The period
Trace: F-03
Status: active

- Function: name the period the sentence covers and let the user move to another period's result, so the record reads as a sequence of weeks rather than one number; the same control carries a month period when the monthly report (F-12) ships, and until then no month is offered, because the Could feature reuses this control and adds no screen of its own (`_inventory.md`).
- Data: the period named in words ("this week", "last week"), the dates it covers, the entries it holds, and the earlier periods as their own sentences with their own counts; a month period, once F-12 ships, states the same sentence shape over that span with the number of entries behind it.
- Actions: step to the earlier or later period; return to the current week; open the entries that produced a period.

## Implementation options

### Pattern research

informed-by: references/visual-research/b5-pattern-history/ANALYSIS.md#Group-B
informed-by: references/visual-research/b3-direction-light-ground/ANALYSIS.md#Group-B

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b5_05_1091560028450790460.jpg | the week explained by one sentence, with the illustration kept to the empty area | the sentence-first reading | a shape on the same reading as the sentence | yes — DD-04 |
| b5_13_アイデア_Ui_デザイン_レイアウトデザイン_メモアプリ.jpg | the insight as named drivers with their strength | drivers as labelled words with their counts | a chart of the same drivers | yes — DD-04, DD-05 |
| b5_14_333829391151639282.jpg | a period control with the standouts of the chosen period | a period control that carries a later month period | two shapes side by side | yes — DD-04; the control later carries F-12 |
| b5_18_251920172899651186.jpg | the period named as a large word above its data | naming the period | a legend explaining what the word contains | partly — DD-04 prefers the sentence over a large label |
| b5_34_Task_Management_App_UI_Calendar_View_Dai.jpg | the period's details placed around a ring, read through a legend | nothing taken | a shape whose meaning needs a legend | no — a chart without a sentence, which DD-04 forbids |
| b3_25_522487994290607986.jpg | one reading with a caption beneath it instead of a legend | one reading per view, its caption at caption size | a reading beside a list of the same data | yes — DD-06 |

### Block SCR-08.B01

| Criterion | Option A: the sentence leads, its drivers behind it | Option B: the ranked drivers lead, the strongest restated as a line of text above them |
|---|---|---|
| Steps for the main task | read one sentence, then open the drivers if wanted — the finding is one reading | read the list, compare the counts, then arrive at the finding the list implies |
| Fit with DD-04 | the sentence is the product and the list is its disclosure | the list is the product, and the sentence only repeats its strongest item |
| Fit with DD-06 | one reading leads the view | the view becomes a page of metrics, which is the competitor weakness named in MKT-01 |
| Informed by | b5_05, b5_13 | b5_13, b5_14, b5_18 |
| Risk / build cost | the sentence must stay at most 14 words for every tag name, which constrains the wording | a list with several counts must be ranked and explained, and the user still has to state the finding themselves |
| Accessibility | the sentence is one element that reads the sentence and then the count behind it (DD-04) | the list forces a scan of each count before the finding is known |

**Choice:** A — because DD-04 makes the sentence the product and MKT-02 is the market gap this product answers (the category keeps correlation reading to the user); the drivers stay behind the sentence as its disclosure (b5_13), which is also what keeps the screen from becoming the metric page of MKT-01.

### Block SCR-08.B02

| Criterion | Option A: drivers as labelled words with their counts | Option B: drivers with a strength reading beside each name |
|---|---|---|
| Steps for the main task | read each driver and its count — one reading per driver | read each name, then decode its strength, then compare shapes |
| Fit with DD-05 | every driver is a word with its count and its direction stated in words | the strength is carried by a visual, so the words alone no longer say which driver moved most |
| Fit with DD-06 | the driver list is one reading (what did the moving) inside the period's question | the view carries the finding, the list and a second reading of strength at once |
| Informed by | b5_13 | b5_13, b3_25 |
| Risk / build cost | a long tag name makes a longer driver label, which the count has to stay beside | a strength reading is a shape without a sentence, so it needs a legend that DD-05 then has to carry |
| Accessibility | each driver reads as a labelled value with its count | a strength visual needs a spoken equivalent, which is the labelled value it replaced |

**Choice:** A — because DD-05 asks for labelled words before chrome and the anti-goal forbids a shape carrying meaning on its own; b5_13's own analysis names "a chart of the same data" as the thing to avoid, and B is that chart in miniature.

## Delight moments

- The week answers the question the user actually has: a week of small check-ins becomes one sentence naming the likely cause with the count behind it, so the user gets something they could not see by reading their own entries (DD-04). Feeling: it noticed something about me.
- The sentence opens twice: first into the drivers, then into the entries that produced them, so the claim can be checked against the user's own week and believed rather than accepted (DD-04, the direction's disclosure signature). Feeling: I can check it myself.

## Edge cases

- First launch: the pre-sentence state — B01 states the period, the entries it holds and what is still missing, and hands the user to the check-in question; nothing is invented and nothing is sold.
- No data at all: the same state with the count absent rather than a zero, and no illustration beyond the single admitted empty-state image (TOK-23, DD-07).
- A lot of data (years of entries): B03 steps through the periods, and each reading recomputes in the background within NFR-05's bound for three years of entries; the driver list stays short by tier so the screen cannot grow into a metric page (DD-06).
- Failed sync: a period whose entries are partly unsynced states how many check-ins the sentence actually read and that more may follow, instead of silently recomputing to a different driver (NFR-06).
- Empty week inside the record: B01 says the period holds no entries; the previous period's sentence is never reused as if it were this week's, and stepping onwards costs nothing (DD-07).
- Entries present but no driver separated: B01 says no single thing stands out yet, following F-03's own fallback of saying so instead of inventing a pattern.
- Lost access: the insight needs no permission and no network, because it is computed on the device from the local store (NFR-02); no state on this screen can be locked by a declined permission.
- Later period (F-12, Could): the month reading reuses B03's control and the same sentence shape; until the feature ships, no month period is offered here, per the reason recorded in `_inventory.md`.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-04 | B01 is the sentence with the count behind it, at most 14 words, and it never appears beside a shape carrying the same finding (option A above); the drivers open behind it and the entries behind them. |
| DD-06 | The screen answers one question — what moved the mood over this period; B02's drivers stay inside that question, mood and energy never share the view, and no average or second metric is added beside the sentence. |
| DD-05 | B02 names every driver as a plain word with its count and its direction in words (option A above); B03 names each period in words rather than as an unlabelled step. |
| DD-01 | The sentence, the drivers and the period are separated by spacing; the only tonal material is the sentence's own reading (TOK-19), and no container is drawn around a part that spacing already groups. |

- Anti-goals respected: no chart without a sentence — the screen carries no chart at all, and the drivers are words with counts; at most 1 question per screen — the screen asks none, the question belongs to the check-in; at most 2 type families — the serif carries B01's sentence alone and every driver, count and period name stays in neutral system type; at most 1 accent colour per view — there is no commit action on this screen, so the accent is absent rather than borrowed for emphasis (DD-02); no numeral without a label — the count behind the sentence, each driver's count, the check-in count and the period's entry count each stand beside their word; no gradient anywhere; mood never carried by colour alone — where a driver is illustrated with the days behind it, every mark carries its word (TOK-24).
- Signature motifs used: the serif sentence (B01), one weekly reveal (the sentence assembling when a new period's result arrives, at most once a week), the page-shaped day (an entry opens its day page from B02 and B03).
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric (the finding and its count from one sentence, the entries behind it in two steps); First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` two finished batches); every pattern row states whether it fits the direction, including the rejected wheel (b5_34)
- ✅ Direction check cites DD-04, DD-06, DD-05 and DD-01, every anti-goal and the signature motifs; verdict "on direction"
- ✅ `Surface: iphone`, matching the Surface column in `_inventory.md`
- ✅ (Splash/onboarding only) not applicable — this is a main iPhone screen
- ✅ (Non-iPhone surfaces only) not applicable — this screen is on the iPhone surface
- ✅ Every block traces to F-03, matching the F → SCR matrix in `_inventory.md`; F-12 is mentioned only as a later period of this screen, per the inventory's reason
- ✅ Blocks are ordered by value (the sentence, the drivers behind it, the period), each with data and actions
- ✅ Two comparisons of two viable options, each with a choice and a DD-based reason
- ✅ Delight moments traced to DD-04
- ✅ Edge cases cover the first time, the empty week and the error (partial sync), plus a lot of data, the no-driver state and the later month period
- ✅ No words for position, size, colour value or layout components; readings are named through their tokens
- ✅ No feature beyond the PRD: the sentence, the count and the drivers are F-03; the month period is F-12, mentioned as a later period of the same control and not built here

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
