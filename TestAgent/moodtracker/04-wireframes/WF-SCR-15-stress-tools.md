---
spec: 04-wireframes/WF-SCR-15-stress-tools
version: 0.4
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-15-stress-tools@0.6
updated: 2026-10-27
---

# WF-SCR-15 · Wireframe Stress tools
Trace: SCR-15, DD-01, DD-02, DD-04
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-15` wins (Figma is the source of truth).

## References

- Screen: SCR-15 — start a reset matched to the recorded stress level and run it without leaving the app
- Surface: iphone
- Governing principles: DD-01 (one filled orange block per state, the accent on the single verb) · DD-02 (one reset is proposed, one thing happens at a time) · DD-04 (the session can be stopped at every second) · DD-06 (the phase and the level are always words)
- Option chosen in step 3: A — one matched reset is proposed and the other three are one tap away; a catalogue of twenty sessions was refused because a decision under stress is a decision the app should not hand back

## Layout regions

### R1 · The matched reset
- Blocks: SCR-15.B01
- Priority: primary — First Glance is the reset that matches the recorded state, with its length; the user must know what the app is about to make them do before it starts
- Surface: L2 primary — one white card on TOK-42 holds the one group this state is about: the reset's name, its length and the line that says what it does; the orange inside this region is the start control, not the card
- Relation: R1 is replaced by R2 when the session starts; R3 and R4 are absent in this state, and the screen never holds a list of sessions to browse
- Principle: DD-02

### R2 · The running session
- Blocks: SCR-15.B02
- Priority: primary — while the reset runs, the phase and the time left are the whole screen, and the stop control answers within one touch at every second
- Surface: L0 none — the pacing object is drawn on the ground with no gradient and no glow; the one filled orange thing in this state is the pause control
- Relation: R2 takes R1's place; the remaining seconds sit with the pacing object so the state is read in one glance, and the stop control never leaves the reach of the thumb
- Principle: DD-04

### R3 · Keep the session on the Lock Screen
- Blocks: SCR-15.B03
- Priority: secondary — a convenience, not a step; the session runs on the phone without it
- Surface: L0 none — one text action on the ground, quieter than the stop control
- Relation: appears beside R2 while the session runs and ends with it; when the Live Activity cannot start, this region says so in words and the session continues on the phone
- Principle: DD-07

### R4 · The result
- Blocks: SCR-15.B04
- Priority: primary — the session ends by asking for the after-value in the user's own words, which is the only thing the session leaves behind
- Surface: L0 none — the change is a line of type carrying the two level words; a container would hide the change behind a frame
- Relation: replaces R1 and R2 when the session ends; R3 ends with the session, and the screen returns to a fresh proposal the next time it opens
- Principle: DD-03

## Content slots

- **reset-name** · text · source: the reset set of F-04, one of Breathe · Ground · Reset walk · Reframe · one word · type TOK-28 · color TOK-04 · overflow: never truncates
- **reset-length** · numeral with unit · source: the length of the chosen reset · a number with a smaller unit, "30 seconds", from one to three minutes · type TOK-27 · color TOK-04 · overflow: the unit drops under the number at the largest text size, the number never truncates
- **reset-reason** · text · source: the recorded stress level that chose this reset, or the absence of one · one line, at most 12 words, "your last stress reading was Tense" · type TOK-29 · color TOK-05 · overflow: wraps to two lines
- **reset-note** · text · source: what the reset does · one line, at most 10 words · type TOK-29 · color TOK-05 · overflow: wraps to two lines
- **pace-value** · text · source: the pace of the chosen reset · one of "Slower" · "Normal" · "Faster" · type TOK-30 · color TOK-04 · overflow: never truncates
- **start-label** · control label · source: the verb of the action · "Start" · type TOK-30 · color TOK-64 · overflow: never truncates
- **phase-word** · text · source: the phase of the current cycle · one of "Breathe in" · "Hold" · "Breathe out" · type TOK-28 · color TOK-04 · overflow: one line, never truncated
- **remaining-count** · numeral with unit · source: the seconds left in this reset · "0:18 left", the only count on the session · type TOK-27 · color TOK-04 · overflow: the unit drops under the number at the largest text size
- **pause-label** · control label · source: the verb that holds the pace · "Pause" · type TOK-30 · color TOK-64 · overflow: never truncates
- **stop-label** · control label · source: the verb that ends the session · "Stop" · type TOK-30 · color TOK-04 · overflow: never truncates
- **lock-label** · control label · source: the action that carries the session to the Lock Screen · "Keep on Lock Screen" · type TOK-30 · color TOK-05 · overflow: wraps to two lines
- **result-title** · text · source: the heading of the result · "Reset done" · type TOK-28 · color TOK-04 · overflow: never truncates
- **result-length** · numeral with unit · source: the length the session ran · "30 seconds", or the seconds elapsed when it was stopped early ("8 seconds") · type TOK-27 · color TOK-04 · overflow: the unit drops under the number at the largest text size
- **result-close** · text · source: the reset that ran and how it ended · "Breathe · done" after a finished session, "Breathe · stopped early" after a stopped one · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **stress-before** · text · source: the stress level recorded before the session · one of Calm · Mild · Tense · Overloaded · type TOK-30 · color TOK-04 · overflow: never truncates
- **stress-now** · level choice · source: the user's own answer after the session · one of Calm · Mild · Tense · Overloaded, unanswered until the user picks one · type TOK-30 · color TOK-04 · overflow: the four words share one line at the default size and stack at the largest
- **change-line** · text · source: the two levels, before and after, stated in words · "Tense → Mild · a little calmer" · type TOK-28 · color TOK-04 · overflow: wraps to two lines
- **save-label** · control label · source: the verb that keeps the after-value · "Save how you feel now" · type TOK-30 · color TOK-04 · overflow: wraps to two lines
- **dismiss-label** · control label · source: the way out of the result · "Done — skip it" · type TOK-30 · color TOK-05 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| start-label | tap | R1 gives way to R2 and the session begins | haptic.select TOK-51 | one tap from this screen to a running reset, so the goal of two taps or fewer from opening holds (DD-02) |
| pace-value | tap | the pace cycles through its three values and the length stays printed | haptic.select TOK-51 | the pace is adjustable without leaving the reset, and without the app guessing it (DD-04) |
| phase-word | tap | nothing — the phase is shown, not set | none | the words carry the state, so the pacing object stays a single-purpose object (DD-06) |
| pause-label | tap | the pace holds, the phase word freezes and the remaining seconds hold | haptic.select TOK-51 | the session can be held at any point; the accent mark on this one control tells the user what is live (DD-01) |
| stop-label | tap | the session ends at once and R4 opens with the length that ran | haptic.select TOK-51 | the stop answers within one touch at every second of the session, which is the value contract of this screen (DD-04) |
| lock-label | tap | the Live Activity starts and the Lock Screen shows the phase and the seconds left | haptic.select TOK-51 | the session survives the locked phone, which is when the user is away from it (F-12) |
| save-label | tap | the after-value is stored with the session and the screen closes | haptic.success TOK-52 | the session ends as a record of what happened, not as a screen the user must dismiss twice (DD-03) |
| dismiss-label | tap | the result closes and the after-value is not asked again | none | refusing to answer costs the user nothing (DD-07) |

## States

### WF-SCR-15.S-default · The matched reset, and the session it starts
- R1 proposes one reset with its length, the line that says what it does, and the reason it was chosen
- Tapping start replaces R1 with R2: the phase word and the remaining seconds take the screen, and the stop control is already there
- R3 appears beside R2 while the session runs
- The choice is deterministic: a recorded Overloaded or Tense level gets the slower paced reset, Calm or Mild gets the other, and with no reading at all Breathe is proposed

### WF-SCR-15.S-empty · No stress reading saved
- R1 still proposes one reset, Breathe, and its reason line says that no stress reading is saved
- The proposal is not weaker for that: the same start control, the same printed length
- The reason line is the only difference from the default state; there is no empty chart and no illustration (DD-03)

### WF-SCR-15.S-success · The session ended
- R4 replaces R1 and R2: the reset's name and length, the level recorded before it, the four level words for the level now, and the change in words when both exist
- The length that ran is printed even when the session was stopped early
- Saving the after-value confirms it in the success colour TOK-09 and closes the screen; the next visit opens R1 with a fresh proposal

### WF-SCR-15.S-error · The Live Activity could not start
- R2 keeps running on the phone, and R3 states that the session continues here because the Lock Screen could not be used
- Nothing about the pace, the phase or the time left changes; the failure is reported in words rather than by a silent absence
- The stop control is unaffected and still answers within one touch

### WF-SCR-15.S-permission · Haptics are not available
- The phase still changes on screen, on the same timing
- The tick is off and nothing else on the screen changes; no error is shown, because the tick is an addition and not a step
- The stop control still answers within one touch

## Adaptivity

- Largest Dynamic Type: the phase word and the remaining seconds stack in one column, the pacing object shrinks rather than pushing the stop control away, and the stop control stays in thumb reach; the four level words in R4 stack one per line
- Smallest supported screen: R2 and the stop control are kept first, and R3's text action shortens to "Lock Screen"
- Dark mode: the pacing object is drawn in ink on the dark ground with the single accent on the pause control, and the level words keep TOK-04 on TOK-01
- VoiceOver: reading order R1 → R2 → R3; the phase word is announced as it changes, the stop control reads "Stop the reset", and the session's one count announces "18 seconds left"
- Reduce Motion: the pacing object is replaced by the phase word and a text pace cue, and each phase change is marked by haptic.select TOK-51 instead of by movement (TOK-48)

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | Exactly one filled orange block per state: the start control in R1, the pause control in R2; the pacing object carries no gradient and no glow |
| DD-02 | One reset is proposed and one thing happens at a time; the other three are one tap away and never a list to browse |
| DD-03 | The length, the remaining seconds and the change are numbers and words, never an unlabelled shape |
| DD-04 | The session starts only on a tap, the pace is adjustable, and the stop answers within one touch at every second |
| DD-06 | The phase is a word, the stress levels are words, and the state is never carried by colour alone |
| DD-07 | Stopping early costs nothing, the after-value may be refused, and the session leaves a record rather than a score |

- Anti-goals respected: one accent family, the orange is the only hue besides the neutrals; one filled block per state; no gradient and no glow on the pacing object; no card inside a card, and the one card in R1 holds a group, not a lone label; two type families; no chart anywhere on this screen.
- Signature motifs used: the deep-orange pill as the one verb button (R1 start, R2 pause); the number with a smaller unit (reset length, remaining seconds); the level words of the stress scale.
- Vocabulary: PRD §8 words only — the stress scale Calm · Mild · Tense · Overloaded, and the reset names Breathe · Ground · Reset walk · Reframe from F-04.
- Anti-slop scan (style vocabulary section 5): none found — no card soup, the pacing object is a native drawing with no decorative glow, no gradient orb, no celebration, and the control set stays at one verb plus one stop.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the proposal, the running state and the result each have one clear subject, and the stop control is never more than one touch away.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-15 and DD-01, DD-02, DD-04
- ✅ Every SCR-15.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3, B04 in R4; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, success, error, permission)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No image slot — the pacing object is drawn natively so it can follow the session timeline and respect Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Stress tools (Retro Dark) | WF-SCR-15.S-default | baseline: R1 matched reset, R3 lock screen, R4 result |
| 2 | Stress tools · No stress reading today (Retro Dark) | WF-SCR-15.S-empty | R1 header reads no reading today; the same reset stands |
| 3 | Stress tools · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | the reset rows stack, R3 sits below the fold |
| 4 | Stress tools · Session (Retro Dark) | WF-SCR-15.S-default | R2 replaces R1: the pacing object, the time left, the pace, the stop |
| 5 | Stress tools · Session paused (Retro Dark) | — (not drawn) | the pause control reads Resume, the pacing object and the time left hold |
| 6 | Stress tools · Session · Lock Screen didn’t start (Retro Dark) | WF-SCR-15.S-error | R2 gains a banner above the pacing object; the session keeps running |
| 7 | Stress tools · Result (Retro Dark) | WF-SCR-15.S-success | R4 replaces R2: the before value, the after scale, the save |
| 8 | Stress tools · Stopped early (Retro Dark) | WF-SCR-15.S-success | R4 shows the time that ran and the ten-second note in place of the save; the after scale and the change line stay drawn |
| 9 | Stress tools (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |
| 10 | Stress tools · Session (Retro Light) | — (not drawn) | the session, light theme — no region change |
| 11 | Stress tools · Result (Retro Light) | — (not drawn) | the result, light theme — no region change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-15, SCR-15.B01…B04 |
| 0.2 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-15 supersede conflicting slots | WF-SCR-15 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-15, WF-SCR-15.S-default, WF-SCR-15.S-empty, WF-SCR-15.S-success, WF-SCR-15.S-error, TOK-09 |
| 0.3 | 2026-10-23 | CR-13 review pass 2: pace reads Slower · Normal · Faster, the chooser slot and its sheet interaction are gone (the alternates are rows under "Or try"), no elapsed figure anywhere, result slots named as drawn ("Reset done", "30 seconds", "Breathe · done"), save and skip labels fixed, the pacing object is not a ring | WF-SCR-15, WF-SCR-15.S-default, WF-SCR-15.S-success |
| 0.4 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
