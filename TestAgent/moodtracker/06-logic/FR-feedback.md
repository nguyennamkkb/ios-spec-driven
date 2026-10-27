---
spec: 06-logic/FR-feedback
version: 0.6
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-27
---

# FR · Feedback

Group scope: the sixteen feedback surfaces the screens draw — `FBK-01`…`FBK-17`, with `FBK-06` retired by `CR-08` — each on the screen that triggers it, each drawn with a named component (`CMP-R20 Toast`, `CMP-R21 Sheet dialog`, `CMP-R22 Popover`, `CMP-R23 Inline banner`, an iOS context menu, an iOS alert or the iOS system alert) and each with its own dismissal rule. The copy below is quoted from the host screen's `## Copy as built` and `## Edge cases`; the dismissal durations and gestures are the component's own (`_components.md`).

## Requirements

### FR-201 · Saving a check-in confirms the new reading in a toast and updates Today
Trace: SCR-09.B02
Surface: FBK-01
Status: active

WHEN a check-in is saved and `SCR-09` is shown again THE SYSTEM SHALL raise one `CMP-R20 Toast · Success` reading "Steady · saved" over "Today now reads 2.5", carrying the day's new word and its recomputed value, and leave the screen's band already showing that value.

#### FR-201.AC1 · The confirmation names the new value
Status: active

- Given a check-in saved as Steady that brings today's mean to 2.5
- When the app hands back to Today
- Then the toast reads "Steady · saved" and "Today now reads 2.5", and the band's meta line already counts the new entry

#### FR-201.AC2 · The toast leaves on its own
Status: active

- Given the toast is showing
- When four seconds pass or the user swipes it down
- Then it is gone and Today keeps the new reading; no further confirmation is asked

#### FR-201.AC3 · Nothing else is announced
Status: active

- Given the save also filled energy, stress and tags
- When the toast appears
- Then it still carries only the day word and the value — the toast never enumerates the saved fields

### FR-202 · Earning a badge announces it over the screen where the entry was saved
Trace: SCR-16.B04
Surface: FBK-02
Status: active

WHEN a saved entry earns one or more badges THE SYSTEM SHALL show one `CMP-R20 Toast · Badge` over the host screen reading "New badge · Five light days" over "5 days read Light · earned today" with the action "See", and hold the remaining badges without waiting for the toast to be read.

#### FR-202.AC1 · One badge at a time, newest first
Status: active

- Given one entry earns two badges
- When the save lands on Today
- Then one toast is shown for the newest badge and the other is already earned and listed in the badge set

#### FR-202.AC2 · See opens the badge's own sheet
Status: active

- Given the badge toast is showing
- When the user taps "See"
- Then `SCR-16` opens on the earned badge's sheet (FR-216) and the toast is dismissed

#### FR-202.AC3 · The badge survives the toast
Status: active

- Given the badge toast is shown or swiped away
- When six seconds pass and no action is taken
- Then the toast is gone and the badge remains earned; the dismissal loses nothing

### FR-203 · Deleting an entry confirms it with an undo over the day
Trace: SCR-17.B02
Surface: FBK-03
Status: active

WHEN an entry is deleted on `SCR-17` THE SYSTEM SHALL raise one `CMP-R20 Toast · Undo` reading "Entry deleted" over "21:05 · Steady" — the deleted entry's own time and word — with the action "Undo", and recompute the day's mean, word and colour immediately.

#### FR-203.AC1 · Undo restores the entry
Status: active

- Given the "Entry deleted" toast is showing for the 21:05 entry
- When the user taps "Undo"
- Then the entry returns to the list at its place and the day's mean and colour return to their previous values

#### FR-203.AC2 · The toast names the entry it removed
Status: active

- Given a day holds two entries and the latest is deleted
- When the toast appears
- Then its second line reads that entry's time and word, so the wrong-row case is visible

#### FR-203.AC3 · Letting it fade commits the deletion
Status: active

- Given the toast is showing
- When six seconds pass, or the user swipes it down
- Then the toast is gone and the deletion stands; undo is no longer offered for that entry

### FR-204 · Holding a mood word shows its plain meaning and releases it
Trace: SCR-10.B01
Surface: FBK-04
Status: active

WHILE a mood word is held on the first stage of the check-in THE SYSTEM SHALL show one `CMP-R22 Popover · Word` naming that word's plain meaning — "Level, able to meet the day" for Steady, "Enough for the basics only" for Low, "Tight and hard to settle" for Tense — with its tail on the held word, and dismiss it the moment the hold ends.

#### FR-204.AC1 · Hold raises the meaning
Status: active

- Given the mood stage showing its four words under "Hold a word to see what it means"
- When the user presses and holds Steady
- Then the popover reads "Level, able to meet the day" and no selection is made

#### FR-204.AC2 · Release dismisses and selects nothing
Status: active

- Given the popover is showing
- When the hold ends
- Then the popover is gone and the mood is still unselected; a tap, not a hold, is what chooses

#### FR-204.AC3 · VoiceOver reaches the same meaning
Status: active

- Given VoiceOver is on
- When the Steady word receives focus
- Then its hint carries the same meaning as the popover, so the hold is never required

### FR-205 · Holding a day in History peeks at its value without leaving the month
Trace: SCR-12.B01
Surface: FBK-05
Status: active

WHILE a recorded day cell is held on `SCR-12` THE SYSTEM SHALL show one `CMP-R22 Popover · Day` over the field reading "Sun 18 Oct · Light" over "3.5 · 2 entries", and dismiss it on release so the month stays where it was.

#### FR-205.AC1 · The peek carries word, value and count
Status: active

- Given the October field with Sunday 18 Oct recorded
- When the user presses and holds that cell
- Then the popover reads "Sun 18 Oct · Light" and "3.5 · 2 entries"

#### FR-205.AC2 · Release keeps the month
Status: active

- Given the day popover is showing
- When the hold ends
- Then the popover is gone and the field is still on October at the same scroll position

#### FR-205.AC3 · An empty day raises nothing
Status: active

- Given a day cell with no entry
- When the user presses and holds it
- Then no popover appears, because there is no value to peek at

### FR-207 · Closing a page that holds text asks once whether to keep the draft
Trace: SCR-11.B04
Surface: FBK-07
Status: active

WHEN the user closes `SCR-11` while the page holds text THE SYSTEM SHALL raise one `CMP-R21 Sheet dialog · KeepDiscard` reading "Keep this draft?" over "You wrote 129 characters. Keep them for later, or let them go." with the actions "Keep draft" and "Discard", and shall write or drop the draft only on an explicit choice.

#### FR-207.AC1 · Keep draft stores it
Status: active

- Given a page with 129 characters
- When the user closes and taps "Keep draft"
- Then the sheet closes, the text is kept as a draft in the shared store, and the page can be reopened with it

#### FR-207.AC2 · Discard drops it and cannot be undone
Status: active

- Given the same sheet
- When the user taps "Discard"
- Then the sheet closes and the draft is gone; no second confirmation is asked

#### FR-207.AC3 · The sheet resolves, never strands
Status: active

- Given the sheet is showing
- When the user swipes it down
- Then it resolves as "Keep draft", because the sheet's own copy promises the text is kept for later and a dismissal may never lose writing silently

### FR-208 · A failed transcription keeps the page and offers a retry
Trace: SCR-11.B02
Surface: FBK-08
Status: active

IF dictation cannot be transcribed THE SYSTEM SHALL leave the page's existing text in place and show one `CMP-R23 Inline banner · Dictation failed` above the page reading "Couldn’t transcribe that" over "Your words are safe — keep typing or try again." with the action "Retry", in the flow of the page rather than over it.

#### FR-208.AC1 · The text already written survives
Status: active

- Given a page holding text and a dictation that fails
- When the failure is reported
- Then the page still holds its text, the keyboard still works and the banner sits above the page

#### FR-208.AC2 · Retry starts dictation again
Status: active

- Given the banner is showing
- When the user taps "Retry"
- Then dictation starts again and the banner clears only when a transcript lands or the page closes

#### FR-208.AC3 · The banner never auto-dismisses
Status: active

- Given the banner is showing and the user keeps typing
- When a minute passes
- Then the banner is still there until "Retry" succeeds, the banner is dismissed, or the page closes — nothing times out

### FR-209 · Deleting everything asks once, names what is lost, and only Cancel backs out
Trace: SCR-18.B04
Surface: FBK-09
Status: active

WHEN the user invokes "Delete everything" in `Your data` THE SYSTEM SHALL raise one `CMP-R21 Sheet dialog · Destructive` reading "Delete everything?" over "Every entry, note and photo will be erased from this iPhone. This can’t be undone." with the line "48 entries · 3 Sep – 22 Oct 2026" — the same count and range the group prints — and the actions "Delete everything" and "Cancel".

#### FR-209.AC1 · The sheet states the loss in the user's own numbers
Status: active

- Given a record of 48 entries between 3 Sep and 22 Oct 2026
- When the sheet is raised
- Then its third line reads "48 entries · 3 Sep – 22 Oct 2026" and matches the group behind it exactly

#### FR-209.AC2 · Cancel changes nothing
Status: active

- Given the delete sheet is showing
- When the user taps "Cancel"
- Then the sheet closes and every entry, note and photo is still on the iPhone

#### FR-209.AC3 · Only Cancel dismisses the sheet
Status: active

- Given the delete sheet is showing
- When the user swipes it down or taps outside it
- Then the sheet stays and nothing is erased; this is the one sheet whose only dismissal is "Cancel"

### FR-210 · Settings states when reminders are off and offers the way to iOS Settings
Trace: SCR-18.B01, SCR-18.B04
Surface: FBK-10
Status: active

IF notification permission for DUOMOOD is off THE SYSTEM SHALL place one `CMP-R23 Inline banner · Notifications off` above the settings groups reading "Reminders are off" over "Notifications are turned off for DUOMOOD in iOS Settings." with the action "Open", while the reminder row keeps its chosen time and its next occurrence.

#### FR-210.AC1 · The banner sits above the groups and the time stays
Status: active

- Given a reminder set to 21:00 and permission turned off in iOS Settings
- When `SCR-18` is opened
- Then the banner reads "Reminders are off" and "Notifications are turned off for DUOMOOD in iOS Settings." with "Open", and the row still reads "21:00" and "Next: today at 21:00"

#### FR-210.AC2 · Open reaches the system screen
Status: active

- Given the banner is showing
- When the user taps "Open"
- Then the app opens its own page in iOS Settings and the banner stays until permission is actually granted

#### FR-210.AC3 · A failed export is a separate, timed message
Status: active

- Given an export that fails for lack of storage
- When the attempt ends
- Then one `CMP-R20 Toast · Error` reads "Export failed" over "Storage is full · nothing lost" with "Retry", leaving after six seconds or on swipe down, and the entry count, range and last export date stay on screen because they are still true

### FR-211 · A completed purchase is confirmed as a receipt over the paywall
Trace: SCR-19.B04
Surface: FBK-11
Status: active

WHEN StoreKit returns a successful purchase THE SYSTEM SHALL raise one `CMP-R21 Sheet dialog · Confirm` over `SCR-19` reading "Trial started" over "Plus is on. Your record, check-in and colours stay exactly as they are." with the line "Free until 29 Oct · then $3.99/mo", the primary "Great" and the secondary "Manage subscription".

#### FR-211.AC1 · Great lands on the Plus active state
Status: active

- Given the purchase of Monthly succeeded
- When the user taps "Great"
- Then the sheet closes onto the paywall's Plus active state, whose commit reads "Manage subscription"

#### FR-211.AC2 · Manage subscription leaves for the system screen
Status: active

- Given the receipt is showing
- When the user taps "Manage subscription"
- Then the iOS subscription screen opens and the app's record is untouched

#### FR-211.AC3 · The receipt never reads as a change to the record
Status: active

- Given the receipt's body
- When it is read in full
- Then it names the record, the check-in and the colours as unchanged, and makes no claim about new data or a new account

### FR-212 · Plans that cannot load are reported without closing the free tier
Trace: SCR-19.B01
Surface: FBK-12
Status: active

IF StoreKit cannot be reached when the paywall opens THE SYSTEM SHALL show one `CMP-R23 Inline banner · Plans unavailable` over the plan section reading "Plans can’t load right now" over "The free tier still works. Try again in a moment." with "Retry", the line "Nothing can be bought until plans load. Your check-in, month and year stay free." and the action "Continue free".

#### FR-212.AC1 · Retry asks StoreKit again
Status: active

- Given the banner is showing
- When the user taps "Retry"
- Then the plans are requested again and the banner stays until a plan list arrives

#### FR-212.AC2 · Continue free is always available
Status: active

- Given plans cannot load
- When the user taps "Continue free"
- Then the paywall closes to the free tier, and check-in and the month keep working

#### FR-212.AC3 · The failure is never a dead end
Status: active

- Given the banner is on screen
- When it is read in full
- Then the same surface that reports the failure names the free tier as working, and no commit that starts a purchase is offered

### FR-213 · Asking for notifications explains itself in the system alert and asks once
Trace: SCR-06.B02
Surface: FBK-13
Status: active

WHEN the user taps "Turn on the 21:00 reminder" THE SYSTEM SHALL raise the iOS system alert — whose title, body and buttons are the system's own (CR-14) — only after `SCR-06` has stated "One reminder a day." and "Nothing else. We'll ask iOS once.", and SHALL schedule exactly one daily reminder on Allow and store the denial on "Don’t Allow".

#### FR-213.AC1 · The body names one reminder and nothing else
Status: active

- Given the permission has never been requested
- When the system alert appears
- Then the alert is the system's own, with its "Don’t Allow" and "Allow" buttons, and the step behind it reads "One reminder a day." and "Nothing else. We'll ask iOS once."

#### FR-213.AC2 · Allow schedules one reminder
Status: active

- Given the alert is showing
- When the user taps "Allow"
- Then one daily reminder is scheduled for 21:00, and `SCR-06` stays on screen in its set state with "✓ Reminder set · today at 21:00" and the commit "Continue" (FR-028)

#### FR-213.AC3 · Deny is recorded and the step shows it
Status: active

- Given the alert is showing
- When the user taps "Don’t Allow"
- Then the denial is stored, no reminder is scheduled, and `SCR-06` stays on screen in its denied state with the "Reminders are off" banner and the commit "Continue anyway", which pushes `SCR-29` without asking again (FR-029, FR-284)

### FR-214 · Holding a tag offers rename and hide without leaving the check-in
Trace: SCR-10.B03
Surface: FBK-14
Status: active

WHILE a tag chip is held on the tags stage THE SYSTEM SHALL show the iOS context menu with the actions "Rename" and "Hide from check-in" over the held chip, and dismiss it without changing the entry when the hold ends or the menu is tapped away.

#### FR-214.AC1 · The menu carries exactly two actions
Status: active

- Given the tags stage showing "Work · Sleep · People · Study"
- When the user presses and holds "Work"
- Then the context menu offers "Rename" and "Hide from check-in", and the tag is not toggled on or off

#### FR-214.AC2 · Dismissal changes nothing
Status: active

- Given the context menu is open
- When the user releases outside it, or taps away
- Then the menu closes and the entry's tag count and selection are exactly as before

#### FR-214.AC3 · Hide removes the chip from the picker only
Status: active

- Given the menu on "Work"
- When the user chooses "Hide from check-in"
- Then the chip leaves the row for this and later check-ins, and entries already tagged with it keep the tag

### FR-215 · Renaming a tag renames it for past entries too
Trace: SCR-10.B03
Surface: FBK-15
Status: active

WHEN the user chooses "Rename" from a tag's context menu THE SYSTEM SHALL raise the iOS alert titled Rename “Work” with the body "Past entries show the new name too.", a text field holding "Office", and the buttons "Cancel" and "Save".

#### FR-215.AC1 · Save renames everywhere
Status: active

- Given the alert open on the tag "Work" with the field edited to "Office"
- When the user taps "Save"
- Then the chip reads "Office" and every past entry tagged "Work" shows "Office" instead

#### FR-215.AC2 · Cancel keeps the old name
Status: active

- Given the same alert
- When the user taps "Cancel"
- Then the tag is still "Work" on the chip and on every past entry

#### FR-215.AC3 · The alert states the reach before it happens
Status: active

- Given the alert is on screen
- When it is read before saving
- Then the body states that past entries show the new name too, so the retroactive rename is never a surprise

### FR-216 · An earned badge opens its own sheet with the full reason and the date
Trace: SCR-16.B01
Surface: FBK-16
Status: active

WHEN an earned badge on `SCR-16` is tapped THE SYSTEM SHALL open one `CMP-R21 Sheet dialog · Confirm` carrying the badge's name, its long reason, "Earned Thu 22 Oct", the primary "Done" and the secondary "Share as image".

#### FR-216.AC1 · The sheet carries name, reason and date
Status: active

- Given the earned badge "Five light days", earned on Thursday 22 Oct
- When the user taps its row
- Then the sheet reads "Five light days", "Five days read Light. Badges never expire — this one stays with your record." and "Earned Thu 22 Oct"

#### FR-216.AC2 · Done returns to the set
Status: active

- Given the badge sheet is open
- When the user taps "Done"
- Then the sheet closes onto the earned set with its count unchanged

#### FR-216.AC3 · Share as image leaves from the sheet
Status: active

- Given the badge sheet is open
- When the user taps "Share as image"
- Then the system share sheet opens with the badge image and the badge stays earned either way

### FR-217 · Removing a care habit is undoable and names the past ticks as kept
Trace: SCR-18.B03
Surface: FBK-17
Status: active

WHEN a care habit is removed on `SCR-18` THE SYSTEM SHALL raise one `CMP-R20 Toast · Undo` reading "Water removed from Today" over "Its past ticks stay in your days" with the action "Undo", and SHALL leave every past day's tick untouched.

#### FR-217.AC1 · Undo puts the habit back where it was
Status: active

- Given "Water" removed from position one of the care habits
- When the user taps "Undo"
- Then "Water" returns to its former place in the list and on Today

#### FR-217.AC2 · Letting it fade keeps the removal
Status: active

- Given the toast is showing
- When six seconds pass or the user swipes it down
- Then the habit stays removed and the past ticks are still in their days

#### FR-217.AC3 · The removal never reads as losing the record
Status: active

- Given the toast is on screen
- When it is read in full
- Then its second line states that the past ticks stay in the user's days, so the removal is about Today only

## Self-check

- ✅ Every feedback surface the inventory lists is described once, by its own FR, and `FBK-06` remains retired
- ✅ Each FR names the component that draws the surface and its dismissal rule (4 s / 6 s / swipe / button / release)
- ✅ Copy is quoted from the host screen's `## Copy as built` and `## Edge cases`, verbatim
- ✅ Each FR carries 1–3 measurable Given/When/Then criteria and a trace to the block that draws the surface

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft — the sixteen feedback surfaces with their component, copy and dismissal | FR-201…FR-217, FBK-01…FBK-17 |
| 0.2 | 2026-10-23 | CR-14: the reminder alert is the system's own | FR-213 |
| 0.3 | 2026-10-23 | CR-15: "See" opens the badge sheet of FR-216; Allow and Don't Allow leave `SCR-06` on its set or denied state with "Continue" / "Continue anyway" | FR-202.AC2, FR-213.AC2, FR-213.AC3 |
| 0.4 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
| 0.5 | 2026-10-27 | CR-63: "Continue anyway" after a denial pushes `SCR-29` Widgets | FR-213.AC3 |
| 0.6 | 2026-10-27 | CR-70: the free tier is check-in and the month | FR-212.AC2 |
