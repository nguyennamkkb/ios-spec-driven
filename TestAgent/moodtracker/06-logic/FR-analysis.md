---
spec: 06-logic/FR-analysis
version: 0.2
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.2
updated: 2026-10-27
---

# FR · Metric analysis

Group scope: the Mood, Energy and Stress analysis pushed from entry detail (`SCR-28.B01`…`B06`), opened from the three cards on `SCR-17`. Edges: none — the push carries the metric and the day, and the paywall opens as a cover.

## Requirements

### FR-274 · Analysis opens from the entry-detail cards
Trace: SCR-28.B01, SCR-17.B02
Status: active

WHEN the user taps the day card, the Energy card or the Stress card on SCR-17 while the day is not being edited THE SYSTEM SHALL push that metric's analysis for that day with the Day tab chosen.

#### FR-274.AC1 · Day tab first
Status: active

- Given the user reads 21 Oct with entries
- When the user taps the day card
- Then the Mood analysis opens with "Day" chosen before "Week", and the switch reads "Day" then "Week"

#### FR-274.AC2 · Nothing opens while editing
Status: active

- Given the day is being edited
- When the user taps the Energy card
- Then no analysis opens and the edit stays open

### FR-275 · The Week tab reads the calendar week
Trace: SCR-28.B02, SCR-28.B03, SCR-28.B04
Status: active

WHEN the Week tab is shown THE SYSTEM SHALL state the calendar week's average with its nearest level's word, its change against the previous week, and its best and lowest days, and draw one bar per day of the week.

#### FR-275.AC1 · Average and delta
Status: active

- Given the week averages 2.9 with 4 recorded days and the previous week averaged 2.5
- When the Week tab opens
- Then the summary reads "This week · Average" with 2.9 and Steady, and a chip reads "▲ 0.4 vs last week"

#### FR-275.AC2 · Empty previous week hides the chip
Status: active

- Given the previous week holds no entry
- When the Week tab opens
- Then the summary shows the average with no delta chip

#### FR-275.AC3 · Best and lowest figures
Status: active

- Given the week holds recorded days
- When the Week tab opens
- Then the figures read "Best day" with its weekday, word and value and "Hardest day" with its weekday, word and value; for Energy they read "Highest day" and "Lowest day", for Stress "Calmest day" and "Most tense"; a tie keeps the later day, and for Stress the best day is the calmest one

#### FR-275.AC4 · Seven bars
Status: active

- Given the week holds recorded days
- When the Week tab opens
- Then seven bars are drawn, the best day ringed and an empty day dashed with "—"

### FR-276 · The Day tab reads one day entry by entry
Trace: SCR-28.B02, SCR-28.B03, SCR-28.B04, SCR-28.B05
Status: active

WHEN the Day tab is shown THE SYSTEM SHALL plot one point per entry on the 00–24 h line, state the day's average against the week's average, and show the same-weekday and yesterday cards.

#### FR-276.AC1 · Points and average
Status: active

- Given 21 Oct holds 3 entries
- When the Day tab opens
- Then the line carries 3 points at their times with the newest ringed, and the summary states the day's mean against the week

#### FR-276.AC2 · Same-weekday card
Status: active

- Given Wednesdays of the previous 8 weeks hold 3 recorded days averaging 2.9
- When the Day tab opens
- Then a card reads "Vs Wednesdays" with 2.9 and "Your Wednesday average"

#### FR-276.AC3 · Same-weekday card needs two days
Status: active

- Given Wednesdays of the previous 8 weeks hold 1 recorded day
- When the Day tab opens
- Then no same-weekday card is shown and the yesterday card takes its place

#### FR-276.AC4 · Yesterday card
Status: active

- Given 20 Oct averaged 3.0
- When the Day tab for 21 Oct opens
- Then a card reads "Vs yesterday" with the weekday, the word and 3.0; with no entry yesterday it reads "No entry yesterday"

### FR-277 · The chart and the summary are Plus
Trace: SCR-28.B02, SCR-28.B03, SCR-19
Status: active

WHEN a Free user opens the analysis THE SYSTEM SHALL blur the summary card and the chart card, keep one "DUOMOOD Plus" pill on the chart, keep the switch, the patterns, Moves with, Tags today and the next step clear, and open the paywall on tap.

#### FR-277.AC1 · Blurred Free read
Status: active

- Given a Free user opens the Mood analysis
- When the Week tab is shown
- Then the summary is blurred with no pill, the chart is blurred with one "DUOMOOD Plus" pill, and "Patterns", "Moves with" and the next step stay clear

#### FR-277.AC2 · The pill opens the paywall
Status: active

- Given a Free user sees the blurred chart
- When the user taps the pill or the blurred area
- Then the paywall opens titled "See what moves your mood"

#### FR-277.AC3 · Plus sees everything
Status: active

- Given a Plus user opens the analysis
- When either tab is shown
- Then no card is blurred and no pill is drawn

### FR-278 · Moves with names one factor
Trace: SCR-28.B05
Status: active

WHEN the 30 days ending on the day hold a tag or habit with at least 2 recorded days with it and at least 2 without it whose means differ by 0.3 or more THE SYSTEM SHALL name the factor with the largest difference under "Moves with" and hide the card when no factor qualifies.

#### FR-278.AC1 · Tags read as tags
Status: active

- Given Work days average 1.2 above the other days over the window
- When the analysis opens
- Then the card names Work with "Days tagged Work were 1.2 steadier."; a fall reads "Days tagged Work were 1.2 heavier."

#### FR-278.AC2 · Habits read as ticks and win a name clash
Status: active

- Given Walk ticks average 1.7 above the other days and Sleep is both a tag and a habit
- When the analysis opens
- Then a ticked habit reads "On days you ticked Walk, mood was 1.7 higher.", a fall reads "On days you ticked Walk, mood was 1.7 lower.", and the shared name is treated as a habit

#### FR-278.AC3 · Energy moves Mood only
Status: active

- Given Mood only, days with Steady or Charged energy average 3.0 above Drained or Low days
- When the analysis opens
- Then the card with no name reads "Days with Steady or Charged energy were 3.0 steadier than Drained or Low ones."; a fall reads "Days with Steady or Charged energy were 3.0 heavier than Drained or Low ones."; the energy split never runs for Energy or Stress, a day with no energy value sits in neither group, and the 2.5 line counts as with

#### FR-278.AC4 · Energy and Stress sentences
Status: active

- Given the Energy analysis with a qualifying factor
- When the analysis opens
- Then a rise reads "Days tagged Work were 0.8 higher in energy." and a fall reads "Days tagged Work were 0.8 lower in energy."; a ticked habit reads "On days you ticked Walk, energy was 0.8 higher." and "On days you ticked Walk, energy was 0.8 lower."; for Stress a rise reads "Days tagged Work were 0.9 more tense." and a fall reads "Days tagged Work were 0.9 calmer.", while a ticked habit reads "On days you ticked Walk, stress was 0.9 higher." and "On days you ticked Walk, stress was 0.9 lower."

### FR-279 · A yesterday line under the value
Trace: SCR-28.B04
Status: active

WHEN yesterday holds a value THE SYSTEM SHALL print one comparison line under the yesterday value from the day average minus yesterday, rounded to 0.1, and print "About the same" for a change under 0.3 either way.

#### FR-279.AC1 · Small changes read the same
Status: active

- Given the day averages 3.0 and yesterday averaged 2.76
- When the Day tab opens
- Then the yesterday card adds "About the same"

#### FR-279.AC2 · Mood and Energy lines
Status: active

- Given the day averages 3.0 and yesterday averaged 2.7
- When the Day tab opens
- Then Mood adds "Steadier today" and a fall adds "Heavier today"; Energy adds "More energy today" and a fall adds "Less energy today"

#### FR-279.AC3 · Stress lines
Status: active

- Given Stress averages 3.5 and yesterday averaged 2.5
- When the Day tab opens
- Then the card adds "A little more tense" and a fall adds "A little calmer"

### FR-280 · Tags today tells the day's story
Trace: SCR-28.B05
Status: active

WHEN the day holds 2 or more entries THE SYSTEM SHALL print one sentence in the Tags today card, preferring a shared tag over the first-to-last move, and show the card with 2 or more entries and no tags whenever the sentence exists.

#### FR-280.AC1 · One shared tag
Status: active

- Given 2 entries both tagged Work
- When the Day tab opens
- Then the card reads "Tags today" with "Work" and "Both entries were tagged Work."; with 3 entries sharing Exercise it reads "All 3 entries were tagged Exercise."

#### FR-280.AC2 · The day moves
Status: active

- Given no shared tag and Unsettled in the morning rising to Light by evening
- When the Day tab opens
- Then Mood reads "Your mood lifted from Unsettled in the morning to Light by evening." and a fall reads "Your mood dipped from Light earlier to Heavy later."; Energy reads "Your energy rose from Low in the morning to Charged by evening." and a fall reads "Your energy dropped from Charged in the morning to Drained later."; Stress reads "Stress rose from Calm in the morning to Overloaded later." and a fall reads "Stress eased from Tense earlier to Mild later."; a first entry at or after 12:00 reads "earlier", a last entry before 17:00 reads "later"

#### FR-280.AC3 · The day holds still
Status: active

- Given no shared tag and Steady first and last
- When the Day tab opens
- Then Mood reads "Your mood stayed Steady through the day."

#### FR-280.AC4 · One entry and missing values
Status: active

- Given one entry only
- When the Day tab opens
- Then with one entry the card reads "One check-in so far. Add another later to see how the day moves."; with 2 entries and fewer than 2 metric values no sentence is printed

### FR-281 · One next step per metric
Trace: SCR-28.B06
Status: active

WHEN the analysis is read THE SYSTEM SHALL offer one next step for the metric and the tab, opening the journal sheet for Mood, a breathing reset for Energy and the Tools tab for Stress.

#### FR-281.AC1 · The four labels
Status: active

- Given the Mood analysis on the Day tab
- When the screen is read
- Then the action reads "Write about today"; on the Week tab it reads "Write about this week"; Energy reads "Try a breathing reset" and Stress reads "Start a 2-minute reset"

#### FR-281.AC2 · Journal is pending
Status: active

- Given the user taps the Mood next step
- When the journal screen is still pending
- Then the sheet opens over the analysis and the analysis keeps its state

### FR-282 · Empty week, loading and error
Trace: SCR-28.B02, SCR-28.B03
Status: active

WHEN the week holds an empty week with fewer than 2 recorded days, or the read is running, or the read fails, THE SYSTEM SHALL keep the screen usable with the switch working and state the condition instead of a score.

#### FR-282.AC1 · An empty week shows no score
Status: active

- Given an empty week with 1 recorded day
- When the Week tab opens
- Then the summary reads "—" with no chip, no figures and no Moves with card, and the bars stay drawn with the recorded day in place

#### FR-282.AC2 · Loading keeps the switch
Status: active

- Given the entries are being aggregated
- When the analysis opens
- Then the screen reads "Opening your entries…" and the Day and Week switch stays usable

#### FR-282.AC3 · Error reuses the Insight copy
Status: active

- Given the read fails
- When the analysis opens
- Then the screen reads "This week couldn’t be read" with "Your entries are safe. Try again, or open History to see each day." and the failing tab can be retried

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|
| Largest text size | every card stacks its lines, the figures pair wraps, and no sentence is clipped | FR-275, FR-276, FR-280 |
| No energy value anywhere in the window | the energy split has no with days and no without days, so Mood falls back to tags and habits | FR-278 |
| Day with entries but no metric value | the points line is empty, the average reads "—", and Tags today still names the tags | FR-276, FR-280 |
| Removed habit ticks stay in the past | only live habits feed Moves with; a removed habit's old ticks still name its days | FR-278 |

## Self-check

- ✅ Every FR follows exactly one EARS pattern and describes one behaviour
- ✅ Every FR has a Trace to an SCR-28.B block and ≥ 1 measurable AC
- ✅ No Swift code or implementation details
- ✅ Empty, loading, error and largest-text states are covered
- ✅ Every quoted string also stands in the SCR-28 copy list

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-27 | First draft: analysis open, Week, Day, Plus lock, Moves with, yesterday line, Tags today, next step, empty and error | FR-274…FR-282 |
| 0.2 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
