---
spec: 03-screens/SCR-26-checkin-intent
version: 0.5
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-23
---

# SCR-26 · Check-in intent

Trace: F-11
Kind: main
Surface: extension:intents
Status: active

## Goal

Let Siri, Shortcuts or the Action button log today's mood without the user opening the app, and hand a fuller check-in to the app when it is needed.
Success metric: a mood-only intent completes in ≤ 2 s; the full check-in reaches `SCR-10` with the intent's answer already filled in.
First Glance: the system surfaces the intent's own title and the value it will save, because the user is confirming, not exploring.
Value contract: the system finishes the short case entirely; only a check-in with more than one scale needs the app.

## Usage context

- Persona: PER-02 (logging a mood from the Action button in a meeting) and PER-01 (Siri at the bus stop)
- Moment and mood: very short attention, hands occupied, in public
- Comes from: Siri, a Shortcut, the Action button
- Surface context: inside the system host — the intent sheet or the Shortcuts app; the app's own UI is not available, and the intent has no screen of its own

## Functional blocks

### SCR-26.B01 · The parameters
Trace: F-11
Status: active

- Function: accept the values the host passes in.
- Data: an optional mood level, an optional energy level and an optional stress level, each using the PRD's words; the spoken or typed value is shown before it is saved.
- Actions: the host asks for the missing ones; a value can be skipped.

### SCR-26.B02 · The confirmation
Trace: F-11
Status: active

- Function: state what will be saved and save it.
- Data: one line naming the values ("Steady, saved for today"), the time and what was not recorded ("21:10 · energy and stress not recorded"), and the one action "Open for a full check-in"; nothing else appears on the sheet.
- Actions: confirm; the entry is written to the shared store and the host shows the result.

### SCR-26.B03 · The hand-off
Trace: F-11
Status: active

- Function: open the app for the case the system cannot finish.
- Data: the values already given, carried into `SCR-10` with the remaining scales ready.
- Actions: open `SCR-10` with the app; used when the user asks for a full check-in, a note or a photo.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b9_25 (G4) | The intent detail lists the actions it will run, then one control to run it | The actions are listed before they run; one run control | A parameter the user cannot see | Yes — DD-03 |
| b9_18 (G3) | A sheet that shows exactly what will be sent, then one confirm | The preview is the confirmation | A confirm that repeats the preview | Yes — DD-02 |

### Block SCR-26.B02

| Criterion | Option A: a one-line confirmation of the value, then save | Option B: open the app for every check-in |
|---|---|---|
| Steps to log a mood | 1 spoken value, 1 confirm | Open the app, then the check-in steps |
| Fit with DD-01 | One accent on the confirm; nothing else on the sheet | The app's own hierarchy applies, but the cost is the extra step |
| Informed by | b9 G4, b9 G3 | none — no reference shows an intent that only opens an app |
| Risk / build cost | An App Intent, a parameter set, a store write | A deep link and no parameters |
| Accessibility | The host reads the value and the result; dictation needs no keyboard | Same, but with an app launch in between |

**Choice:** A — because MKT-01 names quick logging outside the app as the most requested missing surface, and the host can already carry a spoken value; sending the user into the app for a single word would defeat the point of the surface.

## Delight moments

- The host says "Steady, saved for today" and the Lock Screen widget updates with the new value, so the intent feels connected to the record without the app ever opening (DD-03).

## Image need

- none — the intent is the system's own surface with a line of text.

## Edge cases

- First launch: the intent needs no setup; a first run with no data still works and creates the first entry.
- No data: the intent is the fastest way to create the first entry, so it is never blocked by an empty store.
- A lot of data: the intent only writes today's entry; it never reads history.
- Error / lost permission: a failed save is stated in the host's result and nothing is lost; a note or photo request opens the app instead of failing.
- Ambiguous speech: the host asks which level was meant, offering the four words; nothing is guessed.
- Privacy: only the values the user says are stored; the intent never reads the microphone beyond the value.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent on the confirm; the sheet carries one line |
| DD-02 | The system finishes the short case; the app is only opened for what needs it |
| DD-03 | The value to be saved is shown before it is saved, in words |
| DD-06 | Every level is a word, spoken and displayed the same way |

- Anti-goals respected: one accent family; no gradient or glow; no chart; no artwork; no text below the host's minimum.
- Signature motifs used: the word as the value; the confirm as the one verb.
- Vocabulary: PRD §8 words only — the three scales verbatim, and the spoken level names.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); level words from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` extension:intents, a declared target, matching `_inventory.md`
- ✅ The served F (F-11) has `Target: iphone, extension:intents`; blocks are few and the hand-off to `SCR-10` is named
- ✅ Every block traces to F-11
- ✅ Blocks ordered by value: the parameters, the confirmation, the hand-off
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first launch, empty, error, ambiguous input, privacy
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## States drawn or dropped (CR-09, 2026-10-23)

- Siri asks only what is missing: "How are you right now?" with the four words (item 1).
- Confirmation: "Steady, saved for today" · "21:10 · energy and stress not recorded" · "Open for a full check-in" (item 2).
- Shortcuts action and Action button: the "Evening check" action with "Log mood", the Mood / Energy / Stress parameters ("Ask each time" · "Skip" · "Ask each time") and "Open full check-in" off; the note under the board reads "Also on the Action button: one press asks the mood, saves it, done."
- Ambiguous word: Siri asks which of two levels, never guesses (item 3). Couldn't save: "Nothing was stored" + Open DUOMOOD (item 4). Hand-off: "Opening DUOMOOD…" with the mood filled in (item 5).
- Nothing is dropped: every state in the board is described here or in `SCR-26.B01`…`B03`.

## Copy as built (CR-13, 2026-10-23)

- Siri: "How are you right now?" with "Light · Steady · Unsettled · Heavy".
- Invocations, spoken to Siri: "Log my mood in DUOMOOD" (opens the question) · "Log my mood in DUOMOOD as okay" (saves or asks which level) · "Do a full check-in in DUOMOOD" (opens the hand-off). Every App Shortcut phrase contains the app name; the board's utterance labels ("Hey Siri, log my mood") predate this and need the text updated in the file (CR-15).
- The follow-up prompt ("How are you right now?") is the app's dialog; Siri may phrase it its own way, so the wording cannot be guaranteed (FR-143).
- Confirmation: "Steady, saved for today" · "21:10 · energy and stress not recorded" · "Open for a full check-in".
- Ambiguous: "Which is closer to “okay”?" with the four words.
- Couldn't save: "Couldn't save that" · "Nothing was stored. Try again in the app." · "Open DUOMOOD".
- Hand-off: "Opening DUOMOOD…" · "Your mood is filled in; add energy and stress there." · "Open for a full check-in".
- Shortcuts: "Evening check" · "Log mood" · "DUOMOOD" · "Mood: Ask each time" · "Energy: Skip" · "Stress: Ask each time" · "Open full check-in: Off".

## States drawn (columns, left→right)

CR-13 (2026-10-23): the board draws every host surface and state of the intent side by side; the column below is the one board frame for `SCR-26`, its items left→right, and the build wins on every conflict.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | SCR-26 · Check-in intent · board (Retro Dark) | Board of Siri, Shortcuts and Action button states | The board reads left→right as: every Siri column carries the app name "DUOMOOD" above its lines (the time "21:10" appears in the confirmation), and the utterance that produced the column sits above it; then 1 Siri asks only what is missing ("“Hey Siri, log my mood”" · "How are you right now?" with four words) · 2 Confirmation ("“Steady”" · "Steady, saved for today" · "21:10 · energy and stress not recorded" · "Open for a full check-in") · Shortcuts action and Action button (the "Evening check" action, the three parameters, "Open full check-in" off) · 3 Ambiguous ("“Log my mood as okay”" · "Which is closer to “okay”?" — Siri asks, never guesses) · 4 Couldn't save ("Couldn't save that" · "Nothing was stored. Try again in the app." · "Open DUOMOOD") · 5 Hand-off ("“Do a full check-in”" · "Opening DUOMOOD…" · "Your mood is filled in; add energy and stress there." · "Open for a full check-in"). |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-26, SCR-26.B01…B03 |
| 0.2 | 2026-10-23 | CR-09: states drawn / dropped | SCR-26 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-26, SCR-26.B01…B03 |
| 0.4 | 2026-10-23 | CR-13 review pass 2: the confirmation names the missing scales and "Open for a full check-in", the three Siri invocations are quoted, the board names its "DUOMOOD" header | SCR-26, SCR-26.B02 |
| 0.5 | 2026-10-23 | CR-15: App Shortcut phrases carry the app name; the follow-up wording is the system's | SCR-26.B01 |
