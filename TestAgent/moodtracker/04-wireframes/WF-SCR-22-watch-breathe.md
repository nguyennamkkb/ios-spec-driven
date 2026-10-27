---
spec: 04-wireframes/WF-SCR-22-watch-breathe
version: 0.3
status: approved
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-22-watch-breathe@0.5
updated: 2026-10-23
---

# WF-SCR-22 · Wireframe Watch breathe
Trace: SCR-22, DD-01, DD-03, DD-04, DD-06, DD-07
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-22` wins (Figma is the source of truth).

## References

- Screen: SCR-22 — run a paced reset on the wrist, guided by haptics, and stop it at any second
- Surface: watch (from the screen file)
- Governing principles: DD-01 (one accent on the face) · DD-03 (the remaining seconds is the reading, the phase is a word) · DD-04 (stillness wins when motion competes with the ability to stop) · DD-06 (the phase is always a word) · DD-07 (the session belongs to the user and nothing is lost when it stops)
- Target overrides in §7 of the direction: DD-02 is overridden — the watch screen is one reading plus one action · DD-05 is overridden — the wrist face is the surface, so there is no card on it
- Option chosen in step 3: A — a timed phase with a haptic tick, not a guided animation the user has to watch

## Layout regions

### R1 · The phase and the count
- Blocks: SCR-22.B01
- Priority: primary — the wrist was raised to know whether the session is still running and how long is left; this region answers that without any scroll at the smallest case
- Surface: L0 none — the wrist face is the surface itself; a card here would be a container inside a container (DD-05 is overridden on this target)
- Relation: R1 stays visible for the whole session; R2 sits under it and is reachable in one tap from any phase, so the count in R1 and the stop in R2 are read together
- Principle: DD-03

### R2 · The stop
- Blocks: SCR-22.B02
- Priority: secondary — it is the one control and it is the only filled element on the face, but the user's eye should land on the phase and the count first
- Surface: L2 primary — the single filled verb on the wrist (DD-01); it is a control, not a container
- Relation: R2 never scrolls out of reach during a session; the remaining seconds sit directly under it, so the user never looks away from the stop to know how long is left
- Principle: DD-04

### R3 · The complication on the watch face
- Blocks: SCR-22.B03
- Priority: tertiary — it is the way in and the proof that a session is running, not a step of the session
- Surface: L0 none — the face carries it directly; the accent is used for the active session only (TOK-57)
- Relation: R3 lives outside the app: tapping it opens this screen at R1; it refreshes at start, pause and end, and it stops showing a session the moment the session ends
- Principle: DD-01

## Content slots

- **phase-word** · level word · source: the current phase of the session · one of "Breathe in", "Hold", "Breathe out" · type TOK-56 · color TOK-04 · overflow: never truncated — the face is sized for one phrase
- **remaining-seconds** · count · source: the session clock · one number with a smaller unit, from the session length down to zero; the session length is the reset's own length, 30 s or 60 s · type TOK-56 for the number, TOK-31 for the unit · color TOK-04 · overflow: the number never truncates; the unit is the first thing shortened
- **elapsed-count** · count · source: the session clock · one number with a smaller unit, from zero up to the session length · type TOK-31 · color TOK-05 · overflow: never truncated; it is dropped before the remaining count
- **pace-value** · count · source: the pace the user set with the crown · one number of seconds per phase, from the slowest to the fastest phase the session offers · type TOK-31 · color TOK-05 · overflow: never truncated
- **stop-label** · control label · source: the one verb of the session · one word, "Stop" · type TOK-30 · color TOK-64 · overflow: never truncated
- **start-label** · control label · source: the one verb before the session runs · one word, "Start" · type TOK-30 · color TOK-64 · overflow: never truncated
- **tick-note** · text · source: the haptic setting · one line naming that the tick is off, shown only when haptics are unavailable · type TOK-31 · color TOK-05 · overflow: never truncated
- **elapsed-result** · text · source: the finished session · one line stating the elapsed seconds, for example "12 seconds" · type TOK-31 · color TOK-05 · overflow: never truncated
- **complication-label** · text · source: the watch face's own label slot · one line, "session active · 60 s" for the rectangular family; the circular family carries the remaining seconds alone · type TOK-31 · color TOK-05 · overflow: never truncated

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| phase-and-count (R1) | tap | starts the session from the ready state; the first phase begins at once | haptic.select TOK-51 | a session starts in one tap, so the user can keep their eyes closed and their hand still (DD-04) |
| stop-label (R2) | tap | ends the session immediately from any phase and states the elapsed seconds | haptic.success TOK-52 | stopping never needs a second tap and never loses anything (DD-07) |
| pace (R1) | Digital Crown | changes the pace, the seconds per phase, before or during the session; the value is read out as it changes | haptic.select TOK-51 per step | the pace is adjustable and the crown is the wrist's natural control; the crown never starts or stops the session on its own (F-04) |
| complication (R3) | tap | opens this screen at R1 in S-default | none | the face shows that a session is running and opens it (DD-03) |

- Hand-off to the phone: the session never asks for anything — the after-value is collected on the phone later, so no sheet and no editor appear on the wrist.

## States

### WF-SCR-22.S-default · Ready to run
- R1 shows the first phase word and the full session length; the control in R2 reads "Start"
- No synced data is needed, so there is no loading state on this screen: the session is available on the first wrist raise
- R3 shows no session on the face until one starts

### WF-SCR-22.S-success · The session is over
- R1 states the elapsed seconds in one line and the control in R2 reads "Done"
- The complication in R3 stops showing a session at the same moment, so the face never claims a session that has ended
- The after-value is not asked for on the wrist; it is offered on the phone later

### WF-SCR-22.S-error · The tick is off
- R1 still changes the phase word and the count when haptics are unavailable, and the note in R1 says the tick is off
- The session is otherwise unchanged, because the meaning of the phase never depends on the haptic

### WF-SCR-22.S-offline · The phone is out of reach
- The session runs entirely on the wrist; nothing on the face changes and nothing is queued silently
- The after-value waits for the phone and is offered there; the session itself is never interrupted

- There is no empty state: a breathing session is either not started, which is the default, or running; nothing in between is possible

## Adaptivity

- Always-On (luminance-reduced): the phase word and the remaining seconds stay readable in TOK-04; the accent of the stop dims to the system tint, so the control is still findable but stops shouting
- Smallest case size: the phase word and the remaining count keep their size; the elapsed count is dropped first; the stop control never shrinks below the wrist's touch target
- Largest Dynamic Type: the phase word and the remaining count keep their full size and the elapsed count wraps to a second line rather than truncating
- VoiceOver: reading order R1 → R2 → R3; the phase change is announced as the phase word ("Breathe out, 18 seconds remaining") so the meaning is never carried by the haptic alone; the stop reads "Stop"; the elapsed count is decorative in the face
- Reduce Motion: the phase change is an instant text change with no expanding ring and no crossfade; the haptic tick carries the phase, and the pace value stays as text (TOK-48 falls back to an instant state change)

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | The stop in R2 is the only filled element on the face; no second colour appears and the complication uses the same single accent |
| DD-03 | The remaining seconds in R1 is the reading and the phase is a word beside it; there is no chart and no progress ring |
| DD-04 | The session starts only on a tap, stops in one tap, and the pacing is carried by a haptic rather than by an animation that would compete with stopping |
| DD-06 | The phase is always a word, so the meaning survives a face with no colour and a user with no haptic |
| DD-07 | Stopping early states the elapsed seconds and loses nothing; the session never scores or pressures the user |

- Anti-goals respected: one accent family (TOK-57 for the face, TOK-62 for the one verb) plus the level marks — no other hue · one filled element per state — no second filled block · no gradient and no glow · no card anywhere, so no nested cards and no card holding a single label · two type families at most (TOK-56 with TOK-31 as its unit) · no chart, so no chart without numbers · no orange text below large size.
- Signature motifs used: the number with a smaller unit ("60 s" in R1) · the ink pill as the one verb (the stop in R2).
- Vocabulary: PRD §8 words only — the stress words when a level is shown, and the phase names as words ("Breathe in", "Hold", "Breathe out").
- Anti-slop scan (style vocabulary section 5): none found — no card soup, no decorative icon, no gradient, no centred-everything, no token explosion; the only ornament on the face is the control the user needs.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the stop is reachable from every phase and the phase is never carried by motion alone.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-22 and to DD-01, DD-03, DD-04, DD-06, DD-07
- ✅ Every SCR-22.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Exactly one primary glance region (R1), fully visible without scrolling at the smallest case; R2 and R3 are secondary or tertiary
- ✅ Digital Crown and scroll behaviour are described, with the haptic each one fires, and the crown never changes a value silently
- ✅ Short-session states present: default, success, error for a missing haptic, offline with the phone away
- ✅ Adaptivity covers always-on, the smallest case size, the largest Dynamic Type, VoiceOver reading order and Reduce Motion
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Watch breathe · board (Retro Dark) | — (board of sub-states) | one board; six sub-states inside, the wireframe keeps R1 to R3 |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-22, SCR-22.B01…B03 |
| 0.2 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-22 supersede conflicting slots | WF-SCR-22 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-22 |
