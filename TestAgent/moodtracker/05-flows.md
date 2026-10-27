---
spec: 05-flows
version: 0.3
status: review
built_from:
  - 01-prd@0.4
  - 03-screens/_inventory@0.9
updated: 2026-10-27
---

# Screen Flow · DUOMOOD

## 1. Entry points

| Entry point | Leads to | Stack built | Source requirement |
|---|---|---|---|
| `ENTRY:first-launch` | `SCR-00` | splash, then the onboarding stack with SCR-01 as its root | F-01, NFR-05 |
| `ENTRY:launch` | `SCR-00` | splash, then the restored tab (`SCR-09` by default) | NFR-05, NFR-06 |
| `ENTRY:notification` | `SCR-09` | the Today tab, no sheet | F-07, NFR-09 |
| `ENTRY:deeplink` | `SCR-17` | the History tab with the day pushed on top | F-02 |
| `ENTRY:watch-launch` | `SCR-21` | the watch stack, `SCR-22` one page down | F-01, F-04 |
| `ENTRY:shortcut` | `SCR-26` | the intent sheet inside the system host | F-11 |
| `ENTRY:extension` | `SCR-27` | the share sheet's single host-presented screen | F-14 |

Widget and Live Activity taps use the second form: `SCR-23`, `SCR-24` and `SCR-25` are their own roots and hand over with `Nav: open-app`, so the widget screen is part of a flow instead of an invisible entry.

## 2. Navigation structure

- **iPhone frame: one `TabView` with three tabs** — Today (`SCR-09`), History (`SCR-12`), Tools (`SCR-15`) — each tab owning one `NavigationStack`. Because the build draws three tabs (`CMP-R04` Active = Today · History · Tools) and the inventory settles the third tab on the stress tools (CR-03, CR-07 · E).
- **Tabs and root stacks:** Today is the home (`Kind: home`); History keeps its own range state (month/year) per tab; Tools holds the reset list and the session.
- **Global screens:** `SCR-10` check-in is a `sheet` over any caller; `SCR-11` journal is a full-height `sheet`; `SCR-19` paywall is a `fullScreenCover` (the hero bleeds to every edge); `SCR-17` entry detail is a `push` from History and a sheet content when it arrives from the share extension; `SCR-18` Settings and `SCR-16` Badges are `push` from Today; `SCR-13`, `SCR-14` and `SCR-20` push inside the History stack.
- **watch:** a `NavigationStack` with `SCR-21` as the root and `SCR-22` pushed for a session; the Digital Crown scrolls, nothing nests deeper than two.
- **widget:** no in-widget navigation. `SCR-23` and `SCR-24` are read surfaces with tap targets that open the app (`open-app`) at `SCR-10` or `SCR-17`.
- **extension:intents:** `SCR-26` is a single host-presented intent screen; it either completes in place or opens the app at `SCR-10`.
- **extension:share:** `SCR-27` is a single host-presented screen; it saves into the App Group store and dismisses, and the app opens `SCR-17` on its next activation.

## 3. Flows


### FL-01 · First run and first value
Trace: F-01
Status: active

The ten onboarding screens (the Apple Watch step only with a paired watch, CR-63) end with one real check-in saved, so the first Today the user sees already holds their own reading.

#### FL-01.E01 · Cold start, first run
From: ENTRY:first-launch
To: SCR-00
Nav: replace
Status: active

- Trigger: app launched with `onboarding.completed` unset
- Condition: the flag is unset
- Data: none
- Way back: SCR-00 hands over on its own

#### FL-01.E02 · Returning launch
From: ENTRY:launch
To: SCR-00
Nav: replace
Status: active

- Trigger: app launched with `onboarding.completed` set
- Condition: the flag is set
- Data: the last tab and today's reading are restored
- Way back: SCR-00 hands over to SCR-09

#### FL-01.E03 · Splash to Welcome
From: SCR-00
To: SCR-01
Nav: replace
Status: active

- Trigger: start-up finished
- Condition: first run
- Data: none
- Way back: no way back: the splash never returns

#### FL-01.E04 · Begin
From: SCR-01
To: SCR-02
Nav: push
Status: active

- Trigger: `begin-label` tap
- Condition: always
- Data: `onboarding.started = true`
- Way back: `back` pops to SCR-01

#### FL-01.E05 · Answer the goal
From: SCR-02
To: SCR-03
Nav: push
Status: active

- Trigger: `continue-label` tap
- Condition: an answer is chosen
- Data: `profile.context` = Study · Work · Both
- Way back: `back` pops to SCR-02, the answer kept in memory

#### FL-01.E06 · Skip the goal
From: SCR-02
To: SCR-03
Nav: push
Status: active

- Trigger: `skip-label` tap
- Condition: always
- Data: `profile.context = Both`
- Way back: `back` pops to SCR-02

#### FL-01.E07 · Answer the context
From: SCR-03
To: SCR-04
Nav: push
Status: active

- Trigger: `continue-label` tap
- Condition: one to four tags chosen
- Data: `profile.tags[]`
- Way back: `back` pops to SCR-03

#### FL-01.E08 · Skip the context
From: SCR-03
To: SCR-04
Nav: push
Status: active

- Trigger: `skip-label` tap
- Condition: always
- Data: `profile.tags[]` = Study · Work · Sleep · People
- Way back: `back` pops to SCR-03

#### FL-01.E09 · Save the first check-in
From: SCR-04
To: SCR-05
Nav: push
Status: active

- Trigger: `save-label` tap on the All-set? step
- Condition: mood is set (energy and stress may be empty)
- Data: the entry written to the App Group store, `entry.first`
- Way back: `back` pops to SCR-04 with the entry still saved

#### FL-01.E10 · First save fails
From: SCR-04
To: SCR-05
Nav: push
Status: active

- Trigger: `save-label` tap
- Condition: the store write throws
- Data: the entry kept in memory; the screen opens in its Not-saved state
- Way back: `Try again` rewrites; `Back to check-in` pops to SCR-04

#### FL-01.E11 · Leave the receipt
From: SCR-05
To: SCR-06
Nav: push
Status: active

- Trigger: `continue-label` tap or `Skip the rest`
- Condition: always
- Data: none
- Way back: `back` pops to SCR-05

#### FL-01.E12 · Set the reminder
From: SCR-06
To: SCR-29
Nav: push
Status: active

- Trigger: `commit-label` tap, then the system alert; then "Continue" (allowed) or "Continue anyway" (denied)
- Condition: the time is chosen
- Data: `profile.reminder` = the chosen time; the notification scheduled when allowed
- Way back: `back` pops to SCR-06

#### FL-01.E13 · Decline the reminder
From: SCR-06
To: SCR-29
Nav: push
Status: active

- Trigger: `not-now-label` tap
- Condition: always
- Data: `profile.reminder` = 21:00, no permission requested
- Way back: `back` pops to SCR-06

#### FL-01.E14 · Finish the reset
From: SCR-07
To: SCR-08
Nav: push
Status: active

- Trigger: `continue-label` tap
- Condition: the session ended or never started
- Data: `profile.reset` and the optional after-value
- Way back: `back` pops to SCR-07

#### FL-01.E15 · Skip the reset
From: SCR-07
To: SCR-08
Nav: push
Status: active

- Trigger: `skip-label` tap
- Condition: always
- Data: `profile.reset = Breathe`
- Way back: `back` pops to SCR-07

#### FL-01.E16 · Enter Today
From: SCR-08
To: SCR-09
Nav: replace
Status: active

- Trigger: `today-label` tap
- Condition: always
- Data: `onboarding.completed = true`; the tab state reset to Today
- Way back: no way back: onboarding is done

#### FL-01.E17 · See the plans
From: SCR-08
To: SCR-19
Nav: fullScreenCover
Status: active

- Trigger: `plans-label` tap
- Condition: always
- Data: the source = onboarding
- Way back: `Continue free` dismisses back to SCR-08

#### FL-01.E18 · Widgets, then the watch
From: SCR-29
To: SCR-30
Nav: push
Status: active

- Trigger: `continue-label` tap
- Condition: an Apple Watch is paired with the iPhone (the WatchConnectivity session is activated and `isPaired`)
- Data: none
- Way back: `back` pops to SCR-29

#### FL-01.E19 · Widgets, no watch
From: SCR-29
To: SCR-07
Nav: push
Status: active

- Trigger: `continue-label` tap
- Condition: no Apple Watch is paired
- Data: none
- Way back: `back` from the pick step pops to SCR-29

#### FL-01.E20 · Watch to the reset
From: SCR-30
To: SCR-07
Nav: push
Status: active

- Trigger: `continue-label` tap
- Condition: always (the step exists only with a paired watch)
- Data: none
- Way back: `back` from the pick step pops to SCR-30


### FL-02 · Daily check-in
Trace: F-01
Status: active

One tap from Today to a saved entry, including the mood-only entry and the abandoned draft.

Failures that leave the user on the same screen are states, not edges: a failed save keeps the sheet open with its answers and offers `Try again` (SCR-10, `FBK-08`-style banner), and a failed first save in onboarding opens SCR-05 in its Not-saved state (FL-01.E10).

#### FL-02.E01 · Open the check-in
From: SCR-09
To: SCR-10
Nav: sheet
Status: active

- Trigger: `checkin-label` tap
- Condition: always
- Data: the caller, today's date, the mood question ready
- Way back: the sheet dismisses back to SCR-09

#### FL-02.E02 · Save from the mood step
From: SCR-10
To: SCR-09
Nav: dismiss
Status: active

- Trigger: `save-label` tap
- Condition: mood is set, energy and stress empty
- Data: the entry written to the store; the day's mean and word recomputed
- Way back: the caller is now updated; a success toast reads "Steady · saved"

#### FL-02.E03 · Save with the scales
From: SCR-10
To: SCR-09
Nav: dismiss
Status: active

- Trigger: `save-label` tap on any step
- Condition: mood is set
- Data: the entry with mood, energy, stress, tags and note
- Way back: the same toast, plus a badge toast when a milestone is crossed

#### FL-02.E04 · Close with a draft
From: SCR-10
To: SCR-09
Nav: dismiss
Status: active

- Trigger: the sheet's close control
- Condition: answers exist but nothing was saved
- Data: the draft kept for this session only
- Way back: reopening in the same session restores it; the next launch discards it

#### FL-02.E05 · Open today's entries
From: SCR-09
To: SCR-17
Nav: push
Status: active

- Trigger: `day-mark` tap
- Condition: today has at least one entry
- Data: the day
- Way back: `back` pops to SCR-09

#### FL-02.E06 · Reminder notification
From: ENTRY:notification
To: SCR-09
Nav: replace
Status: active

- Trigger: the daily reminder fires and is tapped
- Condition: notifications are allowed
- Data: today's date; the check-in not opened automatically
- Way back: SCR-09 is the root; no back

#### FL-02.E07 · Longer note from Today
From: SCR-09
To: SCR-11
Nav: sheet
Status: active

- Trigger: the note action
- Condition: always
- Data: today's date
- Way back: the sheet dismisses back to SCR-09


### FL-03 · Read the record
Trace: F-02, F-16, F-19
Status: active

The month and the year as a field of colours, a day opened from it, and the recap and share that come out of it.

#### FL-03.E01 · Open History
From: SCR-09
To: SCR-12
Nav: tab
Status: active

- Trigger: `History` tab tap
- Condition: always
- Data: the last range used (month)
- Way back: the `Today` tab returns to SCR-09

#### FL-03.E02 · Open a day
From: SCR-12
To: SCR-17
Nav: push
Status: active

- Trigger: `day-cell` tap
- Condition: the day has an entry
- Data: the day and its entries
- Way back: `back` pops to SCR-12

#### FL-03.E03 · Read the recap
From: SCR-12
To: SCR-20
Nav: push
Status: active

- Trigger: the `See the October recap ›` link
- Condition: the period has ended
- Data: the month
- Way back: `back` pops to SCR-12

#### FL-03.E04 · Back from the recap
From: SCR-20
To: SCR-12
Nav: pop
Status: active

- Trigger: the system back control
- Condition: always
- Data: none
- Way back: —

#### FL-03.E05 · Change the goal
From: SCR-12
To: SCR-18
Nav: push
Status: active

- Trigger: `goal-count` tap
- Condition: always
- Data: the goal row focused
- Way back: `back` pops to SCR-12 with the new target

#### FL-03.E06 · Open a day by link
From: ENTRY:deeplink
To: SCR-17
Nav: replace
Status: active

- Trigger: `moodtracker://day/YYYY-MM-DD`
- Condition: the day exists
- Data: the day; the app builds a single-screen stack over SCR-12
- Way back: the back control returns to SCR-12

### FL-04 · Insight and comparison
Trace: F-05, F-03, F-17
Status: active

One score, one comparison and the tags that lift the days; the paid ranges are reached from here.

#### FL-04.E01 · Open the week
From: SCR-09
To: SCR-14
Nav: push
Status: active

- Trigger: `week-link` tap
- Condition: the week has at least one entry
- Data: the current week
- Way back: `back` pops to SCR-09

#### FL-04.E02 · Compare periods
From: SCR-14
To: SCR-13
Nav: push
Status: active

- Trigger: a comparison line tap
- Condition: always
- Data: the metric and the period under the finger
- Way back: `back` pops to SCR-14

#### FL-04.E03 · Days behind a tag
From: SCR-14
To: SCR-12
Nav: push
Status: active

- Trigger: `tag-row` tap
- Condition: the tag has at least 3 days
- Data: the tag, highlighted in the field
- Way back: `back` pops to SCR-14

#### FL-04.E04 · Check in from a threshold
From: SCR-14
To: SCR-10
Nav: sheet
Status: active

- Trigger: the threshold action
- Condition: the period has too few days
- Data: today's date
- Way back: the sheet dismisses back to SCR-14

#### FL-04.E05 · Unlock a paid range
From: SCR-13
To: SCR-19
Nav: fullScreenCover
Status: active

- Trigger: the locked 90-day bar tap
- Condition: the user is on Free
- Data: the source = a locked range
- Way back: `Continue free` dismisses back to SCR-13

#### FL-04.E06 · Milestone line
From: SCR-14
To: SCR-16
Nav: push
Status: active

- Trigger: a milestone line tap
- Condition: a badge was earned in the period
- Data: the badge focused
- Way back: `back` pops to SCR-14

#### FL-04.E07 · Back from Compare
From: SCR-13
To: SCR-14
Nav: pop
Status: active

- Trigger: the system back control
- Condition: always
- Data: none
- Way back: —


### FL-05 · Reset and relief
Trace: F-04, F-12
Status: active

A reset matched to the state, run on the phone with a Live Activity, and picked up again from the Lock Screen.

#### FL-05.E01 · Reset offered after a save
From: SCR-09
To: SCR-15
Nav: push
Status: active

- Trigger: `reset-offer` tap
- Condition: the last save was Tense or Overloaded
- Data: the matched reset
- Way back: `back` pops to SCR-09

#### FL-05.E02 · Tools tab
From: SCR-09
To: SCR-15
Nav: tab
Status: active

- Trigger: `Tools` tab tap
- Condition: always
- Data: the last reset used
- Way back: the `Today` tab returns to SCR-09

#### FL-05.E03 · Pick the session up
From: SCR-25
To: SCR-15
Nav: open-app
Status: active

- Trigger: the banner tap on the Lock Screen
- Condition: a session is running
- Data: the session id
- Way back: the app opens at the running session

#### FL-05.E04 · After the session
From: SCR-15
To: SCR-09
Nav: pop
Status: active

- Trigger: `Done — skip it` or the after-value saved
- Condition: the session ended
- Data: the after-value, when given
- Way back: `back` pops to SCR-09

#### FL-05.E05 · Watch session hand-off
From: SCR-22
To: SCR-15
Nav: open-app
Status: active

- Trigger: the after-question is deferred to the phone
- Condition: the wrist session ended
- Data: the session id; the after-value still empty
- Way back: the app opens at the result step


### FL-06 · Badges
Trace: F-06
Status: active

Earned milestones are read as a set, and a single badge opens its own sheet.

#### FL-06.E01 · Open Badges
From: SCR-09
To: SCR-16
Nav: push
Status: active

- Trigger: the avatar tap
- Condition: always
- Data: the earned set and the next one
- Way back: `back` pops to SCR-09

#### FL-06.E02 · Back from Badges
From: SCR-16
To: SCR-09
Nav: pop
Status: active

- Trigger: the system back control
- Condition: always
- Data: none
- Way back: —

#### FL-06.E03 · New badge toast
From: SCR-09
To: SCR-16
Nav: push
Status: active

- Trigger: `See` on the badge toast
- Condition: a badge was just earned
- Data: the badge id
- Way back: `back` pops to SCR-09


### FL-07 · Longer writing
Trace: F-10, F-23
Status: active

The journal editor writes a longer entry with a prompt, one photo and dictation; the audio is always discarded.

#### FL-07.E01 · From a day
From: SCR-17
To: SCR-11
Nav: sheet
Status: active

- Trigger: the add-note action
- Condition: always
- Data: the day and its prompt
- Way back: the sheet dismisses back to SCR-17

#### FL-07.E02 · From Today
From: SCR-09
To: SCR-11
Nav: sheet
Status: active

- Trigger: the note action
- Condition: always
- Data: today
- Way back: the sheet dismisses back to SCR-09

#### FL-07.E03 · Save the entry
From: SCR-11
To: SCR-17
Nav: dismiss
Status: active

- Trigger: `save-label` tap
- Condition: the page has text or a photo
- Data: the entry written to the store
- Way back: SCR-17 shows it as part of the day

#### FL-07.E04 · Close with text
From: SCR-11
To: SCR-09
Nav: dismiss
Status: active

- Trigger: the close control
- Condition: text exists
- Data: the draft kept only if `Keep draft` is chosen
- Way back: `Discard` throws it away

#### FL-07.E05 · Shared into the journal
From: SCR-27
To: SCR-17
Nav: open-app
Status: active

- Trigger: the extension's `save-label` tap
- Condition: the host passed text, a link or one photo
- Data: the note written to today's entry in the App Group
- Way back: the app opens on SCR-17 with the entry visible


### FL-08 · Settings, plan and data
Trace: F-07, F-08, F-09, F-21
Status: active

Reminders, the goal, habits, export, deletion and the plan all live behind the gear.

#### FL-08.E01 · Open Settings
From: SCR-09
To: SCR-18
Nav: push
Status: active

- Trigger: the gear tap
- Condition: always
- Data: none
- Way back: `back` pops to SCR-09

#### FL-08.E02 · Back from Settings
From: SCR-18
To: SCR-09
Nav: pop
Status: active

- Trigger: the system back control
- Condition: always
- Data: none
- Way back: —

#### FL-08.E03 · Open the plan
From: SCR-18
To: SCR-19
Nav: fullScreenCover
Status: active

- Trigger: the plan row tap
- Condition: always
- Data: the source = Settings
- Way back: `Continue free` dismisses back to SCR-18

#### FL-08.E04 · Export on Free
From: SCR-18
To: SCR-19
Nav: fullScreenCover
Status: active

- Trigger: the export row tap
- Condition: the user is on Free
- Data: the source = export
- Way back: after purchase the export resumes; `Continue free` dismisses

#### FL-08.E05 · Purchase done
From: SCR-19
To: SCR-18
Nav: dismiss
Status: active

- Trigger: `Start the 7-day trial` or `Unlock once`
- Condition: StoreKit returns a transaction
- Data: the entitlement written; the plan row now reads Plus
- Way back: the receipt's `Great` closes the receipt and stays on the paywall in its Plus active state (FR-120, FR-211); the user then dismisses it to the caller. Exception: when the paywall was opened from the export gate (FL-08.E04, source = export), `Great` returns to the caller and the export resumes (FR-113.AC2)

#### FL-08.E06 · Purchase cancelled
From: SCR-19
To: SCR-18
Nav: dismiss
Status: active

- Trigger: the close control
- Condition: always
- Data: nothing written
- Way back: the caller is unchanged

#### FL-08.E07 · Reminder row
From: SCR-18
To: SCR-06
Nav: push
Status: active

- Trigger: the reminder row tap
- Condition: always
- Data: the current time
- Way back: `back` pops to SCR-18; the row reflects the change


### FL-09 · Cross-surface entries
Trace: F-11, F-12, F-14, F-20
Status: active

The wrist, the widgets, the Live Activity, Siri and the share sheet each start somewhere outside the app and hand over to it.

#### FL-09.E01 · Watch launch
From: ENTRY:watch-launch
To: SCR-21
Nav: replace
Status: active

- Trigger: the watch app or the complication opens
- Condition: watchOS 11
- Data: the last reading from the shared store
- Way back: the Digital Crown pages to SCR-22

#### FL-09.E02 · Watch breathe
From: SCR-21
To: SCR-22
Nav: push
Status: active

- Trigger: the stress offer on the glance
- Condition: a stress reading exists
- Data: the session length
- Way back: `back` pages to SCR-21

#### FL-09.E03 · Watch hand-off for a note
From: SCR-21
To: SCR-10
Nav: open-app
Status: active

- Trigger: the note, tag or photo action, offered as Handoff ("Continue on iPhone"); the watch cannot open the phone app by itself
- Condition: always
- Data: the values already given on the wrist
- Way back: when the user continues on the iPhone, the phone opens the check-in with those values filled

#### FL-09.E04 · Siri or Shortcut
From: ENTRY:shortcut
To: SCR-26
Nav: replace
Status: active

- Trigger: `Log my mood in DUOMOOD` (every App Shortcut phrase contains the app name) or a Shortcut runs
- Condition: the intent is configured
- Data: the spoken words
- Way back: the intent completes in place or hands off

#### FL-09.E05 · Intent hands off
From: SCR-26
To: SCR-10
Nav: open-app
Status: active

- Trigger: `Open for a full check-in`
- Condition: the intent has a partial entry
- Data: the mood, energy and stress already given
- Way back: the phone opens SCR-10 with those answers filled

#### FL-09.E06 · Share extension
From: ENTRY:extension
To: SCR-27
Nav: replace
Status: active

- Trigger: another app shares text, a link or a photo
- Condition: the host passes supported content
- Data: the shared payload
- Way back: the extension saves and dismisses, or hands off

#### FL-09.E07 · Check-in widget
From: SCR-23
To: SCR-10
Nav: open-app
Status: active

- Trigger: the reading, a face or the accessory tap
- Condition: always
- Data: the widget's date
- Way back: the phone opens the check-in with the mood question ready

#### FL-09.E08 · Pixels widget, empty day
From: SCR-24
To: SCR-10
Nav: open-app
Status: active

- Trigger: an empty day cell or the accessory tap
- Condition: the day has no entry
- Data: today's date
- Way back: the phone opens the check-in

#### FL-09.E09 · Pixels widget, recorded day
From: SCR-24
To: SCR-17
Nav: open-app
Status: active

- Trigger: a recorded day cell tap
- Condition: the day has an entry
- Data: that day
- Way back: the phone opens the day

#### FL-09.E10 · Live Activity banner
From: SCR-25
To: SCR-15
Nav: open-app
Status: active

- Trigger: the Lock Screen banner tap
- Condition: a session is running
- Data: the session id
- Way back: the phone opens at the running session


## 4. Overall map

```mermaid
flowchart LR
  subgraph phone[iPhone]
    S00["SCR-00 Splash"] --> S01["SCR-01 Welcome"]
    S01 --> S02["SCR-02 Goal"] --> S03["SCR-03 Context"] --> S04["SCR-04 Check-in"] --> S05["SCR-05 Receipt"]
    S05 --> S06["SCR-06 Reminder"] --> S29["SCR-29 Widgets"] --> S30["SCR-30 Apple Watch"] --> S07["SCR-07 Reset"] --> S08["SCR-08 Free & paid"] --> S09["SCR-09 Today"]
    S29 -- no paired watch --> S07
    S09 --> S10["SCR-10 Check-in sheet"]
    S09 --> S12["SCR-12 History"] --> S17["SCR-17 Day"] --> S11["SCR-11 Journal"]
    S12 --> S20["SCR-20 Recap"]
    S09 --> S14["SCR-14 Insight"] --> S13["SCR-13 Compare"]
    S09 --> S15["SCR-15 Tools"]
    S09 --> S16["SCR-16 Badges"]
    S09 --> S18["SCR-18 Settings"]
    S08 --> S19["SCR-19 Paywall"]
    S13 --> S19
    S18 --> S19
  end
  subgraph wrist[watch]
    W21["SCR-21 Watch check-in"] --> W22["SCR-22 Watch breathe"]
  end
  subgraph surfaces[widgets and extensions]
    G23["SCR-23 Check-in widget"]
    G24["SCR-24 Pixels widget"]
    G25["SCR-25 Live Activity"]
    X26["SCR-26 Check-in intent"]
    X27["SCR-27 Share to journal"]
  end
  W21 -. open-app .-> S10
  W22 -. open-app .-> S15
  G23 -. open-app .-> S10
  G24 -. open-app .-> S10
  G24 -. open-app .-> S17
  G25 -. open-app .-> S15
  X26 -. open-app .-> S10
  X27 -. open-app .-> S17
```


## Self-check

- ✅ Every entry point the PRD/NFR mentions has an ENTRY edge: first-launch, launch, notification, deeplink, watch-launch, shortcut, extension
- ✅ Navigation structure settled for every declared surface (iPhone tabs, watch stack, widgets, two extensions), with reasons
- ✅ Every flow traces to F; every edge has From, To, Nav, trigger, condition, data and way back
- ✅ Every cross-surface edge uses `Nav: open-app` and names its payload and the stack built on arrival
- ✅ Every widget/extension screen appears in an edge and states how it ends; every watch screen is reachable from `ENTRY:watch-launch`
- ✅ Every sheet and full-screen cover has a `dismiss` edge or another way out
- ✅ Cancel and failure paths exist: first save fails (edge to the Not-saved receipt), purchase cancelled, plans can't load and a failed check-in save are in-place states with their own way out, draft kept, deletion confirmed
- ✅ Mermaid diagrams match the defined edges
- ✅ Scan reports no unreachable screen and no dead end

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft: 7 entry points, 3 tabs, 9 flows and their edges, including the five cross-surface hand-offs | FL-01…FL-09 |
| 0.2 | 2026-10-23 | CR-15: after a purchase "Great" stays on the paywall (back to the caller only from the export gate); the watch hand-off is Handoff; the Siri phrase carries the app name | FL-08.E05, FL-09.E03, FL-09.E04 |
| 0.3 | 2026-10-27 | CR-63: the reminder step leads to SCR-29 Widgets; SCR-29 leads to SCR-30 Apple Watch when a watch is paired, otherwise to SCR-07; SCR-30 leads to SCR-07; ten onboarding screens | FL-01, FL-01.E12, FL-01.E13, FL-01.E18, FL-01.E19, FL-01.E20 |
