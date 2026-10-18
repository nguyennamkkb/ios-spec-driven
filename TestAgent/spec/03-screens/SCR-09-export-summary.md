---
spec: 03-screens/SCR-09-export-summary
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-09 · Export summary
Trace: F-10
Kind: main
Surface: iphone
Status: active

## Goal

Produce a summary to hand to a therapist.
Success metric: a period is chosen and one readable document is produced in ≤ 3 actions from opening the screen, with no assembly step in between.
First Glance: the summary the therapist will read must win before any format or action is offered, because PER-02's complaint is handing over "a CSV nobody reads" (MKT-04) and only seeing the sentences removes that fear.
Value contract: "this is the same reading you already trust, for the period you choose, in one document; the raw rows are beside it as a plain CSV."

## Usage context

- Persona: PER-02 (primary — the session on the calendar); PER-01 (a first therapist, or a practitioner who asked for a record).
- Moment and mood: the morning of a therapy session, slightly anxious, deciding how much to reveal; or the Sunday evening before it, calm, planning.
- Comes from: SCR-08 (the week insight, taking it further), SCR-11 (the export entry in the data group), and SCR-10 when the export is still locked.
- Surface context: iPhone in hand, one-handed, often with a minute to spare before leaving the house.

## Functional blocks

### SCR-09.B01 · The summary for the chosen period
Trace: F-10
Status: active

- Function: show exactly the reading the document will carry — the period's sentences, the drivers behind them with their counts, and the notes in the user's own words — before any file exists. The period is the first decision, not a setting: the last 30 days, the last 90 days, or a range the user names (for example, since the previous session).
- Data: the period in words ("21 Sep – 18 Oct"); three to four sentences of ≤ 14 words each, each with the count behind it ("4 of the 7 low days had work after 20:00"); every driver with its count; up to six notes quoted whole, a 40-word note included at its full length and never cut mid-sentence; and the number of days with an entry against the days in the period ("21 of 28 days have an entry").
- Actions: choose the period; open one sentence to see the entries behind it (the same expansion as SCR-08); include or leave out the notes — a consent decision, since notes are the most personal thing in the record.

### SCR-09.B02 · Produce the document
Trace: F-10
Status: active

- Function: produce the summary as one shareable document of at most two pages — the same words the user just read, opening with the period and the number of entries behind it, with nothing reinterpreted at export time.
- Data: the document's name ("MoodTracker summary · 21 Sep – 18 Oct"); its length ("two pages"); the line naming what leaves the phone and what does not ("notes included, tags in words, no raw timestamps beyond each entry").
- Actions: preview the document as it will read; share it through the system share surface, including print and save to Files.

### SCR-09.B03 · The plain CSV
Trace: F-10
Status: active

- Function: offer the raw rows for anyone who wants them, with a first line that names every column so a therapist or a spreadsheet can read it without a legend.
- Data: one row per entry — date and time, mood word, energy word, the tags in words, the note, and the surface the entry came from (app, widget, Live Activity, Apple Watch, Siri). A 90-day period at three check-ins a day is about 270 rows; the full history is offered in the same file with its row count stated first ("1,140 rows").
- Actions: share the CSV; read the row count before sharing it.

### SCR-09.B04 · What this document is not
Trace: F-10
Status: active
Static: true

- Function: say in words what the summary does not claim, so the user can hand it over without having to defend it in the session.
- Data: "a record of what you logged, with the counts — not a diagnosis, not a clinical scale, not a prediction"; "the file is produced on this phone and leaves it only when you share it" (NFR-02, NFR-03).
- Actions: none — read only.

## Implementation options

### Pattern research

informed-by: references/visual-research/b5-pattern-history/ANALYSIS.md#Group-B, references/visual-research/b6-pattern-onboarding-paywall/ANALYSIS.md#Group-A

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b5 KEEP 05 | the period explained by one sentence, with the count under it | the sentence as the unit of the summary, counts as its evidence | a chart on the same reading | yes — DD-04: sentences carry the finding, the chart stays optional disclosure |
| b5 KEEP 13 | drivers as named entries with their strength | drivers as words with counts, never a second view of the same numbers | a visualisation of data already stated in words | yes — DD-05, DD-06: labelled, one reading |
| b5 KEEP 14 | a period control with the standouts of the chosen period | the period as the first decision, which also carries F-12 later | two periods compared at once | yes — DD-06: one period, one reading |
| b6 KEEP 12 | numbered steps plus a preview of the result | preview the outcome before the work is done | an explainer longer than two steps | yes — DD-05: the document is read in its own words before it is produced |

### Block SCR-09.B01

| Criterion | Option A: one reading, the period chosen once | Option B: a document builder |
|---|---|---|
| Steps for the main task | 3 — open, name the period, produce | 6–8 — open, name the period, choose sentences, choose drivers, choose notes, order them, produce |
| Fit with DD-04 | yes — the document is the sentence set the user already reads, and the export adds no new claim | partly — assembling the sentence invites rewriting it, which turns the product into a report writer |
| Fit with DD-06 | yes — one reading for one period, with the entries behind a sentence only on request | no — selection and result sit in one view, two readings at once |
| Informed by | b5 KEEP 05, 13, 14 | b5 KEEP 13 read as a selection screen |
| Risk / build cost | the reading and the document must share one renderer so they cannot drift; one renderer to build and test | a larger surface with more states, and the therapist can receive a curated selection the user later remembers differently |
| Accessibility | the period is the only control, and the preview is text that VoiceOver reads in order | several targets per entry plus reordering, the hardest operation at the largest Dynamic Type |

**Choice:** A — DD-04 makes the sentence the product, so a summary the user has to assemble would be a second product; DD-06 forbids showing the selection and the result in one view. The single inclusion decision kept is notes, which is a consent question under NFR-03, not a composition question.

## Delight moments

- Choosing the period offers "since your last session" as words, remembered from the previous export, so the second hand-over costs one decision instead of a date range — the user feels the app kept their rhythm rather than their diary (DD-05).
- The document closes with the days that have an entry beside the days that do not, before anyone has to ask — the user feels they are handing over evidence, not a defence (DD-07).

## Edge cases

- First visit on the free tier: the screen states that the export belongs to premium, names what stays free, links to SCR-10, and produces nothing; a document already shared earlier is untouched.
- No data in the chosen period: the period line says "no entries between 12 Sep and 18 Oct" and offers the last 90 days rather than producing an empty document.
- A lot of data: three years of entries — the summary stays at three or four sentences, the document at two pages, and the CSV carries every row with its count stated before sharing.
- No notes: the document says "no notes in this period" instead of leaving a title with nothing under it.
- Error: the document cannot be produced (storage full) → a status line in words, a retry, and the CSV still offered.
- Lapsed subscription: the screen stops producing new files and says so; nothing already produced or stored is deleted (NFR-10).

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-04 | B01 is the sentences with their counts; B02 carries the same sentences into the document and B03 the raw rows, so no chart is needed to make the finding |
| DD-05 | Every value is a word: mood and energy as labels, tags in words, the period named in words, a CSV whose first line names every column (B03); B04 states the document's limits |
| DD-06 | One reading per view — the period, then its sentences; the entries behind a sentence appear only when opened |
| DD-07 | The closing line and B04 report days with and without an entry as a record, never as a missed count |

- Anti-goals respected: no chart without a sentence — the screen carries no chart at all, and an expansion shows entries, not a chart; at most 1 question per screen — the only decision is the period, a choice of range rather than a question about the user; at most 2 type families — the sentences in `type.sentence`, everything else in system type; at most 1 accent colour per view — the produce action is the only accent, and it is this screen's commit; no numeral without a label — every count sits inside a sentence or beside its label ("21 of 28 days"); no gradient anywhere — flat type on the page ground, and the document carries the same; mood never carried by colour alone — every mood in the summary is a word, and the mark appears only beside its word.
- Signature motifs used: the serif sentence (the summary and the document are `type.sentence`); a hairline only at the period boundary, because the period is the one input here. The today tint is not used — nothing on this screen is today, and tinting a period would claim it is.
- Verdict: on direction

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` two finished batches); every pattern row states whether it fits the direction
- ✅ Direction check cites the governing DDs (DD-04, DD-05, DD-06, DD-07), every anti-goal of the chosen direction and the signature motifs; verdict "on direction"
- ✅ `Surface:` is iphone and matches `_inventory.md`
- ✅ (Splash/onboarding) Not applicable — this screen is a main iPhone screen
- ✅ (Non-iPhone surface) Not applicable — `Surface: iphone`
- ✅ Every block has `Trace:` to F-10, matching `_inventory.md`
- ✅ Blocks ordered by value (the reading, the document, the rows, the limits), each with data and actions
- ✅ Comparison of 2 options with a choice and a DD-based reason
- ✅ Delight moments traced to DD
- ✅ Edge cases: first time, empty, a lot of data, error, lapsed premium
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond `01-prd` F-10 — the period choice serves "the period" in F-10, and the notes inclusion serves the NFR-03 consent rule

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
