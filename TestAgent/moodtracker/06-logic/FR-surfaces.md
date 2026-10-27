---
spec: 06-logic/FR-surfaces
version: 0.4
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-27
---

# FR · Surfaces

Group scope: the surfaces that live outside the app — the watch app and its complications (`SCR-21.B01…B04`, `SCR-22.B01…B03`), the Check-in widget (`SCR-23.B01…B03`), the Pixels widget (`SCR-24.B01…B04`), the check-in intent (`SCR-26.B01…B03`) and the share extension (`SCR-27.B01…B04`) — together with the writes they make to the App Group store and over WatchConnectivity, the refresh triggers, the deep links each tap uses and the hand-offs `FL-09.E03` and `FL-09.E05`. `SCR-24.B02` is deprecated and carries no behaviour of its own; its removal is asserted by FR-139.

## Requirements

### FR-121 · The watch glance states today's stress level and the time of the last entry
Trace: SCR-21.B01
Status: active

WHEN the watch app is opened or raised THE SYSTEM SHALL show today's stress word with its mark and the time of the last entry as "last at 09:12", read from the shared store.

#### FR-121.AC1 · A recorded day
Status: active

- Given an entry today with the stress word "Tense" saved at 09:12
- When the watch app is raised
- Then the glance reads "Where you stand" · "Tense" · "last at 09:12" · "Check in"

#### FR-121.AC2 · No entry yet today
Status: active

- Given no entry today and at least one entry on an earlier day
- When the watch app is raised
- Then the glance reads "Today" · "Not recorded" · "no check-in yet" · "Check in", with no mark shown

#### FR-121.AC3 · Before the first sync
Status: active

- Given the watch has never received data from the phone
- When the watch app is raised for the first time
- Then it reads "First time" · "Hello" · "Check in now — it syncs once your iPhone connects." · "Check in"

### FR-122 · Always-On on the watch keeps the word and dims the secondary time
Trace: SCR-21.B01
Status: active

WHILE the watch screen is in Always-On THE SYSTEM SHALL keep the level's word and its mark at full legibility and dim only the time line.

#### FR-122.AC1 · Words survive Always-On
Status: active

- Given the glance showing "Tense" and "last at 09:12"
- When the wrist is lowered and the screen enters Always-On
- Then the word "Tense" and its mark are still shown and "last at 09:12" is dimmed

#### FR-122.AC2 · Nothing else appears while dimmed
Status: active

- Given Always-On on the glance
- When the dimmed screen is read
- Then no element other than the level word, its mark, the time line and "Check in" is present

### FR-123 · The watch records the three scales one at a time
Trace: SCR-21.B02
Status: active

WHEN the user starts a check-in on the watch THE SYSTEM SHALL present the three scales in the PRD's order, one scale at a time, four words each, scrollable with the Digital Crown and tappable for every step.

#### FR-123.AC1 · The three steps and their words
Status: active

- Given a started watch check-in
- When the steps are walked
- Then they read "Mood · 1/3" with "Light · Steady · Unsettled · Heavy", "Energy · 2/3" with "Charged · Steady · Low · Drained" and "Stress · 3/3" with "Calm · Mild · Tense · Overloaded"

#### FR-123.AC2 · One scale on screen at a time
Status: active

- Given the "Mood · 1/3" step
- When the screen is read
- Then exactly four mood words are shown and no other scale is present

#### FR-123.AC3 · The Crown and a touch alternative
Status: active

- Given the "Energy · 2/3" step
- When the user turns the Digital Crown or taps a word directly
- Then the chosen word is stated as a word and the next step follows in 1 step of either input

### FR-124 · The watch check-in saves itself after the last scale
Trace: SCR-21.B02
Status: active

WHEN the third scale is answered THE SYSTEM SHALL write the entry, give one haptic confirmation and state "Saved" with the three chosen words, without a confirmation tap.

#### FR-124.AC1 · Auto-save with the three values stated
Status: active

- Given "Steady", "Low" and "Tense" chosen in that order
- When the stress word "Tense" is tapped
- Then the entry is written without any further tap and the screen reads "Saved" · "Steady · Low · Tense"

#### FR-124.AC2 · One haptic, no motion required
Status: active

- Given the same save with Reduce Motion on
- When the third word is tapped
- Then a single haptic fires and the "Saved" screen appears with no transition animation

#### FR-124.AC3 · A carried draft
Status: active

- Given "Steady" chosen on "Mood · 1/3" and the wrist lowered
- When the watch app is raised again within the same day
- Then the check-in resumes on "Energy · 2/3" with the mood answer still held

### FR-125 · The complication carries today's stress level and refreshes only on save and rollover
Trace: SCR-21.B03
Status: active

WHEN a watch check-in is saved or the day rolls over THE SYSTEM SHALL write today's stress level and its time to the complication's shared key, and the circular and rectangular families SHALL show that level with its word and its time.

#### FR-125.AC1 · Content per family
Status: active

- Given today's stress is "Tense" saved at 09:12
- When the complication is read
- Then the rectangular family reads "Stress today" · "Tense" · "last at 09:12" and the small circular family shows the level's mark with "Tense" in its label

#### FR-125.AC2 · Refresh triggers
Status: active

- Given the complication showing "Tense" at 09:12
- When a new check-in is saved or midnight passes
- Then the complication is reloaded within the same save and at the rollover, and at no other time

#### FR-125.AC3 · A stale value looks stale
Status: active

- Given the last save was at 09:12 and it is now 18:00
- When the complication is read
- Then it still shows "Tense" with "last at 09:12" and never a value without its time

### FR-126 · Tapping the complication opens the watch check-in
Trace: SCR-21.B03
Status: active

WHEN the user taps the complication THE SYSTEM SHALL open the watch check-in at the glance, with no phone launch and no intermediate screen.

#### FR-126.AC1 · One tap to the glance
Status: active

- Given the complication on the watch face
- When it is tapped
- Then the watch app opens on "Where you stand" in 1 tap and the phone stays untouched

#### FR-126.AC2 · From the first-launch state
Status: active

- Given the watch has never synced
- When the complication is tapped
- Then the app opens on "First time" · "Hello" with "Check in" available

### FR-127 · A check-in made without the phone is queued and says so
Trace: SCR-21.B04
Status: active

IF the phone is not reachable WHEN a watch check-in is saved THE SYSTEM SHALL keep the entry on the watch and state "On the watch · syncs when the phone is back".

#### FR-127.AC1 · The queue line on the saved state
Status: active

- Given the phone out of range and "Steady · Low · Tense" saved
- When the "Saved" screen appears
- Then it reads "Saved" · "Steady · Low · Tense" · "On the watch · syncs when the phone is back"

#### FR-127.AC2 · The entry is kept locally
Status: active

- Given the same save with no phone
- When the watch app is closed and reopened offline
- Then the entry is still on the watch and the queue still holds exactly 1 unsent entry

#### FR-127.AC3 · The queue line is not shown when connected
Status: active

- Given the phone reachable and a check-in saved
- When the "Saved" screen appears
- Then only "Saved" and the three words are shown and no queue line is present

### FR-128 · A queued watch entry merges into the shared store on reconnect
Trace: SCR-21.B04
Status: active

WHEN the phone becomes reachable THE SYSTEM SHALL send every queued watch entry over WatchConnectivity within the next sync and write it into the shared store, keeping each queued entry as its own entry for its own day.

#### FR-128.AC1 · Merge on reconnect
Status: active

- Given 1 queued watch entry for today
- When the phone reconnects
- Then the entry appears in the app's record for today and the watch queue returns to 0 entries

#### FR-128.AC2 · Conflict rule
Status: active

- Given a queued watch entry and a phone entry carrying the same identifier
- When they merge
- Then exactly 1 entry is kept — the one with the later save time — and the other is discarded without a duplicate

#### FR-128.AC3 · A later phone entry is never overwritten
Status: active

- Given a watch entry saved at 09:12 still queued and a phone entry saved at 21:10 for the same day
- When the merge runs
- Then both entries survive as 2 entries and the phone's 21:10 entry is unchanged

### FR-129 · A note, tag or photo asked for on the wrist hands the values to the phone check-in
Trace: FL-09.E03
Status: active

WHEN the user asks for a note, a tag or a photo from the watch check-in THE SYSTEM SHALL offer the check-in to the iPhone through Handoff ("Continue on iPhone") carrying the values already given on the wrist, and WHEN the user continues it on the iPhone THE SYSTEM SHALL open the phone's check-in with those values filled in, without discarding them. The watch never opens the iPhone app by itself: no public API allows it (CR-15).

#### FR-129.AC1 · Values carried
Status: active

- Given "Steady", "Low" and "Tense" given on the wrist and a note requested
- When the user continues the Handoff on the iPhone ("Continue on iPhone")
- Then `SCR-10` shows "Steady", "Low" and "Tense" already selected and the note field ready

#### FR-129.AC2 · The queued entry is not duplicated
Status: active

- Given the same hand-off with the watch entry still queued
- When the phone check-in is saved
- Then exactly 1 entry exists for the day, and the queued copy merges into it by the FR-128 conflict rule

### FR-130 · The breathe session runs on the watch with a word per phase and a haptic tick
Trace: SCR-22.B01
Status: active

WHEN a session is started THE SYSTEM SHALL run the paced phases on the watch alone for the length the offer passed (30 s Breathe by default), stating each phase as "Breathe in", "Hold" or "Breathe out" with the remaining seconds, and mark each phase change with a haptic.

#### FR-130.AC1 · Ready and running states
Status: active

- Given no session running
- When the session is started once
- Then the screen moves from "Breathe" · "0:30" · "Crown · pace normal" · "Start · 30 s" to "Breathe in" · "0:18" · "Crown · pace slower" · "Stop · 18 s left"

#### FR-130.AC2 · One haptic per phase change
Status: active

- Given a 30 s session running with haptics on
- When the phase changes
- Then exactly one haptic fires per change and the phase word on screen is the new phase

#### FR-130.AC3 · The ring always paces the session
Status: active

- Given any running session, whether or not the wrist haptic is felt
- When the phase changes
- Then the ring and the phase word pace it on time; the app does not try to detect whether the system haptics are off (no public API reports it), so the "Haptics off · follow the ring" state drawn on `SCR-22` is not shown (CR-15)

### FR-131 · The session continues while the wrist is down and stays readable in Always-On
Trace: SCR-22.B01
Status: active

WHILE a session is running and the wrist is lowered THE SYSTEM SHALL keep the phase, the remaining seconds, "Crown · pace slower" and "Stop · 18 s left" on screen and dim only the accent.

#### FR-131.AC1 · Always-On keeps the four facts
Status: active

- Given a running session at "Breathe in" · "0:18"
- When the screen enters Always-On
- Then the phase, "0:18", "Crown · pace slower" and "Stop · 18 s left" are all present and the accent is dimmed

#### FR-131.AC2 · Timing survives the dim
Status: active

- Given the same session dimmed for 10 s
- When the screen is woken
- Then the remaining seconds have advanced by 10 s and the phase matches the elapsed time

### FR-132 · The stop control ends the session in one touch and states the elapsed time
Trace: SCR-22.B02
Status: active

WHEN the stop control is touched THE SYSTEM SHALL end the session at once, close it and state the elapsed time, from every running state.

#### FR-132.AC1 · Full session
Status: active

- Given a 30 s session that runs to the end
- When it finishes
- Then the screen reads "30 seconds" · "Breathe · done" · "Done"

#### FR-132.AC2 · Stopped early
Status: active

- Given a session stopped at 8 s
- When the stop control is touched once
- Then the screen reads "8 seconds" · "Breathe · stopped early" · "Done" and no answer is lost

#### FR-132.AC3 · The after-question is skipped under 10 s
Status: active

- Given a session stopped at 9 s
- When the session closes
- Then no after-value question is offered, while a session stopped at 10 s or later still offers it

### FR-133 · The breathe complication shows a running session and refreshes at start, pause and end
Trace: SCR-22.B03
Status: active

WHILE a session is active THE SYSTEM SHALL show it on the face — "session active" with the session length in the rectangular family and the remaining seconds in the circular family — and reload that data only at start, pause and end. The length is the one the offer passed, 30 s Breathe by default; the drawn "60 s" is the case of a 60-second session (CR-15).

#### FR-133.AC1 · Content per family
Status: active

- Given a 60-second session passed by the offer, with 42 s left
- When the complication is read
- Then the circular family reads "42" with "Session active" and the rectangular family reads "Breathe · 60 s", and a default session reads "Breathe · 30 s"

#### FR-133.AC2 · Refresh triggers
Status: active

- Given the complication showing an active session
- When the session is started, paused or ended
- Then the complication is reloaded at that moment and at no other moment

#### FR-133.AC3 · No session, no claim
Status: active

- Given no session running
- When the complication is read
- Then it does not state that a session is active

### FR-134 · Tapping the breathe complication opens the running session
Trace: SCR-22.B03
Status: active

WHEN the user taps the breathe complication THE SYSTEM SHALL open the session screen on the watch, resuming the running session if one is active.

#### FR-134.AC1 · Resume at the elapsed second
Status: active

- Given a session with 42 s left
- When the complication is tapped
- Then the session screen opens showing the current phase and 42 s remaining, not a fresh 0:30

#### FR-134.AC2 · No phone needed
Status: active

- Given the phone out of reach
- When the complication is tapped
- Then the session screen opens in 1 tap and no phone launch is attempted

### FR-135 · The check-in widget states today's level, the time and, in the medium family, the entry count
Trace: SCR-23.B01
Status: active

WHEN the widget renders THE SYSTEM SHALL show today's level word with the time of the last entry, or "Not recorded" with the date, using only the values of the shared store and never a computed live value.

#### FR-135.AC1 · Recorded and not recorded
Status: active

- Given no entry today on 22 October
- When the widget renders
- Then the small family reads "Thu 22 Oct" · "Not recorded" · "Check in", and with an entry saved at 09:12 it reads "Today" · "Steady" · "last at 09:12" · "Check in"

#### FR-135.AC2 · The medium family
Status: active

- Given 2 entries today with the last one "Steady"
- When the medium family renders
- Then it reads "Today" · "Steady" · "2 entries" · "Log how you feel" with the four faces "Heavy · Unsettled · Steady · Light"

#### FR-135.AC3 · Lock Screen families stay private and tinted
Status: active

- Given the Lock Screen families in tinted mode
- When they render
- Then accessoryRectangular reads "DUOMOOD" · "Steady · 09:12" · "Tap to check in", accessoryInline reads "Steady · last at 09:12", accessoryCircular shows "+", and no note, tag or photo appears in any of them

### FR-136 · The medium widget logs today's mood in place and states what it saved
Trace: SCR-23.B02
Status: active

WHEN one of the four faces is tapped in the systemMedium family THE SYSTEM SHALL save that mood as today's entry without opening the app and replace the commit line with what was saved; the widget gives no haptic, because a widget has no API to play one (CR-15).

#### FR-136.AC1 · Saved in place
Status: active

- Given the medium family on the Lock Screen and the face "Steady" tapped
- When the intent completes
- Then the app has not opened and the commit line reads "Steady · saved 21:10"

#### FR-136.AC2 · The commit exists only where the faces do
Status: active

- Given the systemSmall family
- When it is read
- Then no face and no commit control is present and its only action is the "Check in" line

#### FR-136.AC3 · Refresh after the save
Status: active

- Given the same save
- When the widget reloads
- Then the reading shows "Steady" with the new time and the timeline is not reloaded again before the next save, watch merge or rollover

### FR-137 · A failed widget commit states the failure and opens the check-in
Trace: SCR-23.B02
Status: active

IF a widget commit cannot be written WHEN the face is tapped THE SYSTEM SHALL state "Couldn't save — tap to open" in the medium family and make that line open `SCR-10`, never claiming the mood was saved.

#### FR-137.AC1 · The failure line
Status: active

- Given a commit that fails
- When the result is shown
- Then the medium family reads "Couldn't save — tap to open" and no "saved" time appears

#### FR-137.AC2 · The way out
Status: active

- Given the failure line on screen
- When it is tapped
- Then `SCR-10` opens with the mood question ready and the failed value not preselected as saved

### FR-138 · Every other widget tap opens the check-in with the widget's date
Trace: SCR-23.B03
Status: active

WHEN the small family, the accessoryCircular "+" or any other accessory is tapped THE SYSTEM SHALL open `SCR-10` with the mood question ready, carrying the widget's own date so the answer cannot be attributed to another day.

#### FR-138.AC1 · The destination is the check-in
Status: active

- Given the small family showing "Not recorded" for 22 October
- When its "Check in" line is tapped
- Then `SCR-10` opens in 1 tap with the mood question ready

#### FR-138.AC2 · The date travels with the tap
Status: active

- Given a widget rendered at 23:58 on 22 October and tapped at 00:02
- When the check-in is saved
- Then the entry carries the widget's date, 22 October, and not 23 October

### FR-139 · The Pixels widget shows the month as day cells with today ringed and empty days left empty
Trace: SCR-24.B01
Status: active

WHEN the Pixels widget renders THE SYSTEM SHALL draw the month as day cells coloured by the mean of that day's entries, ring today's cell, leave a day with no entry as an empty cell, and carry no range control — the month is fixed and the only configuration is the family size.

#### FR-139.AC1 · Month content per family
Status: active

- Given 19 of the month's 22 days recorded with "Steady 9 · Light 4 · Unsettled 4 · Heavy 2"
- When the medium family renders
- Then it reads "October" · "19 of 22 days recorded" with those four counts, and the large family adds the day letters "M T W T F S S" over the field

#### FR-139.AC2 · An empty day is not a level
Status: active

- Given a day with no entry
- When its cell renders
- Then the cell carries no level colour and is announced as "no entry"

#### FR-139.AC3 · The week lives only on the Lock Screen
Status: active

- Given the accessoryRectangular family
- When it renders
- Then it reads "This week" · "4 of 7 days" over seven days, and no Home Screen family offers a week, year or range control

### FR-140 · The Pixels field is refreshed on save, watch merge and rollover, and never shows a wrong value
Trace: SCR-24.B01
Status: active

WHEN a save, a watch merge or the day's rollover happens THE SYSTEM SHALL reload the field within that trigger, and IF the shared store cannot be read THE SYSTEM SHALL show the placeholder or "Oct" · "Couldn't load" rather than an invented month.

#### FR-140.AC1 · Refresh triggers
Status: active

- Given the field rendered before a check-in
- When a check-in is saved
- Then today's cell shows the new level in the reloaded field and the month is not more than 1 day stale

#### FR-140.AC2 · Unreadable store
Status: active

- Given a store that cannot be read
- When the widget renders
- Then the small family reads "Oct" · "Couldn't load", or the placeholder when nothing has ever been read, and no day colour is shown

#### FR-140.AC3 · No data at all
Status: active

- Given a month with no entry
- When the widget renders
- Then it reads "Oct" · "0 of 22", every day cell is empty, and no level is implied

### FR-141 · The Pixels widget states the days per level
Trace: SCR-24.B03
Status: active

WHEN the Pixels widget renders a month THE SYSTEM SHALL state the days per level in the vocabulary's order — a list of rows with level dots in the medium family, one row in the large (CR-53) — and in the smallest family SHALL keep only the count of days recorded.

#### FR-141.AC1 · The counts line
Status: active

- Given "Steady 9 · Light 4 · Unsettled 4 · Heavy 2"
- When the medium or large family renders
- Then those four counts appear once, in the order Steady, Light, Unsettled, Heavy, and VoiceOver reads them as that one line (CR-53)

#### FR-141.AC2 · The smallest family
Status: active

- Given the same month
- When the small family renders
- Then it reads "Oct" · "19 of 22" and no per-level word list appears

#### FR-141.AC3 · Nothing is claimed for an empty day
Status: active

- Given a day with no entry in the month
- When the counts are read
- Then that day is in none of the four counts and the four counts sum to 19

### FR-142 · A day tap opens the check-in or the day itself
Trace: SCR-24.B04
Status: active

WHEN a day cell or an accessory is tapped THE SYSTEM SHALL open `SCR-10` with the mood question ready if that day has no entry, and open `SCR-17` for that day if it has one.

#### FR-142.AC1 · Empty day
Status: active

- Given today's cell has no entry
- When it is tapped
- Then `SCR-10` opens with the mood question ready and today's date

#### FR-142.AC2 · Recorded day
Status: active

- Given 21 October has an entry
- When that cell is tapped
- Then `SCR-17` opens on 21 October's entry in 1 tap

### FR-143 · The intent accepts the three scales as optional parameters and asks only for what is missing
Trace: SCR-26.B01
Status: active

WHEN the intent runs THE SYSTEM SHALL accept an optional mood, energy and stress level in the PRD's words, show each value before it is saved, and ask the host for a missing value that a supplied value can skip. Every App Shortcut phrase contains the app name — the main one is "Log my mood in DUOMOOD" — and the wording of the follow-up prompt belongs to the system, so the app supplies its dialog but cannot guarantee how Siri phrases it (CR-15).

#### FR-143.AC1 · Only the missing question
Status: active

- Given "Log my mood in DUOMOOD" with no value
- When the intent starts
- Then it asks for the mood alone, with the app's dialog "How are you right now?" (the system may phrase it its own way) and "Light · Steady · Unsettled · Heavy", and no second question

#### FR-143.AC2 · A skipped value is not recorded
Status: active

- Given the Shortcuts action "Evening check" with "Energy: Skip"
- When the intent runs
- Then energy is left unrecorded and the confirmation names energy as not recorded

#### FR-143.AC3 · An ambiguous word is never guessed
Status: active

- Given "Log my mood in DUOMOOD as okay"
- When "okay" does not match one level
- Then the host asks "Which is closer to “okay”?" with the four words and nothing is saved before the answer

### FR-144 · The intent confirms the value in one line and writes it to the shared store
Trace: SCR-26.B02
Status: active

WHEN the value is confirmed THE SYSTEM SHALL write today's entry to the shared store and state what was saved, the time and what was not recorded, with "Open for a full check-in" as the only other action.

#### FR-144.AC1 · The confirmation line
Status: active

- Given mood "Steady" with energy and stress skipped at 21:10
- When it is confirmed
- Then the host reads "Steady, saved for today" · "21:10 · energy and stress not recorded" · "Open for a full check-in"

#### FR-144.AC2 · The write reaches the record
Status: active

- Given the same confirmed intent
- When the app is next opened
- Then today has an entry with mood "Steady" and no energy or stress value

#### FR-144.AC3 · The completion time
Status: active

- Given a mood-only intent
- When it is confirmed and completes
- Then the intent returns its result in ≤ 2 s without opening the app

### FR-145 · A failed intent save states that nothing was stored
Trace: SCR-26.B02
Status: active

IF the intent cannot write today's entry THE SYSTEM SHALL state "Couldn't save that" · "Nothing was stored. Try again in the app." with "Open DUOMOOD", and SHALL have written no partial entry.

#### FR-145.AC1 · The failure result
Status: active

- Given a store write that fails
- When the intent returns
- Then the host reads "Couldn't save that" · "Nothing was stored. Try again in the app." · "Open DUOMOOD"

#### FR-145.AC2 · No half entry
Status: active

- Given the same failed write with mood given and energy skipped
- When today's record is read
- Then it holds no entry created by that intent

### FR-146 · A full check-in or a note hands the given values to the app
Trace: SCR-26.B03
Status: active

WHEN the user asks for a full check-in, a note or a photo THE SYSTEM SHALL open `SCR-10` with every value already given by the intent filled in and the remaining scales ready.

#### FR-146.AC1 · Values carried
Status: active

- Given the intent holding mood "Steady" and stress "Tense"
- When "Open for a full check-in" is used
- Then `SCR-10` shows "Steady" and "Tense" selected and only energy still unanswered

#### FR-146.AC2 · The hand-off states itself
Status: active

- Given the same hand-off
- When the app opens
- Then the host reads "Opening DUOMOOD…" · "Your mood is filled in; add energy and stress there."

### FR-147 · The share extension previews exactly what it received before saving
Trace: SCR-27.B01
Status: active

WHEN content arrives from another app THE SYSTEM SHALL show the shared text as a quoted block under a label naming its kind — "SHARED TEXT", "SHARED LINK" or "SHARED PHOTO", never the app it came from, which an extension cannot know — or a thumbnail of the shared image, with "Saves to today's entry · Thu 22 Oct" as the destination line, before any save control is used.

#### FR-147.AC1 · Shared text is labelled by its kind
Status: active

- Given text shared from another app on Thursday 22 October
- When the sheet opens
- Then it reads "SHARED TEXT" over the quoted text (a link reads "SHARED LINK", an image "SHARED PHOTO"), no source app is named and "Saves to today's entry · Thu 22 Oct"

#### FR-147.AC2 · Silence while reading
Status: active

- Given content still being read
- When the sheet opens
- Then it reads "Reading what you shared…" with the note field empty and both save actions still present

#### FR-147.AC3 · Content that cannot be read is never claimed as saved
Status: active

- Given a host that hands over no text
- When the sheet resolves
- Then it reads "COULDN'T READ IT" · "This item couldn't be read. Copy it, then paste it into today's note." with a copy action and no success state

### FR-148 · The share extension lets a note be written over the shared text
Trace: SCR-27.B02
Status: active

WHEN the sheet shows shared text THE SYSTEM SHALL prefill the "Note" field with that text, let it be edited, and carry the date shown in the destination line into the entry.

#### FR-148.AC1 · Prefilled, not typed
Status: active

- Given the shared text "Walked to the river after work. First time in weeks I didn’t check my phone."
- When the sheet opens
- Then the "Note" field holds "Walked to the river after work. First time in weeks I didn’t check my phone." and the user has typed nothing

#### FR-148.AC2 · Edits win over the shared text
Status: active

- Given the prefilled field edited to "Walked to the river after work. First time in weeks I didn’t check my phone."
- When the content is saved
- Then the entry's note reads the edited sentence and not the original

#### FR-148.AC3 · The date is the shown date
Status: active

- Given the destination line "Thu 22 Oct"
- When the content is saved
- Then the entry belongs to 22 October

### FR-149 · The share extension writes to the App Group store and closes, and the app picks the entry up on next activation
Trace: SCR-27.B03
Status: active

WHEN "Save to today's entry" is used THE SYSTEM SHALL write the content into today's entry in the App Group store and dismiss the sheet, and WHEN the app is next activated THE SYSTEM SHALL open `SCR-17` on that entry.

#### FR-149.AC1 · One tap, then gone
Status: active

- Given a preview of shared text
- When "Save to today's entry" is tapped once
- Then the content is written and the sheet is dismissed without the app opening

#### FR-149.AC2 · Pickup on next activation
Status: active

- Given the content saved by the extension
- When the app is next opened
- Then `SCR-17` opens on that entry and the content is present in it

#### FR-149.AC3 · Yesterday and repeats
Status: active

- Given two shares on the same day and the second saved with "Save to yesterday instead"
- When the record is read
- Then today's entry holds the first content, yesterday's entry holds the second, and no earlier entry was rewritten

### FR-150 · The share extension states that nothing is uploaded
Trace: SCR-27.B04
Status: active

WHILE the share sheet is open THE SYSTEM SHALL state "Saved on this device. Nothing is uploaded." and SHALL read only the content the host passed.

#### FR-150.AC1 · The line is present in every drawn state
Status: active

- Given the default, the loading and the error state of the sheet
- When each is read
- Then the line "Saved on this device. Nothing is uploaded." appears in the default state and no state states or implies an upload

#### FR-150.AC2 · Only the passed content is stored
Status: active

- Given a share of one image
- When it is saved
- Then exactly the passed image is stored, scaled on device, and no other content from the host app is read

## State machine

| State | Event | Condition | New state | FR |
|---|---|---|---|---|
| Watch: no entry today | check-in saved | phone reachable | Saved (synced) | FR-124 |
| Watch: no entry today | check-in saved | phone unreachable | Saved (queued) | FR-127 |
| Saved (queued) | phone reaches the watch | — | Saved (synced), queue empty | FR-128 |
| Watch check-in step 1 | one word chosen | — | step 2, draft held | FR-123, FR-124 |
| Watch check-in step 3 | one word chosen | — | Saved | FR-124 |
| Breathe: ready | Start touched | — | running | FR-130 |
| Breathe: running | phase timer fires | — | running, next phase | FR-130 |
| Breathe: running | Stop touched | elapsed ≥ 10 s | ended, after-question offered | FR-132 |
| Breathe: running | Stop touched | elapsed < 10 s | ended, no after-question | FR-132 |
| Breathe: running | session reaches 0:00 | — | ended | FR-132 |
| Breathe: ended | Done tapped | — | ready | FR-132 |
| Widget commit: idle | a face tapped, medium family | write succeeds | saved ("Steady · saved 21:10") | FR-136 |
| Widget commit: idle | a face tapped, medium family | write fails | failed ("Couldn't save — tap to open") | FR-137 |
| Pixels: loaded | save, watch merge or rollover | — | loaded, field reloaded | FR-140 |
| Pixels: loaded | save, watch merge or rollover | store unreadable | "Couldn't load" / placeholder | FR-140 |
| Intent: running | value confirmed | write succeeds | completed in place | FR-144 |
| Intent: running | value confirmed | write fails | "Couldn't save that" | FR-145 |
| Intent: running | "Open for a full check-in" | partial entry exists | handed off to `SCR-10` | FR-146 |
| Share: reading | content readable | — | preview with note line | FR-147 |
| Share: reading | content unreadable | — | "COULDN'T READ IT" | FR-147 |
| Share: preview | save action tapped | — | written, sheet dismissed | FR-149 |

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|
| Watch has never synced | "First time" · "Hello"; the check-in saves on the watch and syncs when the phone connects | FR-121, FR-127 |
| No entry yet today | "Not recorded" with its date, never an empty mark | FR-121, FR-135 |
| Phone out of reach during a watch check-in or session | Entry queued with "On the watch · syncs when the phone is back"; the breathe session runs fully on the watch and the after-value is offered on the phone | FR-127, FR-131 |
| Same save arriving twice from the watch | One entry kept by the later save time, no duplicate | FR-128 |
| Watch notification permission refused | The check-in still saves and the queue still works | FR-127 |
| Haptics off | Not detected (no public API); the ring and the phase words always pace the session | FR-130 |
| Session stopped before 10 s | Elapsed seconds stated, no after-question | FR-132 |
| Reduce Motion | Saves and phase changes carry a haptic and text, no animation | FR-124, FR-130 |
| Widget commit fails | "Couldn't save — tap to open" opens `SCR-10`; the value is never claimed as saved | FR-137 |
| Widget tapped across midnight | The widget's own date travels with the tap | FR-138 |
| App never opened | Placeholder states what will appear; no invented month or level | FR-135, FR-140 |
| Store unreadable for a widget | Placeholder or "Couldn't load"; never a wrong value | FR-140 |
| Lock Screen tinted mode | Only level words, times, counts and day colours; the day marks become one accent | FR-135, FR-139 |
| The host hands no text to the extension | "COULDN'T READ IT" with the copy action; nothing is claimed as saved | FR-147 |
| Unsupported content type | Named and refused with its reason; nothing is written | FR-147 |
| A very large image shared | Stored as a scaled version on device with its size stated | FR-150 |
| Several shares in one day | They append to today's entry; earlier entries are never rewritten | FR-149 |
| Ambiguous spoken level | "Which is closer to “okay”?" with the four words; nothing guessed | FR-143 |
| Intent save fails | "Nothing was stored" with "Open DUOMOOD"; no partial entry | FR-145 |
| Note or photo requested from Siri | Opens `SCR-10` with the values filled rather than failing | FR-146 |
| Day rollover | Complications, widget reading and Pixels field reload at midnight | FR-125, FR-136, FR-140 |

## Self-check

- ✅ Every FR follows exactly one EARS pattern and describes one behaviour
- ✅ Every FR has a Trace to an SCR.B or FL.E and ≥ 1 measurable AC
- ✅ No Swift code or implementation details
- ✅ Relevant NFRs have become FRs (NFR-02 store and merge: FR-128, FR-149; NFR-06 offline: FR-127; NFR-07 widget budget and Lock Screen privacy: FR-135, FR-136; NFR-04 Reduce Motion: FR-124, FR-130)
- ✅ State machine (when behaviour has several states) and edge cases are present
- ✅ No contradiction with an NFR
- ✅ Cross-target data FRs state what is written, where (App Group / WatchConnectivity), the trigger (timeline reload, sync, hand-off pickup) and the failure or conflict rule, traced to the SCR.B or FL.E where it happens — not applicable to this group.
- ✅ Analytics FRs exist only for a feature KPI or an NFR and name the event from 00-market.md — none in this group — not applicable to this group.
- ✅ Every block of the group carries at least one FR; `SCR-24.B02` is deprecated and covered by FR-139

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft | FR-121…FR-150 |
| 0.3 | 2026-10-27 | CR-53: Pixels counts drawn as Figma lays them out | FR-141, FR-141.AC1 |
| 0.2 | 2026-10-23 | CR-15: Handoff "Continue on iPhone" from the watch; session length is the one the offer passes (30 s Breathe by default); haptics-off detection and widget haptics dropped; App Shortcut phrases carry the app name; share labels name the kind, not the source app | FR-129, FR-130, FR-130.AC3, FR-133, FR-136, FR-143, FR-147, FR-147.AC1 |
| 0.4 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
