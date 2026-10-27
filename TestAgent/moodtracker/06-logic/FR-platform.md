---
spec: 06-logic/FR-platform
version: 0.3
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-24
---

# FR · Platform

Group scope: the behaviours that cut across screens — the shared store, lock-screen privacy, notifications, widget and watch sync, the Live Activity, export and deletion, the KPI log, the response budget and accessibility. Each traces to the block or edge where it happens.

## Requirements


### FR-151 · Write every entry to the shared store
Trace: SCR-27.B03
Status: active

WHEN an entry is saved from the app, the widget hand-off, an intent or the share extension THE SYSTEM SHALL write it to the App Group store in one transaction before the confirmation is shown.


#### FR-151.AC1 · A save is durable
Status: active

- Given a save that returns success
- When the app is terminated immediately after
- Then the entry is present at the next launch


#### FR-151.AC2 · A failed write is never silent
Status: active

- Given a write that throws
- When the confirmation would appear
- Then no confirmation appears and the screen offers `Try again`


### FR-152 · Keep entry text out of the lock screen
Trace: SCR-23.B01
Status: active

WHILE the device is locked THE SYSTEM SHALL render widgets and the Live Activity from the level word, the time and the day marks only, never from note text or a photo.


#### FR-152.AC1 · No note text in a widget
Status: active

- Given an entry with a note
- When the widget renders while locked
- Then the widget shows the word and time only


#### FR-152.AC2 · No photo in the Live Activity
Status: active

- Given a session running while locked
- When the activity renders
- Then no photo and no note text appear


### FR-153 · Schedule one daily reminder
Trace: SCR-06.B02
Status: active

WHEN a reminder time is chosen and notifications are allowed THE SYSTEM SHALL schedule exactly one repeating notification for that time and cancel any previous one.


#### FR-153.AC1 · One reminder only
Status: active

- Given 21:00 chosen twice
- When the schedule is inspected
- Then exactly one pending request exists for 21:00


#### FR-153.AC2 · Declining schedules nothing
Status: active

- Given `Not now` on the reminder step
- When the schedule is inspected
- Then no reminder request exists


### FR-154 · Open Today from a reminder
Trace: FL-02.E06
Status: active

WHEN the daily reminder is tapped THE SYSTEM SHALL open the app on the Today tab with the check-in sheet closed.


#### FR-154.AC1 · Reminder lands on Today
Status: active

- Given the app was last on History
- When the reminder is tapped
- Then Today is the visible tab and no sheet is presented


### FR-155 · Reload widgets after a save
Trace: SCR-23.B03
Status: active

WHEN an entry is written or a habit is ticked THE SYSTEM SHALL reload the timelines of the check-in widget and the Pixels widget.


#### FR-155.AC1 · Timeline follows the record
Status: active

- Given a save at 09:12
- When the widget next renders
- Then it reads the new word and time


#### FR-155.AC2 · A failed save reloads nothing
Status: active

- Given a write that throws
- When the timeline is inspected
- Then the previous content stays


### FR-156 · Sync the watch from the phone
Trace: SCR-21.B04
Status: active

WHEN an entry is written on the phone THE SYSTEM SHALL push the day's reading to the watch through WatchConnectivity, and the watch SHALL apply it on the next activation.


#### FR-156.AC1 · Glance follows the phone
Status: active

- Given a save on the phone
- When the watch app is opened
- Then the glance shows the new word


#### FR-156.AC2 · Phone out of reach
Status: active

- Given the phone is unreachable
- When the watch opens
- Then the last known reading is shown with its time


### FR-157 · Queue a watch check-in offline
Trace: SCR-21.B04
Status: active

WHEN a check-in is saved on the watch while the phone is unreachable THE SYSTEM SHALL queue it locally and send it on the next successful connection, newest last.


#### FR-157.AC1 · Queue survives a restart
Status: active

- Given a queued check-in
- When the watch app restarts
- Then the entry is still pending


#### FR-157.AC2 · No duplicates
Status: active

- Given a queued entry delivered twice
- When the phone receives both
- Then one entry exists for that watch save


### FR-158 · Run the Live Activity for one session
Trace: SCR-25.B01
Status: active

WHEN a reset session starts THE SYSTEM SHALL begin exactly one Live Activity and end it on Stop or on the session's end, keeping the phase and the time left.

This applies from v1.1 (F-12), when the user has chosen "Keep on Lock Screen"; in the MVP that row is hidden and no Live Activity starts (FR-097, CR-15).


#### FR-158.AC1 · One activity
Status: active

- Given two starts in a row
- When activities are counted
- Then exactly one is active


#### FR-158.AC2 · Lock does not end it
Status: active

- Given a running session
- When the screen locks
- Then the activity still shows the phase and time left


### FR-159 · Write the export file
Trace: SCR-18.B04
Status: active

WHEN export runs on Plus THE SYSTEM SHALL write one CSV of entries and one PDF of the record to a temporary file and hand both to the system share sheet.


#### FR-159.AC1 · Both files
Status: active

- Given 48 entries
- When export completes
- Then the CSV holds 48 rows and the PDF holds the period's figures


#### FR-159.AC2 · Free never exports
Status: active

- Given a Free user
- When the export row is tapped
- Then the paywall opens and no file is written


### FR-160 · Erase everything on confirmation
Trace: SCR-18.B04
Status: active

WHEN the destructive sheet is confirmed THE SYSTEM SHALL delete every entry, journal page, badge and session, and SHALL keep the habits, the reminder, the goal, the profile and the onboarding flag (FR-114.AC3).


#### FR-160.AC1 · The record is erased, the setup is kept
Status: active

- Given 48 entries, a reminder at 21:00, a goal and two habits
- When deletion completes
- Then the store holds 0 entries, 0 journal pages, 0 badges and 0 sessions, the habits, the reminder, the goal and the profile are unchanged, and the next launch opens on Today, not on onboarding


#### FR-160.AC2 · Cancel deletes nothing
Status: active

- Given the sheet open
- When `Cancel` is tapped
- Then the entry count is unchanged


### FR-161 · Record the five KPI events
Trace: FL-01.E16
Status: active

WHEN a KPI event occurs THE SYSTEM SHALL record it locally with no account and no network call: `first_checkin_saved`, `checkin_saved`, `day_opened`, `trial_started`, `export_written`.


#### FR-161.AC1 · Events are local
Status: active

- Given a first check-in saved
- When the log is read
- Then `first_checkin_saved` is present once

#### FR-161.AC2 · No identifiers
Status: active

- Given any event
- When the payload is inspected
- Then it carries no user or device identifier

#### FR-161.AC3 · An existing record gets the event at the next launch
Status: active

- Given a store that already holds entries while the log holds no `first_checkin_saved`
- When the app launches
- Then the event is appended once, with no account, no network call and no entry text (CR-18)


### FR-162 · Meet the response budget
Trace: SCR-09.B02
Status: active

WHEN the user taps a control THE SYSTEM SHALL show its feedback within 100 ms and open the check-in sheet within one frame of the tap.


#### FR-162.AC1 · Sheet opens fast
Status: active

- Given Today with 200 entries
- When `Check in again` is tapped
- Then the sheet is on screen within 100 ms


#### FR-162.AC2 · Cold start
Status: active

- Given a cold launch
- When the store is read
- Then Today renders within one second


### FR-163 · Scale and label for assistive use
Trace: SCR-09.B01
Status: active

WHILE Dynamic Type is set above the default THE SYSTEM SHALL keep every level word and reading visible, wrap chips, and expose each level as word plus value to VoiceOver.


#### FR-163.AC1 · No clipped words
Status: active

- Given the largest text size
- When Today renders
- Then no level word is truncated


#### FR-163.AC2 · VoiceOver reads the reading
Status: active

- Given VoiceOver on
- When the state band is focused
- Then it announces the word, the value and the entry count


## State machine

| State | Event | Condition | New state | FR |
|---|---|---|---|---|
| store idle | save requested | write succeeds | store idle, entry persisted | FR-151 |
| store idle | save requested | write throws | store idle, nothing persisted | FR-151 |
| session idle | session starts | none active | activity running | FR-158 |
| activity running | Stop or session end | always | activity ended | FR-158 |
| watch idle | check-in saved offline | phone unreachable | queued | FR-157 |
| watch queued | connection restored | delivery acknowledged | watch idle | FR-157 |

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|
| Save while the share extension is still writing | the app reads the store after activation, never mid-write | FR-151 |
| Two widgets on the same Home Screen | both reload from the same store; neither writes | FR-155 |
| Watch save delivered twice | one entry kept, the duplicate dropped by its local id | FR-157 |
| Live Activity killed by the system | the session keeps running in the app and can be restarted | FR-158 |
| Export while the store is locked | export waits for the first unlock and then writes | FR-159 |
| Deletion during a running session | the session ends first, then the erase proceeds | FR-160 |

## Self-check

- ✅ Every FR follows one EARS pattern and describes one behaviour
- ✅ Every FR traces to an SCR.B or FL.E and has measurable ACs
- ✅ No Swift code or implementation detail
- ✅ The NFRs that need behaviour became FRs: NFR-02 (store), NFR-03/NFR-07 (privacy, lock state), NFR-04 (accessibility), NFR-05 (performance), NFR-09 (notifications)
- ✅ State machine covers the store, the session and the watch queue; edge cases name the conflict rules
- ✅ Cross-target FRs state what is written, where, the trigger and the failure rule (FR-151, FR-155…FR-158) — not applicable to this group.
- ✅ Analytics FRs name the KPI events and carry no identifier (FR-161) — not applicable to this group.

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft: the shared store, lock-screen privacy, notifications, widget/watch sync, Live Activity, export/delete, KPI log, performance and accessibility | FR-151…FR-163 |
| 0.2 | 2026-10-23 | CR-15: the reminder trace is FL-02.E06; erasing everything keeps the habits, reminder, goal, profile and onboarding flag (FR-114); the Live Activity is v1.1 | FR-154, FR-158, FR-160, FR-160.AC1 |
| 0.3 | 2026-10-24 | CR-18: `first_checkin_saved` is backfilled once for a record written before this layer; duplicated Given/When/Then prefixes removed | FR-161.AC3 |
