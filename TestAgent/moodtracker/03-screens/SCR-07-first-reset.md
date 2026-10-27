---
spec: 03-screens/SCR-07-first-reset
version: 0.9
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-07 · Try a reset

Trace: F-04
Kind: onboarding
Surface: iphone
Status: active

## Goal

Let the user run one 30-second reset so they feel the second half of the promise — the app does something about the stress, not only records it.
Success metric: ≥ 65 % of users who reach this step start a reset; ≥ 80 % of started resets reach the end; ≤ 40 s for the whole step including the session.
First Glance: the chosen reset and its length in seconds, because the user needs to know this costs half a minute, not ten.
Value contract: this is interruptible — stop at any second, nothing is lost, and the same reset is one tap away from Today.

## Usage context

- Persona: PER-02 (tense mid-day, wants a concrete action) and PER-01 (evening wind-down)
- Moment and mood: willing but impatient; has already given the app three taps and a time
- Comes from: `SCR-30` when an Apple Watch is paired, otherwise `SCR-29` (CR-63); back from the pick step returns there
- Surface context: iPhone in hand, portrait; ninth step of ten; skippable; the same session can later run on the watch (`SCR-22`)

## Functional blocks

### SCR-07.B01 · The reset and its length
Trace: F-04
Status: active

- Function: show the chosen reset, what it does in one line, and how long it takes.
- Data: all four — Breathe · Ground · Reset walk · Reframe — each with one line of plain description and its length as a number with its unit ("30 seconds"); the chosen one is preselected from `profile.reset`, else Breathe.
- Actions: start; choose another reset from the four rows (CR-40); change the pace if the reset is paced.

### SCR-07.B02 · The session
Trace: F-04
Status: active

- Function: run the reset with one pacing object and one control.
- Data: the elapsed count or the breath phase in words ("Breathe in", "Hold", "Breathe out"); the remaining seconds.
- Actions: pause, resume, stop; a haptic tick marks each phase change; stopping returns to `SCR-07.B01` with the session counted as started.

### SCR-07.B03 · The end
Trace: F-04
Status: active

- Function: close the session and say what happened.
- Data: one line ("30 seconds · Breathe"), the stress level before and after if the user recorded one, and one action to save the after-value.
- Actions: save the after-value (optional), continue.

### SCR-07.B04 · Finish the setup
Trace: F-04
Status: active

- Function: hand over to the last onboarding step.
- Data: one primary action "Continue".
- Actions: advance to `SCR-08`.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b8_12 Breathus | One orb is the pacing object, a counted value under it, one hold control | One object carries the pacing; the count is the progress; pause instead of a menu | A gradient orb carrying state by colour alone | Yes — DD-02, DD-03, DD-04 |
| b8_13 Breathwork | Technique, one-line description, duration chip, one play control | Duration stated as a number before the session | Three equal chips that hide a mode | Yes — DD-03 |
| b8_19 Timer | The count owns the screen and there is one control besides close | The state is legible at a glance | No indication of what ends the session | Yes — DD-02 |

### Block SCR-07.B02

| Criterion | Option A: one pacing object with pause and stop | Option B: a timed checklist of steps |
|---|---|---|
| Steps for the main task | 1 tap to start, 1 to pause, 1 to stop | Reading each step, then confirming |
| Fit with DD-01 | The accent sits on the single control | Each step row competes for the accent |
| Informed by | b8 G2 (12, 19) | none — no reference shows a stepped reset |
| Risk / build cost | One animation driven by a timeline | A step model, per-step state and a second screen |
| Accessibility | One adjustable control; the phase is announced in words | Each step needs its own focus target and announcement |

**Choice:** A — because DD-04 says stillness wins when motion competes with the user's ability to stop: one object, one pause, one stop. A checklist would also add a second idea to a screen whose job is a single 30-second action.

## Delight moments

- When the session ends, the app offers to record the stress level again, and if it dropped, states the change in words ("Tense → Mild") instead of celebrating (DD-03, DD-06).

## Image need

- none — the pacing object is drawn natively so it can follow the session timeline; an image would freeze it.

## Edge cases

- First launch: `profile.reset` may be empty, in which case Breathe is proposed and stated as the suggestion.
- No data: with no stress value recorded, the end states only the length and the reset name.
- A lot of data: not applicable; a single session.
- Error / lost permission: audio or haptics unavailable → the session runs silently and states that the tick is off; no motion permission is needed.
- Leaving halfway: pausing keeps the session; leaving the app pauses it and states the remaining seconds on return.
- Largest text size: the phase word and the count stack; the control stays reachable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One control carries the accent during the session; the end screen's accent goes to "Continue" |
| DD-02 | One thing at a time: choose, run, close — each is its own state on the same step |
| DD-03 | The length is a number with a unit; the after-change is stated in words |
| DD-04 | One slow pacing motion, pauses instantly, and Reduce Motion turns the object into a static word; the ended state's mark answers the end with TOK-48 feedback, never a celebration (CR-30) |
| DD-06 | The breath phase is always a word; the object never carries the phase by shape alone |

- Anti-goals respected: one accent family; one filled block per state; no gradient or glow on the pacing object; no chart; no orange text at body size.
- Signature motifs used: the number with a smaller unit ("30 seconds"); the ink pill for the one control.
- Vocabulary: PRD §8 words only — the stress levels Calm · Mild · Tense · Overloaded and "Not recorded"; the reset names come from the PRD's reset set.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); every level word is from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-04, DD-06, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone, matches `_inventory.md`
- ✅ Kind onboarding, skippable, no terms, no rating prompt
- ✅ Every block traces to F-04
- ✅ Blocks ordered by value: what will run, the run, the result, the exit
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03 and DD-06
- ✅ Edge cases cover first time, empty, error, leaving halfway
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- On the end screen the user picks the after-level and **Continue** saves it; **Skip — don't save the after-value** leaves it out. There is no separate save button (#24).

## States drawn or dropped (CR-09, 2026-10-23)

- Drawn: ten frames — the pick step, the session, the paused session, the haptics-off session, the done step (each at least in Retro Dark), their Retro Light counterparts (pick, session, done) and two largest-text frames (pick, done).
- Paused: the phase reads "Paused", the commit becomes Resume (55:16987).
- Haptics off: the pattern line ends "· haptics off — follow the ring" (55:17032).
- Pick: the four resets are listed at once with one line each and their length ("Breathe · Slow in, slower out · 30 s", "Ground · 5-4-3-2-1 with your senses · 60 s", "Reset walk · A short walk, phone away · 2 min", "Reframe · Rewrite one thought · 90 s"); the change line is gone (CR-40) and the commit states the length ("Start · 30 seconds").

## Copy as built (CR-10, 2026-10-23)

- Title "A 30-second reset" · support "Suggested for a first try. Stop any time — nothing is lost." · reset rows "Breathe" / "Slow in, slower out" / "30 s" · "Ground" / "5-4-3-2-1 with your senses" / "60 s" · "Reset walk" / "A short walk, phone away" / "2 min" · "Reframe" / "Rewrite one thought" / "90 s" · commit "Start · 30 seconds" · skip "Skip the reset" · session header "Breathe · 30 seconds" · pace "Slower" / "Normal" / "Faster" · pattern "4s in · 4s hold · 6s out" · controls "Pause" / "Stop — nothing is lost" · end "Breathe · done" / "Before" / "How tense now?" / "Continue" / "Skip — don’t save the after-value".

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section 07 of the Figma file; the default state is the first column. A screen may therefore have several state screens.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-07 · Onboarding · First reset · Pick (Retro Dark)` | default | — |
| 2 | `SCR-07 · Onboarding · First reset · Pick · Largest text (AX adapted) · full scroll (Retro Dark)` | largest text, pick step | reset rows grow and the screen scrolls; commit and skip stay reachable |
| 3 | `SCR-07 · Onboarding · First reset · Pick (Retro Light)` | light theme, pick step | same copy and layout on the light palette |
| 4 | `SCR-07 · Onboarding · First reset (Retro Dark)` | session running | "Breathe in", 0:18 left, pace control, pattern line, Pause and Stop |
| 5 | `SCR-07 · Onboarding · First reset · Paused (Retro Dark)` | session paused | phase reads "Paused" and Pause becomes Resume |
| 6 | `SCR-07 · Onboarding · First reset (Retro Light)` | session running, light theme | same session on the light palette |
| 7 | `SCR-07 · Onboarding · First reset · Haptics off (Retro Dark)` | session, haptics off | pattern line adds "· haptics off — follow the ring" |
| 8 | `SCR-07 · Onboarding · First reset · Done (Retro Dark)` | done | "Breathe · done", Before value, "How tense now?" with four levels, Continue and skip |
| 9 | `SCR-07 · Onboarding · First reset · Done · Largest text (AX adapted) · full scroll (Retro Dark)` | largest text, done | before/after block grows and the screen scrolls; both actions stack |
| 10 | `SCR-07 · Onboarding · First reset · Done (Retro Light)` | done, light theme | same done state on the light palette |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-07, SCR-07.B01…B04 |
| 0.2 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-07 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-07 |
| 0.4 | 2026-10-23 | CR-10: copy as built in Figma | SCR-07 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-07 |
| 0.8 | 2026-10-25 | CR-40: all four resets are drawn on the pick step and the change line goes; the unchanged line goes from the end | SCR-07.B01, SCR-07.B03 |
| 0.9 | 2026-10-27 | CR-63: ninth step of ten; comes from `SCR-30` or `SCR-29` | SCR-07 |
