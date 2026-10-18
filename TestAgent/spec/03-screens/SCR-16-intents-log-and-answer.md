---
spec: 03-screens/SCR-16-intents-log-and-answer
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-16 · Log and answer

Trace: F-06
Surface: extension:intents
Status: active

## Goal

Log a mood or an energy level, or hear this week's short form, without opening the app.
Success metric: one utterance or one control tap completes the intent and returns a labelled string within one second, with no second step and no app launch (NFR-08).
First Glance: the returned string is the whole surface — one labelled answer, read or heard once, with no chrome around it.
Value contract: every answer says what it is; a bare number never comes back.

## Usage context

- Persona: PER-02 (between meetings, phone in hand, Siri or the Control Center control), PER-01 (a shortcut at the reminder hour).
- Moment and mood: the user is inside another app, on the Lock Screen, or talking to Siri; the app's UI is the last thing they want to open.
- Comes from: ENTRY:shortcut (Siri, Shortcuts) and ENTRY:extension (the Control Center control), both listed in the app's shortcut set.
- Host and its constraints: Siri, the Shortcuts app and the Control Center control own the chrome, the colour and the display budget. The extension has no ground, no accent and no grouping of its own, and finishes inside the extension's memory and time budget (NFR-08).
- Fixed intent set: log a mood, log an energy level, and answer with the short form of this week's sentence. It never browses history, never offers a second question and never opens the app to finish an answer (`02-design-direction` §7, DD-03).
- Tier: premium (F-06). The entitlement is read from the shared container; without it the intent returns one labelled line and points to SCR-10 without writing.

## Functional blocks

### SCR-16.B01 · Log one answer in place
Trace: F-06
Status: active

- Function: takes one labelled answer — a mood or an energy level — writes it as today's entry and confirms in words, all inside the extension (NFR-07, NFR-08).
- Data: the four mood words or the four energy levels, each already named by the user in the utterance; the returned string is "Today: steady, logged." or "Energy: some, logged.", and an existing entry keeps its other values.
- Actions: writes into the App Group store through the shared model; on failure returns "Not saved — open MoodTracker to finish" and hands off to today's page (SCR-03) so nothing is lost (NFR-08); the answer itself is never written without the confirmation being returned.

### SCR-16.B02 · Answer with the week's short form
Trace: F-06
Status: active

- Function: reads the one reading the sentence layer can state inside a host's display budget — the declared short form, the same string the widget carries (SCR-12.B04).
- Data: the driver and its direction in at most five words ("sleep lifts your mood"), or the honest pre-sentence line ("not enough entries yet — two more days"); never the long sentence, never a numeral on its own.
- Actions: read-only. A follow-up link to the week insight (SCR-08) is offered only when the host provides one, and never required to get the answer.

### SCR-16.B03 · The Control Center control
Trace: F-06
Status: active

- Function: the one-tap host for B01 — the control presents the four labelled words in its own surface and logs the chosen answer without launching the app.
- Data: the four mood words, then the same labelled confirmation as B01; no history, no tag list, no second question.
- Actions: tapping a word writes and shows the confirmation; a failure shows the labelled line and opens SCR-03; the control never navigates anywhere on success.

## Implementation options

### Pattern research

informed-by: references/visual-research/b7-pattern-targets/ANALYSIS.md#Group-A

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| 02 (b7) | state one fact in words next to a value | the returned string names what it is ("steady"), never a bare number | a numeral without a label | yes — DD-05, the rule behind `extension.answer.text` |
| 17 (b7) | a control acts in place, with immediate feedback | one action, one confirmation, no navigation | an action that silently fails | yes — DD-03, NFR-08 |
| 21 (b7) | one idea per surface | one intent, one answer | a surface that carries two jobs | yes — DD-03 |
| 36 (b7) | values keep their label at the smallest size | a label even where the host truncates | values distinguished by colour only | yes — DD-05; the string must survive the host's budget |

### Block SCR-16.B01

| Criterion | Option A: one intent per answer, with a fixed labelled parameter | Option B: one intent that asks which value, then the answer |
|---|---|---|
| Steps for the main task | 1 utterance or 1 tap | 2 turns — a question, then the answer |
| Fit with DD-03 | strong — one interaction, one answer | weak — a second question inside the intent |
| Fit with NFR-08 | finishes in one call inside the budget | two calls, more time and more memory in the extension |
| Informed by | keep 17 with keep 02, Group A | a dialogue convention, no pattern in the batch |
| Risk / build cost | low — a fixed enum parameter and one write | medium — intent chaining, a disambiguation state and its error paths |
| Accessibility | one labelled parameter, resolvable by voice, VoiceOver, Switch Control or the control's own target | two confirmations, and a disambiguation step that is hard to hear in one pass |

**Choice:** A — because the intent must finish in one call without launching the app (NFR-08) and the fixed vocabulary already removes the need for a second question (DD-03); B would add a turn and a failure mode for no information the answer does not already carry.

## Delight moments

- The confirmation names what was recorded ("Energy: some, logged.") instead of saying "done", so the user can trust the entry without opening the app (DD-05).
- When there is no sentence yet, the answer says so in one plain line and gives the number of days still needed — the product owns the empty state instead of a generic error (DD-04, DD-07).

## Edge cases

- First launch, app never opened: no intent writes before the first check-in exists, because onboarding owns that entry (SCR-01); the intent returns one labelled line and hands off to SCR-01.
- No data: B02 returns the pre-sentence line; B01 and B03 work on the very first day.
- A lot of data: the extension reads only the tag list and the current day (NFR-08); the short form is computed at call time and never reads a cached sentence older than the current week.
- Error / lost permission: a failed write returns the labelled line and the explicit hand-off to SCR-03; a lapsed entitlement returns the labelled premium line and points to SCR-10 without writing.
- Stale data, app never opened: the string is computed from the shared store at call time, so a check-in made in the widget or on the watch is already visible to the next intent.
- Privacy redaction: a spoken answer is public by nature, so the intent returns the label the user just gave and never a different day's mood; on a locked device the intent requires unlock before it writes or answers, matching the redaction rule of SCR-12 and SCR-13 (NFR-03).
- Host truncation: the short form is written to fit the declared display budget of each host; a string that would be cut is shortened before it is returned, never truncated by the host (`extension.answer.text`).

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | Overridden per `02-design-direction` §7: the host owns the chrome, so the extension draws no ground and groups nothing; it returns one line or performs one write. |
| DD-02 | Overridden per §7: the extension adds no accent of its own and never competes with the host's control colour. |
| DD-03 | One intent, one answer, no second question and no browsing (B01, B03); the short form answers a question that was already asked once a week (B02). |
| DD-04 | B02 is the sentence layer's only appearance here, and only in its declared short form. |
| DD-05 | Every returned string carries its label — "steady", "energy: some", "5 of 7 days" — and a bare number is never returned (`extension.answer.text`). |
| DD-07 | A missing sentence says how many days are still needed instead of what the user failed to do; no streak and no missed-day line. |
| DD-08 | Overridden per §7: no tonal grouping and no second floating layer exist in the extension. |

- Anti-goals respected: no chart without a sentence — no chart and no image is returned · at most one question per screen — one intent, one answer · at most two type families — the host's type only · at most one accent per view — none, the host draws it · no numeral without a label — every count arrives inside a labelled phrase · no gradient — none · mood never carried by colour alone — the answer is a word.
- Target overrides restated: DD-01, DD-02 and DD-08 are overridden exactly as §7 declares for the intents extension — no ground, no accent, no grouping; DD-04 is limited to the declared short form.
- Signature motifs used: the serif sentence is not used and only its declared short form appears; the today tint is absent; the dot row appears only as the labelled count inside B02's string when the sentence names one.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` a finished batch); every pattern row says whether it fits the direction
- ✅ Direction check cites the governing DDs, every anti-goal, the target overrides and the signature motifs; verdict "on direction"
- ✅ `Surface: extension:intents` is declared in `01-prd` `targets:` and matches `_inventory.md`
- ✅ No `Kind:` line, as required for a non-iPhone surface
- ✅ Served F-06 carries `Target: iphone, widget, extension:intents`; three blocks, no browsing, with SCR-01, SCR-03, SCR-08 and SCR-10 named as hand-off targets
- ✅ Every block has `Trace:` to F-06 and matches `_inventory.md`
- ✅ Blocks ordered by value, each with data and actions
- ✅ Comparison of two viable options with a choice and a DD-based reason
- ✅ Delight moments traced to DD
- ✅ Edge cases cover first time, empty, error, stale data, the app never opened and privacy
- ✅ No words for position, size, colour or layout components; the three hosts are the only surface vocabulary
- ✅ No feature beyond the PRD; the intent set is the fixed one from `02-design-direction` §7, and the mismatch with `01-prd` §2 is raised as CR-01

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
