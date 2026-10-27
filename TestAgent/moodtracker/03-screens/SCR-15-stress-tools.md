---
spec: 03-screens/SCR-15-stress-tools
version: 1.2
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-15 · Stress tools

Trace: F-04
Kind: main
Surface: iphone
Status: active

## Goal

Start a reset matched to the current state, and run it without leaving the app.
Success metric: a reset running within ≤ 2 taps of opening; ≥ 55 % of started sessions are finished; the stop control always responds within one touch.
First Glance: the reset that matches the recorded state, with its length, because the user needs to know what the app is about to make them do.
Value contract: the session is interruptible at every second and nothing is lost when it is stopped.

## Usage context

- Persona: PER-02 (tense at work, needs something now) and PER-01 (evening, wants to come down)
- Moment and mood: wound up, wants a concrete action, will abandon anything that feels like a course
- Comes from: `SCR-09` (the offer after a Tense or Overloaded save), `SCR-07`, the Live Activity (`SCR-25`), the watch (`SCR-22`)
- Moment and mood constraint: one hand, possibly standing
- Surface context: iPhone in hand, portrait; the session runs on the Lock Screen through a Live Activity

## Functional blocks

### SCR-15.B01 · The matched reset
Trace: F-04
Status: active

- Function: propose the reset that matches the current stress level, with its length and one line of what it does.
- Data: one of Breathe · Ground · Reset walk · Reframe, chosen by the stress level (Overloaded and Tense get the slower paced one); the length as a number with its unit ("30 seconds"); the pace adjustable.
- Actions: start; adjust the pace; move one of the other three into the card from its row under "Or try" (CR-41).
- Drawn: the screen is headed "Tools" and states why this reset was chosen in one line ("Matched to Tense"); the proposal is one card — name, "30 seconds · slower pace", the pace row "Slower · Normal · Faster", one "Start" — and the other three follow under "Or try" with their name, one line and length.
- Drawn: the Lock Screen offer is a row under the resets — "Keep on Lock Screen" with the sub-line "Shows the phase and seconds left".

### SCR-15.B02 · The session
Trace: F-04
Status: active

- Function: run the reset with one pacing object and one control.
- Data: the phase in words ("Breathe in", "Hold", "Breathe out"), the remaining seconds — time left only, no elapsed figure.
- Actions: start, pause, resume, stop; the session opens held at its full length and counts only after "Start" (CR-43), so a tip or the first look never costs seconds; a haptic tick on each phase change; the stop is available at every second.
- Drawn: the header reads "Breathe · 30 s"; the phase word stands over its remaining time as a number with its unit ("0:18" and "left"); the pace row stays on the session screen; the phase rhythm is spelled out under it ("4s in · 4s hold · 8s out (slower)"); paused replaces the phase word with "Paused" and the two controls become "Stop" and "Resume".

### SCR-15.B03 · Keep the session on the Lock Screen
Trace: F-12
Status: active

- Function: let the session continue while the phone is locked.
- Data: one action "Keep on Lock Screen"; the Live Activity shows the phase and the remaining seconds.
- Actions: start the Live Activity; ending the session ends it, and it goes stale ten minutes after the start and is removed on the next activation of the app.
- Release: the Live Activity is F-12 (v1.1). In the MVP the "Keep on Lock Screen" row is hidden (FR-097, CR-15).

### SCR-15.B04 · The result
Trace: F-04
Status: active

- Function: close the session by asking for the after-value, in the user's own words.
- Data: the length and the reset name; the stress level before; one prompt for the level now; the change stated in words when both exist.
- Actions: save the after-value, dismiss.
- Drawn: the result is headed "Reset done", prints the length that ran ("30 seconds") and the reset's close ("Breathe · done"), then "Before" with the level, the question "How tense now?", the four words, the change line ("Tense → Mild · a little calmer"), one commit ("Save how you feel now") and one skip ("Done — skip it").
- Drawn: a session stopped under ten seconds keeps the same screen with the actual length ("8 seconds") and "Breathe · stopped early"; the after-card is not drawn (CR-42), the note "Nothing is lost — it still counts as a started reset. Under 10 seconds we don’t ask how you feel." stands under the close line, and the exits are "Back to tools" and "Done — skip it". Behaviour: under ten seconds the after-value is not stored.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b8_13 Breathwork | Technique, one-line description, duration chip, one play control | Duration as a number before the session; change without leaving | Three equal chips hiding a mode | Yes — DD-03 |
| b8_12 Breathus | One orb is the pacing object, a count under it, one hold control | One object carries the pacing; pause instead of a menu | A gradient orb carrying state by colour alone | Yes — DD-02, DD-04 |
| b8_19 Timer | The count owns the screen, one control besides close | The state is legible at a glance | No indication of what ends the session | Yes — DD-02, DD-04 |

### Block SCR-15.B01

| Criterion | Option A: one matched reset proposed, others one tap away | Option B: a catalogue of twenty sessions |
|---|---|---|
| Steps to a running session | 1 tap | Browse, then tap |
| Fit with DD-01 | One accent on the proposed reset and the one start control | A list of twenty makes no single recommendation |
| Informed by | b8 G2 (13) | none — no reference in this batch shows a catalogue |
| Risk / build cost | Four resets, a rule, one session component | Twenty sessions, twenty descriptions, a browse screen |
| Accessibility | One proposal, one action, one focus order | A long list the user must scan under stress |

**Choice:** A — because MKT-05 records that tracking without a next step leaves users stuck; under stress a catalogue is a decision the app should not hand back, and DD-02 says one thing competes at a time.

## Delight moments

- The result states the change in the user's own words ("Tense → Mild") instead of congratulating them, so the session reads as a record of what happened (DD-03, DD-06).

## Image need

- none — the pacing object is drawn natively so it can follow the session timeline and respect Reduce Motion.

## Edge cases

- First launch: reachable from `SCR-07` first; the stress level may be unrecorded, in which case Breathe is proposed and the reason stated.
- No data: with no stress reading, the match line reads "No stress reading today" and the proposal's own line reads "30 seconds · a good first reset".
- A lot of data: not applicable; one session at a time.
- Error / lost permission: haptics unavailable → the tick is off and the phase still changes on screen; the Live Activity failing to start states that the session continues on the phone.
- Stopping early: the result still opens with the length that ran, and the after-value is not stored when the session ran under ten seconds.
- Largest text size: the phase word and counts stack; the stop control stays within reach.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent on the start control; during the session the accent is on the single pause |
| DD-02 | One reset is proposed and one thing happens at a time |
| DD-03 | The length, the remaining seconds and the change are numbers and words |
| DD-04 | One slow motion, instant stop, and Reduce Motion replaces the object with a static word |
| DD-06 | The phase and the level are always words |

- Anti-goals respected: one accent family; one filled block per state; no gradients or glows on the pacing object; no chart; no orange text at body size.
- Signature motifs used: the number with a smaller unit ("30 seconds"); the ink pill for the one verb.
- Vocabulary: PRD §8 words only — Calm · Mild · Tense · Overloaded, and the reset names from the PRD's set.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); every level word from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-04, DD-06, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind main; matches `_inventory.md`
- ✅ Every block traces to an F (F-04, F-12)
- ✅ Blocks ordered by value: the reset, the session, the Lock Screen, the result
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03 and DD-06
- ✅ Edge cases cover first time, empty, error, early stop
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- The other resets are listed **inline** under "Or try" (name, one line, length) — no sheet. Pace is a segmented control **Slower · Normal · Faster** ("Steady" is reserved for mood). The session shows **time left only**, no elapsed count (#13, #19).

## States drawn or dropped (CR-09, 2026-10-23)

- No stress reading today: "No stress reading today" replaces the match line, Breathe is offered (55:15231).
- Live Activity couldn't start: inline banner "Lock Screen timer is off · The session keeps running here." with Settings; the toggle shows Off (55:15264).

## Copy as built (CR-10, 2026-10-23)

- Result: "How tense now?" · change line "Tense → Mild · a little calmer" · commit "Save how you feel now" · skip "Done — skip it".
- Change line, other cases (CR-22): "much calmer" · "about the same" · "a little more tense".
- Tools screen: heading "Tools" · match line "Matched to Tense" · proposal "Breathe" "30 seconds · slower pace" · pace "Slower" "Normal" "Faster" · start "Start" · "Or try" · "Ground" "5-4-3-2-1 with your senses" "60 s" · "Reset walk" "A short walk, phone away" "2 min" · "Reframe" "Rewrite one thought" "90 s"
- Lock Screen row: "Keep on Lock Screen" · "Shows the phase and seconds left"
- Session: "Breathe · 30 s" · "Breathe in" · "0:18" "left" · "4s in · 4s hold · 8s out (slower)" · "Stop" · "Pause" · paused "Paused" and "Resume"
- Result header: "Reset done" · "30 seconds" · "Breathe · done" · "Before"
- Stopped early: "8 seconds" · "Breathe · stopped early" · "Before" "Tense" · "How tense now?" "Calm" "Mild" "Tense" "Overloaded" · "Tense → Mild · a little calmer" · "Nothing is lost — it still counts as a started reset. Under 10 seconds we don’t ask how you feel." · "Back to tools" · "Done — skip it"
- No stress reading: "No stress reading today" · "30 seconds · a good first reset"
- Lock Screen didn't start: "Lock Screen timer is off" · "The session keeps running here." · action "Settings"

## States drawn (columns, left→right)

CR-13 (2026-10-23): every state below is a column on the 📱 Screens page, in the order the file draws them left to right; the frame name in the table is the reference. The Retro Dark tools screen is the default, and the Retro Light frames change appearance only.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | Stress tools (Retro Dark) | Default, tools | "Matched to Tense", Breathe proposed as one card with its pace row and "Start", the other three under "Or try", the Lock Screen row |
| 2 | Stress tools · No stress reading today (Retro Dark) | No stress reading today | The match line becomes "No stress reading today" and the proposal is explained as a first try ("30 seconds · a good first reset") |
| 3 | Stress tools · Largest text (AX adapted) · full scroll (Retro Dark) | Largest text size | The frame grows past the screen height; the proposal and the three alternates stack and the whole list is reached by scrolling |
| 4 | Stress tools · Session (Retro Dark) | Session running | The session screen: header "Breathe · 30 s", phase "Breathe in", "0:18 left", the pace row, the Lock Screen row, "Stop" and "Pause" |
| 5 | Stress tools · Session paused (Retro Dark) | Session paused | The phase word becomes "Paused" and the controls become "Stop" and "Resume" |
| 6 | Stress tools · Session · Lock Screen didn’t start (Retro Dark) | Lock Screen timer didn't start | An inline banner under the pace row: "Lock Screen timer is off", "The session keeps running here." and a "Settings" action; the session keeps running |
| 7 | Stress tools · Result (Retro Dark) | Result, after a full session | "Reset done", the length, "Before" with the level, the after-question, the change line, "Save how you feel now" and "Done — skip it" |
| 8 | Stress tools · Stopped early (Retro Dark) | Session stopped under 10 s | The length is the elapsed time ("8 seconds") and the close reads "Breathe · stopped early"; the after-question and the four level words stay drawn, the note about the ten-second rule stands where "Save how you feel now" was, and the exits are "Back to tools" and "Done — skip it" |
| 9 | Stress tools (Retro Light) | Tools, light appearance | Same content as column 1 in the light appearance |
| 10 | Stress tools · Session (Retro Light) | Session, light appearance | Same content as column 4 in the light appearance |
| 11 | Stress tools · Result (Retro Light) | Result, light appearance | Same content as column 7 in the light appearance |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-15, SCR-15.B01…B04 |
| 0.2 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-15 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-15 |
| 0.4 | 2026-10-23 | CR-10: copy as built in Figma | SCR-15 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-15, SCR-15.B01…B04 |
| 0.6 | 2026-10-23 | CR-13 review pass 2: stopped-early frame keeps the after-question (note replaces the save), no elapsed figure on the session, no chooser action — the alternates are rows under "Or try", empty-state reason quoted as drawn | SCR-15, SCR-15.B01, SCR-15.B02, SCR-15.B04 |
| 0.7 | 2026-10-23 | CR-15: the Lock Screen row is hidden in the MVP (F-12 is v1.1); the level words are disabled under ten seconds | SCR-15.B03, SCR-15.B04 |
| 0.8 | 2026-10-24 | CR-22: match, proposal and change lines for every level; stopped early keeps the after-card; no close button; the Lock Screen row only in a session | SCR-15.B01, SCR-15.B02, SCR-15.B04 |
| 0.9 | 2026-10-25 | CR-41: an "Or try" row moves into the card instead of starting; close (X) on the session and the result as drawn; tab bar hidden during a session; every reset shows its art on the card; motion | SCR-15.B01, SCR-15.B02, SCR-15.B04 |
| 1.0 | 2026-10-25 | CR-42: stopped under ten seconds hides the after-card, as drawn | SCR-15.B04 |
| 1.1 | 2026-10-25 | CR-43: the session waits for "Start" before counting | SCR-15.B02 |
| 1.2 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
