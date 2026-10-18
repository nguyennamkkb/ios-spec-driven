---
spec: 03-screens/SCR-01-first-checkin
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-01 · First check-in

Trace: F-01
Kind: onboarding
Surface: iphone
Status: active

## Goal

Log the first real check-in — a mood and an energy level — while the app says why it asks, so the first entry exists before any explanation of the product.
Success metric: ≥ 70% of new users leave the step with an entry written, in ≤ 4 interactions and ≤ 20 s from first launch (KPI-01, KPI-02).
First Glance: the check-in question must be the first thing understood, so the user realises they are already doing the app's one job rather than reading about it; the reason and the step position stay quiet until the question is answered, and the way past is present from the first view without competing.
Value contract: one answer is a whole check-in and it already counts — after a week of entries the app will say in one sentence what moved the mood (F-03), and the entry never leaves the phone (NFR-03).
Information budget: focal — the day's one question with its answer set; supporting — the plain line under each mood word and the energy level that completes the same entry; contextual — one line on what the entries will produce and one on privacy; deferred — tags and the note (SCR-05) and every weekly reading (SCR-03); suppressed — product features, an illustration (TOK-23 admits none on this path), and any second question that is not yet open.

## Usage context

- Persona: PER-01 on the first run; PER-02 takes the same path (PRD §1, one flow for both).
- Moment and mood: first launch, phone in one hand, curious and slightly sceptical — the user has dropped two mood apps before and does not want a tour (PER-01).
- Comes from: `ENTRY:first-launch` after the launch image.
- Surface context: iPhone in hand; the launch image resembles this step, so the question appears without a brand moment (see `_inventory.md`).

## Functional blocks

### SCR-01.B01 · The first check-in

Trace: F-01
Status: active

- Function: ask the day's one question in the real check-in, answer it with a labelled mood, and complete the same entry with an energy level — the first entry is written here, not demonstrated on sample data.
- Data: the day label "Today, Sat 18 Oct"; the question "How did today feel?"; five mood answers, each a word plus one plain line (Low — "heavy and flat; today cost more than it gave"; Down — "under the weather, but still moving"; Even — "nothing pulled either way"; Good — "steady, and a few things went well"; High — "light and awake; glad the day happened"); the chosen answer read back as word plus line; three energy levels, each a word plus one plain line (Spent — "the day took more than it gave"; Enough — "got through it with nothing to spare"; Full — "there is still something in reserve"); the saved time after commit.
- Actions: choose one mood (`haptic.select`); change it before committing; commit "Save today" (`haptic.success`), which writes the entry and reveals the energy beat; choose one energy level, which writes it to the same entry without a second commit; close without saving, which writes nothing.

### SCR-01.B02 · Why the app asks

Trace: F-01, NFR-03
Status: active
Static: true

- Function: give the reason for the question in two sentences, so the ask does not read as a form collecting data; the reason follows the question, never leads it.
- Data: "One question now, because a day is easier to read back than to remember. After a week of entries the app says one thing about what moved your mood — worked out on this phone, never sent anywhere." (UI copy)
- Actions: none — reading only; it can be passed without interacting.

### SCR-01.B03 · The way past this step

Trace: F-01
Status: active

- Function: keep the way past visible and free, state where the user is in the first run, and make clear that skipping costs no progress.
- Data: "Step 1 of 2"; the skip label "Skip for now"; a line that skipping leaves today unanswered but leaves nothing broken.
- Actions: skip → no entry is written, the answer in progress is discarded, and the run moves to SCR-02; answering and finishing → the run moves to SCR-02 with today's entry written.

## Implementation options

### Pattern research

informed-by: references/visual-research/b4-pattern-checkin/ANALYSIS.md#Group-A, references/visual-research/b6-pattern-onboarding-paywall/ANALYSIS.md#Group-A

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b6 KEEP 01 | one idea and one action per step, with the way past always reachable | the step is a real action, not a message about one | a deck of feature pages | yes — DD-03: the step is the check-in itself |
| b6 KEEP 10 | a question whose options carry a word and a picture, with skipping costing nothing | the free skip and the default | a required quiz | yes — DD-07 for the skip; the picture is dropped and the word kept (DD-05) |
| b4 KEEP 03 | one question, one answer set, one commit | the answer set carries the whole decision; the commit is the only accented control | a second question on the same view | yes — DD-03, DD-02 |
| b4 KEEP 32 | every option carries a word plus a plain description | the description is what lets a user who cannot name the feeling answer (MKT-07) | an unlabelled emoji set | yes — DD-05 |
| b4 MAYBE 25 | an illustrated check-in | the answer set only | an illustration outranking the question | no — DD-03; recorded as a rejected shape, no illustration is used |

### Block SCR-01.B01

| Criterion | Option A: try the real check-in inside onboarding | Option B: explain the app first, then hand over to SCR-04 |
|---|---|---|
| Steps for the main task | 3–4 interactions and the entry exists before the step ends | one extra page, then the same 3–4 interactions on another screen |
| Fit with DD-03 | the question is the step; nothing sits between launch and the first answer | an explanation occupies the first reading, so the question arrives second |
| Informed by | b6 Group A (KEEP 01) and b4 Group A (KEEP 03, 07) | b6 KEEP 01 read as a message page before the task |
| Risk / build cost | the check-in controls are reused from SCR-04, so the extra cost is the onboarding framing only | cheaper to build, but the first screen has to earn a step the user did not ask for, and the step duplicates SCR-04 |
| Accessibility | one open answer set, each option labelled with a word and a line; the energy beat opens after the mood | the user must read and dismiss a page with no control before any answer exists; longer at the largest text size |

**Choice:** A — because DD-03 makes the question the interface, and the first-run value here is the entry itself; b6 Group A's "one idea per step" is honoured by making the idea an action (KPI-01), while a message page would put the app's explanation before its only job.

## Delight moments

- The moment the entry is written, today's mark changes from empty to the chosen mood and one line says what the week will do with it ("From entries like this one, one sentence a week") — the app has already started rather than promised; the feeling is of being underway (DD-03, DD-07).
- The chosen mood reads back with its plain line before the commit, so a user who could not name the feeling sees their day in words they recognise — the feeling is recognition, not data entry (DD-05, MKT-07).

## Edge cases

- First launch: this is the first launch; the launch image resembles the step, so nothing flashes before the question.
- No data: the step is the no-data state — no previous entry, no week, no dot row, and nothing is shown as if it existed.
- A lot of data: on a reinstall with CloudKit entries restored, the step is skipped entirely; if it is reached with today already answered, B01 says so and offers to amend today instead of writing a duplicate.
- Error / lost permission: no permission is required (CloudKit needs none). If the save fails, the answer and the energy choice stay, one line says the entry was not written, and a retry is offered; the step never shows the entry as saved and the skip remains available.
- Skipping halfway: the way past is present from the first view; skipping discards an uncommitted answer, writes nothing, and moves the run to SCR-02.
- Opening the app again before onboarding is finished: the run resumes at the beat where it stopped; a committed mood is not asked again and the energy beat is waiting; an uncommitted answer is not stored.
- The largest text size: the five moods become a longer reading but keep their words and lines, the reason can be passed without being read, the way past stays reachable, and only one answer set is open at a time.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-03 | B01 is the step and the question comes before anything else; B02's reason follows the question; energy opens only after the mood is answered, so one question is open at a time. |
| DD-05 | every mood and energy option is a word plus a plain line; the skip is a labelled word, not an icon; the selected answer reads back as a sentence. |
| DD-02 | the accent appears only on "Save today", and only once an answer exists; the mood answers stay neutral and the chosen one is marked by word, shape and state. |
| DD-07 | skipping costs nothing and is not framed as missing out; no streak, no count of missed days, and no prompt to explain a low answer. |

- Anti-goals respected: no chart appears at all and no count is shown without a word around it (`DD-04`); one question is open at a time, with energy as the same entry's second beat after the mood (`DD-03`); only the serif question and system type are used (`DD-05`); the accent sits on the commit alone (`DD-02`); no numeral appears without a label — "Step 1 of 2" is labelled as the step (`DD-06`); nothing in the step uses a gradient (`DD-08`); mood is carried by word, plain line and shape, never by colour alone (`DD-05`).
- Signature motifs used: the serif question (the daily question, TOK-10) and the today tint on the day being recorded (TOK-02); no dot row and no weekly reveal, because there is no week yet, and no imagery, because TOK-23 admits the illustration only in the pre-sentence state and the question must lead here.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` a finished batch); every pattern row says whether it fits the direction
- ✅ Direction check cites the governing DDs, every anti-goal and the signature motifs; verdict "on direction"
- ✅ `Surface:` is iphone and matches `_inventory.md`
- ✅ (Splash/onboarding) Kind is onboarding, iPhone surface only, skippable, with no terms, rating prompt or iOS how-to
- ✅ (Non-iPhone surface) not applicable — this is an iPhone screen
- ✅ Every block has `Trace:` to an F or NFR, matching `_inventory.md`
- ✅ Blocks ordered by value, with data and actions
- ✅ Comparison of 2 options with a choice and a DD-based reason
- ✅ Delight moment traced to DD
- ✅ Edge cases: first time, empty, error, plus skip, resume and the largest text size
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
