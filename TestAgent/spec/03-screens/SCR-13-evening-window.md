---
spec: 03-screens/SCR-13-evening-window
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-13 · Evening window

Trace: F-06, F-05
Surface: widget
Status: active

## Goal

Open the evening check-in at the reminder hour and finish it in one answer, without the app and without revealing the answer.
Success metric: from the activity's arrival a mood is saved in one interaction; the activity ends within one update once today has an entry; the window closes on its own; a locked display never shows a mood value.
First Glance: the question — the activity exists only while today has no answer, so the question is the whole reason it is there and the state line is read second.
Value contract: the check-in is present, the answer never is.

## Usage context

- Persona: PER-02 first (a tense evening between tasks), PER-01 second (the sofa at the reminder hour, phone face down until it lights).
- Moment and mood: the reminder hour the user chose in SCR-02 or SCR-11; the user is not in the app and may not want to open it.
- Comes from: ENTRY:live-activity — started by F-05's reminder when today has no entry; also visible through ENTRY:notification's activity action.
- Surface context: one activity type with four presentations — the Lock Screen presentation, Dynamic Island compact, Dynamic Island minimal and Dynamic Island expanded. On devices without a Dynamic Island only the Lock Screen presentation and the notification carry the controls.
- Lifecycle: starts at the reminder hour when today has no entry; updates when a check-in is saved from any surface; ends when today has an entry or when the window closes (the day changes, or the window reaches its declared length, whichever comes first). One activity at a time; a dismissed activity is not restarted that evening (DD-07).
- Tier: premium (F-06). Without the cached entitlement the activity is not started at all and the free notification path of F-05 still runs, so a free user loses nothing they had.

## Functional blocks

### SCR-13.B01 · Lock Screen presentation
Trace: F-06, F-05
Status: active

- Function: carries the window's one question on the Lock Screen and takes the answer in place; the entry is written by an App Intent without presenting a form (F-06).
- Data: the state line ("today has no entry yet" or "logged"), the question in the daily-question words of SCR-04, the four labelled mood words, and the no-decision answer ("rough day") from F-05. No mood value of an existing entry is ever rendered here.
- Actions: tapping a word writes the entry in place, confirms with `haptic.success` and ends the activity; "rough day" writes F-05's entry in place; tapping the state line hands off to the check-in question (SCR-04) for energy and tags.

### SCR-13.B02 · Dynamic Island compact
Trace: F-06
Status: active

- Function: keeps the window visible alongside the other activity while the user is in another app.
- Data: one word mark ("check-in") with the day's state as a shape — empty while today has no entry, filled once it does; no mood word, no count.
- Actions: tapping opens the check-in question (SCR-04); no control acts in place at this presentation.

### SCR-13.B03 · Dynamic Island minimal
Trace: F-06
Status: active

- Function: the smallest continuation of the same event, for when another activity holds the compact presentation.
- Data: the day's state as one shape only, with the app's mark; the shape distinguishes "no entry" from "logged" without a word.
- Actions: tapping opens the check-in question (SCR-04).

### SCR-13.B04 · Dynamic Island expanded
Trace: F-06
Status: active

- Function: the full question for a user who is already in another app and has a thumb on the Island.
- Data: the question, the four labelled words, and "rough day"; after the write, one line states "today has an entry" and the activity closes.
- Actions: tapping a word or "rough day" writes in place and ends the activity; touching and holding the activity opens the full question in SCR-04.

## Implementation options

### Pattern research

informed-by: references/visual-research/b7-pattern-targets/ANALYSIS.md#Group-A

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| 11 (b7) | the activity is designed as four presentations of the same event | designing every presentation, not only the Lock Screen one | leaving the activity hanging after the window | yes — it is the shape of this file and supports DD-07 (nothing to fail) |
| 17 (b7) | a control acts inside the surface without opening the app | one in-place action with immediate feedback | an action that silently fails | yes — DD-03, DD-02 |
| 02 (b7) | state one fact in words next to a value | a state phrased in words ("no entry yet") | a bare number | yes — DD-05 |
| 26 (b7) | micro forms carry one value each | a single state shape for the smallest presentations | a gauge without its label | partly — the label is the condition; B03 is the one place a label cannot fit, and the shape must then be unambiguous |

### Block SCR-13.B01

| Criterion | Option A: state and one control | Option B: the question with its four words |
|---|---|---|
| Steps for the main task | 2 — the control opens the question, then one answer | 1 — one answer on the Lock Screen |
| Fit with DD-03 | weak — the question lives behind another tap | strong — the question is the surface |
| Fit with DD-05 | one labelled control, no vocabulary | four plain-language words, each its own answer |
| Informed by | keep 17 alone | keep 02 with keep 17, Group A |
| Risk / build cost | low — one intent, no parameter | medium — four intent buttons inside the activity, entitlement read in the extension |
| Accessibility | one target, one label, easy to hit | four targets that must keep apart on a Lock Screen; each reads its word and state; the whole presentation stays one VoiceOver group |

**Choice:** B — because the reminder exists to be answered once (DD-03) and the words are the question, not the answer, so nothing about the user's day is disclosed by showing them. A would still be correct and loses one tap for nothing; it remains the fallback where the interactive-intent budget is exhausted.

## Delight moments

- The question is on the display the phone already shows when it lights, and one touch ends the activity — the evening is answered without a session, with one haptic and no message (DD-03, DD-02).
- When the entry is already saved elsewhere, the activity simply closes on its next update and the Lock Screen returns to today's state; nothing announces a missed window (DD-07).

## Edge cases

- First launch: the activity cannot start before onboarding has run and a reminder hour exists; with no reminder there is no activity.
- No data: the pre-sentence state is irrelevant here — the question is the same on day one and its answer is what creates the first entry.
- A lot of data: the activity reads one day and one state; it never aggregates.
- Error / lost permission: a failed write keeps the activity on screen with the labelled retry ("not saved · try again") and does not end the window; a lost notification permission leaves the free path intact (F-05).
- Stale data, app never opened: the activity reads the shared store on every update, so a write from the widget (SCR-12), the watch (SCR-14) or an intent (SCR-16) ends it at the next update; the day change ends it even if nothing else ran.
- Privacy redaction: the Lock Screen and both Island text presentations carry the question and the state, never an existing entry's mood word or shape; the activity ends at the write, so a logged answer is never rendered on a locked display. The state word "logged" is the most a locked device reveals.
- Premium gate: without the entitlement the activity never starts; the notification's own actions remain, so a free user is not pushed to the widget.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | Overridden per `02-design-direction` §7: the system draws the activity and the wallpaper sits behind the Lock Screen, so the app contributes no ground and separates its lines by `space.step` and weight only. |
| DD-02 | Overridden per §7: the system owns the tint of the activity, so the app adds no accent of its own and the four words share one weight until one is chosen. |
| DD-03 | B01 and B04 are the question itself, answered in one interaction; the state line hands the remaining context to SCR-04 rather than asking a second question here. |
| DD-05 | Every presentation names its state in words ("no entry yet", "logged") and every answer is a word; the shape in B03 only supports the word of the presentations that have room for it. |
| DD-06 | One reading per presentation: the question on the Lock Screen and the expanded Island, the state in compact, the state shape in minimal. |
| DD-07 | The window ends without a message, a dismissed activity is never restarted, and "logged" replaces any language of a missed evening. |
| DD-08 | Overridden per §7: no tonal grouping is available, so the activity never draws a container and relies on spacing and weight. |
| Privacy rule of §7 | The day's mood is not readable on a locked device: the presentations show the question and the existence of an entry, never its value (NFR-03). |

- Anti-goals respected: no chart without a sentence — no chart exists here · at most one question per screen — one question per presentation, and none once the entry exists · at most two type families — system type at the glance scale (`widget.type.glance`) · at most one accent per view — none added by the app; the chosen word takes weight only · no numeral without a label — no numeral appears · no gradient — none · mood never carried by colour alone — the state is a shape plus a word, and no mood value is shown at all.
- Target overrides restated: DD-01, DD-02, DD-04 and DD-08 are overridden exactly as §7 declares for the widget surface — no white page ground, no long sentence, no tonal grouping, no app accent.
- Signature motifs used: the today tint is absent (the system owns colour); the serif question is carried in the widget's own scale rather than the serif, because the Lock Screen presentation is not a page; the dot row is not used — a window is not a week.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` a finished batch); every pattern row says whether it fits the direction
- ✅ Direction check cites the governing DDs, every anti-goal, the target overrides, the privacy rule and the signature motifs; verdict "on direction"
- ✅ `Surface: widget` is declared in `01-prd` `targets:` and matches `_inventory.md`
- ✅ No `Kind:` line, as required for a non-iPhone surface
- ✅ Served F-06 and F-05 carry matching targets; four blocks, one per presentation, with SCR-04 named as the hand-off
- ✅ Every block has `Trace:` to F-06 (B01 also F-05) and matches `_inventory.md`
- ✅ Blocks ordered by value, each with data and actions
- ✅ Comparison of two viable options with a choice and a DD-based reason
- ✅ Delight moments traced to DD
- ✅ Edge cases cover first time, empty, error, stale data, the app never opened and privacy redaction
- ✅ No words for position, size, colour or layout components; the presentations are the only surface vocabulary
- ✅ No feature beyond the PRD; the start, update and end triggers come from F-05 and F-06

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
