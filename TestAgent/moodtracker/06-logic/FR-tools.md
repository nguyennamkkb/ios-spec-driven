---
spec: 06-logic/FR-tools
version: 0.8
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-27
---

# FR · Tools, reset sessions and badges

Group scope: the matched reset and its pace, the reset session with pause and stop, keeping the session on the Lock Screen, the result and the after-value (`SCR-15.B01…B04`), the Lock Screen banner, the island presentations, the expanded activity and its end (`SCR-25.B01…B04`), the earned and locked badge sets, the next badge and the badge-earned toast (`SCR-16.B01…B04`); edges `FL-05.E03`, `FL-05.E04`, `FL-06.E03`.

## Requirements

### FR-091 · The reset matched to the recorded stress level
Trace: SCR-15.B01
Status: active

WHEN the Tools screen is opened THE SYSTEM SHALL propose the reset that matches the current stress level, with the slower pace for Overloaded and Tense.

#### FR-091.AC1 · The match is stated in words
Status: active

- Given the current stress level is Tense
- When Tools opens
- Then the proposal is Breathe and the reason line reads "Matched to Tense"

#### FR-091.AC2 · No reading today
Status: active

- Given no stress level is recorded for today
- When Tools opens
- Then the match line reads "No stress reading today", the proposal is Breathe and its own line reads "30 seconds · a good first reset"

### FR-092 · The pace is chosen before the session
Trace: SCR-15.B01
Status: active

WHEN the user chooses one of "Slower", "Normal" or "Faster" THE SYSTEM SHALL apply that pace to the proposed reset and state it on the proposal card and on the session's rhythm line.

#### FR-092.AC1 · The proposal states the pace in effect
Status: active

- Given the proposed Breathe reset offers the pace row "Slower · Normal · Faster"
- When "Slower" is chosen
- Then the proposal's second line reads "30 seconds · slower pace"

#### FR-092.AC2 · The session uses that pace
Status: active

- Given the pace "Slower" is selected
- When the session runs
- Then the phase rhythm line under the phase reads "4s in · 4s hold · 8s out (slower)"

### FR-093 · Starting the proposed reset, or another from "Or try"
Trace: SCR-15.B01
Status: active

WHEN the user activates "Start" THE SYSTEM SHALL open the session with the proposed reset at the chosen pace, its full length shown and the countdown held until "Start" is activated on the session screen (CR-43); WHEN the user chooses one of the three resets under "Or try" THE SYSTEM SHALL move that reset into the proposal card with its printed length, put the previous proposal back under "Or try", and start nothing until "Start" is activated (CR-41).

#### FR-093.AC1 · Start runs the proposal
Status: active

- Given Breathe is proposed at 30 seconds
- When "Start" is activated
- Then the session opens with the header "Breathe · 30 s"

#### FR-093.AC2 · An alternate becomes the proposal
Status: active

- Given the "Or try" row "Ground" with the line "5-4-3-2-1 with your senses" and the length "60 s"
- When that row is chosen, then "Start" is activated
- Then the card names Ground before the start, no session runs until the start, and the session opens with the header "Ground · 60 s"

### FR-094 · The session shows the phase and the time left only
Trace: SCR-15.B02
Status: active

WHILE a reset session is running THE SYSTEM SHALL show the current phase as a word and the remaining seconds with the unit "left", and SHALL show no elapsed figure.

#### FR-094.AC1 · Phase and time left, nothing elapsed
Status: active

- Given Breathe at 30 seconds with 12 seconds elapsed
- When the session is running
- Then the phase word is the current phase ("Breathe out") and the reading is "0:18" with "left" under it, with no elapsed value anywhere on the session screen

#### FR-094.AC2 · The rhythm is spelled out
Status: active

- Given the session runs at the slower Breathe pace
- When the session screen is shown
- Then the line under the pace row reads "4s in · 4s hold · 8s out (slower)"

#### FR-094.AC3 · The phase change ticks
Status: active

- Given haptics are available
- When the session moves from one phase to the next
- Then one haptic tick plays and the phase word changes; if haptics are unavailable the phase word still changes and no tick plays

### FR-095 · Pausing and resuming
Trace: SCR-15.B02
Status: active

WHEN the user activates "Pause" THE SYSTEM SHALL freeze the remaining seconds and replace the phase word with "Paused"; WHEN the user activates "Resume" THE SYSTEM SHALL continue the session from the frozen second.

#### FR-095.AC1 · Paused replaces the phase word
Status: active

- Given the session is running at "0:18 left"
- When "Pause" is activated
- Then the phase word reads "Paused", the reading stays at "0:18 left" and the two controls read "Stop" and "Resume"

#### FR-095.AC2 · Resume continues from the frozen second
Status: active

- Given the session is paused at "0:18 left"
- When "Resume" is activated
- Then the phase word returns to the current phase and the countdown continues from "0:18"

### FR-096 · Stopping at any second
Trace: SCR-15.B02
Status: active

WHEN the user activates "Stop" at any second of the session THE SYSTEM SHALL end the session immediately and open the result with the length that actually ran.

#### FR-096.AC1 · Stop ends the session at once
Status: active

- Given the session is running at 18 seconds in
- When "Stop" is activated
- Then the session ends on that touch and the result opens with "18 seconds" and "Breathe · stopped early"

#### FR-096.AC2 · An early stop keeps its own length
Status: active

- Given the session is stopped after 8 seconds
- When the result opens
- Then it reads "8 seconds" and "Breathe · stopped early"

### FR-097 · Keeping the session on the Lock Screen, and the failure
Trace: SCR-15.B03
Status: active

WHEN the user activates "Keep on Lock Screen" during a session THE SYSTEM SHALL show the phase and the remaining seconds on the Lock Screen; IF the Lock Screen activity cannot start THE SYSTEM SHALL keep the session running on the phone and state that inline.

The Live Activity belongs to F-12 (v1.1). In the MVP the "Keep on Lock Screen" row is hidden on `SCR-15` and this FR, with FR-099…FR-101, applies from v1.1 (CR-15).

#### FR-097.AC1 · The offer names its job
Status: active

- Given a session is running
- When the Lock Screen row is shown
- Then it reads "Keep on Lock Screen" with the sub-line "Shows the phase and seconds left"

#### FR-097.AC2 · A failed start does not stop the session
Status: active

- Given the Lock Screen activity cannot start
- When "Keep on Lock Screen" is activated
- Then an inline banner reads "Lock Screen timer is off" and "The session keeps running here." with the action "Settings", and the remaining seconds keep counting down on the session screen

### FR-098 · The result and the after-value
Trace: SCR-15.B04, FL-05.E04
Status: active

WHEN a session ends THE SYSTEM SHALL open the result with the length that ran, the reset's close, the level before, the after-question and the change once both levels exist; it SHALL store the after-value only when the session ran ten seconds or more, and both exits SHALL return to Today.

#### FR-098.AC1 · A completed session
Status: active

- Given a 30-second Breathe session ran to its end with Tense recorded before it
- When the result opens
- Then it reads "Reset done", "30 seconds", "Breathe · done", "Before" with "Tense", "How tense now?" over "Calm", "Mild", "Tense", "Overloaded", then the change line "Tense → Mild · a little calmer" and the actions "Save how you feel now" and "Done — skip it"

#### FR-098.AC2 · Under ten seconds nothing is asked or stored
Status: active

- Given a session ran 8 seconds and was stopped
- When the result opens
- Then it reads "8 seconds" and "Breathe · stopped early", no after-question or level words are shown (CR-42), the note "Nothing is lost — it still counts as a started reset. Under 10 seconds we don’t ask how you feel." stands under the close line, the exits read "Back to tools" and "Done — skip it", and no after-value is stored

#### FR-098.AC3 · Saving or skipping closes the session
Status: active

- Given the result is open after a session of at least ten seconds
- When "Save how you feel now" or "Done — skip it" is activated
- Then the app returns to Today with no session running, and the after-value is stored only in the saving case

### FR-099 · The Lock Screen banner and the island presentations
Trace: SCR-25.B01, SCR-25.B02, FL-05.E03
Status: active

WHILE a session is kept on the Lock Screen THE SYSTEM SHALL state the reset with its length, the phase and the remaining seconds in the banner, the phase glyph with the seconds in the compact island and the glyph alone in the minimal one; a banner tap SHALL open the running session and a press and hold SHALL expand the activity.

#### FR-099.AC1 · The banner is readable without unlocking
Status: active

- Given a running 30-second Breathe session
- When the Lock Screen banner is shown
- Then it reads "Breathe · 30 s", the phase word "Breathe out" and "0:18" with "left"; when the session is paused it reads "Paused" and "0:18 left"

#### FR-099.AC2 · The island keeps one reading
Status: active

- Given the same session
- When the Dynamic Island is compact, then minimal
- Then the compact presentation shows the phase glyph with "0:18" and the minimal presentation shows the glyph only

#### FR-099.AC3 · Tap and press-and-hold differ
Status: active

- Given the activity is visible
- When the banner is tapped
- Then the app opens at the running session; when the activity is pressed and held it expands instead

### FR-100 · The expanded activity and its Stop
Trace: SCR-25.B03
Status: active

WHEN the activity is expanded THE SYSTEM SHALL show the reset's name, the time left, the phase, the elapsed count, the session length and one "Stop"; activating "Stop" SHALL end the session and the activity immediately.

#### FR-100.AC1 · The expanded reading
Status: active

- Given a running "Breathe" session at 12 seconds of 30
- When the activity is expanded
- Then it reads "Breathe", "0:18 left", "Breathe out", "0:12", "0:30" and "Stop"

#### FR-100.AC2 · Stop from the Lock Screen
Status: active

- Given the expanded activity is shown
- When "Stop" is activated
- Then the session ends at once and the activity leaves the Lock Screen without a further state

### FR-101 · The activity ends with the session, and expires after ten minutes
Trace: SCR-25.B04, FL-05.E04
Status: active

WHEN the session ends THE SYSTEM SHALL show the end state "30 seconds · Breathe" and remove the activity from the Lock Screen shortly after; IF a session is never closed THE SYSTEM SHALL mark the activity stale ten minutes after it started and SHALL remove any leftover activity the next time the app becomes active, because nothing can end it while the app is not running.

#### FR-101.AC1 · The end state is final
Status: active

- Given a 30-second session ended
- When the activity shows its end state
- Then it reads "30 seconds · Breathe" and "Done · leaves the Lock Screen shortly" and offers no stop action

#### FR-101.AC2 · Ten minutes is the ceiling
Status: active

- Given a session was never closed, even with the app no longer running
- When ten minutes have passed since it started
- Then the activity carries its stale date and shows as ended, and on the next activation of the app it is removed so that no stale session remains on the Lock Screen

#### FR-101.AC3 · Nothing private reaches the Lock Screen
Status: active

- Given a session belongs to an entry with a stress level and a note
- When any presentation of the activity is shown
- Then only the phase and the counts appear, never the stress level or the note

### FR-102 · The earned set and the badge sheet
Trace: SCR-16.B01
Status: active

WHEN the Badges screen is opened THE SYSTEM SHALL list every earned badge of the eight-badge set — First check-in, First week, First reset, 25 check-ins, Five light days, Ten resets, A full month, 100 check-ins — with its name, its one-line reason and the date it was earned, newest first under "Earned · n", and the count beside the title.

#### FR-102.AC1 · Five earned, newest first
Status: active

- Given five badges are earned
- When the earned group is read top to bottom
- Then the title reads "Badges" with "5 earned", the label reads "Earned · 5", and the rows run "Five light days · 5 days read Light · Today", "25 check-ins · 25 entries saved · 30 Sep", "First reset · Finished one reset · 12 Sep", "First week · 7 days with a check-in · 9 Sep", "First check-in · Your first entry · 3 Sep"

#### FR-102.AC2 · Nothing earned
Status: active

- Given no badge is earned
- When the screen opens
- Then the count reads "0 earned" and the line under the title reads "Your record, counted. The first one needs a single check-in."

#### FR-102.AC3 · A badge opens its own sheet
Status: active

- Given an earned badge "Five light days"
- When its row is opened
- Then a sheet shows "Five light days", "Five days read Light. Badges never expire — this one stays with your record.", "Earned Thu 22 Oct", "Done" and "Share as image"

### FR-103 · The locked set states the exact threshold
Trace: SCR-16.B02
Status: active

WHEN a badge is not earned THE SYSTEM SHALL list it under "Still ahead" with its progress as a number of what is done, and SHALL NOT offer it any action.

#### FR-103.AC1 · Progress is a number, not a percentage
Status: active

- Given three badges are still ahead
- When the group is read
- Then the rows read "Ten resets · 3 of 10", "A full month · 19 of 31 days" and "100 check-ins · 48 of 100"

#### FR-103.AC2 · A locked badge does nothing
Status: active

- Given a locked badge row
- When it is tapped
- Then no sheet, task or navigation opens

#### FR-103.AC3 · Progress that cannot be read
Status: active

- Given the badge rules cannot be evaluated
- When the screen opens
- Then the earned rows stay as they were, a banner reads "Progress couldn’t be checked" and "Earned badges are safe." with the action "Retry", and every locked row prints "—" in place of its number

### FR-104 · The next badge
Trace: SCR-16.B03
Status: active

WHEN the Badges screen is opened THE SYSTEM SHALL name the single closest locked milestone in a "Next one" block above the earned set, with its progress and the line that it arrives on its own.

#### FR-104.AC1 · The closest one
Status: active

- Given "Ten resets" is the locked badge with the fewest steps remaining
- When the "Next one" block is read
- Then it shows "Ten resets" and "3 of 10 · it earns itself"

#### FR-104.AC2 · Nothing earned yet
Status: active

- Given no badge is earned and no entry exists
- When the "Next one" block is read
- Then it shows "First check-in" and "0 of 1 · it earns itself"

#### FR-104.AC3 · It cannot be pushed
Status: active

- Given the "Next one" block is shown
- When it is tapped
- Then nothing opens and the badge is earned only by the entries that meet its threshold

### FR-105 · The badge-earned toast
Trace: SCR-16.B04, FL-06.E03
Status: active

WHEN an entry earns one or more badges THE SYSTEM SHALL show one toast over the screen where the entry was saved, naming the badge and the condition it met; WHEN several are earned at once SHALL show them one at a time, newest first, and keep every one earned whether or not the toast is read; the toast's "See" SHALL open that badge's sheet.

#### FR-105.AC1 · The toast's two lines
Status: active

- Given an entry makes five days read Light
- When the toast appears over the screen where the entry was saved
- Then its first line reads "New badge · Five light days", its second line "5 days read Light · earned today" and its one action reads "See"

#### FR-105.AC2 · Several badges, one toast
Status: active

- Given one entry earns three badges at once
- When the toasts are shown
- Then exactly one toast is visible at a time, newest first, and all three appear in the earned set even if no toast is read

#### FR-105.AC3 · See opens the sheet, leaving loses nothing
Status: active

- Given the badge toast is showing
- When "See" is activated
- Then that badge's sheet opens with its long reason and "Earned" date; when the toast leaves on its own instead, the badge stays earned and the count "Earned · n" has already increased

## State machine

| State | Event | Condition | New state | FR |
|---|---|---|---|---|
| No session | "Start" (an "Or try" row only moves into the card, CR-41) | — | Running, at the printed length | FR-093 |
| Running | "Pause" | — | Paused, seconds frozen | FR-095 |
| Paused | "Resume" | — | Running, from the frozen second | FR-095 |
| Running | "Stop" | — | Result, "stopped early" | FR-096 |
| Running | Last phase completes | Session length reached | Result, "done" | FR-098 |
| Running | "Keep on Lock Screen" | Activity can start | Running, activity shown | FR-097 |
| Running | "Keep on Lock Screen" | Activity cannot start | Running, inline banner | FR-097 |
| Activity absent | Session starts with the Lock Screen kept | — | Activity shown, banner and island | FR-099 |
| Activity shown | Session ends | — | End state, then removed shortly after | FR-101 |
| Activity shown | Ten minutes pass | Session never closed | Activity stale; removed on the next app activation | FR-101 |

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|
| Haptics unavailable | No tick on a phase change; the phase word still changes on screen | FR-094 |
| Stress level unrecorded (first launch) | Breathe is proposed with "No stress reading today" and "30 seconds · a good first reset" | FR-091 |
| After-level compared with Before | One level lower "a little calmer", two or more "much calmer", the same "about the same", higher "a little more tense" | FR-098 |
| Session stopped under ten seconds | The result shows no after-question and stores no after-value; the ten-second note stands under the close line (CR-42) | FR-098 |
| Lock Screen activity fails to start | The session continues on the phone; the inline banner states "Lock Screen timer is off" with "Settings" | FR-097 |
| Phone locked mid-session | The activity keeps the session alive and the counts keep ticking | FR-099 |
| Session never closed | The activity ends after ten minutes so no stale session stays on the Lock Screen | FR-101 |
| Largest text size | The phase word and counts stack; "Stop" stays reachable; badge rows stack name, reason and date or count | FR-094, FR-102 |
| Badge rules cannot be evaluated | Earned badges stay visible, the banner offers "Retry", locked rows print "—" | FR-103 |
| Several badges earned by one entry | One toast at a time, newest first; every badge is earned regardless | FR-105 |
| No entries at all | "0 earned", the sub-line about the first check-in, "Next one" reads "First check-in · 0 of 1" | FR-102, FR-104 |

## Self-check

- ✅ Every FR follows exactly one EARS pattern and describes one behaviour
- ✅ Every FR has a Trace to an SCR.B or FL.E and ≥ 1 measurable AC
- ✅ No Swift code or implementation details
- ✅ Relevant NFRs have become FRs
- ✅ State machine (when behaviour has several states) and edge cases are present
- ✅ No contradiction with an NFR
- ✅ Cross-target data FRs (only when optional targets exist) state what is written, where (App Group / WatchConnectivity), the trigger (timeline reload, sync, hand-off pickup) and the failure or conflict rule, and trace the SCR.B or FL.E where it happens — not applicable to this group.
- ✅ Analytics FRs exist only for a feature KPI or an NFR and name the event from 00-market.md — not applicable to this group.

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft | FR-091…FR-105 |
| 0.2 | 2026-10-23 | CR-15: Lock Screen row hidden in the MVP (F-12 is v1.1); level words disabled under ten seconds; the ten-minute ceiling uses a stale date and cleanup on the next activation | FR-097, FR-098.AC2, FR-101, FR-101.AC2 |
| 0.3 | 2026-10-24 | CR-22: match line for every level, proposal line for paced and unpaced resets, change-line words | FR-091, FR-092, FR-098 |
| 0.4 | 2026-10-24 | CR-23: NEXT ONE hidden when progress is unavailable; full month counted against the current month | FR-103, FR-104 |
| 0.8 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
