---
spec: 03-screens/SCR-25-reset-activity
version: 0.5
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-25 · Reset session activity

Trace: F-12
Kind: main
Surface: widget
Status: active

## Goal

Keep a running reset session visible on the Lock Screen and in the Dynamic Island, with the phase and the time left, and end it cleanly.
Success metric: the activity starts within 1 s of the request and ends with the session; ≤ 10 minutes maximum; the phase is readable in the compact presentation.
First Glance: the phase as a word and the remaining seconds, because the user glances to know whether to keep going.
Value contract: the session is visible without unlocking, and it never stays on the Lock Screen after the session is over.

## Usage context

- Persona: PER-02 (a reset running while they walk back to their desk) and PER-01 (a reset running in bed)
- Moment and mood: mid-session, phone face down, wants to know it is still running
- Comes from: `SCR-15` (the phone session), `SCR-22` (the watch session)
- Surface context: Lock Screen banner and Dynamic Island compact, minimal and expanded presentations; the activity must survive the screen locking and be readable in tinted mode

## Functional blocks

### SCR-25.B01 · The Lock Screen banner
Trace: F-12
Status: active

- Function: state the phase, the remaining time and what started it.
- Data: the phase as a word ("Breathe out"), the remaining seconds, and the reset's name ("Breathe · 30 s").
- Actions: tap opens `SCR-15` at the running session.

### SCR-25.B02 · The compact presentation
Trace: F-12
Status: active

- Function: carry the session in the Dynamic Island without stealing space.
- Data: one glyph for the phase and the remaining seconds; the minimal presentation keeps only the glyph.
- Actions: press and hold expands the activity to the expanded presentation.

### SCR-25.B03 · The expanded presentation
Trace: F-12
Status: active

- Function: give the full reading without leaving the Lock Screen.
- Data: the reset's name ("Breathe"), the time left ("0:18 left"), the phase ("Breathe out"), the elapsed count ("0:12"), the session length ("0:30") and one action to stop the session ("Stop").
- Actions: stop the session from the activity; the stop ends it immediately.

### SCR-25.B04 · The end
Trace: F-12
Status: active

- Function: close the activity when the session ends, and not before.
- Data: the end state shows the elapsed time and one line ("30 seconds · Breathe"); it disappears from the Lock Screen shortly after.
- Actions: none; the activity ends with the session, or after ten minutes if the session was never closed.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b9_02 (G1) | A Lock Screen banner stating one fact with one progress reading and a trailing glyph | One line of state plus one progress number; the banner never shows a chart | A map competing with the state line; colour as the only progress signal | Yes — DD-02 and DD-03 |
| b9_06 (G1) | The compact island as one small pill holding a single glyph on a quiet ground | The minimal presentation holds one glyph and nothing else | A decorative glyph; a second colour inside the pill | Yes — DD-01 and DD-06 |

### Block SCR-25.B03

| Criterion | Option A: the expanded activity with the phase, the counts and a stop | Option B: the expanded activity with a progress ring and no numbers |
|---|---|---|
| Steps to know how long is left | Read the number | Estimate the ring |
| Fit with DD-01 | One accent on the stop action; the ring is not used | A ring adds a second visual language and hides the value |
| Informed by | b9 G1 (02) | none — no reference in this batch shows a progress ring for a timed session |
| Risk / build cost | Text states plus one action | A ring plus its colour rules in tinted mode |
| Accessibility | The number is read aloud; the phase is a word | A ring is read as a percentage, not as time left |

**Choice:** A — because DD-03 says the number stays primary and the chart supports it; a ring in tinted mode would also be the only place the accent repeats, and DD-01 allows one accent.

## Delight moments

- The remaining seconds tick down on the Lock Screen while the phone stays face down, so the session can be followed without touching the phone at all (DD-04).

## Image need

- none — the activity is words and counts; the glyph is a system symbol, not artwork.

## Edge cases

- First launch: the activity only exists once a session is running.
- No data: no activity; the watch face complication is the empty state.
- A lot of data: not applicable; one session at a time.
- Error / lost permission: if the activity cannot start, the session continues on the phone and the screen says so; if the phone is locked mid-session, the activity keeps the session alive.
- Stale data: the activity is ended automatically after ten minutes so no stale session stays on the Lock Screen.
- Privacy on the Lock Screen: the phase and the counts only; the stress level and any note never appear here (NFR-07).
- Reduced motion and Always-On: the countdown text is the state; the transition between phases is a short crossfade.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent: the stop action in the expanded presentation; the compact island keeps one glyph |
| DD-02 | One fact per presentation, one job for the whole activity |
| DD-03 | The remaining seconds leads; there is no chart on the Lock Screen |
| DD-04 | The session runs without the user touching the phone; the phase changes are quiet |
| DD-06 | The phase is always a word; the glyph never carries the state alone |

- Anti-goals respected: one accent family; no gradient or glow; no chart; type at 11 pt or larger; no artwork.
- Signature motifs used: the number with a smaller unit; the ink pill for the one verb.
- Vocabulary: PRD §8 words only — the phase names and the reset names.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason)
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-04, DD-06, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` widget, a declared target, matching `_inventory.md`
- ✅ The served F (F-12) has `Target: iphone, widget`; the start trigger, the end trigger and the hand-off are named
- ✅ Every block traces to F-12
- ✅ Blocks ordered by value: banner, compact, expanded, end
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-04
- ✅ Edge cases cover first launch, empty, error, stale, privacy
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## States drawn or dropped (CR-09, 2026-10-23)

- States row: Lock Screen paused, placeholder before the first update; a failed start is shown in the app (SCR-15 session banner), never on the Lock Screen.
- The board also draws the running Lock Screen, the ended Lock Screen ("30 seconds · Breathe" with "Done · leaves the Lock Screen shortly"), and the three island presentations (compact glyph + seconds, minimal glyph only, expanded with the counts and Stop).
- Nothing is dropped: every presentation the spec declares is drawn.

## Copy as built (CR-13, 2026-10-23)

- Lock Screen, running: "Thursday 22 October" · "21:10" · "Breathe · 30 s" · "Breathe out" · "0:18" · "left".
- Compact: the phase glyph with "0:18"; minimal: the glyph only.
- Expanded: "Breathe" · "0:18 left" · "Breathe out" · "0:12" · "0:30" · "Stop".
- Ended: "30 seconds · Breathe" · "Done · leaves the Lock Screen shortly".
- Paused: "Breathe · 30 s" · "Paused" · "0:18 left".

## States drawn (columns, left→right)

CR-13 (2026-10-23): the board draws every presentation of the activity side by side; the column below is the one board frame for `SCR-25`, its items left→right, and the build wins on every conflict.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | SCR-25 · Reset session Live Activity · board (Retro Dark) | Board of Lock Screen and island presentations | The board reads left→right as: Lock Screen, running ("Breathe · 30 s" · "Breathe out" · "0:18 left") · compact (glyph + "0:18") · minimal (glyph only) · expanded ("Breathe" · "0:18 left" · "Breathe out" · "0:12" · "0:30" · "Stop") · Lock Screen, ended ("30 seconds · Breathe" · "Done · leaves the Lock Screen shortly") · Lock Screen, paused ("Breathe · 30 s" · "Paused" · "0:18 left") · Lock Screen at the placeholder before the first update · a failed start, which is shown in the app on `SCR-15` instead of on the Lock Screen. |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-25, SCR-25.B01…B04 |
| 0.2 | 2026-10-23 | CR-09: states drawn / dropped | SCR-25 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-25, SCR-25.B01…B04 |
| 0.4 | 2026-10-23 | CR-13 review pass 2: expanding is a press-and-hold (not a tap), and the expanded set is described as drawn — name, time left, phase, elapsed, total, Stop | SCR-25, SCR-25.B02, SCR-25.B03 |
| 0.5 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
