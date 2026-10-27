---
spec: 06-logic/FR-capture
version: 0.7
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-27
---

# FR · Capture

Group scope: what Today states about the current day and how it opens the check-in (`SCR-09.B01…B05`), the three-tap check-in through its save, failure and draft (`SCR-10.B01…B05`), and the journal page through its save and close (`SCR-11.B01…B04`). Today states only the mean, the word, the count and the delta; the entities themselves live in `data-model.md`.

- `SCR-09.B01…B05` — today's reading, the check-in entry point, the reset offer, habits, the week strip
- `SCR-10.B01…B05` — mood, energy and stress, tags, note, save
- `SCR-11.B01…B04` — the journal page, dictation, one photo, save and close
- Edges: `FL-02.E01…E04`, `FL-02.E07`, `FL-07.E02…E04`

## Requirements

### FR-041 · The day is stated as the mean of its entries
Trace: SCR-09.B01
Status: active

WHEN the entries of the current day change THE SYSTEM SHALL state the day as the mean of those entries in the PRD word and value form, and SHALL state "Not recorded yet" while the day has no entry.

#### FR-041.AC1 · Two entries are averaged, not overwritten
Status: active

- Given two check-ins today, one Steady and one Unsettled
- When the second entry is saved
- Then the band reads "Steady · 2.5"

#### FR-041.AC2 · A three-entry heavy day
Status: active

- Given three check-ins today whose mean is 1.3
- When Today is shown
- Then the band reads "Heavy" and "1.3 / 4"

#### FR-041.AC3 · Empty day
Status: active

- Given no entry today
- When Today is shown
- Then the band's eyebrow reads "0 check-ins" and its title reads "Not recorded yet today"

### FR-042 · The delta against the last seven days is stated in words
Trace: SCR-09.B01
Status: active

WHEN the day has at least one entry and at least one of the previous seven days has an entry THE SYSTEM SHALL compare today's mean with the mean of those days' means, state a change of 0.3 or more in either direction as steadier or heavier and anything smaller as no change, and SHALL keep that sentence supportive when the day reads heavier.

#### FR-042.AC1 · Steadier day
Status: active

- Given a day that reads Steady after a week that read lower
- When Today is shown
- Then the delta line reads "A little steadier than last week"

#### FR-042.AC2 · Heavier day
Status: active

- Given a day that reads Heavy after a heavier week than before
- When Today is shown
- Then the delta line reads "Heavier than last week. Go gently."

#### FR-042.AC3 · No entry, no delta
Status: active

- Given no entry today
- When Today is shown
- Then no delta sentence is shown

#### FR-042.AC4 · No change
Status: active

- Given a day whose level reads the same as the previous seven days
- When Today is shown
- Then the delta line reads "About the same as last week"

### FR-043 · The band carries the entry count and the last time
Trace: SCR-09.B01
Status: active

WHEN the day's entries are stated THE SYSTEM SHALL state the number of entries today and the time of the most recent one on the band's meta line.

#### FR-043.AC1 · Two entries
Status: active

- Given two check-ins today, the last saved at 09:12
- When the band is shown
- Then its meta line reads "2 check-ins · last 09:12"

#### FR-043.AC2 · Three entries
Status: active

- Given three check-ins today, the last saved at 18:40
- When the band is shown
- Then its meta line reads "3 check-ins · last 18:40"

#### FR-043.AC3 · Empty day
Status: active

- Given no entry today
- When the band is shown
- Then the count reads "0 check-ins" and no last-time is stated

### FR-044 · The check-in stays one action away
Trace: SCR-09.B02
Status: active

WHEN Today is shown THE SYSTEM SHALL offer one primary action that opens the check-in on the mood step, labelled "Check in" while the day is empty and "Check in again" once it has an entry, and SHALL keep that action available even when the entries cannot be read.

#### FR-044.AC1 · Empty day opens the mood step
Status: active

- Given no entry today
- When the user taps "Check in"
- Then the check-in sheet opens with the label "1 / 3 · mood" and no word selected

#### FR-044.AC2 · Label after the first save
Status: active

- Given one saved entry today
- When Today is shown again
- Then the action reads "Check in again"

#### FR-044.AC3 · Store unreadable
Status: active

- Given the shared store cannot be read
- When Today is shown
- Then the screen states "Couldn’t read your entries" with "Your check-in still works.", offers "Try again", and the check-in action is still available

### FR-045 · The reset is offered only after a hard reading
Trace: SCR-09.B03
Status: active

WHEN a check-in is saved with stress Tense or Overloaded THE SYSTEM SHALL offer the reset matched to that level (Breathe, slower pace — FR-180) on Today with a line naming that level ("Tense — a 30-second reset?"); IF the stress level is Calm, Mild or not recorded THEN THE SYSTEM SHALL not show the offer.

#### FR-045.AC1 · Offer after a Tense save
Status: active

- Given a saved entry whose stress is Tense
- When Today is shown
- Then the offer reads "Tense — a 30-second reset?" and its action is "Start", opening the reset

#### FR-045.AC2 · Offer after an Overloaded save
Status: active

- Given a saved entry whose stress is Overloaded
- When Today is shown
- Then the offer reads "Overloaded — a 30-second reset?"

#### FR-045.AC3 · Dismissed for that entry
Status: active

- Given the offer is showing for a saved entry
- When the user dismisses it with one tap
- Then the offer is gone and does not return for that entry, while it may appear again after a later hard save

### FR-046 · Habits are ticked once a day and never fail
Trace: SCR-09.B04
Status: active

WHEN the user taps a habit THE SYSTEM SHALL record it as done for that day, WHEN the user taps it again THE SYSTEM SHALL return it to not done, and the block SHALL state the count of habits done.

#### FR-046.AC1 · Count reflects the ticks
Status: active

- Given four habits, of which Water and Walk are ticked
- When Today is shown
- Then the block states "2 of 4"

#### FR-046.AC2 · Untick
Status: active

- Given "2 of 4" with Water ticked
- When the user taps Water again
- Then Water returns to not done and the count reads "1 of 4"

#### FR-046.AC3 · No habits, no block
Status: active

- Given no habit exists
- When Today is shown
- Then the care block is absent rather than empty, and no habit is ever presented as "failed"

### FR-047 · The week is seven cells with today named
Trace: SCR-09.B05
Status: active

WHEN Today is shown THE SYSTEM SHALL state the current week as seven day cells carrying the weekday labels "Mon" · "Tue" · "Wed" · "Today" · "Fri" · "Sat" · "Sun", with today's cell labelled "Today" in place of its weekday, and SHALL state how many days of the week hold an entry.

#### FR-047.AC1 · Today replaces its weekday
Status: active

- Given today is Thursday
- When the strip is shown
- Then the fourth cell reads "Today" and no cell reads "Thu"

#### FR-047.AC2 · Recorded days counted
Status: active

- Given four days of the week hold an entry
- When the strip is shown
- Then its count reads "4 of 7 days"

#### FR-047.AC3 · Largest text
Status: active

- Given the largest text size
- When the week card is shown
- Then the seven cells become seven rows of initial · day name · day word ("Monday · Unsettled"), and a day with no entry reads "—" ("Friday · —")

### FR-048 · A mood is required before saving
Trace: SCR-10.B01
Status: active

WHILE no mood word is chosen THE SYSTEM SHALL keep save unavailable and state "Pick a mood to save"; WHEN the user taps a mood word THE SYSTEM SHALL select it and reveal the next question in place rather than replacing the sheet.

#### FR-048.AC1 · Four words, best first
Status: active

- Given the check-in opens on the mood step
- When the step is shown
- Then it presents "Light" · "Steady" · "Unsettled" · "Heavy" above the question "How are you right now?" and the hint "Hold a word to see what it means"

#### FR-048.AC2 · Save blocked without a mood
Status: active

- Given no mood word is chosen
- When the sheet is shown
- Then the save line reads "Pick a mood to save" and the save action is unavailable

#### FR-048.AC3 · Meaning on hold
Status: active

- Given the mood step is shown
- When the user holds "Steady"
- Then the meaning "Level, able to meet the day" is shown beside the word

#### FR-048.AC4 · The meaning can be read before the next step
Status: active

- Given the mood, energy or stress step is shown
- When the user taps "Steady"
- Then the word is marked with its meaning "Level, able to meet the day" and the next step comes 1.2 s later; tapping another word in that time marks it and starts the 1.2 s again; tapping the marked word again moves on at once; "Not now — leave it empty" moves on at once (CR-59, CR-66)

### FR-049 · Mood alone is a complete entry
Trace: SCR-10.B05, FL-02.E02
Status: active

WHEN the user saves with only a mood chosen THE SYSTEM SHALL write the entry with energy and stress empty, close the sheet back to the launching screen, and state that the day has been updated.

#### FR-049.AC1 · Mood-only save
Status: active

- Given Steady is chosen and nothing else
- When the user taps "Save" on the mood step
- Then the entry is stored with energy and stress empty and the sheet closes

#### FR-049.AC2 · Confirmation and updated day
Status: active

- Given the mood-only entry is saved
- When Today is shown
- Then a toast reads "Steady · saved" and "Today now reads 2.5" after the second entry, and the day's word, value, count and delta have moved

#### FR-049.AC3 · Three taps, no typing
Status: active

- Given the check-in is opened fresh
- When the user taps one mood word and "Save"
- Then the entry is saved without any tag, note, photo or keyboard use

### FR-050 · An empty scale is stored empty and excluded from averages
Trace: SCR-10.B02
Status: active

WHEN the user skips energy or stress with "Not now — leave it empty" THE SYSTEM SHALL store that scale empty and exclude it from every average, and WHEN the user answers a scale THE SYSTEM SHALL record its word.

#### FR-050.AC1 · Skipping stress
Status: active

- Given Steady and Low are answered
- When the user taps "Not now — leave it empty" on the stress step
- Then the entry is stored with stress empty and its save line reads "Steady · Low energy"

#### FR-050.AC2 · Both scales answered
Status: active

- Given Steady · Low · Tense
- When the stress word "Tense" is tapped
- Then the save line reads "Steady · Low · Tense"

#### FR-050.AC3 · Exclusion from the mean
Status: active

- Given an entry with mood Steady and no energy
- When averages are computed
- Then the entry counts once by its mood and not twice, and no empty scale is averaged as a zero

### FR-051 · Tags are toggled without the keyboard
Trace: SCR-10.B03
Status: active

WHEN the user taps a tag THE SYSTEM SHALL toggle it on the entry and state how many tags the entry now holds; WHEN the user taps "New" THE SYSTEM SHALL open an alert titled "New tag" with one field whose placeholder reads "Name" and the actions "Add" and "Cancel"; IF no tag is attached THEN THE SYSTEM SHALL still treat the entry as complete.

#### FR-051.AC1 · Toggle and count
Status: active

- Given the tags and note stage is shown with no tag attached
- When the user taps "Work"
- Then "Work" is attached and the stage states "1 added"

#### FR-051.AC2 · Untoggle
Status: active

- Given "Work" is attached and the stage states "1 added"
- When the user taps "Work" again
- Then the tag is removed and the count returns to "0 added"

#### FR-051.AC3 · Summary includes the tag
Status: active

- Given Steady · Low · Tense with "Work" attached
- When the stage is shown
- Then the save line reads "Steady · Low · Tense · Work"

#### FR-051.AC4 · The new-tag alert
Status: active

- Given the tags and note stage is shown
- When the user taps "New"
- Then an alert titled "New tag" shows one field with the placeholder "Name" and the actions "Add" and "Cancel"; "Add" creates the tag and attaches it to the entry, "Cancel" closes the alert and adds nothing

### FR-052 · A renamed tag is renamed on past entries too
Trace: SCR-10.B03
Status: active

WHEN the user holds a tag and chooses Rename THE SYSTEM SHALL open an alert titled with the current name and stating that past entries take the new name, and WHEN the user confirms THE SYSTEM SHALL show the new name on the tag and on every past entry that carries it.

#### FR-052.AC1 · The rename alert
Status: active

- Given the tag "Work" exists
- When the user holds it and chooses Rename
- Then an alert reads "Rename “Work”" with the body "Past entries show the new name too.", a field holding "Office", and the actions "Cancel" and "Save"

#### FR-052.AC2 · Past entries follow
Status: active

- Given the tag "Work" appears on three past entries
- When the user renames it to "Office" and taps "Save"
- Then the chip and all three past entries read "Office"

#### FR-052.AC3 · Cancel
Status: active

- Given the rename alert is open with "Office" typed
- When the user taps "Cancel"
- Then the tag still reads "Work" everywhere and no entry changes

### FR-053 · The note states its 500-character limit
Trace: SCR-10.B04
Status: active

WHEN the user types in the check-in note THE SYSTEM SHALL state the characters used against the 500-character limit, and SHALL hold no more than 500 characters.

#### FR-053.AC1 · Counter as typed
Status: active

- Given the note holds 41 characters
- When the note stage is shown
- Then its counter reads "41 / 500"

#### FR-053.AC2 · Empty note
Status: active

- Given the user has typed nothing
- Then the counter reads "0 / 500"

#### FR-053.AC3 · Limit
Status: active

- Given the note holds 500 characters
- When the user types one more character
- Then the counter does not pass "500 / 500" and the extra character is not held

### FR-289 · The note field reads as a field and lets the keyboard go
Trace: SCR-10.B04
Status: active

WHEN the tags and note stage is shown THE SYSTEM SHALL draw the note field with a visible boundary and, while it is empty, the placeholder "Write a few words…"; WHEN the user taps anywhere inside that boundary THE SYSTEM SHALL start writing the note and mark the field as focused; WHEN the user taps outside the field or scrolls the sheet THE SYSTEM SHALL put the keyboard away (CR-67).

#### FR-289.AC1 · The whole field takes the tap
Status: active

- Given the note is empty and the keyboard is down
- When the user taps the lower part of the field, below the first line
- Then the keyboard opens, the user is writing the note and the boundary turns 2 pt `text/primary`

#### FR-289.AC2 · Placeholder while empty
Status: active

- Given the note is empty
- When the stage is shown
- Then the field shows "Write a few words…" and the counter reads "0 / 500"

#### FR-289.AC3 · A tap outside puts the keyboard away
Status: active

- Given the user is writing the note
- When the user taps the sheet outside the field, or scrolls it
- Then the keyboard goes away, the typed text is kept and the boundary returns to 1 pt `border/subtle`

#### FR-289.AC4 · Controls keep their own taps
Status: active

- Given the user is writing the note
- When the user taps a tag chip or "Save"
- Then that control acts as it does without the keyboard

### FR-054 · Dictation becomes text and its audio is always discarded
Trace: SCR-10.B04, SCR-11.B02
Status: active

WHEN dictation stops THE SYSTEM SHALL place the transcript in the note as text and discard the recorded audio, and IF transcription fails THEN THE SYSTEM SHALL state that it could not transcribe, keep the text already held, and offer one retry.

#### FR-054.AC1 · Transcript replaces speech
Status: active

- Given the user dictates "Long day" into an empty note
- When dictation stops
- Then the note holds "Long day" as editable text

#### FR-054.AC2 · No audio retained
Status: active

- Given dictation has produced a transcript
- When the entry is saved
- Then no audio is stored with it and no control exists to keep the audio

#### FR-054.AC3 · Failed transcription
Status: active

- Given the note already holds "Long day"
- When transcription fails
- Then a banner reads "Couldn’t transcribe that" with "Your words are safe — keep typing or try again." and "Retry", and "Long day" is still in the note

### FR-055 · Save works from any step and restates the entry as words
Trace: SCR-10.B05
Status: active

WHEN the user taps "Save" on any step with a mood chosen THE SYSTEM SHALL write the entry with everything answered so far, close the sheet, and hand back to the launching screen.

#### FR-055.AC1 · Save from the energy step
Status: active

- Given Steady and Low are answered, stress not yet asked
- When the user taps "Save"
- Then the entry is stored with mood and energy, stress empty, and the sheet closes

#### FR-055.AC2 · Save line as the entry is built
Status: active

- Given the user has chosen Steady, then Low, then Tense, then attached Work
- When each stage is shown
- Then the save line reads "Steady · energy & stress optional", then "Steady · Low energy · stress next", then "Steady · Low · Tense", then "Steady · Low · Tense · Work"

#### FR-055.AC3 · Opening the entries
Status: active

- Given the check-in is opened on an existing day
- When the draft is still being read
- Then the save line reads "Opening your entries…" and the four mood words are shown but not yet armed

### FR-056 · A failed save keeps every answer and offers one retry
Trace: SCR-10.B05, SCR-11.B04
Status: active

IF the store cannot be written THEN THE SYSTEM SHALL keep the entry on screen unchanged with every answer intact, state that it was not saved, and offer one retry action in place of the save.

#### FR-056.AC1 · Check-in failure
Status: active

- Given a check-in with tags and note filled
- When the write fails on "Save"
- Then the sheet stays on the tags and note stage with the line "Couldn't save — try again. Your answers are kept." and the action "Try again"

#### FR-056.AC2 · Retry succeeds
Status: active

- Given the failure line and "Try again" are shown
- When the store becomes writable and the user taps "Try again"
- Then the entry is saved once and the sheet closes to the launching screen

#### FR-056.AC3 · Journal failure
Status: active

- Given a journal page holding 129 characters
- When the write fails on "Save"
- Then the page is unchanged with "Couldn’t save the note", "Kept as a draft on this iPhone" and one "Retry" action

### FR-057 · The check-in draft lives for this session only
Trace: FL-02.E04, SCR-10.B05
Status: active

WHEN the user closes the check-in sheet with answers present and nothing saved THE SYSTEM SHALL keep the draft for the current session only, restore it once on the next opening in that session, and discard it at the next launch.

#### FR-057.AC1 · Reopening resumes
Status: active

- Given Steady and Low were answered and the sheet was closed without saving
- When the user opens the check-in again in the same session
- Then the sheet resumes with Steady and Low still chosen

#### FR-057.AC2 · Resumed once
Status: active

- Given the draft was resumed and closed again without saving
- When the user opens the check-in a third time in the same session
- Then the sheet opens with nothing chosen and the save line reads "Pick a mood to save"

#### FR-057.AC3 · Next launch discards it
Status: active

- Given a draft was kept and the app was terminated
- When the app is launched again
- Then the check-in opens empty and no part of the draft is stored

### FR-058 · The journal page opens ready with its prompt and its 2000-character counter
Trace: SCR-11.B01
Status: active

WHEN the journal page opens THE SYSTEM SHALL place the caret in the page with a prompt drawn from the user's own context above it, and SHALL state the characters used against the 2000-character limit; the prompt SHALL be replaceable or removable and SHALL fall back to a neutral question when no history exists.

#### FR-058.AC1 · Prompt from today's check-in
Status: active

- Given today's check-in reads Steady
- When the journal opens from Today
- Then the prompt eyebrow reads "Prompt · From today’s steady check-in" and the question reads "What made today feel Steady?"

#### FR-058.AC2 · Prompt without a source
Status: active

- Given the day has no check-in behind it
- When the journal opens
- Then the eyebrow reads "Prompt" and the question reads "What's on your mind today?"

#### FR-058.AC3 · Counter and empty page
Status: active

- Given the page holds 129 characters
- When the page is shown
- Then the counter reads "129 / 2000"; and given the page is empty, it reads "0 / 2000" with the placeholder "Start with one word…"

### FR-059 · One photo per entry, and access is stated when off
Trace: SCR-11.B03
Status: active

WHEN the user adds a photo THE SYSTEM SHALL attach exactly one image to the entry with its caption and store it on the device with the entry, and IF the system photo picker is unavailable or restricted THE SYSTEM SHALL replace the add action with a banner stating that access is off and how to allow it. The system photo picker asks for no photo-library permission, so the banner is only this fallback, never a permission request (CR-15).

#### FR-059.AC1 · One photo, replace, remove
Status: active

- Given the page holds 129 characters and no photo
- When the user adds a photo and writes the caption "Riverside, after work"
- Then the counter line reads "1 photo · 129 / 2000", the photo sits above its caption, and a "Replace" action is offered

#### FR-059.AC2 · A second photo replaces the first
Status: active

- Given one photo is attached
- When the user adds another photo
- Then the entry still holds exactly one photo, the new one, and the earlier photo is no longer attached to the entry

#### FR-059.AC3 · The picker is unavailable
Status: active

- Given the system photo picker is unavailable or restricted on the device
- When the user reaches the photo action
- Then a banner reads "Photo access is off" with "Allow photos for DUOMOOD to add one to this entry." and "Allow", while the caption and "Replace" stay visible

### FR-060 · The page saves when it holds something, and closing asks once
Trace: SCR-11.B04, FL-07.E03, FL-07.E04
Status: active

WHEN the user taps "Save" on a page holding text or a photo THE SYSTEM SHALL write the entry and close the sheet; WHEN the user closes a page holding unsaved text THE SYSTEM SHALL ask once whether to keep the draft, and SHALL discard it only on "Discard".

#### FR-060.AC1 · Save gate
Status: active

- Given the page is empty
- When the user taps "Save"
- Then nothing is written and the page stays open; and given the page holds one character or one photo, "Save" writes it and the sheet closes

#### FR-060.AC2 · Close with text asks once
Status: active

- Given the page holds 129 characters, unsaved
- When the user closes the sheet
- Then a dialog titled "Keep this draft?" reads "You wrote 129 characters. Keep them for later, or let them go." with "Keep draft" and "Discard"

#### FR-060.AC3 · Keep draft
Status: active

- Given the dialog is showing
- When the user taps "Keep draft"
- Then the sheet closes and the draft is stored in the shared store, while "Discard" closes it without keeping anything

## State machine

| State | Event | Condition | New state | FR |
|---|---|---|---|---|
| Mood, nothing chosen | mood word tapped | always | Energy | FR-048 |
| Energy | energy word tapped | always | Stress | FR-050 |
| Energy | "Not now — leave it empty" | always | Stress, energy empty | FR-050 |
| Stress | stress word tapped | always | Tags and note | FR-050 |
| Stress | "Not now — leave it empty" | always | Tags and note, stress empty | FR-050 |
| Tags and note | save tapped | mood set | Saved, sheet closed | FR-049, FR-055 |
| Any step with a mood | save tapped | mood set | Saved, sheet closed | FR-049, FR-055 |
| Any step | save tapped | store write fails | Save failed, answers intact | FR-056 |
| Save failed | "Try again" tapped | store writable | Saved, sheet closed | FR-056 |
| Save failed | "Try again" tapped | store still failing | Save failed | FR-056 |
| Any step | sheet closed, answers present, nothing saved | session alive | Draft kept | FR-057 |
| Draft kept | check-in opened | first reopen of the session | Resumed once | FR-057 |
| Resumed once | check-in opened again or app launched | always | Empty sheet | FR-057 |
| Journal page | save tapped | text or photo present | Saved, sheet closed | FR-060 |
| Journal page | close tapped | text present | Keep this draft? | FR-060 |
| Keep this draft? | "Keep draft" | always | Closed, draft stored | FR-060 |
| Keep this draft? | "Discard" | always | Closed, nothing kept | FR-060 |
| Journal page | save tapped | store write fails | Page unchanged with failure line | FR-056 |

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|
| No entry today | "0 check-ins", "Not recorded yet today", no delta, the check-in is the only action, the week shows empty days | FR-041, FR-042, FR-043, FR-044 |
| Second entry of the day | The mean moves and the delta rewrites rather than the entry replacing the day | FR-041 |
| Store cannot be read on Today | "Couldn’t read your entries" with "Your check-in still works." and "Try again"; the check-in stays available | FR-044 |
| Reset offer after Calm or Mild | No offer is shown | FR-045 |
| Reset offer after an Overloaded save | The offer names "Overloaded" and starts the matching reset | FR-045 |
| No habits configured | The care block is absent, never empty and never "failed" | FR-046 |
| Largest text on Today | The week card becomes seven rows and the screen scrolls instead of growing | FR-047 |
| No mood chosen | Save unavailable with "Pick a mood to save" | FR-048 |
| Energy and stress both skipped | The entry is complete on mood alone; both scales stored empty and not averaged | FR-049, FR-050 |
| Tag renamed | Past entries show the new name | FR-052 |
| Note at 500 characters | Further typing is not held; the counter stops at the limit | FR-053 |
| Dictation fails | The text already held stays; the banner offers "Retry" and typing remains available | FR-054 |
| Save fails | The answers or the page stay exactly as written and one retry action is offered | FR-056 |
| Sheet closed with a draft | The draft is kept for the session, resumed once, discarded at the next launch | FR-057 |
| Journal has no history | The prompt falls back to "Prompt" and "What's on your mind today?" | FR-058 |
| Journal page empty | "Save" writes nothing; saving needs one character or one photo | FR-060 |
| Photo picker unavailable or restricted | The banner replaces the add action; caption and "Replace" stay. The picker needs no permission, so this is the only case the banner covers | FR-059 |
| Closing the journal with text | One question, "Keep draft" or "Discard"; no second prompt | FR-060 |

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
| 0.1 | 2026-10-23 | First draft | FR-041…FR-060 |
| 0.2 | 2026-10-23 | CR-15: "About the same as last week" for no change; the "New tag" alert copy; "Photo access is off" kept only as the fallback when the system picker is unavailable | FR-042.AC4, FR-051, FR-051.AC4, FR-059, FR-059.AC3 |
| 0.3 | 2026-10-24 | CR-19: the delta's baseline and its 0.3 threshold | FR-042 |
| 0.4 | 2026-10-27 | CR-59: a chosen word stays 1.5 s with its meaning before the next step; a second tap moves on at once | FR-048.AC4 |
| 0.5 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
| 0.6 | 2026-10-27 | CR-66: the reading time after a chosen word is 1.2 s (was 1.5 s) | FR-048.AC4 |
| 0.7 | 2026-10-27 | CR-67: FR-289 — the note field shows its boundary and placeholder, takes a tap anywhere inside, and a tap outside or a scroll puts the keyboard away | FR-289 |
