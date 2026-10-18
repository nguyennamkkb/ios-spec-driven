---
spec: 03-screens/SCR-04-checkin-question
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-04 · Check-in question

Trace: F-01, F-06
Kind: main
Surface: iphone
Status: active

## Goal

Answer how today felt, and have that answer saved as today's entry, with one question.
Success metric: an entry is saved in ≤ 2 interactions (answer and commit) and ≤ 5 s, and ≥ 90% of opened check-ins end in a saved entry (KPI-02).
First Glance: the question must be read before any answer is weighed — the user should feel asked, not processed; the commit stays quiet and unusable until an answer exists, and only then becomes the one accented control (DD-02).
Value contract: my answer is the entry — nothing else is required here, energy and context are optional afterwards (SCR-05), and the same entry is what a widget, Live Activity or Siri produces (F-06).
Information budget: focal — the question and its five words; supporting — the one plain line under each word; contextual — the day being recorded and, when relevant, that today already has an entry; deferred — energy, tags and the note (SCR-05), and every reading of history (SCR-06–SCR-08); suppressed — the week, the weekly sentence, any chart, any streak, and any explanation of the app.

## Usage context

- Persona: PER-01 on the sofa around 22:00, tired and slightly guilty about a low day; PER-02 between two meetings, tense with 20 seconds to spare (PRD §3).
- Moment and mood: the day is over or interrupted; the user wants it recorded before it fades, and a low day must cost exactly what a high day costs (MKT-06).
- Comes from: SCR-03's check-in control, the evening notification (F-05), the widget and the Live Activity (F-06), and the Siri or Shortcuts intent (F-06).
- Surface context: iPhone in hand; entered from another surface, the same question opens and the entry written is the same record the app shows (NFR-07).

## Functional blocks

### SCR-04.B01 · The day's question

Trace: F-01, F-06
Status: active

- Function: ask one question, offer one answer set, and write the entry on one commit — the whole check-in except the optional context.
- Data: the day label "Today, Sat 18 Oct"; the question "How did today feel?"; five answers, each a word plus one plain line (Low — "heavy and flat; today cost more than it gave"; Down — "under the weather, but still moving"; Even — "nothing pulled either way"; Good — "steady, and a few things went well"; High — "light and awake; glad the day happened"); the selected answer read back as word plus line; the saved time, e.g. "22:04".
- Actions: choose one answer (`haptic.select`); change it before committing; "Save today" (`haptic.success`) writes the entry and continues to SCR-05; close without saving leaves today unchanged. Before an answer the commit is disabled and keeps its label (the state matrix disables by state, never by colour alone).

### SCR-04.B02 · The cost, stated once

Trace: F-01
Status: active
Static: true

- Function: state the price of the check-in in one line before the answer, so the user knows the question is the whole cost and the context afterwards is optional.
- Data: "About five seconds. Energy and context are optional, after." (UI copy)
- Actions: none — reading only.

### SCR-04.B03 · A day that already has an entry

Trace: F-01, F-06
Status: active

- Function: when today is already recorded, say so before the answer and let the user choose between another check-in for the same day (F-04 allows several) and changing the entry that exists.
- Data: today's mark and word with its time, e.g. "Today · Low · 08:12"; a count when there is more than one, e.g. "3 check-ins today"; the entry written here is added, never merged over an earlier one.
- Actions: continue with a new check-in; open SCR-06 to change the existing entry; close without saving.

## Implementation options

### Pattern research

informed-by: references/visual-research/b4-pattern-checkin/ANALYSIS.md#Group-A, references/visual-research/b4-pattern-checkin/ANALYSIS.md#Group-B

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b4 KEEP 03 | one question, one answer set, one commit | the answer set carries the whole decision; the commit is the only accented control | a second question on the same view | yes — DD-03, DD-02 |
| b4 KEEP 07 | the question is the screen's own title and the answers are its only controls | nothing but the question and its answers | a selection marked by hue alone | yes — DD-03, DD-05 |
| b4 KEEP 09 | one shape, one word as the answer, one commit | the answer is a word, not a number | a numeric scale | yes — DD-05 |
| b4 KEEP 11 | the time cost is stated in words before the answer | the promise line, kept to what the app can keep | a promise the app cannot keep | yes — DD-03, and it supports KPI-02 |
| b4 KEEP 16 | selection carried by shape and fill, not by hue | the answer is marked twice | selection marked by colour only | yes — mood never carried by colour alone |
| b4 KEEP 32 | every option carries a word plus a plain description | a vocabulary that includes the user who cannot name the feeling (MKT-07) | an unlabelled emoji set | yes — DD-05 |
| b4 MAYBE 25 | an illustrated check-in | the answer set only | an illustration outranking the question | no — DD-03; recorded as a rejected shape |

### Block SCR-04.B01

| Criterion | Option A: the mood alone, context afterwards | Option B: mood and energy answered on the same view |
|---|---|---|
| Steps for the main task | 2 interactions to a saved entry; energy and tags are optional afterwards | 3 interactions, all required before anything is saved |
| Fit with DD-03 | one open question; the entry exists as soon as the mood is answered | two answers stand before the save, which is the form the category's reviews describe (MKT-01) |
| Informed by | b4 Group A (KEEP 03, 07, 09, 11) and Group B (KEEP 32) | b4 MAYBE 15's "rating then context" inverted into two answer layers, and the literal reading of F-01's user value |
| Risk / build cost | needs SCR-05 to exist so energy is never lost — it does, and the check-in flow owns both screens | one view fewer, but changing energy later means re-answering the whole check-in, and the screen grows with every future field |
| Accessibility | one answer set per view, each option a label, a word and a value for VoiceOver | two answer sets to traverse before the commit, and a much longer reading at the largest text size |

**Choice:** A — because DD-03 makes the question the interface and MKT-01's failure is exactly a multi-field entry; one answer is the product's advantage, while B's second answer before the save turns the question back into a form. (CR-01 raises the wording of F-01's user value.)

## Delight moments

- The chosen answer reads back as a sentence — word plus plain line — before the commit, so the user recognises their day instead of confirming a datum; the feeling is being understood (DD-05, MKT-07).
- A low answer is met at exactly the same speed as a high one, with no field asking why and no change in tone; the feeling is that a bad day is allowed to be recorded (DD-07, MKT-06).

## Edge cases

- First launch: SCR-01 owns the first entry; this screen's first-launch state appears only when onboarding was skipped and the check-in is started from SCR-03.
- No data: no existing entry, so B03 is absent and the question with its promise is the whole screen.
- A lot of data: several check-ins today → B03 names the count and the latest time; the new answer is added as another check-in and nothing is overwritten; history is not shown here.
- Error / lost permission: no permission is required. If the save fails, the answer stays selected, one line says the entry was not written, and a retry is offered; no success haptic, and the state never claims the entry exists; a retry writes once.
- Skipping halfway: closing without committing writes nothing and leaves today as it was; an uncommitted answer is not kept as a draft.
- Opening the app again before finishing: the screen opens on the question; if the mood was already committed, the check-in continues in SCR-05 and is not asked again here.
- The largest text size: the five answers become a longer reading but keep their words and lines; the question stays the first reading, the commit stays reachable, and the promise line can be passed without being read.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-03 | B01 is the screen; the promise (B02) and the existing-entry line (B03) stay secondary, and energy, tags and the note are deferred to SCR-05. |
| DD-05 | every answer is a word plus a plain line; the selected answer reads back as a sentence; no emoji-only set and no numeric scale. |
| DD-02 | the accent is on the commit alone and appears only once an answer exists; the chosen answer is marked by word, shape and state, never by the accent. |
| DD-06 | one reading: the question. B03 adds a line about today, not a second metric, and no history is visible. |
| DD-07 | a low answer costs what a high answer costs and never asks for a reason; no streak, no missed-day state and no count of days. |

- Anti-goals respected: no chart appears and no count stands without a word (`DD-04`); one question, one answer, one commit (`DD-03`); only the serif question and system type are used (`DD-05`); one accent, on the commit (`DD-02`); every numeral is labelled — "22:04" is a time and "3 check-ins today" is a labelled count (`DD-06`); no gradient (`DD-08`); mood is carried by word, plain line and shape, never by colour alone (`DD-05`).
- Signature motifs used: the serif question (TOK-10) and the today tint on the day being recorded (TOK-02); no dot row and no weekly reveal, because the check-in is one day and the week belongs to SCR-03 and SCR-08.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` a finished batch); every pattern row says whether it fits the direction
- ✅ Direction check cites the governing DDs, every anti-goal and the signature motifs; verdict "on direction"
- ✅ `Surface:` is iphone and matches `_inventory.md`
- ✅ (Splash/onboarding) not applicable — Kind is main
- ✅ (Non-iPhone surface) not applicable — this is an iPhone screen
- ✅ Every block has `Trace:` to an F or NFR, matching `_inventory.md`
- ✅ Blocks ordered by value, with data and actions
- ✅ Comparison of 2 options with a choice and a DD-based reason
- ✅ Delight moment traced to DD
- ✅ Edge cases: first time, empty, error, plus a day with several check-ins, skip and the largest text size
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
