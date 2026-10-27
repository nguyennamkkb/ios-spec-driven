---
spec: 06-logic/FR-history
version: 0.8
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-27
---

# FR · History and entry detail

Group scope: the History field, its range control, counts, week goal, recap link and share sheet (`SCR-12.B01…B05`), and the day opened from it — summary, entries, scales, content and in-place edit (`SCR-17.B01…B05`); edges `FL-03.E02`, `FL-03.E03`, `FL-03.E05`.

## Requirements

### FR-061 · The period is drawn as a field of day cells
Trace: SCR-12.B01
Status: active

WHEN the field is drawn THE SYSTEM SHALL render each day of the shown period as one cell carrying the colour of that day's own mean, its day number, the word of its nearest level and that level's face, with empty days drawn as empty slots and today ringed.

#### FR-061.AC1 · Month cells and numbers
Status: active

- Given the shown period is October 2026 with 19 recorded days and today is the 22nd
- When the field is drawn
- Then 31 cells are printed with the numbers 1–31, 19 of them over their day colour, today's cell is ringed, and the 12 days without an entry are empty slots carrying no colour and no word

#### FR-061.AC2 · A several-entry day shows its mean
Status: active

- Given 18 October holds 2 entries whose mean is 3.5
- When the field is drawn
- Then that day's cell shows the colour of 3.5, the word "Light" and the Light face, and neither entry's own value

#### FR-061.AC3 · Month and year use the same cell
Status: active

- Given the range is Year and 2026 holds 45 recorded days
- When the field is drawn
- Then twelve month blocks are printed with a cell for every day of the year, 45 of them coloured and no cell left without its day number

### FR-062 · Holding a day peeks at its value
Trace: SCR-12.B01
Status: active

WHEN the user presses and holds a day THE SYSTEM SHALL raise a popover over the field with the day and its word on the first line and the day's value with the number of entries behind it on the second, without leaving the period.

#### FR-062.AC1 · Two-line popover for a recorded day
Status: active

- Given 18 October 2026 holds 2 entries with a mean of 3.5
- When the user presses and holds that day
- Then the popover reads "Sun 18 Oct · Light" and "3.5 · 2 entries" and the shown period is unchanged

#### FR-062.AC2 · Release dismisses
Status: active

- Given the popover is open
- When the user releases the press
- Then the popover closes and the field is again fully visible

### FR-063 · Fewer than three days keep the field and add one banner
Trace: SCR-12.B01
Status: active

WHILE the period holds fewer than three recorded days THE SYSTEM SHALL draw one banner above the field with "Your month starts here", the line "One day so far. Three days make the month readable — check in once a day." and the action "Check in now", leaving the grid, the counts and the week goal unchanged and drawing no picture.

#### FR-063.AC1 · Banner over a one-day month
Status: active

- Given October 2026 holds 1 recorded day
- When History is opened
- Then exactly one banner stands above the grid, the grid keeps all 31 cells, the counts line and the week goal are printed as usual, and no image is drawn

#### FR-063.AC2 · Banner clears at the third day
Status: active

- Given the month held 2 recorded days and the third check-in is saved
- When History is shown again
- Then the banner is absent and the field, counts and week goal are unchanged

### FR-064 · An unreadable store keeps the grid and states the failure
Trace: SCR-12.B01
Status: active

IF the store cannot be read THE SYSTEM SHALL keep the grid and the counts, state "Your entries couldn’t be read" with the line "Nothing is lost. Try again — check-in still works from Today." and one "Try again" action, and disable the share action.

#### FR-064.AC1 · Failure above the grid
Status: active

- Given the store read fails on opening History
- When the screen settles
- Then the failure message and "Try again" stand above a grid that still prints every cell, and no recap link is offered

#### FR-064.AC2 · Retry resolves
Status: active

- Given the failure state is shown and the store becomes readable
- When the user taps "Try again"
- Then the field is redrawn with the recorded days' colours and the failure message is gone

#### FR-064.AC3 · Share blocked on failure
Status: active

- Given the failure state is shown
- When the user looks for the share action
- Then the share action is disabled and no empty field can be exported

### FR-065 · The range control switches month and year in place
Trace: SCR-12.B02
Status: active

WHEN the user changes the range or steps the period THE SYSTEM SHALL stay on the same screen, draw the new period's field and name the period once as the screen's largest word ("March 2026" for a month, "2026" for a year).

#### FR-065.AC1 · Month to year
Status: active

- Given the range is Month and the period is October 2026
- When the user selects "Year"
- Then twelve month blocks replace the month grid and the period word reads "2026"

#### FR-065.AC2 · Step to the previous period
Status: active

- Given the range is Month and the period is October 2026
- When the user steps back once
- Then the field draws September 2026 and the period word reads "September 2026"

#### FR-065.AC3 · Year carries no goal and no recap
Status: active

- Given the range is Year
- When the year is drawn
- Then the counts line reads "45 of 295 days recorded · since 3 Sep" and neither a week-goal block nor a recap link is shown

### FR-066 · Counts state the days at each level
Trace: SCR-12.B03
Status: active

WHEN a period's field is drawn THE SYSTEM SHALL print the days recorded and the four level counts in the vocabulary's order, each count naming the level it belongs to.

#### FR-066.AC1 · Month counts line
Status: active

- Given October 2026 is 22 days in and 19 of those days hold an entry
- When the month is drawn
- Then the line reads "19 of 22 days recorded" above "Steady 9 · Light 4 · Unsettled 4 · Heavy 2", and the four counts sum to the 19 recorded days

#### FR-066.AC2 · Tapping a count highlights its days
Status: active

- Given the month counts line reads "Light 4"
- When the user taps "Light 4"
- Then exactly the 4 days at Light are highlighted in the field and all other days stay unhighlighted

#### FR-066.AC3 · A year states its span
Status: active

- Given the range is Year and the first entry was on 3 September
- When the year's counts are drawn
- Then the line reads "45 of 295 days recorded · since 3 Sep" under the twelve months

### FR-067 · The week goal counts filled days, never a streak
Trace: SCR-12.B04
Status: active

WHEN the shown period is the current month and a weekly target exists THE SYSTEM SHALL show the target and the current week's filled days as a count ("This week 4 of 5") as a display-only block (CR-49), and SHALL omit the block entirely when no target exists.

#### FR-067.AC1 · Week progress as a count
Status: active

- Given the target is "5 days a week" and 4 days of the current week hold an entry
- When the month is drawn
- Then the block reads "This week 4 of 5" and marks only those 4 days, with no streak number and no "0" for a missed day

#### FR-067.AC2 · No target, no block
Status: active

- Given the user has set no weekly target
- When the month is drawn
- Then the goal block is absent and no "0 of 0" placeholder is printed

#### FR-067.AC3 · The block is display-only
Status: active

- Given the block reads "This week 4 of 5"
- When the user taps it
- Then nothing opens; the weekly target is changed in Settings (CR-49)

### FR-068 · An ended month offers its recap link
Trace: SCR-12.B03, FL-03.E03
Status: active

WHEN the shown month has ended THE SYSTEM SHALL offer one raised link card under the counts "See the October recap" naming the shown month, which opens the recap for that month on Plus and the paywall on Free (a "Plus" badge marks it on Free) (CR-47), and SHALL omit the link while the month is running, on the year, and in the fewer-than-three-days, loading and unreadable states.

#### FR-068.AC1 · Link names the shown month
Status: active

- Given the shown period is October 2026 and the month has ended
- When the month is drawn
- Then the link card reads "See the October recap" directly under the counts

#### FR-068.AC2 · Link opens that month's recap
Status: active

- Given the link card reads "See the October recap"
- When a Plus user taps it
- Then the October recap opens over History and the back control returns to the same month

#### FR-068.AC4 · Free opens the paywall
Status: active

- Given the plan is Free and the link card carries the "Plus" badge
- When the user taps it
- Then the paywall opens from the recap source and History stays on the same month

#### FR-068.AC3 · Running month has no link
Status: active

- Given the shown period is the current month, which has not ended
- When the month is drawn
- Then no recap link is printed

### FR-069 · The share preview shows exactly the exported image
Trace: SCR-12.B05
Status: active

WHEN the user opens the share preview THE SYSTEM SHALL show the image itself before export — titled with the period in sentence case, footed "DUOMOOD", carrying the same day field at the full width of the image and no summary line (CR-69) — under the title "Share your month", or "Share your year" when the year is shown.

#### FR-069.AC1 · Preview matches the month
Status: active

- Given October 2026 is shown with 19 of its 22 days recorded
- When the share preview is opened
- Then the sheet is titled "Share your month" and the image shows "OCTOBER 2026", "DUOMOOD" and the same 31-day field across the image's full width, with no line of level counts or days recorded (CR-69)

#### FR-069.AC2 · Preview is not a separate summary
Status: active

- Given the month field shows 22 day cells with a colour
- When the preview is opened
- Then the image carries those same 22 coloured cells and no value that the month does not print

### FR-070 · Nothing leaves the phone before the share is confirmed
Trace: SCR-12.B05
Status: active

WHILE the share preview is open THE SYSTEM SHALL keep "Include notes" and "Include tags" off, state "Nothing leaves your phone until you share.", and export nothing until the user confirms "Share image".

#### FR-070.AC1 · Toggles start off
Status: active

- Given the share preview has just opened for a month whose days hold notes and tags
- When the preview is shown
- Then "Include notes" and "Include tags" are both off and the image carries no note text and no tag label

#### FR-070.AC2 · Toggle adds the content to the image
Status: active

- Given "Include notes" is off
- When the user turns "Include notes" on
- Then the preview image shows the days' notes under the field and the field is unchanged

#### FR-070.AC3 · Privacy line before the action
Status: active

- Given the share preview is open with either toggle on or off
- When the user reads the sheet
- Then "Nothing leaves your phone until you share." stands above the "Share image" action, and cancelling the system sheet leaves the phone with nothing sent

### FR-290 · The year of colours is a Plus feature
Trace: SCR-12.B01, F-08
Status: active

WHEN the year is shown on Free THE SYSTEM SHALL draw the year field blurred under the "DUOMOOD Plus" pill (year locked on Free), keep the period title, the range control and the counts readable, and open `SCR-19` from the year when the field is tapped; WHEN the user is on Plus THE SYSTEM SHALL show the year field unblurred (CR-70).

#### FR-290.AC1 · Free sees the year locked
Status: active

- Given the user is on Free
- When the range control is set to Year
- Then the field is blurred under "DUOMOOD Plus", no day can be opened or held, and "2026" and the counts stay readable

#### FR-290.AC2 · The lock opens the paywall from the year
Status: active

- Given the year is locked
- When the user taps the field
- Then `SCR-19` opens titled "See your whole year" with "Your year of colours" as the first addition

#### FR-290.AC3 · The month is never locked
Status: active

- Given the user is on Free
- When the range control is set to Month
- Then the month field is shown in full and every day opens

#### FR-290.AC4 · Plus sees the year
Status: active

- Given the user is on Plus
- When the range control is set to Year
- Then the year field is unblurred and every day opens

### FR-291 · Sharing the month or the year is a Plus feature
Trace: SCR-12.B05, F-08
Status: active

WHEN any user taps the share control on `SCR-12` THE SYSTEM SHALL open the share preview of FR-069; WHEN a Free user then taps "Share image" THE SYSTEM SHALL close the preview and open `SCR-19` from the share, and SHALL send nothing (CR-70); WHEN the preview of the year is open on Free THE SYSTEM SHALL draw its field blurred under the "DUOMOOD Plus" pill (year share locked on Free), and a tap on it SHALL act as "Share image" (CR-71).

#### FR-291.AC1 · Free goes to the paywall
Status: active

- Given the user is on Free and the share preview of the month is open
- When "Share image" is tapped
- Then the preview closes, `SCR-19` opens titled "Share your month and year" with "Share your month and year as an image" as the first addition, and no system share sheet appears

#### FR-291.AC2 · Plus gets the preview
Status: active

- Given the user is on Plus and the share preview is open
- When "Share image" is tapped
- Then the system share sheet opens with the image

#### FR-291.AC3 · The year preview is blurred on Free
Status: active

- Given the user is on Free and the share preview of the year is open
- When the preview is drawn
- Then the field inside the image is blurred under the "DUOMOOD Plus" pill, the title "2026" and "DUOMOOD" stay readable, and tapping the field closes the preview and opens `SCR-19` from the share; on the month preview the field is not blurred

### FR-071 · The day states its own mean, word and entry count
Trace: SCR-17.B01, SCR-17.B02
Status: active

WHEN a day is opened THE SYSTEM SHALL state its date, its mean to one decimal with the word of its nearest level, its colour as the mark beside that value, and its entry count with the unit ("/ 4 · 1 entry", "/ 4 · 2 entries").

#### FR-071.AC1 · Recorded day
Status: active

- Given 21 October 2026 holds 2 entries with a mean of 2.5
- When the day is opened
- Then the block reads "Wed 21 Oct", "2.5", "Steady" and "/ 4 · 2 entries", and the mark carries the Steady colour

#### FR-071.AC2 · Singular count
Status: active

- Given the day holds exactly 1 entry
- When the day is opened
- Then the count reads "/ 4 · 1 entry"

#### FR-071.AC3 · A day whose only check-in was deleted
Status: active

- Given the day's only check-in was deleted and its note and habits remain
- When the day is opened
- Then the block reads "Not recorded" with "—" in place of the value and "/ 4 · 0 entries", the entries group is labelled "Entries · 0" with no rows and states "This day’s only check-in was deleted. The note and habits stay; add one with Add a check-in.", and the note, the habits and "Add a check-in" stay

### FR-072 · The day's entries are listed newest first on a timeline
Trace: SCR-17.B02, FL-03.E02
Status: active

WHEN a day with entries is opened THE SYSTEM SHALL draw every entry as its own card on a vertical timeline, newest first, each card carrying its face, time, three words, tags, its own note cut to two lines and a "•••" control, under a group label with the entry count (CR-58).

#### FR-072.AC1 · Newest entry on top
Status: active

- Given the day holds entries at 08:40 and 21:05
- When the day is opened
- Then "21:05 …" stands above "08:40 …", the group label reads "Entries · 2", the 21:05 rail dot is drawn in the primary text colour and the older dot in the secondary colour, and a line joins the dots

#### FR-072.AC2 · Card content
Status: active

- Given the 21:05 entry is Steady, Low energy, Tense stress, tagged Work and People, with the note "Back-to-back meetings. The walk home helped, and dinner with Linh turned the evening around."
- When its card is drawn
- Then the card reads "21:05", "Steady · Low · Tense", "Work · People" and the note cut to two lines, and the note stands in no other place on the screen

#### FR-072.AC3 · Deleting an entry with undo
Status: active

- Given the timeline shows the 21:05 card
- When the user picks "Delete" from its "•••" menu, swipes the card left and taps "Delete", or taps "Delete check-in" in its edit sheet
- Then the card leaves the timeline, the count drops to the remaining entries and a toast reads "Entry deleted" over "21:05 · Steady" with one "Undo" that puts the card back at its place in the order

#### FR-072.AC4 · A long note opens in place
Status: active

- Given the 21:05 note runs past two lines
- When the user taps the card
- Then the whole note shows inside the same card, and a second tap cuts it back to two lines

#### FR-072.AC5 · One menu per entry
Status: active

- Given the timeline shows the 21:05 card
- When the user taps its "•••" or holds the card
- Then a menu offers "Edit" and "Delete", and "Delete" is drawn as destructive

### FR-073 · Energy and stress are read from the same entries
Trace: SCR-17.B03
Status: active

WHEN a day is opened THE SYSTEM SHALL state the day's energy and stress, each with its word, its level mark and the number of entries behind it, and SHALL read "Not recorded" for a day with no saved reading.

#### FR-073.AC1 · Two scales with their counts
Status: active

- Given the day holds 2 entries, Low energy and Tense stress
- When the day is opened
- Then one row reads "Energy Low 2 entries" and another "Stress Tense 2 entries", each with its own level mark

#### FR-073.AC2 · Nothing saved
Status: active

- Given the day's only check-in was deleted
- When the day is opened
- Then both rows read "Not recorded" with "0 entries" and no level mark

#### FR-073.AC3 · No value of its own
Status: active

- Given the day's energy values differ between its two entries
- When the day's energy row is read
- Then the row states its word with the 2-entry count and adds no separate hand-entered energy value for the day

### FR-074 · Note, photo and habits belong to the day
Trace: SCR-17.B04
Status: active

WHEN a day is opened THE SYSTEM SHALL carry its note under the prompt that drew it, its one photo as a thumbnail beside the text, and the habits of that day as chips reading done or not done, with "not done" never "failed".

#### FR-074.AC1 · Note with its prompt
Status: active

- Given the day's note answers "What took most of your energy?" with "Back-to-back meetings. The walk home helped."
- When the note card is drawn
- Then the prompt stands above that text and the day's photo appears as a thumbnail beside it

#### FR-074.AC2 · A photo that cannot load
Status: active

- Given the day has a photo that cannot be loaded
- When the note card is drawn
- Then the thumbnail is a neutral placeholder reading "Photo couldn’t load · tap to retry", and tapping it retries that photo

#### FR-074.AC3 · A past day's habits are read-only
Status: active

- Given the opened day is before today and its habits are "Water", "Walk", "Stretch", "Read"
- When the habit chips are drawn
- Then the four chips are dimmed and read-only with the line "Past day · habits can only be ticked for today", and a chip shows "not done" where it was not ticked

### FR-075 · An entry is edited in the check-in sheet
Trace: SCR-17.B02, SCR-17.B05, SCR-10.B06
Status: active

WHEN the user picks "Edit" for an entry THE SYSTEM SHALL open the check-in sheet filled with that entry on its last step, and SHALL save the changes onto the same entry, keeping its id, time and creation date (CR-58; replaces the in-place edit mode of CR-08).

#### FR-075.AC1 · The sheet opens on the entry
Status: active

- Given the 21:05 entry of Wed 21 Oct is Steady, Low, Tense, tagged Work and People, with a note
- When the user picks "Edit"
- Then the check-in sheet opens on the tags and note step with the title "Edit 21:05", the hint "Wed 21 Oct · tap a value to change it", the answers as chips, the tags ticked, the note in the field, the commit "Save changes" and the action "Delete check-in"; no step progress is drawn

#### FR-075.AC2 · Changing a scale from its chip
Status: active

- Given the edit sheet shows the chip "Low energy"
- When the user taps it and picks "Charged"
- Then the sheet returns to the tags and note step with "Charged energy" in the chip

#### FR-075.AC3 · Saving keeps the entry
Status: active

- Given the user changed the note and added a tag
- When "Save changes" succeeds
- Then the same entry carries the new note and tags with its id, time and creation date unchanged, the sheet closes, the day recomputes its mean, and no new entry is added

#### FR-075.AC4 · Unsaved changes ask first
Status: active

- Given the user changed a value in the edit sheet
- When the user taps close
- Then a dialog reads "Discard changes?" with "Your edits to the 21:05 check-in will be lost.", "Keep editing" and "Discard"; "Keep editing" returns to the sheet, "Discard" closes it with the entry unchanged, and the sheet cannot be swiped away while changes are unsaved

#### FR-075.AC5 · A failed save keeps the edits
Status: active

- Given the user changed two values and the save fails
- When the failure is reported
- Then the sheet stays open with the edited values and the check-in sheet's save error and retry, and the stored entry is unchanged until a retry succeeds

#### FR-075.AC6 · Adding a check-in to the day
Status: active

- Given the day screen is open
- When the user taps "Add a check-in"
- Then the check-in sheet opens for that day, and the new entry is saved at the current time on today or at 12:00 on a past day

## State machine

**History field**

| State | Event | Condition | New state | FR |
|---|---|---|---|---|
| Loading | entries read | — | Month or Year field | FR-061 |
| Loading | entries read | fewer than 3 recorded days in the period | Fewer than three days | FR-063 |
| Loading | entries read | store cannot be read | Unreadable | FR-064 |
| Unreadable | "Try again" | store now readable | Field with data | FR-064 |
| Field with data | range change or step | — | Field with data, new period | FR-065 |
| Field with data | period stepped to the running month | no goal set | Field with data, goal block absent | FR-067 |
| Field with data | third day recorded in the period | — | Field with data, banner gone | FR-063 |

**Entry detail**

| State | Event | Condition | New state | FR |
|---|---|---|---|---|
| Read | "Edit" on an entry | — | Edit sheet over Read | FR-075 |
| Edit sheet | "Save changes" | save succeeds | Read, recomputed | FR-075 |
| Edit sheet | "Save changes" | save fails | Edit sheet, save failed | FR-075 |
| Edit sheet | close | changes unsaved | Discard dialog | FR-075 |
| Discard dialog | "Discard" | — | Read, unchanged | FR-075 |
| Discard dialog | "Keep editing" | — | Edit sheet | FR-075 |
| Edit sheet | "Delete check-in" | — | Read, undo toast | FR-072 |
| Read | "Delete" from the menu or the swipe | — | Read, undo toast | FR-072 |
| Read | entry deleted | entry was the day's last | Read, deleted-only day | FR-071 |

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|
| First launch: only the current month exists | The month draws with one filled day, today ringed, and the start-here banner over the grid until three days are recorded | FR-063 |
| No data at all | The whole grid stays, the banner and "Check in now" are the one action, the counts and week goal stay, no picture is drawn | FR-063 |
| A year of daily entries | Twelve month blocks draw, each counts line stays one line, no week goal and no recap link | FR-065 |
| Store unreadable | The grid stays, the failure and "Try again" are stated above it, share is disabled and no recap link is offered | FR-064 |
| Entries still loading | No day carries a mark, "Opening your entries…" stands where the days-recorded line goes, the four level counts and the week goal stay printed and no recap link is offered | FR-061 |
| No goal set | The goal block is absent, not "0 of 0" | FR-067 |
| Largest text size | The counts wrap under the field, cells stay tappable at 44 pt, the year scrolls, and a list of recent days with "Show all 22 days ›" sits above the month | FR-061 |
| A day with no entry | The cell stays an empty slot with no colour and no word, and the day cannot be opened (a day is opened only when it has an entry) | FR-061 |
| A day whose only check-in was deleted | The day opens with "Not recorded", both scales at "0 entries", "Entries · 0", the explaining line, and the note, habits and "Add a check-in" kept | FR-071 |
| Photo missing | The thumbnail is a neutral placeholder with "Photo couldn’t load · tap to retry" | FR-074 |
| Habit on a past day | The chips are read-only with "Past day · habits can only be ticked for today" | FR-074 |
| A day with many entries | The list scrolls and the day's mean stays fixed at the top | FR-072 |
| Failed save | The edit sheet stays open with the edited values and its save error | FR-075 |
| Closing the edit sheet with unsaved changes | "Discard changes?" asks before anything is lost | FR-075 |
| Share with notes and tags off | The exported image carries the field, period, counts and "DUOMOOD" only | FR-070 |
| Share cancelled in the system sheet | Nothing is exported and the preview keeps its toggles | FR-070 |
| Day opened by a link | The day opens over History and the back control returns to History | FR-072 |

## Self-check

- ✅ Every FR follows exactly one EARS pattern and describes one behaviour
- ✅ Every FR has a Trace to an SCR.B or FL.E and ≥ 1 measurable AC
- ✅ No Swift code or implementation details
- ✅ Relevant NFRs have become FRs
- ✅ State machine (when behaviour has several states) and edge cases are present
- ✅ No contradiction with an NFR
- ✅ Cross-target data FRs — not applicable: no FR in this group writes cross-target data — not applicable to this group.
- ✅ Analytics FRs — none in this group: no feature KPI or NFR event is assigned to History — not applicable to this group.

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft | FR-061…FR-075 |
| 0.2 | 2026-10-23 | CR-15: the year's share preview is titled "Share your year" | FR-069 |
| 0.4 | 2026-10-27 | CR-58: entries on a timeline with their notes, "•••" menu and swipe to delete; an entry is edited in the check-in sheet; "Add a check-in" replaces "Edit day" | FR-071, FR-072, FR-075 |
| 0.5 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
| 0.6 | 2026-10-27 | CR-69: the share image drops the summary line and the field spans the image | FR-069, FR-069.AC1, FR-070.AC2 |
| 0.7 | 2026-10-27 | CR-70: FR-290 the year is a Plus feature; FR-291 sharing is a Plus feature | FR-290, FR-291 |
| 0.8 | 2026-10-27 | CR-71: the year's share preview is blurred on Free | FR-291, FR-291.AC3 |
