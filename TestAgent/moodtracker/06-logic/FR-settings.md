---
spec: 06-logic/FR-settings
version: 0.13
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-27
---

# FR · Settings, plan and data

Group scope: the reminder (SCR-18.B01), the weekly goal (SCR-18.B02), the care habits (SCR-18.B03), the data group (SCR-18.B04) and privacy, plan and help (SCR-18.B05), plus the paywall reached from the plan row and the export row (SCR-19.B01…B04). Edges: FL-08.E03 (open the plan), FL-08.E04 (export on Free), FL-08.E05 (purchase done), FL-08.E06 (purchase cancelled), FL-08.E07 (reminder row).

## Requirements

### FR-106 · A reminder time is saved and its next occurrence printed
Trace: SCR-18.B01, FL-08.E07
Status: active

WHEN the user picks a reminder time or turns the reminder off THE SYSTEM SHALL save that choice and print the resulting next occurrence on the reminder row.

#### FR-106.AC1 · A time is chosen
Status: active

- Given the reminder is off or set to another time
- When the user picks 21:00 and returns to Settings
- Then the row reads "Daily reminder", "Time" and "21:00", with "Next: today at 21:00" under it, and after 21:00 has passed the line reads tomorrow's occurrence at the same time

#### FR-106.AC2 · The reminder is turned off
Status: active

- Given the reminder is set to 21:00
- When the user turns the reminder off
- Then no notification is scheduled, and the row still prints "21:00" so the chosen time is visible

#### FR-106.AC3 · The change survives a relaunch
Status: active

- Given the reminder was changed to 21:00
- When the app is closed and opened again
- Then the row still reads "21:00" and "Next: today at 21:00"

### FR-107 · Reminders blocked by the system permission are stated, with the way to fix them
Trace: SCR-18.B01
Status: active

WHILE the notification permission for DUOMOOD is denied THE SYSTEM SHALL show a banner above every group saying "Reminders are off" over "Notifications are turned off for DUOMOOD in iOS Settings." with an "Open" action that goes to the iOS Settings page for DUOMOOD.

#### FR-107.AC1 · The banner states the state
Status: active

- Given the reminder is set to 21:00 and notifications are denied in iOS Settings
- When Settings opens
- Then the banner reads exactly "Reminders are off" and "Notifications are turned off for DUOMOOD in iOS Settings." and the reminder row still prints "21:00"

#### FR-107.AC2 · Open leaves the app
Status: active

- Given the banner is shown
- When the user taps "Open"
- Then the iOS Settings page for DUOMOOD is shown, and returning to the app with the permission granted removes the banner without any change to the reminder time

### FR-108 · The weekly goal is one of five targets and shows the week's count
Trace: SCR-18.B02
Status: active

WHEN the user chooses one of the targets 3, 4, 5, 6 or 7 THE SYSTEM SHALL save it as the weekly goal and print "Days a week" with the current week's count on the goal row.

#### FR-108.AC1 · A target is chosen
Status: active

- Given the goal is 5 and 4 days are checked in this week
- When the user taps "7" in the "Days a week" row
- Then "7" is the only target drawn in the accent and the row reads "This week 4 of 7" instead of "This week 4 of 5"

#### FR-108.AC2 · The choice reaches the record screen at once
Status: active

- Given the user changes the target from 3 to 5
- When the user returns to SCR-12
- Then the goal shown there is the new target, with no further confirmation step

#### FR-108.AC3 · The count follows the check-ins
Status: active

- Given the goal is 4 and three days are checked in this week
- When the user saves a check-in on a fourth distinct day of the same week
- Then the goal row reads "This week 4 of 4" and adds no more than one day per calendar day

### FR-109 · No goal hides the goal everywhere
Trace: SCR-18.B02
Status: active

WHEN the user chooses "None" for the weekly goal THE SYSTEM SHALL store no target and stop showing a goal target or a week's count anywhere in the app.

#### FR-109.AC1 · None is chosen
Status: active

- Given the goal is 5
- When the user taps "None"
- Then "None" is the only choice drawn in the accent and no target or count line remains on the row

#### FR-109.AC2 · No goal is left elsewhere
Status: active

- Given no goal is set
- When the user opens SCR-12 and SCR-09
- Then neither screen shows a goal target or a week's count, and the previously chosen target of 5 is not restored

### FR-110 · A habit is added, and never a sixth
Trace: SCR-18.B03
Status: active

WHEN the user adds a habit through "Add a habit" THE SYSTEM SHALL create it with a name and refuse the addition once five habits already exist.

#### FR-110.AC1 · A habit is added
Status: active

- Given four habits exist
- When the user adds a habit named "Water"
- Then a row for "Water" appears in CARE HABITS with the line "Shown on Today" and nothing is truncated on the row's value line

#### FR-110.AC2 · The sixth is refused
Status: active

- Given five habits exist
- When the user reaches the "Add a habit" row
- Then the row states "Up to five" and offers no way to create a sixth habit, and the habit count stays at 5

#### FR-110.AC3 · The limit is stated before it is hit
Status: active

- Given any number of habits up to four
- When the CARE HABITS group is read
- Then the add row prints "Up to five" under "Add a habit"

### FR-111 · A habit is shown on Today or hidden from it
Trace: SCR-18.B03
Status: active

WHEN the user changes where a habit lives THE SYSTEM SHALL add or remove that habit on Today and print the new place on the habit's row.

#### FR-111.AC1 · Shown on Today
Status: active

- Given "Walk" is hidden from Today
- When the user chooses to show it on Today
- Then the row reads "Shown on Today" followed by its count ("Shown on Today · done 3 days this week") and "Walk" is tappable on SCR-09 the same day

#### FR-111.AC2 · Hidden from Today
Status: active

- Given "Walk" is shown on Today
- When the user hides it
- Then the row reads "Hidden from Today" with no count, and "Walk" no longer appears on SCR-09

#### FR-111.AC3 · Hiding keeps the ticks
Status: active

- Given "Walk" was done on three days this week
- When the user hides it and shows it again
- Then the row reads "Shown on Today · done 3 days this week" again

### FR-112 · Removing a habit asks once and is undoable
Trace: SCR-18.B03
Status: active

WHEN the user removes a habit THE SYSTEM SHALL ask once, then remove it from the list and from Today, and offer an "Undo" that puts the habit back in its former place.

#### FR-112.AC1 · One question, then the toast
Status: active

- Given "Water" is shown on Today
- When the user confirms the single removal question
- Then "Water" is gone from the group and from Today, and a toast reads "Water removed from Today" over "Its past ticks stay in your days" with "Undo"

#### FR-112.AC2 · Undo restores the habit
Status: active

- Given the removal toast is still on screen
- When the user taps "Undo"
- Then "Water" returns to its previous position in the group with its previous place on Today and its "done 3 days this week" count

#### FR-112.AC3 · Past ticks are untouched
Status: active

- Given "Water" was ticked on three past days
- When the habit is removed and the toast fades
- Then the three days still hold their ticks, and re-adding a habit named "Water" does not inherit them

### FR-113 · Export needs Plus, and a Free user is sent to the plans
Trace: SCR-18.B04, FL-08.E04
Status: active

WHEN the user taps "Export all entries" THE SYSTEM SHALL export every entry as one file through the system sheet when Plus is active, and open SCR-19 instead when the user is on Free.

#### FR-113.AC1 · The row states the tier and the format
Status: active

- Given the user is on Free and has 48 entries
- When the YOUR DATA group is read
- Then the export row prints "Export all entries" with "CSV and PDF · part of Plus" under it and the value "Plus ›", while a Plus user's row carries no "Plus ›" value; the row is currently hidden (CR-64, temporary), so the group shows only the delete row

#### FR-113.AC2 · A Free tap opens the plans and the export resumes after purchase
Status: active

- Given the user is on Free with 48 entries
- When the user taps the export row, then buys on SCR-19
- Then SCR-19 opens as a full-screen cover with "Continue free" to go back, and once the entitlement is granted the export for the 48 entries runs without a second tap

#### FR-113.AC3 · Progress, and a failure that loses nothing
Status: active

- Given a Plus user taps export
- When the file is being written
- Then the row shows "Exporting…" over "Writing 48 entries…" and cannot be tapped again; if writing fails the toast reads "Export failed" over "Storage is full · nothing lost" with "Retry", and the record is unchanged (CR-64: the count, the range and the last-export line are no longer printed)

### FR-114 · Deleting everything names what is lost and asks once
Trace: SCR-18.B04
Status: active

WHEN the user taps "Delete everything" THE SYSTEM SHALL open a confirm naming the entry count and the date range, and erase every entry, note and photo only on that confirm.

#### FR-114.AC1 · The confirm names the loss
Status: active

- Given the record holds 48 entries from 3 Sep 2026 to 22 Oct 2026
- When the user taps "Delete everything"
- Then the sheet reads "Delete everything?" over "Every entry, note and photo will be erased from this iPhone. This can’t be undone." with the line "48 entries · 3 Sep – 22 Oct 2026" and the actions "Delete everything" and "Cancel"

#### FR-114.AC2 · Cancel changes nothing
Status: active

- Given the confirm is open
- When the user taps "Cancel"
- Then the sheet closes and the record still holds 48 entries with the range unchanged

#### FR-114.AC3 · Confirm empties the record
Status: active

- Given the confirm is open on a record of 48 entries
- When the user taps "Delete everything" in the sheet
- Then no entry, note or photo remains, the delete row is disabled and no footnote is shown, and the reminder, the goal and the habits are kept

### FR-115 · Settings states where the record lives
Trace: SCR-18.B05
Status: active

WHEN Settings opens THE SYSTEM SHALL show one card above every group saying "Stays on this iPhone" over "No account, no cloud. Every entry, note and photo is stored on your device." (CR-64: no row offers the intro replay).

#### FR-115.AC1 · The card is outside the groups
Status: active

- Given the screen is scrolled to the top
- When Settings opens
- Then the card appears above "Reminder" and is not part of any group, and no group repeats the sentence

#### FR-115.AC2 · The claim holds on Free and on Plus
Status: active

- Given the user is on Plus with 48 entries
- When Settings opens
- Then the same card is shown, and no group asks for an account, a sign-in or a cloud consent

#### FR-115.AC3 · The intro replays without the questions
Status: active

- Given the user finished onboarding with a stored goal and context
- When the replay route is presented (no Settings row offers it since CR-64) and the explanation ends
- Then the explanation steps are shown again, no goal or context question is asked, and the stored goal and context are unchanged
- And the replay carries its own actions — "Continue" to the second page, "Done" to close, a ✕ closing from either page — never "Start my first check-in", "Not now", "Go to Today" or "See plans" (CR-25)
- And every first-visit tip is unseen again from the tap, without relaunching the app (CR-25, CR-62)

### FR-116 · The plan row prints the current plan and opens the plans
Trace: SCR-18.B05, FL-08.E03
Status: active

WHEN the user taps the "Plan" row THE SYSTEM SHALL open SCR-19 as a full-screen cover, and the row SHALL print the active plan as a word with its note beside it.

#### FR-116.AC1 · Free is stated
Status: active

- Given the user is on Free
- When the PLAN & HELP group is read
- Then the row prints "Plan" with the value "Free" and no note (CR-64)

#### FR-116.AC2 · Plus is stated
Status: active

- Given the user is on the monthly plan
- When the group is read
- Then the value reads "Plus" with the note "Monthly · renews 29 Nov"

#### FR-116.AC3 · The cover comes back to Settings
Status: active

- Given the plan row is tapped
- When the user taps "Continue free" on SCR-19
- Then the cover dismisses back to SCR-18 with the plan row unchanged

#### FR-116.AC4 · A yearly owner's row
Status: active

- Given the yearly plan is active and renews on 29 Oct
- When Settings opens
- Then the plan row reads value "Plus" with the note "Yearly · renews 29 Oct" (CR-52)

### FR-117 · Both plans are priced on their rows and Monthly is pre-selected
Trace: SCR-19.B01
Status: active

WHEN SCR-19 opens THE SYSTEM SHALL show the two plans — Monthly and Yearly — each with its price, its period and what it adds, with Monthly chosen.

#### FR-117.AC1 · Monthly row
Status: active

- Given the paywall opens on Free
- When the plans are read
- Then the Monthly row reads "Monthly", "$3.99 / month" and "7-day trial" and carries the check (CR-64)

#### FR-117.AC2 · Yearly row
Status: active

- Given the paywall opens on Free
- When the plan rows are read
- Then the Yearly row reads "Yearly", "$19.99 / year · ≈ $1.67/month" and "Best value" (CR-52)

#### FR-117.AC3 · Monthly chosen
Status: active

- Given the paywall opens on Free
- When the plans are read
- Then the Monthly row carries the check, the line under the rows reads "Free for 7 days, then $3.99/month. Cancel anytime." and the commit reads "Start the 7-day trial" (CR-64)

### FR-118 · What stays free and what Plus adds are stated together
Trace: SCR-19.B02
Status: active

WHEN SCR-19 opens THE SYSTEM SHALL state under "More from your record" that the check-in and the month stay free, then name the additions (CR-70).

#### FR-118.AC1 · The free line comes first
Status: active

- Given the paywall is opened from Settings
- When the section is read
- Then the first line is "Check-in and month stay free" and it precedes every addition

#### FR-118.AC2 · The additions, year first
Status: active

- Given the paywall is opened from Settings
- When the section under "More from your record" is read
- Then it lists "Unlock every Plus feature", "Your year of colours", "Share your month and year as an image", "Comparisons over 90 days and a year", "A recap of every month" and "Charts and AI reads for mood, energy and stress" in that order; "Unlock every Plus feature" always comes first, and the line of the source that opened the paywall (year, share, comparisons, recap, analysis) follows it; export and reset tools are not listed, and opened from Export the list keeps the default order (CR-70, CR-72)

### FR-119 · The terms of the chosen plan are printed before the commit
Trace: SCR-19.B03, SCR-19.B04
Status: active

WHILE a plan is chosen THE SYSTEM SHALL print that plan's price, its renewal or its end, and how to stop it, and the commit SHALL carry that plan's label.

#### FR-119.AC1 · Monthly chosen
Status: active

- Given the paywall is open with nothing chosen
- When the user taps the Monthly row
- Then the line reads "Free until 29 Oct 2026, then $3.99 every month. Cancel any time in iOS Settings › Subscriptions." with a "Terms" link, and the commit reads "Start the 7-day trial"

#### FR-119.AC2 · Yearly chosen
Status: active

- Given the paywall is open with nothing chosen
- When the user taps the Yearly row
- Then the line reads "$19.99/year from today. Cancel anytime." with a "Terms" link, and the commit reads "Subscribe for $19.99 / year" (CR-52)

#### FR-119.AC3 · Plus already active
Status: active

- Given the monthly plan is active
- When the paywall is opened
- Then the header reads "You’re on Plus", the Monthly row is "Active" with "$3.99/mo · renews 29 Nov", the Yearly row offers "Switch", the line reads "Renews 29 Nov 2026 at $3.99. Cancel any time in iOS Settings › Subscriptions — your record stays free." and the commit reads "Manage subscription"

#### FR-119.AC4 · Monthly without an introductory offer
Status: active

- Given the user is not eligible for the introductory offer
- When the Monthly row is chosen
- Then the line reads "$3.99 every month from today. Cancel any time in iOS Settings › Subscriptions." and the commit reads "Subscribe for $3.99" (CR-24)

#### FR-119.AC5 · A yearly purchase is confirmed like a monthly one
Status: active

- Given the Yearly row is chosen
- When the purchase is confirmed
- Then the receipt reads "You’re on Plus" with the action "Manage subscription", and a trial line "Free until 3 Nov 2026 · then $19.99/year" is drawn only when an introductory offer was taken (CR-52)

### FR-120 · A purchase attempt always ends in a stated outcome
Trace: SCR-19.B04, FL-08.E05, FL-08.E06
Status: active

WHEN a purchase attempt ends THE SYSTEM SHALL state the outcome — confirmed, failed or cancelled — and SHALL charge nothing unless a transaction was confirmed.

#### FR-120.AC1 · Confirmed
Status: active

- Given the paywall is open with the Monthly plan chosen
- When the user taps "Start the 7-day trial" and a transaction is confirmed
- Then the sheet reads "Trial started" over "Plus is on. Your record, check-in and colours stay exactly as they are." with the line "Free until 29 Oct · then $3.99/mo", and "Great" closes it to the Plus active paywall with the plan row on SCR-18 reading "Plus"

#### FR-120.AC2 · Failed
Status: active

- Given the paywall is open with the Monthly plan chosen
- When StoreKit returns a failure
- Then the sheet reads "Purchase didn’t go through" over "You weren’t charged — try again." with "Retry", and no entitlement is written

#### FR-120.AC3 · Cancelled or restored
Status: active

- Given the paywall is open with a plan chosen
- When the purchase is dismissed, or "Restore purchase" is tapped
- Then a dismissal charges nothing and leaves the caller unchanged, and a restore that finds an earlier purchase shows the Plus active state with "Manage subscription" and "You’re on Plus"

### FR-271 · The paywall leads with what the user just tapped
Trace: SCR-19.B01, FL-08.E01
Status: active

WHEN the paywall opens from a locked feature THE SYSTEM SHALL title it after that feature, put the matching addition first in Semibold, and, when the yearly price is known, print it with its share per month.

#### FR-271.AC1 · Title and first addition by source
Status: active

- Given a Free user taps a blurred chart or AI read
- When the paywall opens
- Then the title reads "See what moves your mood" and "Charts and AI reads for mood, energy and stress" is the first addition; from Compare the title reads "Compare every period", from Recap "Your month, in full", from export "Keep your record safe", from more resets "More ways to reset", and from Settings or onboarding "More from your record" with the usual order

#### FR-271.AC2 · Yearly priced per month
Status: active

- Given Yearly is $19.99
- When the plan rows are drawn
- Then the Yearly row reads "$19.99 / year · ≈ $1.67/month" (CR-52)

### FR-272 · No upsell right after a heavy moment
Trace: SCR-19, FL-08
Status: active

IF the latest check-in was Heavy or Unsettled less than 10 minutes ago, or a support card is on screen, THE SYSTEM SHALL not show any offer, toast or paywall on its own; a paywall the user opens by tapping still opens.

#### FR-272.AC1 · Quiet after a heavy check-in
Status: active

- Given the user saved a Heavy check-in 4 minutes ago
- When a rule would show the free-week offer
- Then nothing is shown, and the rule may fire again after 10 minutes

#### FR-272.AC2 · A tap still opens
Status: active

- Given the quiet window is running
- When the user taps a blurred chart
- Then the paywall opens

### FR-273 · A free week is offered after a habit forms
Trace: SCR-19, FL-08
Status: active

WHEN a Free user who has never seen the offer reaches 5 days in a row of check-ins, or earns a second badge, and the Monthly plan carries a trial, THE SYSTEM SHALL show the free-week offer once, after any check-in toasts.

#### FR-273.AC1 · The offer
Status: active

- Given a Free user saves the fifth check-in day in a row
- When the check-in toasts have gone
- Then a sheet shows "5 days in a row", "You showed up five days straight", "Plus free for 7 days", "Start my free week" and "Maybe later", with "Free for 7 days, then $3.99/month. Cancel anytime."

#### FR-273.AC2 · Accept or decline
Status: active

- Given the offer is open
- When the user taps "Start my free week" and the purchase is confirmed, or taps "Maybe later"
- Then the sheet closes and the offer never shows again; a cancelled purchase keeps the sheet, a failed one shows the purchase-failed toast

### FR-283 · A Plus card closes Today for Free users
Trace: SCR-09.B06, FL-08
Status: active

WHEN Today has loaded for a Free user while the Monthly plan carries a trial and no quiet window is running THE SYSTEM SHALL draw the Plus card after the week card as the last block of the scroll.

#### FR-283.AC1 · The card, its copy and where it goes
Status: active

- Given the user is Free, the Monthly offer reads a price with a 7-day trial and no Heavy or Unsettled check-in was saved in the last 10 minutes
- When Today loads
- Then the last block after "This week" reads "Plus", "More from your record", "• Charts and AI reads for mood, energy and stress", "• Compare every period", "• Monthly recap and export", "Plus free for 7 days" and "Free for 7 days, then $3.99/month. Cancel anytime.", and tapping the card opens SCR-19 titled "More from your record"

#### FR-283.AC2 · No trial draws no card
Status: active

- Given the user is Free but the Monthly plan carries no trial
- When Today loads
- Then no card is drawn after "This week" and nothing else takes its place

#### FR-283.AC3 · The quiet window hides the card
Status: active

- Given the user saved a Heavy check-in 4 minutes ago
- When Today loads
- Then no card is drawn; 11 minutes after that save the card returns on the next Today read

#### FR-283.AC4 · Plus users and failed reads see no card
Status: active

- Given the user is on Plus, or the entries could not be read
- When Today loads
- Then no card is drawn; buying Plus removes the card on the next Today read

## State machine

| State | Event | Condition | New state | FR |
|---|---|---|---|---|
| Reminder off | time chosen | notifications allowed | Reminder scheduled | FR-106 |
| Reminder scheduled | reminder turned off | — | Reminder off, last time still printed | FR-106 |
| Reminder scheduled | permission denied in iOS Settings | app returns | Reminder scheduled, banner "Reminders are off" shown | FR-107 |
| Goal none | target 3–7 chosen | — | Goal set, count printed on SCR-18 and SCR-12 | FR-108 |
| Goal set | "None" chosen | — | Goal none, no target shown anywhere | FR-109 |
| Four habits | add habit | fewer than five exist | Five habits, add row keeps "Up to five" | FR-110 |
| Habit present | remove confirmed | — | Habit removed, undo toast shown | FR-112 |
| Habit removed, toast visible | "Undo" tapped | toast not faded | Habit present in its former place | FR-112 |
| Habit removed, toast visible | toast fades | no undo | Habit gone, past ticks untouched | FR-112 |
| Export idle, Free | export row tapped | Free | SCR-19 open, source = export | FR-113 |
| Exporting | write ends | file written | Export idle, last export date updated | FR-113 |
| Exporting | write fails | storage full | Export idle, error toast with "Retry", record unchanged | FR-113 |
| Delete confirm open | "Cancel" tapped | — | Settings, record unchanged | FR-114 |
| Delete confirm open | "Delete everything" tapped | — | Record empty, "No entries yet" | FR-114 |
| Settings | plan row tapped | — | Paywall, nothing chosen | FR-116, FR-117 |
| Paywall, nothing chosen | a plan row chosen | — | Paywall, that plan chosen, its terms line and commit label printed | FR-119 |
| Paywall, plan chosen | purchase confirmed | transaction returned | Paywall Plus active | FR-120 |
| Paywall, plan chosen | purchase failed | — | Paywall, failure sheet, plan still chosen | FR-120 |
| Paywall, plan chosen | purchase dismissed | — | Paywall, plan still chosen, nothing charged | FR-120 |
| Today loaded, Free | Monthly without a trial | — | Today, no Plus card, nothing in its place | FR-283 |
| Today loaded, Free with a trial | Heavy check-in inside 10 minutes, or entries unreadable, or Plus active | — | Today, no Plus card until the window passes or on the next read | FR-283 |

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|
| No entries recorded | YOUR DATA reads "No entries yet" and "Your first check-in will appear here"; the export sub-line reads "Available after your first entry" and export does nothing until an entry exists | FR-113, FR-114 |
| Export tapped with 0 entries after a deletion | the row is not actionable and keeps "Available after your first entry" | FR-113 |
| Delete confirm opened, then the count changes behind it | the sheet keeps the count and range it named, and Cancel is always available | FR-114 |
| Habits group with zero habits | the group shows only "Add a habit" with "Up to five"; no empty row is invented | FR-110 |
| A habit is renamed | the new name replaces the old one and the place line keeps its "Shown on Today" / "Hidden from Today" value | FR-111 |
| Weekly count above the target | the count prints the real number of days (e.g. "This week 6 of 5") and never caps silently | FR-108 |
| Week rolls over on Monday | "This week" counts from 0 again and the target is unchanged | FR-108 |
| Notifications denied at first launch | the banner is present before a time is ever chosen, and the row shows no time until one is picked | FR-107 |
| Largest text size | every row stacks its value line under its label and every group stays readable; no value is clipped | FR-106, FR-108, FR-113 |
| Plans cannot load | SCR-19 shows "Plans can’t load right now" over "The free tier still works. Try again in a moment." with "Retry" and "Continue free"; nothing can be bought | FR-117, FR-120 |
| Restore finds nothing | the paywall stays on the chosen state and nothing is charged | FR-120 |
| User taps "Continue free" from the export gate | the cover dismisses and the export does not run | FR-113 |
| Plus card at the largest text size | the kicker, the title, the three additions, the pill and the fine print wrap to new lines; nothing is clipped | FR-283 |
| Plus card with no trial drawn | no pill copy and no price line exist for that case — not drawn on Figma — so nothing is drawn | FR-283 |
| Plus card without a close action | the card carries no dismiss; it returns whenever its four conditions hold again | FR-283 |
| Reminder time passes while the app is open | "Next: today at 21:00" becomes the next day's occurrence without a relaunch | FR-106 |

## Self-check

- ✅ Every FR follows exactly one EARS pattern and describes one behaviour
- ✅ Every FR has a Trace to an SCR.B or FL.E and ≥ 1 measurable AC
- ✅ No Swift code or implementation details
- ✅ Relevant NFRs have become FRs (NFR-03 through FR-115)
- ✅ State machine (when behaviour has several states) and edge cases are present
- ✅ No contradiction with an NFR
- ✅ Cross-target data FRs (only when optional targets exist) state what is written, where (App Group / WatchConnectivity), the trigger (timeline reload, sync, hand-off pickup) and the failure or conflict rule, and trace the SCR.B or FL.E where it happens — not applicable to this group.
- ✅ Analytics FRs exist only for a feature KPI or an NFR and name the event from 00-market.md — not applicable to this group.

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft | FR-106…FR-120 |
| 0.7 | 2026-10-27 | CR-52: Yearly replaces One-time unlock | FR-116.AC4, FR-117, FR-119.AC2, AC3, AC5, FR-271 |
| 0.8 | 2026-10-27 | CR-57: Plus card at the end of Today | FR-283 |
| 0.9 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
| 0.10 | 2026-10-27 | CR-62: Replay makes the tips unseen at once (no datastore clear at next launch) | FR-115.AC3 |
| 0.12 | 2026-10-27 | CR-70: the free line names check-in and month; the year leads the additions | FR-118, FR-118.AC1, FR-118.AC2 |
| 0.13 | 2026-10-27 | CR-72: the additions open with "Unlock every Plus feature"; export and reset tools leave the list; share and analysis join it | FR-118.AC2 |
