---
spec: 06-logic/FR-navigation
version: 0.2
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-23
---

# FR · Navigation, stacks and app hand-offs

Group scope: the moves the flows name but no screen block owns — the three tabs and the stack each one keeps, the pushes, sheets, pops and dismisses around Today, History and Tools, and the hand-offs that open the app from a widget, the Lock Screen, the watch, Siri and the share sheet. Edges `FL-02.E03`, `FL-02.E05`, `FL-02.E06`, `FL-03.E01`, `FL-03.E04`, `FL-03.E06`, `FL-04.E01`, `FL-04.E06`, `FL-04.E07`, `FL-05.E01`, `FL-05.E02`, `FL-05.E05`, `FL-06.E01`, `FL-06.E02`, `FL-07.E01`, `FL-07.E05`, `FL-08.E01`, `FL-08.E02`, `FL-09.E01`, `FL-09.E02`, `FL-09.E04`, `FL-09.E06`, `FL-09.E07`, `FL-09.E08`, `FL-09.E09`, `FL-09.E10`. The frame is one tab bar with three tabs — Today (`SCR-09`), History (`SCR-12`), Tools (`SCR-15`) — each owning one stack; a tab's stack and its range survive a switch to another tab, and no screen in this group writes a second copy of a block's own content behaviour.

## Requirements

### FR-171 · Saving the check-in dismisses the sheet onto Today
Trace: FL-02.E03 · SCR-10.B05, SCR-09.B01
Status: active

WHEN a check-in is saved from the sheet THE SYSTEM SHALL dismiss `SCR-10` and land on `SCR-09` in the Today tab with the day's reading already recomputed from the new entry, the saved toast over it and no screen pushed.

#### FR-171.AC1 · The sheet closes onto Today
Status: active

- Given `SCR-10` is open as a sheet over Today with mood Steady, energy Low, stress Tense, the tag Work and a note
- When `Save` is used
- Then the sheet is gone, the Today tab is the visible tab at its root, the reading carries the new mean with its word and the count of entries, and the saved toast is the only thing over the screen

#### FR-171.AC2 · The entry travels, the stack does not
Status: active

- Given the same save
- When the store is read
- Then one entry exists for today carrying that mood, energy, stress, tag and note, and the Today stack holds exactly the one screen it held before the sheet opened

#### FR-171.AC3 · A crossed milestone adds its toast
Status: active

- Given the save crosses a badge milestone
- When the sheet closes
- Then the badge toast follows the saved toast on `SCR-09`, the reading stays as recomputed and still no screen is pushed

### FR-172 · Today's day mark pushes the day onto the Today stack
Trace: FL-02.E05 · SCR-09.B01, SCR-17.B01
Status: active

WHEN today's day mark is tapped while today holds at least one entry THE SYSTEM SHALL push `SCR-17` for today's date onto the Today stack, and `back` SHALL pop it to `SCR-09` with the tab and the rest of the stack unchanged.

#### FR-172.AC1 · One push, one day
Status: active

- Given today holds 2 entries and the Today tab is at its root
- When the day mark is tapped
- Then `SCR-17` is pushed once for today's date, the tab bar still marks Today and the back control is the only way out

#### FR-172.AC2 · Back pops, the tab stays
Status: active

- Given the day pushed as above
- When the system back control is used
- Then the Today stack returns to `SCR-09` with the reading it had, the Today tab is still visible and the History stack is untouched

### FR-173 · The reminder replaces the screen with Today at its root
Trace: FL-02.E06 · SCR-09.B01
Status: active

WHEN the daily reminder notification is tapped THE SYSTEM SHALL replace whatever screen the app was showing with the Today tab at its root, carrying today's date, and SHALL NOT open the check-in.

#### FR-173.AC1 · Today, no sheet
Status: active

- Given the app was last left on the Tools tab and the reminder fires
- When the notification is tapped
- Then the Today tab is the visible tab at its root, today's reading is shown for today's date, no sheet is presented and no check-in step is open

#### FR-173.AC2 · No back control
Status: active

- Given the app opened from the reminder
- When the screen is read
- Then the Today stack holds one screen, no back control is drawn because `SCR-09` is the root the app rebuilt, and the tab bar marks Today

### FR-174 · The History tab keeps its own range and stack
Trace: FL-03.E01 · SCR-12.B01, SCR-12.B02
Status: active

WHEN the History tab is tapped THE SYSTEM SHALL show `SCR-12` in the History stack with the last range used — the month on a first visit — and its period, leaving the Today stack as it was.

#### FR-174.AC1 · First visit opens the month
Status: active

- Given the app is on Today and History has never been opened
- When the History tab is tapped
- Then `SCR-12` is the visible screen with the month range and its period named, and the tab bar marks History

#### FR-174.AC2 · The range is remembered
Status: active

- Given History was left on the year range for 2026
- When the user goes back to Today and taps the History tab again
- Then the year range and its period are still shown, not the month

#### FR-174.AC3 · Today returns as it was left
Status: active

- Given History is visible and the Today tab was left at its root
- When the Today tab is tapped
- Then `SCR-09` is visible with the reading it had and the History stack keeps its range for the next visit

### FR-175 · Back from the recap pops to the field
Trace: FL-03.E04 · SCR-20.B01, SCR-12.B02
Status: active

WHEN the system back control is used on the recap THE SYSTEM SHALL pop `SCR-20` off the History stack and return to `SCR-12` with the range and period it showed before the recap, carrying no data.

#### FR-175.AC1 · The field comes back as it was
Status: active

- Given the recap was pushed from the October 2026 month
- When the back control is used
- Then `SCR-12` is visible on October 2026 with the same range, the recap is gone and the History stack holds only the field

#### FR-175.AC2 · Nothing is carried back
Status: active

- Given the recap was switched to the year range while it was open
- When it is popped
- Then the field still shows the range it was pushed from and no recap figure, share state or period change lands on it

### FR-176 · A day link builds one screen over History
Trace: FL-03.E06 · SCR-17.B01, SCR-12.B01
Status: active

WHEN the app opens from the day link for a day that exists THE SYSTEM SHALL replace the current screen with the History tab and build a single-screen stack over `SCR-12` holding `SCR-17` for that day, so `back` returns to the field.

#### FR-176.AC1 · The link lands on the day
Status: active

- Given the link names 18 October 2026 and that day holds 2 entries
- When the app opens from the link
- Then the History tab is visible, `SCR-17` is on top for 18 October with that day's colour and entries, and `SCR-12` sits under it

#### FR-176.AC2 · Back returns to the field, not to Today
Status: active

- Given the day opened by the link
- When the system back control is used
- Then `SCR-12` is visible on the month that contains 18 October and the Today stack is untouched

### FR-177 · The week card pushes the week read onto Today
Trace: FL-04.E01 · SCR-09.B05, SCR-14.B01
Status: active

WHEN the week card is tapped while the current week holds at least one entry THE SYSTEM SHALL push `SCR-14` for the current week onto the Today stack, and `back` SHALL pop to `SCR-09`.

#### FR-177.AC1 · The current week is the payload
Status: active

- Given today is Thursday 22 October 2026 and the week holds 4 recorded days
- When the week card is tapped
- Then `SCR-14` is pushed once on the Today stack with the current week as its period and 4 days behind the score

#### FR-177.AC2 · Back pops to the same Today
Status: active

- Given the week read pushed as above
- When the system back control is used
- Then `SCR-09` is visible with the week card, the reading and the tab as they were, and the History stack is untouched

### FR-178 · A milestone line pushes Badges with that badge open
Trace: FL-04.E06 · SCR-14.B01, SCR-16.B01
Status: active

WHEN a milestone line on `SCR-14` is tapped while the period earned a badge THE SYSTEM SHALL push `SCR-16` onto the stack that holds Insight with that badge open, and `back` SHALL pop to `SCR-14` with its period.

#### FR-178.AC1 · The badge travels with the push
Status: active

- Given the week read names First week as earned and its milestone line is tapped
- When `SCR-16` is pushed
- Then the earned set is shown with the First week badge open on its reason and the date it was earned, and the stack is the one that already held `SCR-14`

#### FR-178.AC2 · Back pops to the week read
Status: active

- Given Badges pushed from the milestone line
- When the system back control is used
- Then `SCR-14` is visible with the current week still its period and the milestone line unchanged

### FR-179 · Back from Compare pops to Insight
Trace: FL-04.E07 · SCR-13.B01, SCR-14.B01
Status: active

WHEN the system back control is used on Compare THE SYSTEM SHALL pop `SCR-13` off the stack that holds `SCR-14` and return to `SCR-14` with the period and metric it was showing, carrying no data.

#### FR-179.AC1 · Insight is where the user came from
Status: active

- Given Compare was pushed from `SCR-14` on the current week with the mood metric
- When the back control is used
- Then `SCR-14` is visible on the current week with the mood metric still chosen and Compare is gone from the stack

#### FR-179.AC2 · Nothing is carried back
Status: active

- Given Compare was read at 90 days and left on the stress metric
- When it is popped
- Then `SCR-14` keeps the period and metric it had before the push and no comparison value lands on it

### FR-180 · The reset offer pushes the matched reset onto Today
Trace: FL-05.E01 · SCR-09.B03, SCR-15.B01
Status: active

WHEN the reset offer is tapped after a save at Tense or Overloaded THE SYSTEM SHALL push `SCR-15` onto the Today stack carrying the matched reset, and `back` SHALL pop to `SCR-09` with the offer no longer drawn for that entry.

#### FR-180.AC1 · The matched reset is the payload
Status: active

- Given the last save carried stress Tense and the offer names a 30-second reset
- When the offer is tapped
- Then `SCR-15` is pushed on the Today stack with Breathe as the proposed reset, stated as matched to Tense, and its length printed

#### FR-180.AC2 · Back pops to Today
Status: active

- Given the reset screen pushed from the offer
- When the system back control is used before a session starts
- Then `SCR-09` is visible with the reading it had and the offer is absent for that entry

### FR-181 · The Tools tab keeps its own reset stack
Trace: FL-05.E02 · SCR-15.B01
Status: active

WHEN the Tools tab is tapped THE SYSTEM SHALL show `SCR-15` in the Tools stack with the reset matched by FR-091 as the proposal — Breathe when no stress reading exists today — leaving the Today stack as it was.

#### FR-181.AC1 · The tools list is the tab's root
Status: active

- Given the app is on Today
- When the Tools tab is tapped
- Then `SCR-15` is the visible screen at the root of the Tools stack with the matched reset and the other three under their row, and the tab bar marks Tools

#### FR-181.AC2 · With no stress reading the proposal is Breathe
Status: active

- Given the last reset used was Ground and no stress level is recorded for today
- When the Tools tab is opened again
- Then the proposal is Breathe with "No stress reading today" (FR-091.AC2), Ground stays in the list under it, and the Tools stack still holds one screen

#### FR-181.AC3 · Today returns as it was left
Status: active

- Given Tools is visible and the Today tab was left at its root
- When the Today tab is tapped
- Then `SCR-09` is visible with the reading it had and the Tools stack is kept for the next visit

### FR-182 · A deferred wrist session opens the phone at its result step
Trace: FL-05.E05 · SCR-15.B04, SCR-22.B02
Status: active

WHEN a wrist session defers its after-question to the phone THE SYSTEM SHALL open the app on the Tools tab at the result step of `SCR-15` for that session id, with the after-value still empty.

#### FR-182.AC1 · The result step, not the list
Status: active

- Given a 30-second session ran on `SCR-22` and the after-question was deferred
- When the app is opened on the phone
- Then the Tools tab is visible with `SCR-15` at the result step for that session id, the length that ran and the stress level before stated, and the four level words unanswered

#### FR-182.AC2 · The after-value lands on that session
Status: active

- Given the result step opened from the wrist session
- When the stress level now is chosen and the after-value saved
- Then the value is stored against that session id and the app returns to `SCR-09` in the Today tab

#### FR-182.AC3 · Skipping leaves it empty
Status: active

- Given the same result step
- When the skip action is used
- Then no after-value is stored for that session id, the app returns to `SCR-09` in the Today tab and the Tools stack is left at its root

### FR-183 · The avatar pushes Badges onto Today
Trace: FL-06.E01 · SCR-16.B01, SCR-16.B03
Status: active

WHEN the avatar on Today is tapped THE SYSTEM SHALL push `SCR-16` onto the Today stack carrying the earned set and the next badge, and `back` SHALL pop to `SCR-09`.

#### FR-183.AC1 · The set is the payload
Status: active

- Given the user has earned 5 badges and the next one is 100 check-ins
- When the avatar is tapped
- Then `SCR-16` is pushed once on the Today stack with the earned set counted, its rows newest first, and the next badge under its own label

#### FR-183.AC2 · Back pops to the same Today
Status: active

- Given Badges pushed from the avatar
- When the system back control is used
- Then `SCR-09` is visible with the reading it had and the Today stack holds one screen

### FR-184 · Back from Badges pops to Today
Trace: FL-06.E02 · SCR-16.B01
Status: active

WHEN the system back control is used on Badges THE SYSTEM SHALL pop `SCR-16` and return to the screen that pushed it — `SCR-09` when it was opened from the avatar — carrying no data.

#### FR-184.AC1 · The pop lands on Today
Status: active

- Given Badges was pushed from the avatar on Today
- When the back control is used
- Then `SCR-09` is visible, the tab bar still marks Today and Badges is gone from the stack

#### FR-184.AC2 · No badge state changes on the way back
Status: active

- Given a badge was opened and closed again on Badges
- When Badges is popped
- Then the earned count on Today is unchanged and no toast is presented by the pop

### FR-185 · The add-note action presents the journal over the day
Trace: FL-07.E01 · SCR-17.B04, SCR-11.B01
Status: active

WHEN the add-note action on a day is used THE SYSTEM SHALL present `SCR-11` as a full-height sheet over `SCR-17` carrying that day and its prompt, and the sheet SHALL dismiss back to `SCR-17` with the day still visible.

#### FR-185.AC1 · The day and its prompt travel
Status: active

- Given 18 October 2026 is open with its note prompt
- When the add-note action is used
- Then `SCR-11` is presented over `SCR-17` with that day's date and its prompt above the page, and `SCR-17` stays in the stack underneath

#### FR-185.AC2 · Dismiss returns to the day
Status: active

- Given the page holds text and the draft is discarded on the close prompt
- When the sheet is dismissed
- Then `SCR-17` is visible again for 18 October with its entries, scales and habits as they were and no page left over

### FR-186 · A saved share opens the day it was written to
Trace: FL-07.E05 · SCR-27.B03, SCR-17.B01
Status: active

WHEN the share extension saves its payload into today's entry in the App Group store THE SYSTEM SHALL, on the app's next activation, switch to the History tab and open `SCR-17` for that day on a single-screen stack over `SCR-12`, with the shared content visible in the day.

#### FR-186.AC1 · The tab and the screen
Status: active

- Given a link shared from another app on 22 October and saved with the extension
- When the app is next activated
- Then the History tab is visible, `SCR-17` is on top for 22 October with the shared content in the day's note, and `SCR-12` sits under it

#### FR-186.AC2 · Back returns to the field
Status: active

- Given the day opened by the pickup
- When the system back control is used
- Then `SCR-12` is visible on the month holding 22 October and the Today stack is untouched

### FR-187 · The gear pushes Settings onto Today
Trace: FL-08.E01 · SCR-18.B01
Status: active

WHEN the gear on Today is tapped THE SYSTEM SHALL push `SCR-18` onto the Today stack at the top of Settings, carrying no data, and `back` SHALL pop to `SCR-09`.

#### FR-187.AC1 · One push on Today
Status: active

- Given the Today tab is at its root
- When the gear is tapped
- Then `SCR-18` is pushed once on the Today stack at the top of the screen and the tab bar still marks Today

#### FR-187.AC2 · Back pops to Today
Status: active

- Given Settings pushed from the gear
- When the system back control is used
- Then `SCR-09` is visible with the reading it had and the Today stack holds one screen

### FR-188 · Back from Settings pops to Today
Trace: FL-08.E02 · SCR-18.B01
Status: active

WHEN the system back control is used on Settings THE SYSTEM SHALL pop `SCR-18` and return to `SCR-09` in the Today tab with the settings just changed already in force, carrying no data.

#### FR-188.AC1 · The pop lands on Today
Status: active

- Given Settings was pushed from the Today gear and the reminder time was changed
- When the back control is used
- Then `SCR-09` is visible, the tab bar marks Today and the changed reminder is already in force with no confirmation screen

#### FR-188.AC2 · The History path keeps its own stack
Status: active

- Given Settings was pushed from the goal row on History instead
- When the back control is used
- Then `SCR-12` is visible on the range it had with the new goal, because that push belongs to the History stack and not to Today

### FR-189 · The watch opens on its glance as the stack root
Trace: FL-09.E01 · SCR-21.B01, SCR-21.B02
Status: active

WHEN the watch app or its complication opens THE SYSTEM SHALL replace the watch stack with `SCR-21` as its root, showing the last reading from the shared store, and SHALL draw no back control.

#### FR-189.AC1 · The glance is the root
Status: active

- Given the phone last synced stress Steady at 09:12
- When the watch app is opened from the complication
- Then `SCR-21` is the visible screen with Steady and 09:12 read from the shared store, and no back control is drawn because the stack holds one screen

#### FR-189.AC2 · The only way forward is the session
Status: active

- Given the glance is visible with a stress reading
- When the stress offer is used
- Then `SCR-22` is pushed one page down and `SCR-21` stays the root the app rebuilds on the next launch

### FR-190 · The stress offer pushes the breathe session on the watch
Trace: FL-09.E02 · SCR-22.B01, SCR-21.B02
Status: active

WHEN the stress offer on the watch glance is used while a stress reading exists THE SYSTEM SHALL push `SCR-22` onto the watch stack carrying the session length, and `back` SHALL page to `SCR-21`.

#### FR-190.AC1 · The length travels
Status: active

- Given the glance offers the default session, 30 s Breathe
- When the offer is used
- Then `SCR-22` is pushed with 30 seconds as the session length ("Start · 30 s") and the phase and remaining seconds drawn from it; a longer offer passes its own length the same way

#### FR-190.AC2 · Back pages to the glance
Status: active

- Given the session screen is pushed
- When the back control or the Digital Crown page back is used
- Then `SCR-21` is visible again with the last reading it had and the watch stack holds one screen

### FR-191 · The intent is one host screen that either finishes or opens the check-in
Trace: FL-09.E04 · SCR-26.B02, SCR-26.B03
Status: active

WHEN the check-in intent runs from Siri, Shortcuts or the Action Button THE SYSTEM SHALL replace the host's screen with `SCR-26` alone, carrying the spoken or typed values, so the intent either finishes in place or hands those values to `SCR-10`.

#### FR-191.AC1 · In place, no app
Status: active

- Given the intent resolves a mood word and nothing else
- When the confirmation is used
- Then the entry is written and `SCR-26` closes back to the host with no app launch and no screen left behind

#### FR-191.AC2 · The hand-off opens the check-in
Status: active

- Given the intent holds mood Steady and stress Tense
- When the full-check-in action is used
- Then the app opens on the Today tab with `SCR-10` presented as a sheet, both values already chosen and only energy unanswered

#### FR-191.AC3 · Dismissing the sheet returns to Today
Status: active

- Given the check-in opened from the intent
- When the sheet is dismissed without saving
- Then `SCR-09` is visible in the Today tab and no entry was written by the hand-off

### FR-192 · The share sheet is one host screen over the App Group write
Trace: FL-09.E06 · SCR-27.B01, SCR-27.B03
Status: active

WHEN another app shares text, a link or one photo THE SYSTEM SHALL replace the host's screen with `SCR-27` alone, previewing the shared payload, so the extension either writes to the App Group store and dismisses or leaves the host untouched.

#### FR-192.AC1 · The payload is what the host passed
Status: active

- Given another app shares one paragraph of text
- When the sheet opens
- Then `SCR-27` is the only screen, the shared text is previewed under its kind label ("SHARED TEXT") and the destination line names today, and no app screen is built underneath

#### FR-192.AC2 · Save dismisses to the host
Status: active

- Given the preview is on screen
- When the save action is used once
- Then the payload is written to today's entry in the App Group store and the sheet closes back to the host app without opening the app

#### FR-192.AC3 · Leaving without saving writes nothing
Status: active

- Given the preview is on screen
- When the sheet is dismissed without the save action
- Then nothing is written to the App Group store, the host app is visible again and no day is opened later

### FR-193 · The check-in widget opens the check-in for the widget's date
Trace: FL-09.E07 · SCR-23.B03, SCR-10.B01
Status: active

WHEN the check-in widget's reading, a face or an accessory is tapped THE SYSTEM SHALL open the app on the Today tab with `SCR-10` presented as a sheet for the widget's date and the mood question ready.

#### FR-193.AC1 · The tab and the sheet
Status: active

- Given the medium family shows today's level and one of its faces is tapped
- When the app opens
- Then the Today tab is visible with `SCR-10` presented over it at the mood question and no other screen pushed

#### FR-193.AC2 · The widget's date is the entry's date
Status: active

- Given a widget rendered at 23:58 on 22 October and tapped at 00:02 on 23 October
- When the check-in is saved and the sheet dismisses
- Then the entry carries the widget's date, 22 October, and the Today tab shows the reading for that day

### FR-194 · An empty Pixels day opens the check-in for today
Trace: FL-09.E08 · SCR-24.B04, SCR-10.B01
Status: active

WHEN an empty day cell or an accessory on the Pixels widget is tapped THE SYSTEM SHALL open the app on the Today tab with `SCR-10` presented as a sheet for today's date.

#### FR-194.AC1 · The check-in opens for today
Status: active

- Given 22 October holds no entry and the widget's today cell is tapped
- When the app opens
- Then the Today tab is visible with `SCR-10` presented over it at the mood question carrying 22 October

#### FR-194.AC2 · The way back is the sheet's dismiss
Status: active

- Given the check-in opened from an empty day
- When the sheet is dismissed without saving
- Then `SCR-09` is visible in the Today tab and 22 October still holds no entry

### FR-195 · A recorded Pixels day opens that day over History
Trace: FL-09.E09 · SCR-24.B04, SCR-17.B01
Status: active

WHEN a recorded day cell on the Pixels widget is tapped THE SYSTEM SHALL open the app on the History tab with `SCR-17` for that day on a single-screen stack over `SCR-12`, and `back` SHALL return to the field.

#### FR-195.AC1 · The day, not the check-in
Status: active

- Given 18 October holds 2 entries and its cell is tapped
- When the app opens
- Then the History tab is visible with `SCR-17` on top for 18 October and its entries, and no check-in sheet is presented

#### FR-195.AC2 · Back returns to the field
Status: active

- Given the day opened from the widget
- When the system back control is used
- Then `SCR-12` is visible on the month holding 18 October and the Today stack is untouched

### FR-196 · The Lock Screen banner opens the running session on Tools
Trace: FL-09.E10 · SCR-25.B01, SCR-15.B02
Status: active

WHEN the Lock Screen banner of a running session is tapped THE SYSTEM SHALL open the app on the Tools tab at the session step of `SCR-15` for that session id, with the phase and the time left as the activity shows them.

#### FR-196.AC1 · The session, not the list
Status: active

- Given a Breathe session is running and its banner shows Breathe out with 0:18 left
- When the banner is tapped
- Then the Tools tab is visible with `SCR-15` at the session step for that session id, the same phase and the same time left

#### FR-196.AC2 · The way back is the session's own end
Status: active

- Given the session opened from the banner
- When `Stop` ends it
- Then the result step states the length that ran and asks for the level now, and saving or skipping the after-value returns to `SCR-09` in the Today tab

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|
| The reminder is tapped while the app was on History | Today is rebuilt as the visible tab at its root; the History stack and its range wait for the next visit | FR-173 |
| A day link arrives while a sheet is open | The sheet is gone with the replaced screen, and the History tab shows the day over the field | FR-176 |
| Badges opened from the Insight milestone line | The back control pops to `SCR-14`, not to Today; the Today stack is untouched | FR-178 |
| Settings opened from the History goal row | The back control pops to `SCR-12` with the new goal, not to Today | FR-188 |
| A widget tap arrives while the app is cold | The app rebuilds the Today tab and presents `SCR-10` over it; nothing sits under the sheet but Today | FR-193 |
| A share is saved while the app is in the background | Nothing opens then; the pickup waits for the next activation and opens `SCR-17` once on the History tab | FR-186 |
| The wrist session is deferred and the phone already has the Tools tab open | The result step is shown for that session id, replacing whatever the Tools stack was showing | FR-182 |
| The watch app is relaunched after a session | `SCR-21` is rebuilt as the root with one screen and no back control | FR-189 |

## Self-check

- ✅ Every FR follows exactly one EARS pattern and describes one behaviour
- ✅ Every FR has a Trace to its `FL.E` edge and 2–3 measurable ACs naming the tab or stack that changes, the payload and the way back
- ✅ The six hand-offs that open the app (`FL-05.E05`, `FL-07.E05`, `FL-09.E07`, `FL-09.E08`, `FL-09.E09`, `FL-09.E10`) state the payload — session id, App Group note, widget date or day — and the screen the app opens
- ✅ The watch and host-presented edges (`FL-09.E01`, `FL-09.E02`, `FL-09.E04`, `FL-09.E06`) state that they replace the host's or the watch's screen and what the host gets back
- ✅ No screen block's content behaviour is restated: only the move, the payload and the way back
- ✅ No Swift code or implementation details
- ✅ No contradiction with `05-flows` §2: three tabs, one stack each, `SCR-17` pushed from History, `SCR-15` the Tools root
- ✅ Analytics FRs — none in this group: a navigation move carries no feature KPI — not applicable to this group.

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft: the tab and stack moves, the pops and dismisses, and the hand-offs that open the app, one FR per edge | FR-171…FR-196 |
| 0.2 | 2026-10-23 | CR-15: Tools proposes Breathe with no stress reading (FR-091); the watch offer passes 30 s Breathe by default; the share preview names its kind, not its source | FR-181, FR-181.AC2, FR-190.AC1, FR-192.AC1 |
