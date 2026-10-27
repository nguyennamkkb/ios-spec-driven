---
spec: 06-logic/FR-insight
version: 0.6
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-27
---

# FR · Insight and Recap

Group scope: the week and month read and its comparison (`SCR-14.B01`…`B05`), the three-period comparison and its scale key (`SCR-13.B01`…`B03`), and the month or year record with its share (`SCR-20.B01`…`B03`). Edges: `FL-04.E02`, `FL-04.E03`, `FL-04.E04`, `FL-04.E05`.

## Requirements

### FR-076 · The three-day reading threshold
Trace: SCR-14.B04
Status: active

WHEN a week or month has fewer than three days recorded THE SYSTEM SHALL replace only the score block with "Not readable yet" and the three-day rule, keeping the period line, What lifts you and the sleep and steps figures in place.

#### FR-076.AC1 · Two days recorded
Status: active

- Given the week has 2 days recorded
- When the user opens Insight
- Then the period line reads "This week" above "This week · 2 days recorded", the score block reads "Not readable yet" and "Three days make a week readable; you have 2. No score is guessed until then.", and the action reads "Check in"

#### FR-076.AC2 · Threshold does not hide the rest
Status: active

- Given the week has 2 days recorded
- When the threshold block is shown
- Then the What lifts you title, its rule line "Tags are ranked once each has 3 days. Work has 2, Sleep has 1." and the sleep and steps figures are still visible

#### FR-076.AC3 · The third day lifts the threshold
Status: active

- Given the week had 2 days recorded
- When the next check-in brings the week to 3 days recorded
- Then the next opening of Insight shows the score and its comparison instead of "Not readable yet"

### FR-077 · The period score and its comparison
Trace: SCR-14.B01
Status: active

WHEN a period has at least three days recorded THE SYSTEM SHALL state its mood as the mean to one decimal with the nearest level's word and face, the previous period's value with its word, the difference in words and the count of days behind it.

#### FR-077.AC1 · Week score
Status: active

- Given the current week averages 2.9 with 4 days recorded and last week averaged 2.4
- When the user reads the Week view
- Then the score reads "2.9" with "Steady", the period line reads "19–25 Oct · 4 days recorded", the comparison reads "Steadier than last week" and the previous value reads "Last week 2.4 · Unsettled"

#### FR-077.AC2 · Month score
Status: active

- Given October averages 3.0 and September averaged 2.8
- When the user reads the Month view
- Then the score reads "3.0 · Steady", the period line reads "1–25 Oct · 19 days recorded" and the comparison reads "A little lighter than September" with "September 2.8 · Steady"

#### FR-077.AC3 · Loading the read
Status: active

- Given the period's entries are being aggregated
- When the score is not yet available
- Then the score, its word and the comparison stay printed with "Opening your entries…" stated, the tag rows are not yet drawn, and the sleep and steps figures stay

### FR-078 · What lifts you ranks the user's tags
Trace: SCR-14.B02
Status: active

WHEN a period has tags THE SYSTEM SHALL order them by the average mood of the days they appear on, showing each ranked tag's place, tag, average as a word and value, and the number of days behind it, and SHALL NOT rank a tag with fewer than three days.

#### FR-078.AC1 · A ranked row
Status: active

- Given Exercise appears on 9 days of the ranking window averaging 3.4
- When the ranking is shown
- Then its row reads "1", "Exercise", "Light on average · 3.4" and "9 days"

#### FR-078.AC2 · A tag under three days
Status: active

- Given Commute appears on 2 days
- When the ranking is shown
- Then its row reads "–", "Commute", "Not enough days yet" and "2 days", and it is not placed last as if it were the worst

#### FR-078.AC3 · The days behind a tag
Status: active

- Given Exercise has at least 3 days in the window
- When the user taps its row
- Then History opens with those days highlighted and the back control returns to Insight

### FR-079 · The ranking window follows the view
Trace: SCR-14.B02
Status: active

WHEN What lifts you is shown THE SYSTEM SHALL rank tags over the last 30 days in the Week view and over that month in the Month view, stating the window beside the block title.

#### FR-079.AC1 · Week view window
Status: active

- Given the user is on the Week view
- When the ranking is shown
- Then the window beside "What lifts you" reads "Last 30 days"

#### FR-079.AC2 · Month view window
Status: active

- Given the user is on the Month view for October
- When the ranking is shown
- Then the window reads "In October" and the ranked counts are the month's, e.g. "14 days", "11 days", "9 days"

### FR-080 · Sleep and steps beside the period
Trace: SCR-14.B03
Status: active

WHEN Health values are available for the period THE SYSTEM SHALL show the average sleep hours and the average steps with their own day counts beside the period's mood, and SHALL NOT write anything back to Health.

#### FR-080.AC1 · Both figures with their counts
Status: active

- Given 6 days of sleep and 7 days of steps were read for the current week
- When the user reads the Week view
- Then sleep reads "7.1 h" with "avg sleep · 6 days" and steps read "6,420" with "avg steps · 7 days"

#### FR-080.AC2 · Counts may differ
Status: active

- Given October has 19 days recorded and steps were read on 25 days
- When the user reads the Month view
- Then sleep reads "avg sleep · 19 days" and steps read "avg steps · 25 days"

### FR-081 · Health off keeps the figures and names the state
Trace: SCR-14.B03
Status: active

IF Health access is off THE SYSTEM SHALL keep both figures exactly as read, add the line "Sleep and steps are off — allow Health in Settings to see them here." under them, and offer a "Settings" action, without blanking or replacing either figure.

#### FR-081.AC1 · Figures unchanged
Status: active

- Given sleep and steps were read before access was turned off
- When the user opens Insight with Health off
- Then "7.1 h" with "avg sleep · 6 days" and "6,420" with "avg steps · 7 days" are still on screen unchanged

#### FR-081.AC2 · The Settings action
Status: active

- Given the Health-off line is shown
- When the user taps "Settings"
- Then the system Settings page for Health access to the app opens

### FR-082 · The tip on the ranking shows until it is seen
Trace: SCR-14.B05
Status: active

WHEN the ranking is first shown THE SYSTEM SHALL present the tip "Ranked from your own tags" with its body "Tags that came with lighter days rise to the top — each needs 3 days." until it is seen — dismissed through an action or the ranking used, never by leaving the screen (FR-265, CR-15) — offering "Got it" and a ✕ close (CR-33), and SHALL NOT block the screen's primary action.

#### FR-082.AC1 · Dismissed with Got it
Status: active

- Given the tip is shown over What lifts you
- When the user taps "Got it"
- Then the tip closes, the score, tag rows and figures remain readable, and the tip is not shown again on a later opening

#### FR-082.AC2 · Closed with ✕
Status: active

- Given the tip is shown
- When the user taps ✕
- Then the tip closes, the screen stays on Insight, and the tip is not shown again on a later opening

#### FR-082.AC3 · Content behind the tip is unchanged
Status: active

- Given the tip is displayed
- When it is on screen
- Then the score, the comparison, the tag rows and the sleep and steps figures read exactly as before it appeared

### FR-083 · Three periods compared with printed values
Trace: SCR-13.B01
Status: active

WHEN a metric with entries is compared THE SYSTEM SHALL draw the 7-, 30- and 90-day periods as one block each carrying its average, its level word, its length and its recorded-day count, and SHALL state the difference in words under them with the basis named.

#### FR-083.AC1 · The blocks and the difference sentence
Status: active

- Given the user compares Mood and the 90-day average is 2.6 with the last 7 days at 2.9
- When the comparison is shown
- Then each period block prints its value, word, length ("7 days") and count ("6 recorded"), and the sentence reads "Last 7 days: Steady 2.9 — steadier than your 90-day average 2.6."

#### FR-083.AC2 · Reading one period
Status: active

- Given the comparison is drawn
- When the user taps a bar
- Then that period's exact value and the count of days behind it are shown; pressing and holding scrubs across the periods

#### FR-083.AC3 · Fewer than three days
Status: active

- Given the user has 2 days recorded in total
- When Compare opens
- Then it states "A comparison needs 3 days" with "You have 2 days recorded. Check in once more and the bars fill in." and the action "Check in"

#### FR-083.AC4 · The entry is always offered
Status: active

- Given a period with fewer than three days recorded, a period whose previous period is under three days, the loading state or the failed state
- When Insight is read
- Then the way into Compare is still drawn, and no data condition removes it
- And while a comparison sentence exists that line is the entry; otherwise a row reading "Compare" with a trailing arrow opens `SCR-13` for the mood metric
- And the threshold block, the error message and the loading line keep their own copy above that row

#### FR-083.AC5 · No days at all invites the first check-in
Status: active

- Given the user has never checked in
- When Compare opens
- Then it states "A comparison needs 3 days" with "No days recorded yet. Check in today and the bars start filling in." and the action "Check in", and the three periods still print "—", "Not recorded" and "0 recorded" behind the message

### FR-084 · Compare is Plus
Trace: SCR-13.B01, FL-04.E05
Status: active

IF the user is on Free THE SYSTEM SHALL compute all three periods but draw the comparison card and the difference sentence blurred under one "DUOMOOD Plus" pill, keep the metric switch and the scale key usable, and open the paywall on a tap of the blurred area.

#### FR-084.AC1 · The blurred comparison
Status: active

- Given a Free user compares Mood
- When the comparison is shown
- Then the three period blocks and the difference sentence are blurred, the pill "DUOMOOD Plus" sits on the comparison card, and no period is locked on its own

#### FR-084.AC2 · The tap opens the paywall
Status: active

- Given the comparison is blurred
- When the user taps the comparison card or the sentence
- Then the paywall opens with the source recorded as a locked range

#### FR-084.AC3 · After unlocking
Status: active

- Given the user is on Plus
- When the same comparison is opened
- Then nothing is blurred and the sentence names the 90-day basis

### FR-085 · Switching the compared metric
Trace: SCR-13.B02
Status: active

WHEN the user switches between Mood, Energy and Stress THE SYSTEM SHALL keep the chosen periods and draw the selected metric, showing "Not recorded" in place of the bars for a metric with no entries rather than drawing it at zero.

#### FR-085.AC1 · Periods survive the switch
Status: active

- Given the user is reading Mood over 7, 30 and 90 days
- When the user taps "Stress"
- Then the three periods stay as chosen and the stress bars, values and the stress scale key replace the mood ones

#### FR-085.AC2 · A metric with no entries
Status: active

- Given stress was never recorded in the last 7 days
- When Stress is selected
- Then the 7-day period reads "—" and "Not recorded" with "0 recorded" and the note "No stress was recorded in the last 7 days — those days are left out, never counted as Calm."

#### FR-085.AC3 · Gaps inside a period
Status: active

- Given stress was not recorded on 3 of 7 days
- When Stress is selected
- Then the note reads "Stress wasn’t recorded on 3 of 7 days — those days are left out, never counted as Calm."

### FR-086 · The scale key and its numbering
Trace: SCR-13.B03
Status: active

WHEN a metric is compared THE SYSTEM SHALL show that scale's four words once under the bars, numbered 1→4 in the file's own order, and SHALL keep the mood key ascending and the stress key running best to worst.

#### FR-086.AC1 · Mood key
Status: active

- Given Mood is the compared metric
- When the key is shown
- Then it reads "Scale" and "1 Heavy · 2 Unsettled · 3 Steady · 4 Light"

#### FR-086.AC2 · Stress key
Status: active

- Given Stress is the compared metric
- When the key is shown
- Then it reads "1 Calm · 2 Mild · 3 Tense · 4 Overloaded"

#### FR-086.AC3 · A tapped word highlights its days
Status: active

- Given the key is shown
- When the user taps "2 Unsettled"
- Then the days at that level are highlighted in the count line — the recorded-days line of each period block, drawn as "6 recorded" — and no other data changes

### FR-087 · The recap headline and its period
Trace: SCR-20.B01
Status: active

WHEN a recap opens THE SYSTEM SHALL name the period once and state its dominant level with the number of days it holds, with the period switchable between Month and Year.

#### FR-087.AC1 · Month headline
Status: active

- Given October holds 19 days recorded and 9 of them are Steady
- When the Month recap opens
- Then the header reads "Recap", the period reads "October 2026", and the headline reads "October · Mostly" with "Steady" and "9 of 19 days"

#### FR-087.AC2 · Year headline
Status: active

- Given the year holds 45 days recorded and 21 of them are Steady
- When the Year recap opens
- Then the period reads "2026" and the headline reads "2026 · Mostly" with "21 of 45 days"

#### FR-087.AC3 · Switching the period
Status: active

- Given the Month recap is open
- When the user taps "Year"
- Then the same layout shows the year's figures and the Year tab is selected

### FR-088 · The four figures of the record
Trace: SCR-20.B02
Status: active

WHEN the period has entries THE SYSTEM SHALL show four labelled figures — the lightest day with its date and word, the most-used tag on Light days with its day count, the check-in count with the days it falls on, and the change against the previous period — each opening the entries behind it.

#### FR-088.AC1 · The four month figures
Status: active

- Given October's lightest day is Sunday 18 at 3.5, Exercise appears on 3 of 4 Light days, 27 check-ins fall on 19 days, and the month averages 2.7 against September's 2.4
- When the Month recap is read
- Then the figures read "Lightest day" / "Sun 18" / "Light · 3.5"; "On light days" / "Exercise" / "3 of 4 Light days"; "Check-ins" / "27" / "on 19 days"; "Vs September" / "Steadier" / "2.7 vs 2.4"

#### FR-088.AC2 · Year label
Status: active

- Given the Year recap is read
- When the change figure is shown
- Then its label reads "Since you started" with "Steadier" and "Oct 2.7 vs Sep 2.4", and the lightest day reads "Sun 18 Oct"

#### FR-088.AC3 · A figure opens its entries
Status: active

- Given a recap figure is shown
- When the user taps it
- Then History or the entry detail opens on the entries behind that figure

### FR-089 · A recap that has no record to show
Trace: SCR-20.B02
Status: active

IF a period has no completed record or its recap cannot be computed THE SYSTEM SHALL state a message in place of the record with one action, and in the error case SHALL keep the four figures drawn behind it.

#### FR-089.AC1 · Empty month
Status: active

- Given October is not yet finished and the recap is opened
- When the empty state is shown
- Then it reads "Your first recap is on its way" with "October’s recap arrives on 1 Nov. 19 days so far — every check-in counts." and the action "See the month"

#### FR-089.AC2 · Failed recap
Status: active

- Given the recap cannot be computed
- When the error state is shown
- Then it reads "This recap couldn’t be made" with "Your entries are safe. Try again in a moment." and "Try again", and the four figures stay behind it

#### FR-089.AC3 · Nothing recorded in the period
Status: active

- Given the period has no entries at all
- When the recap is opened
- Then it states "Nothing recorded in this period" and offers the previous period

### FR-090 · The share image and its privacy options
Trace: SCR-20.B03
Status: active

WHEN the user opens the share block THE SYSTEM SHALL render a preview of the image with notes and tags off by default, state what the image contains, and SHALL NOT let anything leave the device until the system share is confirmed.

#### FR-090.AC1 · Default contents
Status: active

- Given the user has not changed any share option
- When the share block is shown
- Then "Include notes" and "Include tags" are off, "Preview & share" is the action, and the line reads "The image shows the field, the month and these four figures."

#### FR-090.AC2 · Turning an option on
Status: active

- Given "Include tags" is off
- When the user turns "Include tags" on
- Then the preview shows the tags and the stated contents name the tags before the share is confirmed

#### FR-090.AC3 · Nothing leaves early
Status: active

- Given the preview is open
- When the user has not confirmed the share
- Then no image is saved or sent; if the image cannot be made, a failure is stated with a retry and no empty image is offered

## State machine

| State | Event | Condition | New state | FR |
|---|---|---|---|---|
| Threshold | period opened | fewer than 3 days recorded | Threshold | FR-076 |
| Threshold | check-in saved | the period now has ≥ 3 days | Loading | FR-076 |
| Loading | aggregation completes | entries available | Read | FR-077 |
| Loading | aggregation fails | — | Failed | FR-077 |
| Read | period switched | — | Loading | FR-077 |
| Failed | retry | — | Loading | FR-077 |
| Read | Health access turned off | figures already read | Read (Health-off line) | FR-081 |

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|
| Compare opened with fewer than three days recorded | "A comparison needs 3 days" with the day count and a check-in action; bars stay drawn behind the message | FR-083 |
| A compared metric has no entries | Its periods read "—" and "Not recorded" with "0 recorded"; it is never drawn at zero | FR-085 |
| Compare aggregation fails | States "This comparison couldn’t be computed" with "Try again"; the metric switch stays usable | FR-083 |
| Insight aggregation fails | "This week couldn’t be read" (Week) or "This month couldn’t be read" (Month) above the score with "Try again"; every block stays drawn | FR-077 |
| A tag has fewer than three days | "Not enough days yet" in place of a rank | FR-078 |
| Health access is off | Both figures stay exactly as read with the off line and "Settings" | FR-081 |
| A recap period has no entries | "Nothing recorded in this period" with the previous period offered | FR-089 |
| A recap export fails | States that the image could not be made and offers a retry; never offers an empty image | FR-090 |
| Notes and tags in a share image | Off by default; included only after the user turns them on, and the preview shows exactly what will be shared | FR-090 |

## Self-check

- ✅ Every FR follows exactly one EARS pattern and describes one behaviour
- ✅ Every FR has a Trace to an SCR.B or FL.E and ≥ 1 measurable AC
- ✅ No Swift code or implementation details
- ✅ Relevant NFRs have become FRs (on-device rendering, no Health write-back)
- ✅ State machine (when behaviour has several states) and edge cases are present
- ✅ No contradiction with an NFR
- ✅ Cross-target data FRs: none in this group (no optional target writes data here) — not applicable to this group.
- ✅ Analytics FRs: none — no group-specific KPI event is named for these blocks in 00-market.md — not applicable to this group.

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft | FR-076…FR-090 |
| 0.2 | 2026-10-23 | CR-15: the count line is the recorded-days line of each period block; the Month read failure "This month couldn’t be read"; the ranking tip shows until it is seen | FR-086.AC3, FR-077, FR-082 |
| 0.3 | 2026-10-25 | CR-33: the ranking tip offers "Got it" and ✕; "Open today" removed | FR-082, FR-082.AC2 |
| 0.6 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
