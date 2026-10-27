---
spec: 03-screens/SCR-22-watch-breathe
version: 0.7
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-22 · Watch breathe

Trace: F-04
Kind: main
Surface: watch
Status: active

## Goal

Run a paced reset on the wrist, guided by haptics, and let the user stop it at any second.
Success metric: a session started in ≤ 1 tap and stopped in ≤ 1 tap; ≥ 50 % of started sessions run to the end; the session runs without the phone.
First Glance: the phase as a word and the remaining seconds, because the user needs to know it is 30 seconds, not ten minutes.
Value contract: the session runs entirely on the watch — no phone, no network — and stopping it never loses anything.

## Usage context

- Persona: PER-02 (a meeting ends, two minutes before the next one) and PER-01 (late, in bed, phone charging)
- Moment and mood: tense, wants to be guided rather than to read
- Comes from: the stress offer on `SCR-09`, the watch app, the complication
- Surface context: wrist raise; the phone may be far away; the session continues while the wrist is down, and Always-On keeps the phase dimmed but readable

## Functional blocks

### SCR-22.B01 · The session
Trace: F-04
Status: active

- Function: run the reset with a paced phase and a haptic tick.
- Data: the phase as a word ("Breathe in", "Hold", "Breathe out"), the elapsed count and the remaining seconds.
- Actions: start, stop; the Digital Crown changes the pace with a touch alternative; a haptic marks each phase change.

### SCR-22.B02 · The stop
Trace: F-04
Status: active

- Function: end the session in one touch, from any state.
- Data: one control; the remaining seconds under it.
- Actions: stop; the session closes and states the elapsed time.

### SCR-22.B03 · The complication
Trace: F-04
Status: active

- Function: show that a session is running on the face.
- Data: the rectangular family shows "session active" with the session length and the circular family shows the remaining seconds. The length is the one the offer passed, 30 s Breathe by default; the drawn "60 s" is a 60-second session (CR-15).
- Actions: tap to open the session; the data refreshes at start, pause and end.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b7_04 (G1) | One number with its unit, one context line, a labelled list; a dark ground that survives Always-On | One reading wins the glance; the accent stays on the value | Six rows at caption size | Yes — DD-03 |
| b7_02 (G3) | A chart on the watch face | A comparison only when it is the one job | Three encodings on a small face | No — rejected for this job |

### Block SCR-22.B01

| Criterion | Option A: a timed phase with a haptic tick | Option B: a guided animation the user watches |
|---|---|---|
| Steps for the main task | 1 tap to start, eyes elsewhere | 1 tap to start, eyes on the screen |
| Fit with DD-01 | The accent stays on the stop control; the phase is a word | The animation becomes the loudest object |
| Informed by | b7 G1 (04) | none — no reference in this batch shows a breathing animation |
| Risk / build cost | A timer with phases and haptic events | A continuous animation that must respect Always-On and Reduce Motion |
| Accessibility | The phase is announced; the haptic is supplementary | An animation carries meaning a screen reader cannot read |

**Choice:** A — because DD-04 says stillness wins when motion competes with the user's ability to stop: a timed phase with a haptic lets the user keep their eyes closed, and the phase is also stated as a word so the meaning is never carried by the animation.

## Delight moments

- The haptic marks each phase change, so the reset can be run with the eyes closed and the watch out of sight — the calmest possible reading of "calm is a pace" (DD-04).

## Image need

- none — the phase is a word and a count; an animated object would compete with the tick and break the stillness.

## Edge cases

- First launch: the session works without any synced data, so it is available on the first wrist raise.
- No data: no stress reading is needed to run a session; the result asks for the after-value on the phone later.
- A lot of data: not applicable; one session at a time.
- Error / lost permission: haptics off → the phase still changes on screen and states that the tick is off.
- Stopping early: the session closes and states the elapsed seconds; nothing is lost.
- Phone disconnected: the session runs fully on the watch; the after-value is queued and offered on the phone.
- Always-On: the phase word and remaining seconds stay, the accent dims.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent on the stop control; no second colour |
| DD-02 | One thing happens: a paced session with one stop |
| DD-03 | The remaining seconds is the primary reading; the phase is a word |
| DD-04 | The haptic carries the pacing; the screen stays still; Reduce Motion removes the transition |
| DD-06 | The phase is always a word, never a shape alone |

- Anti-goals respected: one accent family; no gradient or glow; no chart; no text below 11 pt; the surface carries no picture.
- Signature motifs used: the number with a smaller unit ("60 s"); the ink pill for the one control.
- Vocabulary: PRD §8 words only — the stress words when a level is shown, and the phase names as words.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason)
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-04, DD-06, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` watch, a declared target, matching `_inventory.md`
- ✅ The served F (F-04) has `Target: iphone, watch`; blocks are few and glanceable, and the phone hand-off is named
- ✅ Every block traces to F-04
- ✅ Blocks ordered by value: the session, the stop, the complication
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-04
- ✅ Edge cases cover first launch, empty, error, early stop, phone disconnected
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- The session shows **time left only** (#13).

## States drawn or dropped (CR-09, 2026-10-23)

- Ready (Start · 30 s), Session (phase word, time left, pace on the Crown), Ended ("30 seconds" · "Breathe · done"), Stopped early (under 10 s, no after-question), Haptics off ("Haptics off · follow the ring" — drawn but not shown: no public API reports that haptics are off, so the ring always paces the session, FR-130, CR-15), Always-On (phase, seconds, "Crown · pace slower" and "Stop · 18 s left" stay; the accent dims) — board items 0, 1, 2, 3, 4, 5.
- The complication is drawn beside the board: "42" · "Session active" · "Breathe · 60 s".

## Copy as built (CR-13, 2026-10-23)

- Ready: "Breathe" · "0:30" · "Crown · pace normal" · "Start · 30 s".
- Session: "Breathe in" · "0:18" · "Crown · pace slower" · "Stop · 18 s left".
- Ended: "30 seconds" · "Breathe · done" · "Done".
- Stopped early: "8 seconds" · "Breathe · stopped early" · "Done".
- Haptics off: "Breathe in" · "0:18" · "Haptics off · follow the ring" · "Stop · 18 s left".
- Complication: "42" · "Session active" · "Breathe · 60 s".

## States drawn (columns, left→right)

CR-13 (2026-10-23): the board draws every state of the watch app side by side; the column below is the one board frame for `SCR-22`, its items left→right, and the build wins on every conflict.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | SCR-22 · Watch breathe · board (Retro Dark) | Board of six items plus the complications | The board reads left→right as: every item opens with the app header "Breathe" over the time "21:10"; then 0 Ready ("Breathe" · "0:30" · "Crown · pace normal" · "Start · 30 s") · 1 Session ("Breathe in" · "0:18" · "Crown · pace slower" · "Stop · 18 s left") · 2 Ended ("30 seconds" · "Breathe · done" · "Done") · 3 Stopped early ("8 seconds" · "Breathe · stopped early" · "Done", the after-question skipped under 10 s) · 4 Haptics off ("Breathe in" · "0:18" · "Haptics off · follow the ring" · "Stop · 18 s left") · 5 Always-On (phase, seconds, "Crown · pace slower" and "Stop · 18 s left" all stay; the accent dims, the words do not). The complications follow: "42" · "Session active" · "Breathe · 60 s". |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-22, SCR-22.B01…B03 |
| 0.2 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-22 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-22 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-22, SCR-22.B01…B03 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: board header named, the Always-On item names "Crown · pace slower" and "Stop · 18 s left" instead of a ring | SCR-22 |
| 0.6 | 2026-10-23 | CR-15: session length is the one the offer passes (30 s by default); the Haptics off state is not shown | SCR-22.B01, SCR-22.B03 |
| 0.7 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
