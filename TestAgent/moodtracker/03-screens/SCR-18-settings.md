---
spec: 03-screens/SCR-18-settings
version: 0.8
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-18 · Settings

Trace: NFR-03
Kind: main
Surface: iphone
Status: active

## Goal

Let the user manage the reminder, the weekly goal, the habits, the data and the plan, and understand what stays on the device.
Success metric: any setting changed in ≤ 2 taps; export produces a file in ≤ 5 s; ≥ 60 % of users who set a reminder also set a weekly goal.
First Glance: the groups of settings with their current values, because a setting the user cannot see the value of is a setting they will not trust.
Value contract: everything is on this device — the export says so, and nothing here requires an account.

## Usage context

- Persona: PER-03 (came back after a lapse and wants control) and PER-01 (setting up for an exam term)
- Moment and mood: deliberate, occasionally suspicious; wants to know what leaves the phone
- Comes from: `SCR-12` (the goal), `SCR-09` (habits), `SCR-06` (the reminder), `SCR-19` (the plan)
- Surface context: iPhone in hand, portrait; a system screen, reached rarely and trusted

## Functional blocks

### SCR-18.B01 · The reminder
Trace: F-07
Status: active

- Function: set or change the daily reminder and see its next occurrence.
- Data: the chosen time, the next occurrence ("Next: today at 21:00"), and the notification permission state with a way to open iOS Settings when it is off.
- Actions: change the time; turn the reminder off; open the system permission screen.
- Drawn: the group is labelled "Reminder"; the row prints its state as the time ("Time", "21:00") and the next occurrence under it ("Next: today at 21:00").
- Off permission: a banner above the groups reads "Reminders are off" over "Notifications are turned off for DUOMOOD in iOS Settings." with "Open" beside it (FBK-10, CMP-R23 · Notifications off); the reminder row keeps its chosen time, so the state is visible without being wrong.

### SCR-18.B02 · The weekly goal
Trace: F-21
Status: active

- Function: choose how many check-in days a week the user is aiming at.
- Data: the five targets 3 · 4 · 5 · 6 · 7, the chosen one, and the current week's count ("This week 4 of 5"); "None" is a valid choice and hides the goal everywhere.
- Actions: choose a target or none; the change appears in `SCR-12` immediately.
- Drawn: the group is labelled "Weekly goal" and its row prints "Days a week" with the week's count ("This week 4 of 5"); the five targets and "None" are drawn inline in that one row, each a labelled choice in the accent only when chosen.

### SCR-18.B03 · The care habits
Trace: F-22
Status: active

- Function: manage the up to five habits that are ticked outside the check-in.
- Data: each habit's name, whether it is shown on Today, and the current streak-free count of days done this week.
- Actions: add, rename, remove a habit; the removal asks once and is undoable, and the undo toast stays until it fades.
- Drawn: the group is labelled "Care habits" and each row prints where the habit lives and how often it was done this week on one line ("Shown on Today · done 3 days this week", "Hidden from Today"); the last row is the add action with its limit under it ("Add a habit", "Up to five").
- Removal toast (FBK-17, CMP-R20 Toast · Undo): "Water removed from Today" · "Its past ticks stay in your days" · "Undo"; the undo puts the habit back where it was, and the past ticks are named as untouched so the removal never reads as losing the record.

### SCR-18.B04 · The data
Trace: F-09
Status: active

- Function: let the user take their record out and delete it.
- Data: one destructive action "Delete everything"; the export action "Export all entries" is temporarily hidden and no count, range or last-export line is printed (CR-64).
- Actions: export a file through the system sheet (when the row returns); delete with a confirm that names what is lost and cannot be undone.
- Drawn: the group is labelled "Your data" and holds only the delete row; the export row ("Export all entries" · "CSV and PDF · part of Plus" · "Plus") is temporarily hidden and the count/range/last-export footnote is removed (CR-64); with nothing recorded the delete row is disabled and no footnote is shown; the destructive row keeps its caution under it ("Asks once. Can’t be undone.").
- Delete confirm (FBK-09, CMP-R21 Sheet dialog · Destructive): "Delete everything?" · "Every entry, note and photo will be erased from this iPhone. This can’t be undone." · "48 entries · 3 Sep – 22 Oct 2026" · "Delete everything" · "Cancel"; "Cancel" leaves the record untouched.
- Export failure (FBK-10, CMP-R20 Toast · Error): "Export failed" · "Storage is full · nothing lost" · "Retry"; nothing is removed from the record.

### SCR-18.B05 · Privacy, plan and help
Trace: F-08, NFR-03
Status: active

- Function: state what the app does with the data and where the plan lives.
- Data: one line that all entries stay on the device; the plan row with the current plan.
- Actions: open `SCR-19`.
- Drawn: the screen opens with one card stating what stays on the device, above every group and separate from them — "Stays on this iPhone" over "No account, no cloud. Every entry, note and photo is stored on your device."; the groups then run "Reminder", "Weekly goal", "Care habits", "Your data" and last "Plan & help", which prints the plan row's value as the word alone ("Free", "Plus") with the note beside it only when Plus is active ("Monthly · renews 29 Nov"), and no replay row (CR-64).

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b8_35 (settings grouped by job) | Rows grouped by job, each row printing its current value, data management in its own group | The current value printed on the row; groups named by job; export and backup together | A search field over a short list | Yes — DD-03 and DD-05 |
| b8_29 Dailyui007 | One row per destination with a word, destructive last | A word per row; the destructive row separated | Icons as the only label; every row as a card | Yes — DD-03 |
| b5_07 (G3) | The reminder offered inline where it is relevant, with a "Set now" action | The reminder offered as a choice, not a demand | Points and multicolour progress bars | Partly: the inline device fits; the gamified dashboard does not (DD-07) |

### Block SCR-18.B02

| Criterion | Option A: five targets in one row group with the current count | Option B: a free numeric field with a slider |
|---|---|---|
| Steps to set a goal | 1 tap on a number | Type a number, then confirm |
| Fit with DD-01 | One accent on the chosen target | A slider track would carry the accent and compete with the plan row |
| Informed by | b8 G4 (35) | none — no reference shows a free-form goal field |
| Risk / build cost | Five fixed values with a default of none | Validation, an error state, an undo |
| Accessibility | Five labelled values, each announcing its number | A field needing a numeric keyboard and a spoken error |

**Choice:** A — because PRD §8 defines the weekly goal as exactly five values, and a fixed set keeps the choice to one tap; the free field would add a validation state for a value the PRD already fixed.

## Delight moments

- The data group states the number of entries and the date range the user has actually built, so the export is a receipt of their record rather than a file to download (DD-03).

## Image need

- none — a settings screen is words and values; a picture would add nothing to the decision.

## Edge cases

- First launch: reachable from the onboarding handover; every setting has a stated default, so nothing is empty.
- No data: the data group states "No entries yet" instead of zeros; export is disabled until an entry exists.
- A lot of data: the entry count and the range are computed, not listed; export writes one file regardless of size.
- Error / lost permission: a denied notification permission states that reminders are off in iOS Settings with a way there; a failed export states the reason and offers a retry.
- Deleting: the confirm names the number of entries and the dates; the deletion cannot be undone, so it is the one action that asks.
- Largest text size: rows stack their value line; groups remain readable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent on the chosen target; rows and groups stay ink |
| DD-02 | One job per group; each row asks one thing |
| DD-03 | Every row prints its current value as a number or a word |
| DD-05 | Groups are named by job and each is one meaningful group; no row is a card |
| DD-07 | The data group is plain about what leaves the device and what cannot be undone; no growth mechanic |

- Anti-goals respected: one accent family; no filled blocks except destructive confirmations; no gradients; no nested cards; no chart; no orange text at body size.
- Signature motifs used: the number with a smaller unit on every value row; the ink pill for a row that opens a sheet.
- Vocabulary: PRD §8 words only — the weekly goal values 3–7, the habit done-or-not-done, the scale words where a level is shown.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); the goal values come from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-05, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind main; matches `_inventory.md`
- ✅ Every block traces to F-07, F-21, F-22, F-09, F-08 or NFR-03
- ✅ Blocks ordered by value: reminder, goal, habits, data, privacy and plan
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first time, empty, error, deletion
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- **Delete everything** sits inside the Your data group, under Export, in the error colour (#21).
- For a Free user the Export row shows **"Plus ›"** (same value style as the Plan row) and the sub-line "CSV and PDF · part of Plus"; a tap opens `SCR-19` (#1).
- A mascot card ("Stays on this iPhone") opens the screen (#29).

- Plan row with the yearly plan active (CR-52): value "Plus", note "Yearly · renews 29 Oct".
## States drawn or dropped (CR-09, 2026-10-23)

- Exporting (Plus user): the export row shows a spinner and "Exporting…", sub-line "Writing 48 entries…"; it cannot be tapped again (55:15736).

- Rows: no replay row (CR-64) · no entries: no footnote is shown and the delete row is disabled.
- Top card: "Stays on this iPhone" · "No account, no cloud. Every entry, note and photo is stored on your device."
- Group labels: "Reminder" · "Weekly goal" · "Care habits" · "Your data" · "Plan & help"
- Reminder: "Daily reminder" · "Next: today at 21:00" · "Time" · "21:00"
- Weekly goal: "Days a week" · "This week 4 of 5" / "This week 0 of 5" · targets "3" "4" "5" "6" "7" "None"
- Care habits: "Water" "Walk" "Stretch" "Read" · "Shown on Today · done 3 days this week" · "Hidden from Today" · "Add a habit" · "Up to five"
- Your data: "Delete everything" · "Asks once. Can’t be undone." (CR-64: export row hidden, footnote removed).
- No entries yet: the delete row is disabled and no footnote is shown · "This week 0 of 5"
- Exporting: the row stays hidden while the file is written (CR-64).
- Plan: "Plan" · value "Free" with no note; active note "Monthly · renews 29 Nov" · value "Plus"
- Permissions off (FBK-10 banner): "Reminders are off" · "Notifications are turned off for DUOMOOD in iOS Settings." · "Open"
- Export failed (FBK-10 toast): "Export failed" · "Storage is full · nothing lost" · "Retry"
- Habit removed (FBK-17 toast): "Water removed from Today" · "Its past ticks stay in your days" · "Undo"
- Delete confirm (FBK-09 sheet): "Delete everything?" · "Every entry, note and photo will be erased from this iPhone. This can’t be undone." · "48 entries · 3 Sep – 22 Oct 2026" · "Delete everything" · "Cancel"

## States drawn (columns, left→right)

CR-13 (2026-10-23): every state below is a column on the 📱 Screens page, in the order the file draws them left to right; the frame name in the table is the reference. Every Settings frame is drawn at full scroll height, because the groups do not fit one screen. The Retro Dark full scroll is the default, and the Retro Light frame changes appearance only.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | Settings · full scroll (Retro Dark) | Default, Free | Every group with its value: reminder "Next: today at 21:00", goal "This week 4 of 5", habit counts, the delete row only, plan "Free" |
| 2 | Settings · No entries yet (Retro Dark) | No entries yet | Your data shows only the disabled delete row, the goal reads "This week 0 of 5" and the habits print their place without a count |
| 3 | Settings · Exporting (Plus) · full scroll (Retro Dark) | Exporting, Plus active | The export row stays hidden while the file is written; the plan row's note reads "Monthly · renews 29 Nov" with the value "Plus" |
| 4 | Settings · Largest text (AX adapted) · full scroll (Retro Dark) | Largest text size | The frame is taller than the others; each row stacks its value line and the groups stay readable |
| 5 | Settings · full scroll (Retro Light) | Light appearance | Same content as column 1 in the light appearance |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft; the weekly goal and the habits added per F-21 and F-22 | SCR-18, SCR-18.B01…B05 |
| 0.2 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-18 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-18 |
| 0.4 | 2026-10-23 | CR-10: copy as built in Figma | SCR-18 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-18, SCR-18.B01…B05 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: FBK-09/10/17 copy stated, "Next: today at 21:00", "Days a week" + "This week 4 of 5" with the targets inline, plan value "Free" / "Plus" with its note, privacy card above the groups | SCR-18, SCR-18.B01…B05 |
| 0.6 | 2026-10-27 | CR-52: plan note for the yearly plan | SCR-18 |
| 0.7 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
