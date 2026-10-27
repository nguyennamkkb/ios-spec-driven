---
spec: 06-logic/FR-states
version: 0.5
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-27
---

# FR · Drawn states

Group scope: one requirement per screen that owns the states the Figma build draws for it — the columns of each screen's `## States drawn (columns, left→right)` table and the states its `## States drawn or dropped` section adds. Every requirement names the states with the table's own words and fixes what each one prints, so a state can never be replaced by a plausible default. Behaviour that the state carries (a save, a tap, a transition) lives in its own group and is only referenced here.

- `SCR-00.B01` … `SCR-27.B01` — the first block of each screen, which the state set belongs to
- Contents: the states named below, with the copy the screen files already quote

## Requirements

### FR-221 · The splash draws both palettes and nothing else
Trace: SCR-00.B01
Status: active

WHEN the app starts THE SYSTEM SHALL draw the splash poster in the default and the light theme, with the same art in both, and SHALL draw no loading or error state on it.

States drawn: `default`, `light theme`.

#### FR-221.AC1 · The default poster
Status: active

- Given the app is starting in the dark palette
- When the splash renders
- Then the full-bleed poster fills the screen and the wordmark and the promise sit on it, and the splash leaves on its own to the first-run or the returning surface without an action

#### FR-221.AC2 · The light palette
Status: active

- Given the app is starting in the light palette
- When the splash renders
- Then the same poster, wordmark and promise are drawn on the light palette, and no extra wait is added before the next screen

### FR-222 · Welcome draws its default, largest text and light theme states
Trace: SCR-01.B01
Status: active

WHEN the welcome step renders THE SYSTEM SHALL draw the default state, the largest text adaptation and the light theme, and SHALL keep the commit reachable in each.

States drawn: `default`, `largest text`, `light theme`.

#### FR-222.AC1 · Largest text keeps the way forward
Status: active

- Given the largest text size is set
- When the welcome step renders
- Then the promise and the support line wrap, the commit label breaks to two lines inside "Start my first check-in" and only the hero art is dropped, and tapping the commit still starts the setup

#### FR-222.AC2 · Light theme
Status: active

- Given the light theme is on
- When the welcome step renders
- Then the promise and the support line keep their copy on the light palette, and "Start my first check-in" stays enabled

### FR-223 · Goal draws nothing chosen and largest text
Trace: SCR-02.B01
Status: active

WHEN the goal step renders THE SYSTEM SHALL draw the default, the nothing chosen state, the light theme and the largest text adaptation, and SHALL state the absence of a choice on the commit itself.

States drawn: `default`, `nothing chosen`, `light theme`, `largest text`.

#### FR-223.AC1 · Nothing chosen
Status: active

- Given no goal is selected
- When the goal step renders
- Then no answer is marked, the commit reads "Continue" and stays disabled, and the skip action "Skip — we'll assume both" is the only way forward

#### FR-223.AC2 · Largest text
Status: active

- Given the largest text size is set
- When the goal step renders
- Then the rows grow and the screen scrolls, and the commit and the skip action stay below the answers and remain tappable

### FR-224 · Context draws the limit reached state
Trace: SCR-03.B01
Status: active

WHEN the context step renders THE SYSTEM SHALL draw the default, the limit reached state, the light theme and the largest text adaptation, and SHALL state the limit in the count line only.

States drawn: `default`, `limit reached`, `light theme`, `largest text`.

#### FR-224.AC1 · Limit reached
Status: active

- Given four tags are chosen
- When a fifth tag is tapped
- Then the fifth tag is not added, the count line reads "4 of 4 — remove one to add another" and the commit still reads "Continue with these 4"; with four chosen and no fifth tap the line reads "4 of 4 chosen" (FR-011.AC2)

#### FR-224.AC2 · Largest text
Status: active

- Given the largest text size is set
- When the context step renders
- Then each tag wraps to two lines and the count line and the commit stay reachable by scrolling

### FR-225 · First check-in draws every scale step and All set?
Trace: SCR-04.B01
Status: active

WHEN the first check-in renders THE SYSTEM SHALL draw the mood, energy and stress steps, the review step All set? with and without a skipped scale, and the largest text and light theme adaptations of them.

States drawn: `default`, `largest text, mood step`, `light theme`, `energy step`, `stress step`, `all set?`, `all set?, stress skipped`, `largest text, all set?`.

#### FR-225.AC1 · Energy and stress steps
Status: active

- Given the mood step has a word
- When the energy step renders
- Then its footer reads "Question 2 of 3" and its skip reads "Not now — leave it empty", and the same holds for the stress step with "Question 3 of 3"

#### FR-225.AC2 · All set? with a skipped scale
Status: active

- Given the stress scale was skipped
- When the All set? step renders
- Then the STRESS row is neutral and reads "Not recorded" with the sub-line that it never counts as Calm, and "Save check-in" still commits the entry

#### FR-225.AC3 · Largest text on All set?
Status: active

- Given the largest text size is set
- When the All set? step renders
- Then the rows and the when-line grow, the screen scrolls, and "Save check-in" and "Back" stack and stay tappable

### FR-226 · The insight receipt draws the not saved state
Trace: SCR-05.B01
Status: active

WHEN the receipt is opened THE SYSTEM SHALL draw the default, the not saved state that replaces the whole screen, the light theme and the largest text adaptation.

States drawn: `default`, `not saved`, `light theme`, `largest text`.

#### FR-226.AC1 · Not saved
Status: active

- Given the first check-in could not be written
- When the receipt renders
- Then the screen reads "Not saved yet." over the three rows, the reason reads "Couldn’t write to this iPhone’s storage", and "Try again" re-runs the save while "Back to check-in" keeps the three words

#### FR-226.AC2 · Largest text
Status: active

- Given the largest text size is set
- When the receipt renders
- Then the sentence and the field grow, the screen scrolls, and the count sits below the field with "Continue" still tappable

### FR-227 · The reminder step draws denied and set
Trace: SCR-06.B01
Status: active

WHEN the reminder step renders THE SYSTEM SHALL draw the default, the permission denied banner, the reminder set receipt, the light theme and the largest text adaptation, and SHALL restate the commit for each of the first two.

States drawn: `default`, `permission denied`, `reminder set`, `light theme`, `largest text`.

#### FR-227.AC1 · Permission denied
Status: active

- Given notifications are off for the app
- When the reminder step renders
- Then the banner reads "Reminders are off", the commit reads "Continue anyway" and the deferral reads "Turn on later in Settings", and both still advance the setup

#### FR-227.AC2 · Reminder set
Status: active

- Given the 21:00 option was accepted
- When the step re-renders
- Then the option stays chosen, the line reads "✓ Reminder set · today at 21:00" and the commit reads "Continue"

### FR-228 · The first reset draws its pick, session and done states
Trace: SCR-07.B01
Status: active

WHEN the first reset renders THE SYSTEM SHALL draw the pick step, the running session, the paused session, the haptics-off session and the done step, with the largest text and light theme adaptations the build draws for them.

States drawn: `largest text, pick step`, `pick step`, `light theme, pick step`, `session running`, `session paused`, `session running, light theme`, `session, haptics off`, `done`, `largest text, done`, `done, light theme`.

#### FR-228.AC1 · Pick step
Status: active

- Given the reset has not started
- When the pick step renders
- Then all four are listed at once — Breathe with "Slow in, slower out" and "30 s", plus Ground, Reset walk and Reframe with their own lines and lengths — no change line is drawn (CR-40), and the commit reads "Start · 30 seconds"

#### FR-228.AC2 · Paused and haptics off
Status: active

- Given the session is running
- When it is paused
- Then the phase reads "Paused" and the control becomes "Resume", and with haptics off the pattern line ends "· haptics off — follow the ring" while Pause and Stop still work

#### FR-228.AC3 · Done
Status: active

- Given the session finished
- When the done step renders
- Then it reads "Breathe · done" with "Before" and "How tense now?", and "Continue" finishes the setup with only the largest text column stacking the two actions

### FR-229 · The free and paid step draws its largest text and light theme
Trace: SCR-08.B01
Status: active

WHEN the free and paid step renders THE SYSTEM SHALL draw the default, the largest text adaptation and the light theme, and SHALL draw neither a not-saved nor a plans-failed state, because no save or price is made here.

States drawn: `default`, `largest text`, `light theme`.

#### FR-229.AC1 · Largest text
Status: active

- Given the largest text size is set
- When the step renders
- Then the free and paid lists grow and the screen scrolls, and "Go to Today" and "See plans" both stay reachable

#### FR-229.AC2 · Light theme
Status: active

- Given the light theme is on
- When the step renders
- Then the free list ending "No account. No ads." keeps its copy on the light palette, and "Go to Today" still opens Today

### FR-230 · Today draws its empty, heavy, loading and error states
Trace: SCR-09.B01
Status: active

WHEN Today renders THE SYSTEM SHALL draw the default in both palettes, the heavy day, the empty day, the loading state, the error state and the largest text adaptation, and SHALL keep the check-in action on every one.

States drawn: `default`, `light theme`, `heavy day`, `empty day`, `loading`, `error`, `largest text`.

#### FR-230.AC1 · Empty day
Status: active

- Given no entry exists today
- When Today renders
- Then the eyebrow reads "0 check-ins", the title reads "Not recorded yet today", care reads "0 of 4", the week reads "3 of 7 days", and "Check in" opens the check-in

#### FR-230.AC2 · Heavy day
Status: active

- Given today's entries mean 1.3 across three check-ins
- When Today renders
- Then the band reads "Heavy" with "1.3 / 4", the delta reads "Heavier than last week. Go gently.", and the reset offer still starts the session

#### FR-230.AC3 · Error
Status: active

- Given the store cannot be read
- When Today renders
- Then it reads "Couldn’t read your entries" and "Your check-in still works." with "Try again", care reads "—", the week link reads "See the week", and the check-in action still opens

### FR-231 · The check-in draws every stage, its draft read and its save failure
Trace: SCR-10.B01
Status: active

WHEN the check-in sheet renders THE SYSTEM SHALL draw the Mood stage with and without a chosen word, the draft being read, the Energy and Stress stages, the Tags and note stage, the save failed state, and the largest text and light appearance adaptations.

States drawn: `mood, default`, `mood, nothing chosen`, `draft being read`, `energy stage`, `mood at the largest text size`, `stress stage`, `mood`, `tags and note`, `save failed`, `light appearance`.

#### FR-231.AC1 · Nothing chosen
Status: active

- Given no mood word is selected
- When the Mood stage renders
- Then the save line reads "Pick a mood to save" and the commit is unavailable, while the four words stay selectable

#### FR-231.AC2 · Draft being read and save failed
Status: active

- Given a draft is being read
- When the sheet renders
- Then the save line reads "Opening your entries…" and the words are drawn but not yet armed, and on a failed save the tags and note stay with "Couldn't save — try again. Your answers are kept." and "Try again" replacing the commit

#### FR-231.AC3 · Light appearance of the Energy stage
Status: active

- Given the light appearance is on
- When the Energy stage renders
- Then the step label reads "2 / 3 · energy", the save line reads "Steady · Low energy · stress next", and "Save" still commits the entry

### FR-232 · The journal editor draws empty, photo, denied and failed states
Trace: SCR-11.B01
Status: active

WHEN the journal editor renders THE SYSTEM SHALL draw the default page, the empty page with its fallback prompt, the page with a photo and the keyboard down, photo access denied, the save failed state that keeps the draft, and the largest text and light appearance adaptations.

States drawn: `Default`, `Empty page`, `Photo attached, keyboard dismissed`, `Photo access denied`, `Save failed`, `Largest text size`, `Light appearance`.

#### FR-232.AC1 · Empty page
Status: active

- Given the page has no text
- When the editor renders
- Then the prompt falls back to "What’s on your mind today?", the placeholder reads "Start with one word…", the counter reads "0 / 2000", and "Save" writes nothing and keeps the page open (FR-060.AC1)

#### FR-232.AC2 · Save failed keeps the draft
Status: active

- Given the save failed
- When the editor renders
- Then the page is unchanged, it states "Couldn’t save the note" with "Kept as a draft on this iPhone", and "Retry" re-runs the save

#### FR-232.AC3 · Photo access denied
Status: active

- Given the system photo picker is unavailable or restricted (the picker itself needs no permission, FR-059)
- When the editor renders
- Then an inline banner reads "Photo access is off" with one "Allow" action, and the caption and "Replace" stay on the page

### FR-233 · History draws its thin, loading, unreadable and share states
Trace: SCR-12.B01
Status: active

WHEN History renders THE SYSTEM SHALL draw the default month, the state before three days exist, the loading skeleton, the store unreadable state, the month at the largest text size, the year, the share preview and the light appearance.

States drawn: `Default, month`, `Fewer than three days`, `Loading`, `Store unreadable`, `Month at the largest text size`, `Year`, `Share preview`, `Month`, `Year, light appearance`.

#### FR-233.AC1 · Fewer than three days
Status: active

- Given two days are recorded
- When the month renders
- Then a banner reads "Your month starts here" above the unchanged grid with "Check in now", and no recap link and no picture is drawn

#### FR-233.AC2 · Loading and store unreadable
Status: active

- Given the store is loading, then unreadable
- When the month renders
- Then loading prints "Opening your entries…" where the reading goes with no day marked, and the failure reads "Your entries couldn’t be read" with "Try again" above the grid

#### FR-233.AC3 · Year and share preview
Status: active

- Given the year range is chosen
- When History renders
- Then twelve months are drawn, the period reads "2026", the counts line reads "45 of 295 days recorded · since 3 Sep", and the share preview sheet is titled "Share your year" and still offers "Share image"

### FR-234 · Compare draws its gaps, thin record and locked period
Trace: SCR-13.B01
Status: active

WHEN Compare renders THE SYSTEM SHALL draw the default mood comparison, the stress comparison with gaps, the state before three days exist, the comparison failed state, the Free period locked at 90 days, the loading state, the seven days with no stress and the largest text size.

States drawn: `Default, mood`, `Stress with gaps`, `Fewer than three days`, `Comparison failed`, `Free, 90 days locked`, `Loading`, `7 days with no stress`, `Largest text size`, `Mood`.

#### FR-234.AC1 · Fewer than three days
Status: active

- Given two days are recorded
- When Compare renders
- Then the block states "A comparison needs 3 days" and "You have 2 days recorded…" with "Check in", and the bars stay drawn behind it

#### FR-234.AC2 · Free with the 90-day period locked
Status: active

- Given the user is on the free tier
- When Compare renders
- Then the 90-day period reads "—" with "Plus", the difference sentence compares 7 with the 30-day average, and tapping the locked bar still opens the paywall

#### FR-234.AC3 · No stress recorded in seven days
Status: active

- Given the 7-day period holds no stress entry
- When the stress metric renders
- Then the period reads "—" and "Not recorded" with "0 recorded", and the note reads "No stress was recorded in the last 7 days — those days are left out, never counted as Calm."

### FR-235 · Insight draws its thin record, health off, loading and failure
Trace: SCR-14.B01
Status: active

WHEN Insight renders THE SYSTEM SHALL draw the default week, the month, the state before three days exist, health access off, the loading state, the read failed state, the largest text size and the light appearance.

States drawn: `Default, week`, `Month`, `Fewer than three days`, `Health access off`, `Loading`, `Read failed`, `Largest text size`, `Week`.

#### FR-235.AC1 · Fewer than three days
Status: active

- Given two days are recorded
- When Insight renders
- Then only the score block is replaced and reads "Not readable yet" with "Check in", while the What lifts you title and the sleep and steps figures stay

#### FR-235.AC2 · Health access off
Status: active

- Given Health access is off
- When the week renders
- Then both figures are unchanged, the line under them states they are off, and its "Settings" action opens the settings surface

#### FR-235.AC3 · Read failed and loading
Status: active

- Given the read failed, then is loading
- When Insight renders
- Then the failure reads "This week couldn’t be read" on the Week view and "This month couldn’t be read" on the Month view, with "Try again" above every block, and loading prints "Opening your entries…" with the score, comparison and figures kept and the tag rows absent

### FR-236 · Stress tools draws no reading, session and result states
Trace: SCR-15.B01
Status: active

WHEN Tools renders THE SYSTEM SHALL draw the default tools, the state with no stress reading today, the running session, the paused session, the state where the Lock Screen timer did not start, the result after a full session, the session stopped under 10 s, and the largest text and light appearance adaptations.

States drawn: `Default, tools`, `No stress reading today`, `Largest text size`, `Session running`, `Session paused`, `Lock Screen timer didn't start`, `Result, after a full session`, `Session stopped under 10 s`, `Tools`, `Session`, `Result`.

#### FR-236.AC1 · No stress reading today
Status: active

- Given no stress reading exists today
- When Tools renders
- Then the match line reads "No stress reading today" and the proposal is explained as a first try, and its "Start" still opens the session

#### FR-236.AC2 · Lock Screen timer didn't start
Status: active

- Given the activity could not start
- When the session renders
- Then the inline banner reads "Lock Screen timer is off" and "The session keeps running here." with a "Settings" action, and "Pause" and "Stop" keep working

#### FR-236.AC3 · Stopped under ten seconds
Status: active

- Given the session was stopped after eight seconds
- When the result renders
- Then the length reads "8 seconds", the close reads "Breathe · stopped early", the ten-second note stands where "Save how you feel now" was, and the exits are "Back to tools" and "Done — skip it"

### FR-237 · Badges draws nothing earned and progress unavailable
Trace: SCR-16.B01
Status: active

WHEN Badges renders THE SYSTEM SHALL draw the default set, the state with nothing earned yet, the state where progress cannot be checked, the largest text size and the light appearance.

States drawn: `Default`, `Nothing earned`, `Progress unavailable`, `Largest text size`, `Light appearance`.

#### FR-237.AC1 · Nothing earned
Status: active

- Given no badge is earned
- When Badges renders
- Then the count reads "0 earned", the sub-line says the first one needs one check-in, the next block reads "First check-in · 0 of 1", and the locked rows reset to 0

#### FR-237.AC2 · Progress unavailable
Status: active

- Given progress cannot be checked
- When Badges renders
- Then the banner reads "Progress couldn’t be checked" with "Retry", the earned rows stay, and each locked row shows "—" in place of its count

### FR-238 · Entry detail draws edit, failed edit, no entry and photo missing
Trace: SCR-17.B01
Status: active

WHEN the day detail renders THE SYSTEM SHALL draw the default, the edit mode, the edit save failed state, the state after the day's only check-in was deleted, the photo missing state, the largest text size and the light appearance.

States drawn: `Default`, `Edit mode`, `Edit save failed`, `The day's only check-in deleted`, `Photo missing`, `Largest text size`, `Light appearance`.

#### FR-238.AC1 · Edit mode and failed edit
Status: active

- Given editing is opened, then the save fails
- When the detail renders
- Then the title gains "Edit" and the commit reads "Save changes", and the failure states "Couldn’t save your changes" and "Your edits are still here" with "Retry" while the edits stay

#### FR-238.AC2 · The day's only check-in deleted
Status: active

- Given the day's only check-in was deleted
- When the detail renders
- Then the day block reads "Not recorded", both scales read "Not recorded · 0 entries", the group is labelled "Entries · 0" with the line explaining what was kept, and "Edit day" stays

#### FR-238.AC3 · Photo missing
Status: active

- Given the photo cannot be read
- When the detail renders
- Then the thumbnail becomes a placeholder reading "Photo couldn’t load · tap to retry", and tapping it retries the load

### FR-239 · Settings draws no entries yet and exporting
Trace: SCR-18.B01
Status: active

WHEN Settings renders THE SYSTEM SHALL draw the default free settings, the state with no entries yet, the exporting state for a Plus user, the largest text size and the light appearance.

States drawn: `Default, Free`, `No entries yet`, `Exporting, Plus active`, `Largest text size`, `Light appearance`.

#### FR-239.AC1 · No entries yet
Status: active

- Given no entry exists
- When Settings renders
- Then the data group shows only the disabled delete row, and the goal reads "This week 0 of 5" (CR-64: no "No entries yet" text, no export sub-line)

#### FR-239.AC2 · Exporting on Plus
Status: active

- Given a Plus export is in progress
- When the data group renders
- Then the export row stays hidden (CR-64, temporary), the plan note reads "Monthly · renews 29 Nov", and the finished file is still handed to the system sheet

### FR-240 · The paywall draws its plans, purchase and manage states
Trace: SCR-19.B01
Status: active

WHEN the paywall renders THE SYSTEM SHALL draw the chosen Monthly plan (default), the purchase failed sheet, the Plus active manage state, the chosen One-time plan, the largest text size and the light theme.

States drawn: `Monthly chosen (default)`, `Purchase failed`, `Plus active`, `One-time chosen`, `Largest text`, `Light theme`.

#### FR-240.AC1 · Monthly chosen
Status: active

- Given the paywall opens on Free
- When the paywall renders
- Then the Monthly row carries the check, the line under the rows reads "Free for 7 days, then $3.99/month. Cancel anytime." and the commit reads "Start the 7-day trial" (CR-64)

#### FR-240.AC2 · Purchase failed
Status: active

- Given the purchase did not go through
- When the paywall renders
- Then a sheet reads "Purchase didn’t go through" and "You weren’t charged — try again." with "Retry", and the default screen stays behind it with "Continue free"

#### FR-240.AC3 · Plus active
Status: active

- Given the subscription is active
- When the paywall renders
- Then the header reads "You’re on Plus", the Monthly row reads "Active" with "$3.99/mo · renews 29 Nov", the commit reads "Manage subscription", and "Continue free" still closes to the free tier

### FR-241 · The recap draws month, year, empty and error
Trace: SCR-20.B01
Status: active

WHEN the recap renders THE SYSTEM SHALL draw the month, the year, the empty state before a month is finished, the error state, the largest text size and the light theme.

States drawn: `Month (default)`, `Year`, `Empty`, `Error`, `Largest text`, `Light theme`.

#### FR-241.AC1 · Empty
Status: active

- Given the month is not finished
- When the recap renders
- Then a state message reads "Your first recap is on its way" and "October’s recap arrives on 1 Nov. 19 days so far — every check-in counts." with "See the month", and that action still opens the month

#### FR-241.AC2 · Error
Status: active

- Given the recap could not be made
- When it renders
- Then the message reads "This recap couldn’t be made" and "Your entries are safe. Try again in a moment." with "Try again", and the figures stay behind it

#### FR-241.AC3 · Year
Status: active

- Given the year range is chosen
- When the recap renders
- Then the header reads "2026", the lightest day reads "Sun 18 Oct", and the share block stays last

### FR-242 · The watch check-in board draws eight items and the complication
Trace: SCR-21.B01
Status: active

WHEN the watch check-in app renders THE SYSTEM SHALL draw the board of eight items in its order — glance, mood, energy, stress, saved queued, first launch offline, Always-On and empty — and the complication beside it.

States drawn: `Board of eight items plus the complications`.

#### FR-242.AC1 · Empty and first launch
Status: active

- Given the watch has no check-in today, then is opened for the first time offline
- When the app renders
- Then the glance reads "Today" and "Not recorded" with "no check-in yet" and "Check in", and the first launch reads "First time" and "Hello" with "Check in" still able to save locally

#### FR-242.AC2 · Saved, queued
Status: active

- Given a check-in was saved on the watch with the phone away
- When the saved item renders
- Then it reads "Saved" and "Steady · Low · Tense" with "On the watch · syncs when the phone is back", and the complication reads "Tense · last at 09:12"

### FR-243 · The watch breathe board draws six items and the complication
Trace: SCR-22.B01
Status: active

WHEN the watch breathe app renders THE SYSTEM SHALL draw the board of six items — ready, session, ended, stopped early, haptics off and Always-On — and the complication beside it.

States drawn: `Board of six items plus the complications`.

#### FR-243.AC1 · Ended and stopped early
Status: active

- Given a full session ended, then one was stopped under ten seconds
- When the board renders
- Then the ended item reads "30 seconds" and "Breathe · done" with "Done", and the stopped item reads "8 seconds" and "Breathe · stopped early" with "Done" and no after-question

#### FR-243.AC2 · Session and haptics off
Status: active

- Given a session is running
- When the board renders
- Then the session item reads "Breathe in" with "Stop · 18 s left", and with haptics off it reads "Haptics off · follow the ring" while Stop still ends the session

### FR-244 · The check-in widget board draws every family and its states
Trace: SCR-23.B01
Status: active

WHEN the check-in widget renders THE SYSTEM SHALL draw the Home Screen families, the three Lock Screen families and the states row — the placeholder and the save failure — with the recorded and the not-recorded pair.

States drawn: `Board of every family plus the states row`.

#### FR-244.AC1 · Not recorded and placeholder
Status: active

- Given the day has no entry, then the widget renders before its first data
- When the families render
- Then systemSmall reads "Not recorded" over "Thu 22 Oct" with "Check in", and the placeholder is neutral and redacted with "Check in" still opening the check-in

#### FR-244.AC2 · Couldn't save
Status: active

- Given a quick log failed to save
- When the systemMedium family renders
- Then it reads "Couldn't save — tap to open", and tapping still opens the check-in

#### FR-244.AC3 · Quick log
Status: active

- Given the systemMedium family is tapped
- When the mood is chosen in place
- Then its line updates to "Steady · saved 21:10", and the four faces stay under "Log how you feel"

### FR-245 · The pixels widget board draws every family and its states
Trace: SCR-24.B01
Status: active

WHEN the pixels widget renders THE SYSTEM SHALL draw the Home Screen month families, the two Lock Screen families and the states row — zero days, placeholder and the load failure.

States drawn: `Board of every family plus the states row`.

#### FR-245.AC1 · Zero days
Status: active

- Given no day is recorded
- When the systemSmall family renders
- Then it reads "Oct" and "0 of 22", and tapping the field still opens the check-in

#### FR-245.AC2 · Load failure and placeholder
Status: active

- Given the field cannot be read, then has no data yet
- When the families render
- Then systemSmall reads "Couldn't load" beside "Oct", and the systemMedium placeholder is redacted, while a tap still opens the app

### FR-246 · The reset activity board draws every presentation
Trace: SCR-25.B01
Status: active

WHEN the reset Live Activity renders THE SYSTEM SHALL draw the running Lock Screen, the three island presentations, the ended Lock Screen, the paused Lock Screen and the placeholder before the first update, and SHALL not draw a failed start on the Lock Screen.

States drawn: `Board of Lock Screen and island presentations`.

#### FR-246.AC1 · Running and paused
Status: active

- Given a session is running, then is paused
- When the activity renders
- Then the banner reads "Breathe · 30 s" with "Breathe out" and "0:18 left", and the paused banner reads "Paused" with "0:18 left"

#### FR-246.AC2 · Ended and expanded
Status: active

- Given the session ended
- When the activity renders
- Then the ended banner reads "30 seconds · Breathe" and "Done · leaves the Lock Screen shortly", and the expanded island keeps "Stop" and the two counts

### FR-247 · The check-in intent board draws Siri, Shortcuts and Action button states
Trace: SCR-26.B01
Status: active

WHEN the intent surfaces render THE SYSTEM SHALL draw the Siri question, the confirmation, the ambiguous-word question, the save failure, the hand-off, and the Shortcuts action with the Action button.

States drawn: `Board of Siri, Shortcuts and Action button states`.

#### FR-247.AC1 · Question and confirmation
Status: active

- Given Siri was asked to log a mood, then the mood was saved
- When the surfaces render
- Then the question reads "How are you right now?" with the four words, and the confirmation reads "Steady, saved for today" and "21:10 · energy and stress not recorded" with "Open for a full check-in" still opening the app

#### FR-247.AC2 · Couldn't save and hand-off
Status: active

- Given the intent could not save, then a hand-off was asked for
- When the surfaces render
- Then the failure reads "Couldn't save that" with "Nothing was stored. Try again in the app." and "Open DUOMOOD", and the hand-off reads "Opening DUOMOOD…" with the mood filled in

### FR-248 · The share extension board draws its three states
Trace: SCR-27.B01
Status: active

WHEN the share extension renders THE SYSTEM SHALL draw the default preview (drawn over Notes, labelled by the content's kind, never by the host app), the loading state and the error state, each keeping the host's Cancel action and the two save actions.

States drawn: `Board of extension states`.

#### FR-248.AC1 · Loading
Status: active

- Given the shared text is still being read
- When the sheet renders
- Then it reads "Reading what you shared…" with the note field in place, and "Save to today's entry" and "Save to yesterday instead" both stay present

#### FR-248.AC2 · Error
Status: active

- Given the host handed over no text
- When the sheet renders
- Then it reads "COULDN'T READ IT" and "This item couldn't be read. Copy it, then paste it into today's note.", and the user can still dismiss with the host's "Cancel"

## Self-check

- ✅ One FR per screen, enumerating the states the build draws for it
- ✅ Every state names the element and the string that changes
- ✅ Largest text and the light appearance are covered wherever the build draws them
- ✅ The primary action of the screen still works in every state
- ✅ No state is invented: each one comes from the screen's columns table or its drawn/dropped list

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft: one requirement per screen for the drawn states, FR-221…FR-248 | SCR-00…SCR-27 |
| 0.2 | 2026-10-23 | CR-15: the limit line only after a fifth tap; photo banner is the picker fallback; "Share your year" and "This month couldn’t be read" added; share labels and error name no source app | FR-224.AC1, FR-232.AC3, FR-233.AC3, FR-235.AC3, FR-248, FR-248.AC2 |
| 0.3 | 2026-10-25 | CR-40: the pick step draws all four resets and no change line | FR-228.AC1 |
| 0.4 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
