---
spec: 06-logic/FR-onboarding
version: 0.8
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.3
updated: 2026-10-27
---

# FR · Onboarding

Group scope: the first run from cold start to Today — `SCR-00` (B01…B03), `SCR-01` (B01…B03), `SCR-02` (B01…B03), `SCR-03` (B01…B03), `SCR-04` (B01…B05), `SCR-05` (B01…B04 and its Not-saved state), `SCR-06` (B01…B03), `SCR-29` (B01…B03), `SCR-30` (B01…B03), `SCR-07` (B01…B04), `SCR-08` (B01…B03); and the edges of `FL-01` (E01…E20), including both skip paths, the back paths and the two failure paths (first save fails, notification permission denied). `SCR-29.B02` and `SCR-30.B02` are deprecated (CR-65) and carry no behaviour of their own; their removal is asserted by FR-285.AC1 and FR-288.AC1.

## Requirements

### FR-001 · The first frame is the poster under the wordmark and the promise
Trace: SCR-00.B01, SCR-00.B02
Status: active

WHEN the app is cold-started THE SYSTEM SHALL show a full-bleed poster with the wordmark "DUOMOOD" and the promise "Know why today felt heavy." as the first frame after the static launch screen, at the same art in both themes.

#### FR-001.AC1 · Wordmark and promise are the drawn strings
Status: active

- Given a cold start
- When the first app-drawn frame appears
- Then the frame contains exactly the strings "DUOMOOD" and "Know why today felt heavy.", and the type block sits in the upper third and does not move for the life of the splash

#### FR-001.AC2 · Same poster in both themes
Status: active

- Given the device is set to the light theme
- When the splash is shown
- Then the poster art is identical to the dark-theme poster; only the type colours differ

### FR-002 · The starting ring appears only after 300 ms
Trace: SCR-00.B03
Status: active

WHILE start-up is still running THE SYSTEM SHALL show a half-ring LOAD-01 at 360° per second, linear, and SHALL show it only after the first 300 ms of start-up have elapsed, with no percentage, step counter or countdown anywhere on the frame.

#### FR-002.AC1 · Fast start shows no ring
Status: active

- Given start-up completes in 250 ms
- When the splash is dismissed
- Then the half-ring was never drawn

#### FR-002.AC2 · Ring is one rotation per second
Status: active

- Given start-up takes 1.2 s
- When 300 ms have elapsed
- Then the half-ring is visible and completes one full turn every 1.0 s

#### FR-002.AC3 · Reduce Motion freezes the ring
Status: active

- Given Reduce Motion is on and start-up takes 1.2 s
- When the half-ring appears
- Then it is drawn static and does not rotate at any point

### FR-003 · The splash hands over without adding a wait
Trace: FL-01.E01, FL-01.E02, FL-01.E03, SCR-00.B01
Status: active

WHEN start-up finishes THE SYSTEM SHALL replace the splash immediately — with `SCR-01` when `onboarding.completed` is unset and with `SCR-09` when it is set — and SHALL never hold the splash for a minimum display time.

#### FR-003.AC1 · First run lands on Welcome
Status: active

- Given a first launch with `onboarding.completed` unset
- When start-up finishes
- Then `SCR-00` is replaced by `SCR-01` and the splash is not reachable again by back navigation

#### FR-003.AC2 · Returning user lands on Today
Status: active

- Given `onboarding.completed` is set
- When start-up finishes
- Then `SCR-00` is replaced by `SCR-09` with the last tab and today's reading restored
- And when the store could not be opened, the tab is Today whatever was stored, so the error surface is the one shown (FR-044)

#### FR-003.AC3 · Splash never pads the start
Status: active

- Given the store and today's reading are ready 450 ms after launch
- When the splash is measured
- Then the splash is gone at 450 ms and no extra interval is added

#### FR-003.AC4 · An unreadable store wins over the first run
Status: active

- Given a first launch with `onboarding.completed` unset and a store that cannot be opened
- When start-up finishes
- Then `SCR-00` is replaced by `SCR-09` in its error state, `onboarding.completed` is left unset, and the next launch that opens the store normally shows `SCR-01` (CR-17)

### FR-004 · Welcome states the promise and the cost in the user's terms
Trace: SCR-01.B01
Status: active

WHEN `SCR-01` is shown THE SYSTEM SHALL display one promise sentence of at most 12 words, "Know why today felt heavy.", over one supporting line that names mood, energy and stress and states the cost as three taps.

#### FR-004.AC1 · Promise stays within 12 words
Status: active

- Given the welcome step is rendered
- When the promise is counted
- Then it reads "Know why today felt heavy." — 5 words, at or under the 12-word limit

#### FR-004.AC2 · Support names the three inputs and the cost
Status: active

- Given the welcome step is rendered
- When the supporting line is read
- Then it contains the words "Mood, energy and stress" and "three taps"

### FR-005 · Begin starts the first check-in flow
Trace: SCR-01.B02, FL-01.E04
Status: active

WHEN the user releases "Start my first check-in" THE SYSTEM SHALL set `onboarding.started = true` and push `SCR-02`.

#### FR-005.AC1 · One release advances one step
Status: active

- Given `SCR-01` is on screen
- When the user releases "Start my first check-in"
- Then `SCR-02` is pushed once and `onboarding.started` is true

#### FR-005.AC2 · Fires on release, not on touch-down
Status: active

- Given the label is touched and dragged away before release
- When the finger lifts outside the control
- Then no navigation occurs and `onboarding.started` is unchanged

### FR-006 · "Not now" leaves the flow with nothing recorded
Trace: SCR-01.B03
Status: active

WHEN the user taps "Not now" THE SYSTEM SHALL close the onboarding flow without a confirm dialog and without storing an answer, and the next launch SHALL resume at `SCR-01`.

#### FR-006.AC1 · No confirmation, no data
Status: active

- Given no answer has been given yet
- When "Not now" is tapped
- Then the flow closes in one action with no dialog, and `profile.context`, `profile.tags[]` and `onboarding.completed` are unchanged

#### FR-006.AC2 · Next launch returns to Welcome
Status: active

- Given the user left with "Not now"
- When the app is launched again
- Then `SCR-00` hands over to `SCR-01`

### FR-007 · The goal question offers three mutually exclusive answers
Trace: SCR-02.B01, FL-01.E05
Status: active

WHEN the user taps one of Study, Work or Both on `SCR-02` THE SYSTEM SHALL mark that answer as the only chosen one and state it back as a word on the continue action.

#### FR-007.AC1 · Only one answer is chosen
Status: active

- Given Study is chosen
- When Work is tapped
- Then Study is no longer marked, Work is the only marked answer, and the commit reads "Continue with Work"

#### FR-007.AC2 · Each answer carries its plain meaning
Status: active

- Given `SCR-02` is shown
- When the three answers are read
- Then Study carries "Lectures, deadlines, exams", Work "Meetings, commute, overtime" and Both "A bit of each"

### FR-008 · With nothing chosen the commit is unavailable
Trace: SCR-02.B01, SCR-02.B02
Status: active

IF no answer has been tapped on `SCR-02` THE SYSTEM SHALL show all three answers unselected and the commit as "Continue" in its disabled state.

#### FR-008.AC1 · Nothing chosen is a real state
Status: active

- Given `SCR-02` has just been pushed with no answer made
- When the step is inspected
- Then no answer is marked, the commit label is exactly "Continue" and the commit does not advance

#### FR-005.AC3 · The track counts fifteen sub-steps
Status: active

- Given the user is on the second screen of the first run
- When the top bar renders
- Then the track is one continuous bar filled to 2/15 of its width (sub-step 2 of 15), with no segments and no number printed
- And the same track is drawn on every onboarding frame, its fill growing to n/15 at sub-step n (`SCR-29` is 10, `SCR-30` is 11; without a paired watch the fill moves from 10 to 12)

### FR-009 · Continue stores the goal and moves on, keeping the answer on back
Trace: SCR-02.B02, FL-01.E05
Status: active

WHEN the user taps "Continue with <choice>" THE SYSTEM SHALL write the chosen value to `profile.context` and push `SCR-03`, and a back pop from `SCR-03` SHALL return to `SCR-02` with that answer still chosen.

#### FR-009.AC1 · Chosen answer is written
Status: active

- Given Work is chosen
- When "Continue with Work" is tapped
- Then `profile.context` is Work and `SCR-03` is pushed

#### FR-009.AC2 · Back keeps the answer
Status: active

- Given Work was saved and `SCR-03` is on screen
- When the user goes back
- Then `SCR-02` shows Work still chosen and its commit reads "Continue with Work"

### FR-010 · Skip stores the stated default Both
Trace: SCR-02.B03, FL-01.E06
Status: active

WHEN the user taps "Skip — we'll assume both" THE SYSTEM SHALL store Both as `profile.context` and push `SCR-03`.

#### FR-010.AC1 · Skip writes the default
Status: active

- Given no answer was tapped
- When "Skip — we'll assume both" is tapped
- Then `profile.context` is Both and `SCR-03` is pushed

#### FR-010.AC2 · The default is never silent
Status: active

- Given the skip action is read
- When its label is inspected
- Then it names the assumed value ("both") in the action itself

### FR-011 · The starting tag set arrives with nothing chosen
Trace: SCR-03.B01, FL-01.E07
Status: active

WHEN `SCR-03` is shown THE SYSTEM SHALL present the eight tags in the order Study, Work, Sleep, People, Exercise, Food, Health, Commute with none chosen, a count line reading "0 of 4 chosen" and the commit disabled until one tag is chosen (CR-39).

#### FR-011.AC1 · Order and no preselection
Status: active

- Given `SCR-03` has just been pushed
- When the tag row is read
- Then the eight words appear in the stated order and none is chosen

#### FR-011.AC2 · Count matches the selection
Status: active

- Given four tags are chosen
- When the count line is read
- Then it reads exactly "4 of 4 chosen"

### FR-012 · A fifth selection explains the limit instead of failing
Trace: SCR-03.B01
Status: active

WHEN the user taps a tag THE SYSTEM SHALL select or deselect it and update the count immediately; IF four tags are already chosen and another is tapped THE SYSTEM SHALL keep the set at four and change the count line to "4 of 4 — remove one to add another".

#### FR-012.AC1 · Count updates on the tap
Status: active

- Given three tags are chosen and the count reads "3 of 4 chosen"
- When a fourth tag is tapped
- Then it is chosen in the same frame and the count reads "4 of 4 chosen"

#### FR-012.AC2 · Fifth tap changes only the count line
Status: active

- Given four tags are chosen
- When a fifth tag is tapped
- Then the chosen set stays at four, the fifth stays unchosen, and the count line reads "4 of 4 — remove one to add another"

### FR-013 · Continue stores the chosen tags
Trace: SCR-03.B02, FL-01.E07
Status: active

WHEN the user taps "Continue with these 4" THE SYSTEM SHALL write the chosen tags to `profile.tags[]` and push `SCR-04`.

#### FR-013.AC1 · Label states the count
Status: active

- Given three tags are chosen
- When the commit is read
- Then it reads "Continue with these 3"

#### FR-013.AC2 · Tags are written in the chosen set
Status: active

- Given Study, Work, Sleep and Exercise are chosen
- When the commit is tapped
- Then `profile.tags[]` holds exactly those four and `SCR-04` is pushed

### FR-014 · Skip keeps the default four and names them
Trace: SCR-03.B03, FL-01.E08
Status: active

WHEN the user taps "Skip — keep Study, Work, Sleep, People" THE SYSTEM SHALL store those four as `profile.tags[]` and push `SCR-04`.

#### FR-014.AC1 · Skip writes the four defaults
Status: active

- Given the user changed nothing or changed the set
- When the skip action is tapped
- Then `profile.tags[]` holds exactly Study, Work, Sleep and People and `SCR-04` is pushed

### FR-015 · The mood step records mood with one tap and moves on
Trace: SCR-04.B01, FL-01.E09
Status: active

WHEN the user taps one of the four mood words on `SCR-04` THE SYSTEM SHALL mark it as the mood of the draft and keep the question on screen, and SHALL advance to the energy question only when "Continue" is tapped (CR-40); the scale steps carry no commit, and "Save check-in" appears only on the All-set? step (as drawn in the file, CR-14).

#### FR-015.AC1 · Mood order and words
Status: active

- Given the mood step is on screen
- When the four words are read from top to bottom
- Then they are Light, Steady, Unsettled, Heavy

#### FR-015.AC2 · Continue advances, and it waits for a word
Status: active

- Given no word has been chosen
- When "Steady" is tapped
- Then the word is marked and the mood question stays on screen with "Continue" now enabled, and the energy question is shown only after "Continue" is tapped
- And no "Save check-in" action is present on any scale step

#### FR-015.AC3 · Mood alone is a whole check-in
Status: active

- Given only a mood word is chosen and energy and stress are both left with "Not now — leave it empty"
- When "Save check-in" is tapped on the All-set? step
- Then the entry is written with mood set and energy and stress empty

### FR-016 · Energy can be recorded or left empty
Trace: SCR-04.B02
Status: active

WHEN the user taps one of Charged, Steady, Low or Drained on the energy question THE SYSTEM SHALL store that value and keep the question on screen until "Continue" is tapped (CR-40); WHEN "Not now — leave it empty" is tapped THE SYSTEM SHALL store energy as empty and advance at once.

#### FR-016.AC1 · Energy words are the drawn four
Status: active

- Given the energy question is on screen
- When the four words are read
- Then they are Charged, Steady, Low, Drained in that order

#### FR-016.AC2 · "Not now" stores empty, not a level
Status: active

- Given no energy word is chosen
- When "Not now — leave it empty" is tapped
- Then the stress question is shown and the draft's energy value is empty — not Steady and not any other level

#### FR-016.AC3 · An empty value is excluded from averages
Status: active

- Given the draft's energy is empty
- When the entry is saved
- Then the entry holds no energy value and it contributes nothing to any energy average

### FR-017 · Stress can be recorded or left empty
Trace: SCR-04.B03
Status: active

WHEN the user taps one of Calm, Mild, Tense or Overloaded on the stress question THE SYSTEM SHALL store that value, keep the question on screen until "Continue" is tapped (CR-40), and advance to All set? on that tap; WHEN "Not now — leave it empty" is tapped THE SYSTEM SHALL store stress as empty and advance at once.

#### FR-017.AC1 · Stress words are the drawn four
Status: active

- Given the stress question is on screen
- When the four words are read
- Then they are Calm, Mild, Tense, Overloaded in that order

#### FR-017.AC2 · Empty stress is never coerced to Calm
Status: active

- Given "Not now — leave it empty" is tapped on the stress question
- When the draft is inspected
- Then stress is empty and no calibration to Calm occurs at any later point

### FR-018 · All set? reads the answers back and allows a change or a back
Trace: SCR-04.B05
Status: active

WHILE `SCR-04` is on its All-set? step THE SYSTEM SHALL show three rows MOOD, ENERGY and STRESS each stating the chosen word or "Not recorded" with a "Change" action, and SHALL return to the addressed scale with that word still selected when "Change" is tapped and to the stress step with every answer kept when "Back" is tapped.

#### FR-018.AC1 · Rows state the words or absence
Status: active

- Given mood Steady, energy Low and stress skipped
- When the All-set? step is shown
- Then MOOD reads "Steady", ENERGY reads "Low" and STRESS reads "Not recorded"

#### FR-018.AC2 · Change returns to the scale with the word kept
Status: active

- Given MOOD reads "Steady"
- When "Change" beside MOOD is tapped
- Then the mood step is shown with "Steady" still marked

#### FR-018.AC3 · Back keeps all three answers
Status: active

- Given all three answers exist
- When "Back" is tapped
- Then the stress step is shown and returning forward still shows all three answers unchanged

### FR-019 · Save writes the entry and hands over to the receipt
Trace: SCR-04.B04, FL-01.E09
Status: active

WHEN the user releases "Save check-in" with a mood set THE SYSTEM SHALL write the entry to the shared store, trigger the save haptic, and push `SCR-05`.

#### FR-019.AC1 · Entry written before the handover
Status: active

- Given mood Steady, energy Low, stress skipped
- When "Save check-in" is released
- Then the entry exists in the store with those values before `SCR-05` appears, and the haptic fires once

#### FR-019.AC2 · Energy and stress may be empty
Status: active

- Given only a mood is set
- When "Save check-in" is released
- Then the entry is written and `SCR-05` is pushed — the save is not blocked

#### FR-019.AC3 · Release only
Status: active

- Given the label is touched and released inside the control
- When the release happens
- Then exactly one entry is written and no duplicate is created by a second release within the same second

### FR-020 · A failed first save opens the Not-saved state instead of the reading
Trace: SCR-04.B04, FL-01.E10
Status: active

IF the store write throws on the first save THE SYSTEM SHALL keep the three answers in memory, NOT treat the entry as saved, and open `SCR-05` in its Not-saved state.

#### FR-020.AC1 · No silent loss and no fake success
Status: active

- Given the store write throws
- When "Save check-in" is released
- Then `SCR-05` shows "Not saved yet." and no reading, month field or count line is shown

#### FR-020.AC2 · Answers survive the failure
Status: active

- Given the write failed with mood Steady, energy Low, stress Tense
- When the Not-saved state is shown
- Then its MOOD, ENERGY and STRESS rows still read "Steady", "Low" and "Tense"

### FR-021 · The receipt states the entry back in the user's words
Trace: SCR-05.B01
Status: active

WHEN `SCR-05` is shown after a save THE SYSTEM SHALL display one sentence built only from the saved levels, with the three chosen words kept visible beside it, and SHALL name "Not recorded" for any scale left empty.

#### FR-021.AC1 · The sentence quotes the saved words
Status: active

- Given the saved entry is mood Steady, energy Low, stress Tense
- When the reading is shown
- Then the sentence contains "Steady", "low energy" and "tense" and no level the entry does not hold

#### FR-021.AC2 · Empty scale is stated, not filled in
Status: active

- Given the saved entry has no stress value
- When the reading and the three words are shown
- Then stress reads "Not recorded" and the sentence names no stress level

### FR-022 · The month preview starts with one filled day
Trace: SCR-05.B02
Status: active

WHEN `SCR-05` is shown THE SYSTEM SHALL draw the current month with the saved day filled at its level's colour, every other day an empty slot, the month name above the weekday initials, and the count line "1 day recorded".

#### FR-022.AC1 · Exactly one filled day
Status: active

- Given the first entry is saved on 22 October
- When the month field is shown
- Then the 22nd is filled, the other 30 days are empty slots, and the count line reads "1 day recorded"

#### FR-022.AC2 · Empty days are absence, not a level
Status: active

- Given an empty slot is read by a screen reader
- When its label is announced
- Then it says "no entry" and never names a mood level

#### FR-022.AC3 · A month that cannot be computed states it
Status: active

- Given the month interval cannot be read
- When the receipt is shown
- Then the month name, the count line and the reading sentence stay, and the grid is replaced by the line "This month can't be shown right now." (CR-17)

### FR-023 · The receipt names the next milestone
Trace: SCR-05.B03
Status: active

WHEN `SCR-05` is shown THE SYSTEM SHALL state the next milestone as one line reading "After 3 days you'll see your first comparison." and SHALL state no statistic the app has not measured.

#### FR-023.AC1 · The milestone is the drawn line
Status: active

- Given one entry exists
- When the milestone line is read
- Then it reads exactly "After 3 days you'll see your first comparison."

### FR-024 · Continue and Skip the rest both leave the receipt
Trace: SCR-05.B04, FL-01.E11
Status: active

WHEN the user taps "Continue" or "Skip the rest" THE SYSTEM SHALL push `SCR-06` without altering the saved entry; "Skip the rest" SHALL leave the remaining steps for later from Settings.

#### FR-024.AC1 · Continue advances
Status: active

- Given the receipt is on screen
- When "Continue" is tapped
- Then `SCR-06` is pushed and the first entry is unchanged

#### FR-024.AC2 · Skip advances without losing data
Status: active

- Given the receipt is on screen
- When "Skip the rest" is tapped
- Then `SCR-06` is pushed and the saved entry is still present

### FR-025 · The Not-saved state offers retry and a way back
Trace: FL-01.E10, SCR-05.B01
Status: active

WHILE `SCR-05` is in its Not-saved state THE SYSTEM SHALL replace the reading with "Not saved yet.", keep the three rows with "Change", show the reason "Couldn’t write to this iPhone’s storage", and offer "Try again" and "Back to check-in"; WHEN "Try again" is tapped THE SYSTEM SHALL attempt the write again and, on success, show the reading state.

#### FR-025.AC1 · The whole screen is the failure
Status: active

- Given the write failed
- When `SCR-05` is shown
- Then the screen reads "Not saved yet." with the reason line and no month field appears

#### FR-025.AC2 · Retry succeeds into the reading
Status: active

- Given the store becomes writable
- When "Try again" is tapped
- Then the entry is written once and the screen switches to the reading with "1 day recorded"

#### FR-025.AC3 · Back returns to the check-in with the answers
Status: active

- Given the Not-saved state is shown
- When "Back to check-in" is tapped
- Then `SCR-04` is shown at the All-set? step with all three answers still held

### FR-026 · The reminder step offers four times with 21:00 suggested
Trace: SCR-06.B01, FL-01.E12
Status: active

WHEN `SCR-06` is shown THE SYSTEM SHALL offer exactly 08:00 Morning, 12:30 Midday, 18:00 Evening and 21:00 Night · suggested, with 21:00 chosen by default, and SHALL state the chosen time as a word and a clock value with its next occurrence.

#### FR-026.AC1 · Four times, default 21:00
Status: active

- Given the step is shown for the first time
- When the times are read
- Then there are four, 21:00 is marked "suggested" and chosen, and the line reads "Next: today at 21:00"

#### FR-026.AC2 · Choosing restates the time
Status: active

- Given 21:00 is chosen
- When "12:30 Midday" is tapped
- Then Midday is the only chosen time, the line reads "Next: today at 12:30", and the commit reads "Turn on the 12:30 reminder"

#### FR-026.AC3 · The denied state carries no next line
Status: active

- Given notifications are denied for the app
- When the step renders
- Then the chosen time stays selected in the four times, the banner is drawn, and the "Next: …" line is not drawn in this state (Figma 39:1520, CR-17)

### FR-027 · The system alert opens once, from the labelled action
Trace: SCR-06.B02, FL-01.E12
Status: active

WHEN the user taps "Turn on the 21:00 reminder" THE SYSTEM SHALL present the system notification alert exactly once — its title, body and buttons are the system's own and cannot carry app copy (CR-14); the promise "One reminder a day. Nothing else." is stated on `SCR-06` before the alert — and SHALL NOT request notification permission at launch or anywhere earlier in onboarding.

#### FR-027.AC1 · Alert copy and single presentation
Status: active

- Given 21:00 is chosen
- When "Turn on the 21:00 reminder" is tapped
- Then the system alert is presented once, the step above it reads "One reminder a day." and "Nothing else. We'll ask iOS once.", and a second tap on the same action does not present a second alert

#### FR-027.AC2 · No earlier prompt
Status: active

- Given a fresh install
- When the user walks from `SCR-00` to `SCR-06`
- Then no permission alert has been shown at any point

#### FR-027.AC3 · A failed schedule is not a refusal
Status: active

- Given the permission was allowed
- When the request cannot be scheduled by iOS
- Then the step returns to its default state with "Next: …" and "Turn on the 21:00 reminder" still offered, no denial is stored, and the failure is logged (CR-17)

### FR-028 · Allow schedules one daily reminder and states it
Trace: SCR-06.B02
Status: active

WHEN the user allows notifications in the system alert THE SYSTEM SHALL schedule one daily reminder at the chosen time, show the line "✓ Reminder set · today at 21:00", and change the commit to "Continue".

#### FR-028.AC1 · One daily reminder at the chosen time
Status: active

- Given 21:00 is chosen
- When Allow is tapped
- Then exactly one repeating daily reminder exists for 21:00 and no other notification is scheduled

#### FR-028.AC2 · The success state is drawn
Status: active

- Given the reminder is scheduled
- When the step is shown
- Then the line reads "✓ Reminder set · today at 21:00" and the commit reads "Continue"

#### FR-028.AC3 · Continue completes the step
Status: active

- Given the reminder is scheduled
- When "Continue" is tapped
- Then `SCR-29` is pushed and `profile.reminder` holds the chosen time

### FR-029 · A denial is stored and never repeated from this screen
Trace: SCR-06.B02
Status: active

IF the user denies notifications THE SYSTEM SHALL store the denial, keep the chosen time in `profile.reminder`, show the banner "Reminders are off" with "Notifications are turned off for DUOMOOD in iOS Settings." and an "Open" action, change the commit to "Continue anyway", and SHALL NOT present the system alert again from `SCR-06`.

#### FR-029.AC1 · Denial continues the flow
Status: active

- Given the alert is on screen
- When the user denies it
- Then the step shows the "Reminders are off" banner, the commit reads "Continue anyway", and tapping it pushes `SCR-29`

#### FR-029.AC2 · No second prompt and no schedule
Status: active

- Given the denial is stored
- When the user returns to `SCR-06` later in the flow
- Then no alert is presented and no reminder is scheduled

#### FR-029.AC3 · Open reaches iOS Settings
Status: active

- Given the denied banner is shown
- When "Open" is tapped
- Then the system Settings page for DUOMOOD notifications opens

### FR-030 · "Not now" leaves with no permission request
Trace: SCR-06.B03, FL-01.E13
Status: active

WHEN the user taps "Not now — turn it on later in Settings" THE SYSTEM SHALL push `SCR-29` with `profile.reminder = 21:00` and SHALL present no system alert.

#### FR-030.AC1 · No alert on the skip path
Status: active

- Given the step is shown
- When "Not now — turn it on later in Settings" is tapped
- Then `SCR-29` is pushed and notification permission is still unrequested

#### FR-030.AC2 · The default time is stored
Status: active

- Given the skip path was taken without choosing a time
- When `profile.reminder` is read
- Then it is 21:00 and no notification is scheduled

### FR-284 · The widgets step follows the reminder step whichever way it was left
Trace: SCR-06.B02, SCR-06.B03, FL-01.E12, FL-01.E13
Status: active

WHEN the user leaves `SCR-06` by "Continue", "Continue anyway" or "Not now — turn it on later in Settings" THE SYSTEM SHALL push `SCR-29` and fill the progress track to 10/15.

#### FR-284.AC1 · From the set state
Status: active

- Given the reminder is scheduled and the commit reads "Continue"
- When "Continue" is tapped
- Then `SCR-29` is pushed and the track is filled to 10/15

#### FR-284.AC2 · From the denied state
Status: active

- Given notifications were denied and the commit reads "Continue anyway"
- When "Continue anyway" is tapped
- Then `SCR-29` is pushed and no system alert is presented

#### FR-284.AC3 · From the skip path
Status: active

- Given the reminder step is shown
- When "Not now — turn it on later in Settings" is tapped
- Then `SCR-29` is pushed, not `SCR-07`

#### FR-284.AC4 · Back returns to the reminder
Status: active

- Given `SCR-29` is shown
- When back is tapped
- Then `SCR-06` is shown and no system alert is presented

### FR-285 · The widgets step explains the widget and asks for nothing
Trace: SCR-29.B01
Status: active

WHEN `SCR-29` is shown THE SYSTEM SHALL show the title "Check in without opening the app." and the subtitle "Add the widget to your Home Screen or Lock Screen.", then the widget art AST-282 directly below them, and the single action "Continue", and SHALL request no permission and call no system API.

#### FR-285.AC1 · The drawn copy
Status: active

- Given `SCR-29` is shown in English
- When the screen is read
- Then it contains exactly "Check in without opening the app.", "Add the widget to your Home Screen or Lock Screen." and "Continue", and no other text or action

#### FR-285.AC2 · The art is decorative
Status: active

- Given VoiceOver is on
- When the user swipes through `SCR-29`
- Then the art is skipped and the first element read is the title "Check in without opening the app."

#### FR-285.AC3 · Nothing is asked for
Status: active

- Given `SCR-29` is shown
- When it is shown and left
- Then no system alert or permission request was presented and nothing was written to the profile

#### FR-285.AC4 · First run only
Status: active

- Given onboarding is complete
- When the user relaunches the app or presents the replay route (no Settings entry since CR-64)
- Then `SCR-29` is not shown

### FR-286 · Continue on the widgets step routes by a paired Apple Watch
Trace: SCR-29.B03, FL-01.E18, FL-01.E19
Status: active

WHEN the user taps "Continue" on `SCR-29` THE SYSTEM SHALL push `SCR-30` if an Apple Watch is paired with the iPhone (the WatchConnectivity session is activated and `isPaired`), and otherwise push the pick step of `SCR-07`.

#### FR-286.AC1 · With a paired watch
Status: active

- Given the WatchConnectivity session is activated and reports `isPaired`
- When "Continue" is tapped on `SCR-29`
- Then `SCR-30` is pushed and the track is filled to 11/15

#### FR-286.AC2 · Without a paired watch
Status: active

- Given no Apple Watch is paired, or the WatchConnectivity session is unsupported or not activated
- When "Continue" is tapped on `SCR-29`
- Then the pick step of `SCR-07` is pushed and the track is filled to 12/15

### FR-287 · The watch step is never shown without a paired Apple Watch
Trace: SCR-30.B01, FL-01.E19
Status: active

IF no Apple Watch is paired with the iPhone THE SYSTEM SHALL NOT show `SCR-30`, going forward from `SCR-29` or going back from the pick step of `SCR-07`.

#### FR-287.AC1 · Forward skips the watch step
Status: active

- Given no Apple Watch is paired
- When the user goes from `SCR-06` through the onboarding to `SCR-08`
- Then `SCR-30` is never shown

#### FR-287.AC2 · Back from the reset skips the watch step
Status: active

- Given no Apple Watch is paired and the pick step of `SCR-07` is shown
- When back is tapped
- Then `SCR-29` is shown

### FR-288 · The watch step explains the watch app and leads to the reset
Trace: SCR-30.B01, SCR-30.B03, FL-01.E18, FL-01.E20
Status: active

WHEN `SCR-30` is shown THE SYSTEM SHALL show the title "Check in from your wrist." and the subtitle "Three taps on Apple Watch, even when your iPhone is out of reach.", then the watch art AST-283 directly below them, and the single action "Continue", which pushes the pick step of `SCR-07`, and SHALL request no permission.

#### FR-288.AC1 · The drawn copy
Status: active

- Given `SCR-30` is shown in English
- When the screen is read
- Then it contains exactly "Check in from your wrist.", "Three taps on Apple Watch, even when your iPhone is out of reach." and "Continue", and no other text or action

#### FR-288.AC2 · The art is decorative
Status: active

- Given VoiceOver is on
- When the user swipes through `SCR-30`
- Then the art is skipped and the first element read is the title "Check in from your wrist."

#### FR-288.AC3 · Continue leads to the reset
Status: active

- Given `SCR-30` is shown
- When "Continue" is tapped
- Then the pick step of `SCR-07` is pushed and the track is filled to 12/15

#### FR-288.AC4 · Back paths with a paired watch
Status: active

- Given an Apple Watch is paired
- When back is tapped on `SCR-30`, or on the pick step of `SCR-07`
- Then `SCR-29` is shown from `SCR-30`, and `SCR-30` is shown from the pick step

#### FR-288.AC5 · First run only
Status: active

- Given onboarding is complete
- When the user relaunches the app or presents the replay route (no Settings entry since CR-64)
- Then `SCR-30` is not shown

### FR-031 · The reset step offers four resets with their length
Trace: SCR-07.B01, FL-01.E14
Status: active

WHEN `SCR-07` is shown THE SYSTEM SHALL list Breathe, Ground, Reset walk and Reframe with one line each and their length ("30 s", "60 s", "2 min", "90 s"), preselect the reset named by `profile.reset` or Breathe when it is empty, and state the length on the commit ("Start · 30 seconds").

#### FR-031.AC1 · Four resets with lengths
Status: active

- Given `profile.reset` is empty
- When the pick step is shown
- Then the four rows read "Breathe · Slow in, slower out · 30 s", "Ground · 5-4-3-2-1 with your senses · 60 s", "Reset walk · A short walk, phone away · 2 min", "Reframe · Rewrite one thought · 90 s", and Breathe is chosen

#### FR-031.AC2 · The default comes from the profile
Status: active

- Given `profile.reset` is Ground
- When the pick step is shown
- Then Ground is chosen and the commit reads "Start · 60 seconds"

#### FR-031.AC3 · Every reset is on screen and can be chosen
Status: active

- Given Breathe is chosen
- When the pick step is shown
- Then Breathe, Ground, Reset walk and Reframe are all drawn at once, each with its description and length, and no extra "Change reset" line exists (CR-40)
- And tapping Ground makes it chosen, its description and length follow it, and the commit reads "Start · 60 seconds"

### FR-032 · The session runs one pacing object with a spoken phase
Trace: SCR-07.B02
Status: active

WHILE a reset session is running THE SYSTEM SHALL show the current phase as a word ("Breathe in", "Hold", "Breathe out") with the remaining seconds, and SHALL mark each phase change with one haptic tick.

#### FR-032.AC1 · Phase is a word, not only a shape
Status: active

- Given a Breathe session is running
- When the middle of the session is inspected
- Then the screen shows one of the three phase words and the remaining seconds, e.g. "0:18 left"

#### FR-032.AC2 · One tick per phase change
Status: active

- Given haptics are available
- When a phase changes
- Then exactly one haptic tick fires at that change and none between changes

### FR-033 · The session can be paused and resumed
Trace: SCR-07.B02
Status: active

WHEN the user taps "Pause" during a session THE SYSTEM SHALL stop the count and the pacing, show the phase as "Paused", and offer "Resume"; WHEN "Resume" is tapped THE SYSTEM SHALL continue from the remaining seconds.

#### FR-033.AC1 · Pause freezes time
Status: active

- Given 0:18 remain
- When "Pause" is tapped and five seconds pass
- Then the phase reads "Paused" and the remaining time is still 0:18

#### FR-033.AC2 · Resume continues, not restarts
Status: active

- Given the session is paused at 0:18
- When "Resume" is tapped
- Then the session continues from 0:18

### FR-034 · Stop returns to the pick step with nothing lost
Trace: SCR-07.B02
Status: active

WHEN the user taps "Stop — nothing is lost" during a session THE SYSTEM SHALL end the session, count it as started, and return to the pick step of `SCR-07`.

#### FR-034.AC1 · Stop lands on the pick step
Status: active

- Given a session at 0:12
- When "Stop — nothing is lost" is tapped
- Then the pick step is shown with the same reset chosen and no error or loss message

#### FR-034.AC2 · A stopped session counts as started
Status: active

- Given a session was stopped after 5 seconds
- When the step is left
- Then the session is recorded as started and no completion is claimed

### FR-035 · A session without haptics runs silently and says so
Trace: SCR-07.B02
Status: active

IF haptics are unavailable while a session runs THE SYSTEM SHALL run the session silently and append "· haptics off — follow the ring" to the pattern line.

#### FR-035.AC1 · The silent run is stated
Status: active

- Given haptics are unavailable
- When the session starts
- Then the pattern line reads "4s in · 4s hold · 6s out · haptics off — follow the ring" and no tick fires

### FR-036 · The end offers an optional after-value, then hands over
Trace: SCR-07.B03, SCR-07.B04, FL-01.E14, FL-01.E15
Status: active

WHEN a session ends THE SYSTEM SHALL show the line "30 seconds · Breathe", the before value when a stress level was recorded, and the four stress levels for an optional after-value; WHEN the user picks a level and taps "Continue" THE SYSTEM SHALL save that after-value and push `SCR-08`, and WHEN "Skip — don’t save the after-value" is tapped THE SYSTEM SHALL push `SCR-08` with no after-value saved.

#### FR-036.AC1 · The end states what ran
Status: active

- Given a 30-second Breathe session ended with stress Tense recorded
- When the end is shown
- Then the line reads "Breathe · done", the length is 30 seconds, and "Before" states Tense
- And no line states that the after-value is unchanged (CR-40): the chips sit under "How tense now?" with nothing below them

#### FR-036.AC2 · Continue saves the optional value
Status: active

- Given the end is shown with Calm picked as the after-value
- When "Continue" is tapped
- Then the after-value is saved with the session and `SCR-08` is pushed

#### FR-036.AC3 · Skip saves nothing and still advances
Status: active

- Given the end is shown
- When "Skip — don’t save the after-value" is tapped
- Then no after-value is written and `SCR-08` is pushed

#### FR-036.AC4 · No before value, no invented one
Status: active

- Given no stress level was recorded in the check-in
- When the session ends
- Then the end states only the length and the reset name and no before/after comparison appears

### FR-037 · Skipping the reset stores Breathe
Trace: SCR-07.B01, FL-01.E15
Status: active

WHEN the user taps "Skip the reset" on the pick step THE SYSTEM SHALL store Breathe as `profile.reset` and push `SCR-08` without starting a session.

#### FR-037.AC1 · Skip writes the default and advances
Status: active

- Given Ground was chosen on the pick step
- When "Skip the reset" is tapped
- Then `profile.reset` is Breathe, no session runs, and `SCR-08` is pushed

### FR-038 · The free side is stated first
Trace: SCR-08.B01
Status: active

WHEN `SCR-08` is shown THE SYSTEM SHALL first state what stays free — check-in on phone, watch and Lock Screen; the month of colours; no account, no ads (CR-70) — under the title "Your record stays free."

#### FR-038.AC1 · The three free lines are the drawn ones
Status: active

- Given the step is shown
- When the free list is read
- Then it holds exactly "Check in on phone, watch & Lock Screen", "Your month of colours" and "No account. No ads." under the heading "Free, always"

#### FR-038.AC2 · Free is read before paid
Status: active

- Given the step is shown
- When the reading order is followed from the title
- Then the free list is reached before the "Plus adds" list

### FR-039 · The paid additions never revoke what the user has
Trace: SCR-08.B02
Status: active

WHEN `SCR-08` is shown THE SYSTEM SHALL list the paid additions — the year of colours, sharing the month and year, comparisons over longer periods (CR-70) — each with one line under "Plus adds", and SHALL keep every free line in force on the same screen.

#### FR-039.AC1 · Three additions, nothing removed
Status: active

- Given the step is shown
- When the paid list is read
- Then it holds exactly "Your year of colours", "Share your month and year as an image" and "Comparisons over longer periods", and all three free lines still appear

#### FR-039.AC2 · No price and no purchase here
Status: active

- Given the step is shown
- When the screen is read
- Then no price, trial length or purchase action appears; the only route to plans is "See plans"

### FR-040 · Enter Today completes onboarding; See plans defers to the paywall
Trace: SCR-08.B03, FL-01.E16, FL-01.E17
Status: active

WHEN the user taps "Go to Today" THE SYSTEM SHALL set `onboarding.completed = true`, reset the tab state to Today and replace the onboarding stack with `SCR-09`; WHEN the user taps "See plans" THE SYSTEM SHALL present `SCR-19` as a full-screen cover with the source recorded as onboarding, and its "Continue free" SHALL dismiss back to `SCR-08`.

#### FR-040.AC1 · The handover ends onboarding
Status: active

- Given the step is shown with the first entry saved
- When "Go to Today" is tapped
- Then `onboarding.completed` is true, `SCR-09` is shown with Today selected, and no onboarding screen remains behind it

#### FR-040.AC2 · Plans open over the step without buying
Status: active

- Given the step is shown
- When "See plans" is tapped
- Then `SCR-19` covers the screen with source = onboarding and no purchase starts

#### FR-040.AC3 · Continue free returns to the step
Status: active

- Given `SCR-19` was opened from `SCR-08`
- When "Continue free" is tapped
- Then `SCR-08` is shown again and `onboarding.completed` is still unset

## State machine

| State | Event | Condition | New state | FR |
|---|---|---|---|---|
| Splash | start-up finished | `onboarding.completed` unset | Welcome | FR-003 |
| Splash | start-up finished | `onboarding.completed` set | Today (restored) | FR-003 |
| Welcome | "Start my first check-in" released | always | Goal | FR-005 |
| Welcome | "Not now" | always | flow closed (Welcome next launch) | FR-006 |
| Goal | answer tapped | one of the three | Goal (answer chosen) | FR-007 |
| Goal | "Continue with <choice>" | an answer chosen | Context | FR-009 |
| Goal | "Skip — we'll assume both" | always | Context (Both) | FR-010 |
| Context | tag tapped | fewer than four chosen | Context (count +1) | FR-012 |
| Context | tag tapped | four already chosen | Context (limit line) | FR-012 |
| Context | continue / skip | one to four chosen / always | First check-in (mood) | FR-013, FR-014 |
| First check-in (mood) | word tapped | always | First check-in (energy) | FR-015 |
| First check-in (energy) | word tapped / "Not now" | always | First check-in (stress) | FR-016 |
| First check-in (stress) | word tapped / "Not now" | always | All set? | FR-017 |
| All set? | "Change" | row addressed | that scale, word kept | FR-018 |
| All set? | "Back" | always | stress step, answers kept | FR-018 |
| All set? | "Save check-in" released | write succeeds | Receipt (reading) | FR-019 |
| All set? | "Save check-in" released | write throws | Receipt (Not saved) | FR-020 |
| Receipt (Not saved) | "Try again" | write succeeds | Receipt (reading) | FR-025 |
| Receipt (Not saved) | "Back to check-in" | always | All set?, answers held | FR-025 |
| Receipt (reading) | "Continue" / "Skip the rest" | always | Reminder | FR-024 |
| Reminder | commit tapped | time chosen, permission undecided | system alert | FR-027 |
| Reminder | allow | — | Reminder (set) | FR-028 |
| Reminder | deny | — | Reminder (denied) | FR-029 |
| Reminder (set) | "Continue" | — | Widgets | FR-028, FR-284 |
| Reminder (denied) | "Continue anyway" | — | Widgets | FR-029, FR-284 |
| Reminder | "Not now — turn it on later in Settings" | — | Widgets | FR-030, FR-284 |
| Widgets | "Continue" | an Apple Watch is paired | Apple Watch | FR-286 |
| Widgets | "Continue" | no Apple Watch is paired | First reset (pick) | FR-286, FR-287 |
| Widgets | back | — | Reminder | FR-284 |
| Apple Watch | "Continue" | — | First reset (pick) | FR-288 |
| Apple Watch | back | — | Widgets | FR-288 |
| First reset (pick) | back | an Apple Watch is paired / not paired | Apple Watch / Widgets | FR-287, FR-288 |
| First reset (pick) | "Start · 30 seconds" | — | First reset (running) | FR-031 |
| First reset (running) | "Pause" | — | First reset (paused) | FR-033 |
| First reset (paused) | "Resume" | — | First reset (running) | FR-033 |
| First reset (running) | "Stop — nothing is lost" | — | First reset (pick) | FR-034 |
| First reset (running) | session reaches its length | — | First reset (done) | FR-036 |
| First reset (done) | "Continue" | after-value picked or not | Free & paid | FR-036 |
| First reset (pick) | "Skip the reset" | — | Free & paid (Breathe) | FR-037 |
| Free & paid | "See plans" | — | Paywall over the step | FR-040 |
| Free & paid | "Go to Today" | — | Today (onboarding complete) | FR-040 |

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|
| Start-up finishes before 300 ms | The ring is never drawn; the poster is still the first frame | FR-002 |
| Reduce Motion on | The ring is static and never rotates | FR-002 |
| Start-up fails (store unreadable) | The splash hands over to `SCR-09` in its Error state rather than staying on the poster | FR-003 |
| Largest text on the splash | The wordmark and the promise stay inside the poster's safe area; the promise wraps to two lines | FR-001 |
| `SCR-01` shown at AX5 | The promise wraps to three lines, the commit label breaks to two and the hero art is dropped | FR-004 |
| "Not now" on `SCR-01`, then relaunch | Welcome is shown again; nothing was answered | FR-006 |
| Back from `SCR-03` after skipping the goal | `SCR-02` shows Both chosen (the stored default) | FR-009, FR-010 |
| A fifth tag is tapped | The set stays at four and the count line says "4 of 4 — remove one to add another" | FR-012 |
| Tag set cannot be written | The step continues with the defaults in memory and the check-in row still shows them | FR-013 |
| Draft abandoned mid-check-in | The draft is kept in memory; returning resumes at the last answered scale | FR-019 |
| Only mood is set | Save still writes the entry; energy and stress are empty and excluded from averages | FR-015, FR-016, FR-017 |
| Energy or stress skipped | The value is stored empty and reads "Not recorded"; stress is never coerced to Calm | FR-018 |
| First save fails | `SCR-05` opens in Not-saved with all three answers held, "Try again" and "Back to check-in" | FR-020, FR-025 |
| Store group unavailable | The entry is written to the app's own store and merged when the shared group returns; the save is not reported as failed | FR-019 |
| Month cannot be computed on the receipt | The sentence and the count still show and the field draws "This month can't be shown right now." | FR-022.AC3 |
| Notifications denied | The flow continues with the feature off; no second prompt from `SCR-06`; Settings opens from the banner | FR-029 |
| Reminder chosen, then denied and returned to | The chosen time stays in `profile.reminder`; the commit reads "Continue anyway" | FR-029 |
| The step is skipped with no time picked | `profile.reminder` is 21:00 and no permission is requested | FR-030 |
| No Apple Watch paired, or WatchConnectivity unsupported or not activated | `SCR-30` is skipped both ways: `SCR-29` continues to `SCR-07` and back from `SCR-07` returns to `SCR-29` | FR-286, FR-287 |
| Replay route presented (CR-64) | `SCR-29` and `SCR-30` are not part of the replay | FR-285, FR-288 |
| No `profile.reset` value | Breathe is proposed and stated as the suggestion | FR-031 |
| App backgrounded mid-session | The session pauses and states the remaining seconds on return | FR-033 |
| Audio or haptics unavailable | The session runs silently and the pattern line states the tick is off | FR-035 |
| Session stopped early | The pick step returns; the session counts as started, not complete | FR-034 |
| No stress value before the reset | The end states only length and reset name; no comparison is invented | FR-036 |
| StoreKit cannot load products | `SCR-08` still hands over to Today; `SCR-19` reports the failure with retry | FR-040 |
| Closing `SCR-08` without a purchase | The user lands on the free tier with the first entry intact | FR-040 |

## Self-check

- ✅ Every FR follows exactly one EARS pattern and describes one behaviour
- ✅ Every FR has a Trace to an SCR.B or FL.E and ≥ 1 measurable AC
- ✅ No Swift code or implementation details
- ✅ Relevant NFRs have become FRs (NFR-05 → FR-001…FR-003)
- ✅ State machine (when behaviour has several states) and edge cases are present
- ✅ No contradiction with an NFR
- ✅ Cross-target data FRs (only when optional targets exist) state what is written, where (App Group / WatchConnectivity), the trigger (timeline reload, sync, hand-off pickup) and the failure or conflict rule, and trace the SCR.B or FL.E where it happens — not applicable to this group.
- ✅ Analytics FRs exist only for a feature KPI or an NFR and name the event from 00-market.md — not applicable to this group.

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft | FR-001…FR-040 |
| 0.2 | 2026-10-23 | CR-14: no commit on the scale steps (Save only on All set?); the system alert carries no app copy | FR-015, FR-027 |
| 0.3 | 2026-10-24 | CR-17: unreadable store on a first run, the month-unavailable line, no next line while denied, a failed schedule is not a refusal | FR-003.AC2, FR-003.AC4, FR-022.AC3, FR-026.AC3, FR-027.AC3 |
| 0.4 | 2026-10-25 | CR-40: a word is marked in place and "Continue" advances on the three scale steps; "Not now" still advances at once; all four resets drawn on the pick step; the unchanged line goes from the end | FR-015, FR-015.AC2, FR-016, FR-017, FR-031.AC3, FR-036.AC1 |
| 0.5 | 2026-10-27 | CR-63: SCR-29 Widgets and SCR-30 Apple Watch after the reminder; every way out of SCR-06 pushes SCR-29; Continue routes by a paired watch; the track counts 15 | FR-005.AC3, FR-028.AC3, FR-029.AC1, FR-030, FR-284…FR-288 |
| 0.7 | 2026-10-27 | CR-65: SCR-29 and SCR-30 show the heading then one hero directly below it; the numbered-steps card and its copy are removed; B02 dropped from the traces | FR-285, FR-285.AC1, FR-288, FR-288.AC1 |
| 0.8 | 2026-10-27 | CR-70: SCR-08 free list keeps the month only; Plus adds the year, sharing and comparisons | FR-038, FR-038.AC1, FR-039, FR-039.AC1 |
