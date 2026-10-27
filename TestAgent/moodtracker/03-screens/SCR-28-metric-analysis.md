---
spec: 03-screens/SCR-28-metric-analysis
version: 0.2
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.3
  - 03-screens/_inventory@0.7
updated: 2026-10-27
---

# SCR-28 · Metric analysis

Trace: F-05
Kind: main
Surface: iphone
Status: active

## Goal

Read one metric (Mood, Energy or Stress) across its week and its day, so the user can say what moved it and by how much.
Success metric: the factor behind a heavy or light week is named in ≤ 2 taps from entry detail; the Day and Week tabs never disagree on the day's mean.
First Glance: the metric's week as one average with its delta, or the day as one average with its points, because the question is one metric at one scale.
Value contract: every stated difference prints its value; a day with no entry is never counted as a level.

## Usage context

- Persona: PER-02 (wants to know whether work weeks were worse) and PER-01 (wants a longer view before an exam period)
- Moment and mood: analytic, curious, occasionally anxious about a bad week
- Comes from: `SCR-17` (the day card, the Energy card, the Stress card)
- Surface context: iPhone in hand, portrait; a screen dedicated to one metric at one scale

## Functional blocks

### SCR-28.B01 · The range switch
Trace: F-05
Status: active

- Function: change between the day and the week without losing the metric or the day.
- Data: two ranges — Day · Week; the screen opens on Day for the day it was pushed with.
- Actions: switch range; the metric and the day stay as pushed.
- Drawn: one segmented row at the top of the screen ("Day", "Week"), above the summary rather than beside it.

### SCR-28.B02 · The summary
Trace: F-05
Status: active

- Function: state the period in one average with its nearest level's word and face.
- Data: the week's mean over recorded days with its delta chip against the previous week ("▲ 0.4 vs last week", hidden when the previous week is empty); the day's mean over its entries with its delta against the week; the label reads "This week · Average" on the Week tab and the weekday with "Average" on the Day tab.
- Actions: none.
- Drawn: the metric's colour block carrying the numeral, the word and the delta chip; Plus blurs it with no pill (CR-55).

### SCR-28.B03 · The chart
Trace: F-05
Status: active

- Function: show where the value sat across the period.
- Data: seven bars on the Week tab ("This week · Mood", the best day ringed, an empty day dashed with "—"); one point per entry on the 00–24 h line on the Day tab with the newest ringed and each point labelled with its time and word; a single entry draws a single point and no line.
- Actions: none; the chart is Plus (CR-55): Free sees it blurred with the single "DUOMOOD Plus" pill, and a tap opens `SCR-19`.
- Drawn: the chart card under the summary carrying the same Plus blur treatment as Compare.

### SCR-28.B04 · The figures and the VS cards
Trace: F-05
Status: active

- Function: name the extremes and the two comparisons.
- Data: "Patterns" with the best and lowest day figures ("Best day" and "Hardest day" for Mood, "Highest day" and "Lowest day" for Energy, "Calmest day" and "Most tense" for Stress, each with its weekday, word and value such as "Steady · 2.9"); "Vs Wednesdays" with the same weekday's mean over the previous 8 weeks and "Your Wednesday average" (hidden below 2 days); "Vs yesterday" with the weekday, word and value such as "Wed 3.0", or "No entry yesterday".
- Actions: none.
- Drawn: the two figure cards side by side, then the VS cards side by side (the yesterday card alone when the weekday card is hidden).

### SCR-28.B05 · Moves with and Tags today
Trace: F-05
Status: active

- Function: name what moved with the metric, and tell the day's story.
- Data: "Moves with" names at most one factor — a tag ("Days tagged Work were 1.2 steadier."), a ticked habit ("On days you ticked Walk, mood was 1.7 higher."), or, for Mood only, Steady-or-Charged energy days against Drained-or-Low ones ("Days with Steady or Charged energy were 3.0 steadier than Drained or Low ones.") — hidden when nothing qualifies; "Tags today" carries the day's chips and one sentence ("One check-in so far. Add another later to see how the day moves.", "Both entries were tagged Work.", "Your mood lifted from Unsettled in the morning to Light by evening.").
- Actions: none.
- Drawn: the Moves with card only on the Week tab's patterns; the Tags today card on the Day tab whenever it has chips or a sentence.

### SCR-28.B06 · The next step
Trace: F-05
Status: active

- Function: offer the one thing to do next for the metric and the tab.
- Data: Mood "Write about today" / "Write about this week" (the journal sheet, still a pending screen); Energy "Try a breathing reset" (a Breathe session); Stress "Start a 2-minute reset" (the Tools tab).
- Actions: take the next step; the journal sheet opens over the analysis.
- Drawn: one primary pill under the cards.

## Implementation options

### Pattern research

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b6_08 (G2) | A legend pairing mark, word and count under a dense field | The figure as word + value | Five saturated hues; hue with no word | Yes — DD-06 |
| b3_20 (G2) | One bar set per screen, full-round caps, direct day labels and no axis | Bars with direct labels; no axis; a screen for one comparison | A second colour for a second metric | Yes — DD-01 and DD-03 |
| SCR-13.B01 | The comparison as bars with printed values | The difference stated in words under the blocks | A line chart with an axis and gaps | Yes — DD-03 |

### Block SCR-28.B03

| Criterion | Option A: bars on Week, points on Day | Option B: one line chart on both tabs |
|---|---|---|
| Steps to read the week | 1 glance at seven labelled bars | Read a line, infer peaks, compare by eye |
| Fit with DD-01 | One accent family on the data marks; values printed | A line needs a second visual language and an axis |
| Informed by | SCR-13 (bars with direct labels) | none — no reference in this batch shows a legible 7-day line on a phone |
| Risk / build cost | Two small components with direct labels | A chart with axis, scale and missing-day gaps |
| Accessibility | Labelled values a screen reader reads in order | A line chart needs a table equivalent |

**Choice:** A — because DD-03 says the number stays primary and a bar with its value is the smallest honest comparison; the Day tab keeps one point per entry because entries, not days, are the day's data.

## Delight moments

- The newest point arrives ringed on the day line, so the latest check-in reads as the head of the day rather than one dot among many (DD-03).

## Image need

- none — every mark is the user's own average or entry; a picture would be the only element not derived from their entries.

## Edge cases

- First launch: a week with fewer than two recorded days states no score — the summary reads "—" with no chip and no figures, while the bars stay drawn.
- No data: a metric with no entries reads "—" and "Not recorded" in place of its figures.
- A lot of data: 30 days behind Moves with render one card and one sentence; no additional density is added.
- Error / lost permission: if aggregation fails, the screen states that the week could not be read and offers a retry; the range switch stays usable.
- Largest text size: the summary, chart, figures, VS cards and sentences keep their order and wrap; the figures pair stacks; nothing is clipped.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent on the data marks; no filled block on the screen at all except the summary |
| DD-02 | One metric per screen; the range switch is a control, not a second subject |
| DD-03 | Every average carries its value; every difference is stated in words under it |
| DD-06 | Every figure gives its level's word; a metric without data is named, never faked |
| DD-07 | The summary and the chart are Plus; Free sees them blurred with one pill (CR-55) |

- Anti-goals respected: one accent family; zero gradients or glows; at most four containers; no chart without numbers; mood colours on mood marks only.
- Signature motifs used: full-round bars with direct labels and no axis; the period as the screen's largest word; level discs sized by level.
- Vocabulary: PRD §8 words only — the four levels of each scale, "Not recorded", and the period lengths as days.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); all level words from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind main; matches `_inventory.md`
- ✅ Every block traces to F-05
- ✅ Blocks ordered by value: the switch, the summary, the chart, the figures, the factors, the next step
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first time, empty, error, a lot of data
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-55, 2026-10-27)

- Open: tapping the day card, the Energy card or the Stress card on `SCR-17` pushes that metric's analysis for that day, Day tab first; the cards do nothing while `SCR-17` is editing. Figma: Week `102:17465` (Mood) / `102:17225` (Energy) / `102:17345` (Stress), Day `102:18946` (Mood) / `102:18756` (Energy) / `102:18852` (Stress), one entry `102:19214`, chevrons `102:19208` / `102:19210` / `102:19212`.
- Plus: Free sees the chart (both tabs, with the pill) and the summary card (no pill) blurred; a tap opens `SCR-19` titled "See what moves your mood". Switch, Patterns, Moves with, Tags today and the next step stay clear. Overlays: summary Energy W `102:19327`, Stress W `102:19332`, Mood W `102:19337`, Energy D `102:19342`, Stress D `102:19347`, Mood D `102:19357`; chart Energy W `102:19292`, Stress W `102:19297`, Mood W `102:19302`, Energy D `102:19307`, Stress D `102:19312`, Mood D `102:19317`, Mood D one entry `102:19322`.
- Next step: Mood "Write about today" / "Write about this week" opens the journal sheet (still a pending screen); Energy "Try a breathing reset" opens a Breathe session; Stress "Start a 2-minute reset" opens the Tools tab.
- Not built: AI read cards (slice 4); the line under VS YESTERDAY and the several-entry Tags today sentences are specified in `FR-analysis` (CR-56).

## States drawn or dropped (CR-55, 2026-10-27)

- Day (all three metrics): the 00–24 h line with one point per entry, the day average against the week, "Vs Wednesdays", "Vs yesterday" and "Tags today" with its sentence.
- One entry: a single point with no line and "One check-in so far. Add another later to see how the day moves."
- Free (Plus blur): summary and chart blurred, one "DUOMOOD Plus" pill on the chart; the same on all three metrics and both tabs.
- Empty week (fewer than 2 days): no score, no chip, no figures and no Moves with card; the bars stay drawn.
- Loading: "Opening your entries…" with the switch usable.
- Error: "This week couldn’t be read" with "Your entries are safe. Try again, or open History to see each day." and a retry.
- Dropped: the light appearance and the Empty Week frames are still to be drawn (plan 17 slice 3 gap).

## Copy as built (CR-55, CR-56, 2026-10-27)

- Switch: "Day" · "Week"
- Week summary: "This week · Average" · delta chip "▲ 0.4 vs last week"
- Week chart: "This week · Mood"
- Figures: "Best day" · "Hardest day" · "Highest day" · "Lowest day" · "Calmest day" · "Most tense" · value "Steady · 2.9"
- Same weekday: "Vs Wednesdays" · "Your Wednesday average"
- Yesterday: "Vs yesterday" · value "Wed 3.0" · "No entry yesterday" · line "About the same" · "Steadier today" · "Heavier today" · "More energy today" · "Less energy today" · "A little more tense" · "A little calmer"
- Moves with: "Moves with" · "Days with Steady or Charged energy were 3.0 steadier than Drained or Low ones." · "Days with Steady or Charged energy were 3.0 heavier than Drained or Low ones." · "On days you ticked Walk, mood was 1.7 higher." · "On days you ticked Walk, mood was 1.7 lower." · "On days you ticked Walk, energy was 0.8 higher." · "On days you ticked Walk, energy was 0.8 lower." · "On days you ticked Walk, stress was 0.9 higher." · "On days you ticked Walk, stress was 0.9 lower." · "Days tagged Work were 1.2 steadier." · "Days tagged Work were 1.2 heavier." · "Days tagged Work were 0.8 higher in energy." · "Days tagged Work were 0.8 lower in energy." · "Days tagged Work were 0.9 more tense." · "Days tagged Work were 0.9 calmer."
- Tags today: "Tags today" · "One check-in so far. Add another later to see how the day moves." · "Both entries were tagged Work." · "All 3 entries were tagged Exercise." · "Your mood lifted from Unsettled in the morning to Light by evening." · "Your mood dipped from Light earlier to Heavy later." · "Your energy rose from Low in the morning to Charged by evening." · "Your energy dropped from Charged in the morning to Drained later." · "Stress rose from Calm in the morning to Overloaded later." · "Stress eased from Tense earlier to Mild later." · "Your mood stayed Steady through the day." · time phrases "in the morning" · "earlier" · "by evening" · "later"
- Next step: "Write about today" · "Write about this week" · "Try a breathing reset" · "Start a 2-minute reset"
- Paywall: "DUOMOOD Plus" · "See what moves your mood"
- Loading: "Opening your entries…"
- Error: "This week couldn’t be read" · "Your entries are safe. Try again, or open History to see each day."

## States drawn (columns, left→right)

CR-55 (2026-10-27): every state below is a column on the 📱 Screens page, in the order the file draws them left to right; the frame name in the table is the reference. The Retro Dark frames are the default; no Retro Light frame is drawn yet.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | Mood analysis · Week (102:17465) | Default | Week summary, 7 bars, figures, Moves with, next step |
| 2 | Energy analysis · Week (102:17225) | Default | Same blocks in the Energy accent |
| 3 | Stress analysis · Week (102:17345) | Default | Same blocks in the Stress accent |
| 4 | Mood analysis · Day (102:18946) | Day | Day summary, 00–24 h line, VS cards, Tags today |
| 5 | Energy analysis · Day (102:18756) | Day | Same blocks in the Energy accent |
| 6 | Stress analysis · Day (102:18852) | Day | Same blocks in the Stress accent |
| 7 | Mood analysis · Day · One entry (102:19214) | One entry | A single point with no line and the one-entry sentence |
| 8 | Mood analysis · Week · Free (Plus blur) | Free | Summary and chart blurred, one pill on the chart |
| 9 | Mood analysis · Week · Empty | Empty week | No score, no chip, no figures and no Moves with card |
| 10 | Analysis · Loading | Loading | Values stay printed with "Opening your entries…" |
| 11 | Analysis · Error | Error | The Insight error copy with a retry |
| 12 | Analysis · Largest text | Largest text | The same blocks at the largest text size; figures stack |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-27 | First draft: range switch, summary, chart, figures, Moves with, Tags today, next step | SCR-28, SCR-28.B01…B06 |
| 0.2 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
