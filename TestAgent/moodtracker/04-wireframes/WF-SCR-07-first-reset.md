---
spec: 04-wireframes/WF-SCR-07-first-reset
version: 0.8
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-07-first-reset@0.7
updated: 2026-10-27
---

# WF-SCR-07 · Wireframe Try a reset
Trace: SCR-07, DD-01, DD-03, DD-04, DD-06
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-07` wins (Figma is the source of truth).

## References

- Screen: SCR-07 — let the user run one 30-second reset, so they feel the second half of the promise
- Surface: iphone
- Kind: onboarding, step 9 of 10; skippable, the session is interruptible at any second
- Governing principles: DD-04 (motion never competes with the user's ability to stop) · DD-02 (one thing at a time: choose, run, close) · DD-03 (the length is a number with a unit, the change is stated in words)
- Option chosen in step 3: A — one pacing object with pause and stop, instead of a timed checklist of steps
- Step frame: the deferral in R4 shares the step's exit block, because the screen file gives the step one way out and the inventory marks the step skippable. `onboarding-wireframes.md` section 6 asks for a step counter, and the build draws one: a progress track (`CMP-R25`) in the top bar — one continuous bar, cream fill on the raised surface, filled to n/15 at sub-step n, with no number on it (CR-13, CR-14). The numeric "Question N of 3 · tap a word" footer is SCR-04's own and appears only there
- Same session: the same reset can later run on the watch (SCR-22), so the words used here are the words used there

## Layout regions

- Screen margins: `space.ml` (TOK-71) on both sides and `space.l` (TOK-36) between blocks — the onboarding frames sit on the wider margin, with more air around the question than a main screen uses.
### R1 · The reset and its length
- Blocks: SCR-07.B01
- Priority: primary — the user needs to know what will run and that it costs half a minute, not ten
- Surface: L0 none — the name, one line of description and the length on the page ground; a card would hold a single label (DD-05)
- Relation: reads first; R2 takes over this place when the session starts, R3 replaces it when the session ends, R4 ends the step
- Principle: DD-02

### R2 · The session
- Blocks: SCR-07.B02
- Priority: primary — the pacing object and the count are the whole screen while the session runs
- Surface: L0 none — one object, one word and one number on the ground; the object carries no glow and no gradient
- Relation: replaces R1 when the session starts and is itself replaced by R3 at the end; the control inside it is the only filled block while it runs
- Principle: DD-04

### R3 · The end
- Blocks: SCR-07.B03
- Priority: secondary — it says what happened, in words, and lets the after-value change with one tap
- Surface: L0 none — a line of words and one action on the ground, never a chart
- Relation: takes the place of R2 when the session stops; the accent moves from the session control to the commit in R4
- Principle: DD-03

### R4 · The commit and the way past it
- Blocks: SCR-07.B04
- Priority: primary — the handover to the last onboarding step, and the quieter way past the session that leaves the user un-nagged
- Surface: L2 primary — the commit is the only filled orange block once the session is over; the skip is a text action on the same ground, so the two exits of one block sit at one level (DD-01)
- Relation: always reachable without scrolling, at every text size; the commit reads after R3, and the skip never competes with it
- Principle: DD-01

Inside this region, in reading order:
- the commit, the one filled orange block once the session is over, which hands over to the last onboarding step
- the skip, a text action on the ground beneath it, which advances without running a session and leaves the app configured and the user un-nagged

## Content slots

- **reset-art** · image · AST-229 · spot · 4:3 · surface: `onb-tile` · concept: a face exhaling one long ribbon for Breathe, a listening face for Ground — the row art of each reset · the slot follows imagery.onboarding-hero (TOK-46) · coverage: the art fills the tile beside the reset name, never behind it · text zone free: the label column · alt: the reset's own drawing
- **reset-name** · control label · source: the chosen reset · Breathe · Ground · Reset walk · Reframe — one or two words, Breathe unless the profile says otherwise · type TOK-30 · color TOK-04 · overflow: never truncates
- **reset-description** · text · source: what the reset does · one line, at most 12 words · type TOK-29 · color TOK-04 · overflow: wraps to two lines
- **reset-length** · text · source: how long the session runs · "30 seconds" — the number is the oversized numeral and "seconds" is its smaller unit · type TOK-27 for the number, TOK-31 for the unit · color TOK-04 for the number, TOK-05 for the unit · overflow: never truncates
- **phase-word** · text · source: the phase of the session, always in words · "Breathe in" · "Hold" · "Breathe out" — one or two words · type TOK-28 · color TOK-04 · overflow: never truncates
- **remaining** · text · source: the seconds still to run · 0 to 30, one number · type TOK-27 · color TOK-04 · overflow: never truncates
- **pace-label** · control label · source: the pace the user can change · one of three paces · type TOK-30 · color TOK-04 · overflow: never truncates
- **session-control** · control label · source: the single control of the running session · "Pause", and "Resume" once paused · type TOK-30 · color TOK-64 · overflow: never truncates
- **stop-label** · control label · source: the action that ends the session early · "Stop — nothing is lost" · type TOK-30 · color TOK-05 · overflow: never truncates
- **end-line** · text · source: what the session did · "30 seconds · Breathe" — one line · type TOK-29 · color TOK-04 · overflow: wraps to two lines
- **end-change** · text · source: the stress level before and after, when both exist · "Tense → Mild" — one line · type TOK-30 · color TOK-04 · overflow: never truncates
- **continue-label** · control label · source: the handover, which also writes the after-value when one was picked · "Continue" · type TOK-30 · color TOK-64 · overflow: never truncates
- **skip-label** · control label · source: the deferral · "Skip the reset" while the reset is offered, "Skip — don’t save the after-value" once the session has ended · type TOK-30 · color TOK-05 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| reset-name | tap | opens the choice of resets and states the new one with its length | haptic.select TOK-51 | the reset belongs to the user, and the choice stays one tap away |
| session-control | tap | pauses the session; the phase word is replaced by a paused cue and the count holds | haptic.select TOK-51 | motion never competes with the user's ability to stop (DD-04) |
| session-control | tap while paused | resumes the session from the same count | haptic.select TOK-51 | the session is interruptible and never loses its place |
| stop-label | tap | ends the session and returns to R1; the session counts as started | haptic.select TOK-51 | stopping early is allowed and costs nothing (DD-07) |
| continue-label | tap | writes the after-value if one was picked and advances to SCR-08 | haptic.select TOK-51 | the last practical step ends on one tap, and nothing else has to be saved |
| skip-label | tap | advances to SCR-08 without a session | haptic.select TOK-51 | the user may decline the session and still finish onboarding (DD-07) |
| back | tap on the system back control | returns to SCR-30 when an Apple Watch is paired, otherwise to SCR-29, with the chosen reset kept | none | every step has a way back (onboarding rule) |

## States

### WF-SCR-07.S-default · The reset is proposed
- R1 names the reset, one line about what it does and the length as a number with its unit; R4 holds the two exits
- R2 replaces R1 when the session starts: one pacing object, the phase word and the remaining seconds
- The session is interruptible: pausing holds the count, and leaving the app pauses it and states the remaining seconds on return
- Nothing celebrates and nothing loops: the phase word changes on the schedule and then the session ends (DD-04)

### WF-SCR-07.S-success · The session ended
- R3 states "30 seconds · Breathe" and, when a stress value exists, the change in words ("Tense → Mild"); the after-value is written by Continue in R4, so no extra save action sits on the screen
- The mark above the length answers the end of the session with TOK-48 feedback — 0.28 s, no bounce, once per session; with Reduce Motion it appears instantly and does not scale (CR-30)
- With no stress recorded, R3 states only the length and the reset name — nothing is invented
- The accent moves from the session control to the commit in R4, so the step still has exactly one filled block (DD-01)

### WF-SCR-07.S-error · The tick cannot be played
- R2 runs silently and says so in one line; the phase word and the count still carry the pace, so the session is still usable
- Nothing else changes: the pause, the stop and the end behave as in the normal state
- No motion permission is needed for the session itself, so the step is never blocked

## Adaptivity

- Largest Dynamic Type: R1's description wraps; the phase word and the remaining count stack; the control stays reachable; R4 stays reachable without scrolling and nothing is truncated
- Smallest supported screen: R1 and the session control are kept first; the pacing object shrinks to the space that is left rather than pushing the count away
- Dark mode: the pacing object and the phase word use TOK-04 on TOK-01; the object carries no glow in either appearance, and the count stays legible on the dark ground
- VoiceOver: reading order R1 → R2 → R4; the phase word is announced as a word on every phase change and the count as "12 seconds left"; the pause control announces "Pause" and then "Resume", never "button"; with Reduce Motion the phase word is the only carrier of the phase (DD-06)
- Reduce Motion: the pacing object becomes a static word — the phase name changes on the same schedule with a haptic tick per phase, and nothing expands, pulses or loops (TOK-48 fallback)

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One control carries the accent while the session runs; the end hands the accent to the commit, so the step never has two filled blocks |
| DD-02 | One thing at a time — choose, run, close — each in its own state on the same step |
| DD-03 | The length is a number with a unit, and the change after the session is stated in words, never charted |
| DD-04 | One slow pacing motion, a pause that stops it instantly, and a Reduce Motion version that is a static word |
| DD-05 | No card: the reset, the session, the result and the exit are four separate things, not one group |
| DD-06 | The phase is always a word; the object never carries the phase by shape alone |
| DD-07 | The session can be stopped at any second, and skipping it costs nothing |

- Anti-goals respected: one accent family (orange plus the neutrals); one filled block per state; no gradient and no glow on the pacing object; no card, so no nested card and no card holding a lone label; no orange text below large size; one type family; no chart, so no chart without numbers.
- Signature motifs used: the number with a smaller unit ("30 seconds") in R1 and R3; the deep-orange pill as the one verb button (R4, and the session control while it runs).
- Vocabulary: PRD §8 words only — the stress levels Calm · Mild · Tense · Overloaded and "Not recorded"; the reset names are the PRD's own set.
- Anti-slop scan (style vocabulary section 5): none found — the step is one description, one number, one object and one button; no card soup, no decorative icon, no gradient, no looping animation, no token explosion.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the value contract holds (the user knows the cost in seconds before starting), the session is stoppable at any point, the phase is always a word, and the commit stays reachable at the largest text size.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-07 and DD-01, DD-03, DD-04, DD-06
- ✅ (Onboarding) Meets section 6 of onboarding-wireframes.md: one idea on the step, a primary action whose label names what happens, a visible deferral, and a way back; the step counter the rule asks for is the continuous progress track in the top bar (filled to n/15), which carries no number (CR-14)
- ✅ Every SCR-07.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3, B04 in R4, where the commit and the deferral are one block; nothing sits outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (success, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Onboarding · First reset · Pick (Retro Dark) | WF-SCR-07.S-default | baseline: R1 four resets with lengths, R4 start and skip |
| 2 | Onboarding · First reset · Pick · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | reset rows stack, R4 keeps the first action below the list |
| 3 | Onboarding · First reset · Pick (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |
| 4 | Onboarding · First reset (Retro Dark) | WF-SCR-07.S-default | R2 replaces R1: the ring, the countdown and the pace control |
| 5 | Onboarding · First reset · Paused (Retro Dark) | — (not drawn) | the pause control reads Resume, the ring and count hold |
| 6 | Onboarding · First reset (Retro Light) | — (not drawn) | session, light theme — no region change |
| 7 | Onboarding · First reset · Haptics off (Retro Dark) | — (not drawn) | R2 adds a haptics-off note under the pace line |
| 8 | Onboarding · First reset · Done (Retro Dark) | WF-SCR-07.S-success | R3 replaces R1: the before value, the after scale, R4 |
| 9 | Onboarding · First reset · Done · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | the after scale sits below the before value, R4 last |
| 10 | Onboarding · First reset · Done (Retro Light) | — (not drawn) | the end state, light theme — no region change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-07, SCR-07.B01…B04 |
| 0.2 | 2026-10-20 | SCR-07.B04 merged into one region (R4, the commit and the way past it); the progress region is renumbered and every cross-reference updated | WF-SCR-07, SCR-07.B04 |
| 0.3 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-07 supersede conflicting slots | WF-SCR-07 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-07, WF-SCR-07.S-default, WF-SCR-07.S-success |
| 0.4 | 2026-10-23 | CR-13 review pass 2: no separate save action (Continue writes the after-value), drawn stop and skip labels, step counter dropped | WF-SCR-07 |
| 0.6 | 2026-10-24 | CR-17: the track is named without measurements | WF-SCR-07 |
| 0.8 | 2026-10-27 | CR-63: step 9 of 10, track filled to n/15; back returns to SCR-30 or SCR-29 | WF-SCR-07 |
