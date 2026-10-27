---
spec: 03-screens/SCR-13-compare
version: 1.1
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-13 · Compare

Trace: F-03
Kind: main
Surface: iphone
Status: active

## Goal

Compare mood, energy and stress across 7, 30 and 90 days, so the user can say which period was heavier and by how much.
Success metric: a comparison read in ≤ 3 taps from opening; the chosen period and metric stay visible while switching the other; ≥ 1 change of period per session when the screen is opened.
First Glance: the chosen metric's three periods as bars with their values printed, because the question is a comparison, not a trend.
Value contract: every bar carries its own number; energy and stress bars are absent where the user recorded nothing, never zero.

## Usage context

- Persona: PER-02 (wants to know whether work weeks are worse) and PER-01 (wants a longer view before an exam period)
- Moment and mood: analytic, curious, occasionally anxious about a bad month
- Comes from: `SCR-14` (a comparison line), `SCR-09` (week line)
- Surface context: iPhone in hand, portrait; a screen dedicated to one comparison

## Functional blocks

### SCR-13.B01 · The comparison
Trace: F-03
Status: active

- Function: show the same metric across three periods as bars with direct values and a stated difference.
- Data: for the chosen metric, three bars (7, 30, 90 days) each with its average and its day count; a line under them stating the difference in words ("30 days average Steady 2.9 — steadier than the 90-day average 2.6"). Compare is a Plus screen (CR-50): a Free user sees all three bars and the difference line computed but blurred, with one "DUOMOOD Plus" pill on the bars card; a tap opens `SCR-19`.
- Actions: tap a bar to read its exact value and the count of days behind it; press and hold to scrub across the periods.
- Drawn: each period is one block carrying its value, its word, its length ("7 days") and the days behind it ("6 recorded"); the difference sentence sits under the three blocks and names its own basis ("Last 7 days: Steady 2.9 — steadier than your 90-day average 2.6.").

### SCR-13.B02 · The metric switch
Trace: F-03
Status: active

- Function: change which scale is compared, without losing the period reading.
- Data: three metrics — Mood · Energy · Stress; metrics with no data are stated as "Not recorded" rather than drawn at zero.
- Actions: switch metric; the periods stay as chosen.
- Drawn: the three metrics are one segmented row at the top of the screen ("Mood", "Energy", "Stress"), above the periods rather than beside them.

### SCR-13.B03 · The scale key
Trace: F-03
Status: active

- Function: keep the levels readable without a legend hunt.
- Data: the four words of the chosen scale, each beside its mark, shown once under the bars; the key is numbered 1→4 in the file's own order: the mood key ascends Heavy→Light (worst to best), the stress key runs Calm→Overloaded (best to worst) ("1 Heavy · 2 Unsettled · 3 Steady · 4 Light"; the stress key runs "1 Calm · 2 Mild · 3 Tense · 4 Overloaded"), the explicit exception to CR-07 · G's best-first order, and the only place on this screen where a list runs worst first.
- Actions: none; tapping a word highlights that level's days in the count line.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b6_08 (G2) | A legend pairing mark, word and count under a dense field | The legend as mark + word + count | Five saturated hues; hue with no word | Yes — DD-06 |
| b6_09 (G3) | The period as the largest word; values as plain rows | Period stated as type; values as rows, not cards | Colour-blocked rows with four hues | Yes — DD-03 |
| b3_20 (G2) | One bar set per screen, full-round caps, direct day labels and no axis | Bars with direct labels; no axis; a screen for one comparison | A second colour for a second metric | Yes — DD-01 and DD-03 |

### Block SCR-13.B01

| Criterion | Option A: three period bars with printed values | Option B: a line chart across 90 days |
|---|---|---|
| Steps to read the comparison | 1 glance at three numbers | Read a line, infer peaks, compare by eye |
| Fit with DD-01 | One accent family on the bars; values printed | A line needs a second visual language and an axis |
| Informed by | b3 G2, b6 G3 | none — no reference in this batch shows a legible 90-day line on a phone |
| Risk / build cost | Three bars and a count per period | A chart with axis, scale and missing-day gaps |
| Accessibility | Three labelled values a screen reader reads in order | A line chart needs a table equivalent |

**Choice:** A — because DD-03 says the number stays primary and a bar with its value is the smallest honest comparison; a line chart over 90 days with gaps would present missing days as a shape rather than as absence.

## Delight moments

- Pressing a bar holds it while the difference line rewrites itself for that period, so comparing feels like touching the data rather than reading a report (DD-03).

## Image need

- none — every mark is the user's own average; a picture would be the only element not derived from their entries.

## Edge cases

- First launch: with fewer than three days recorded, the screen states "A comparison needs 3 days" and offers the check-in.
- No data: a metric with no entries shows "Not recorded" in place of its bars.
- A lot of data: 90 days with full coverage renders three bars and three counts; no additional density is added.
- Error / lost permission: if aggregation fails, the screen states that the comparison could not be computed and offers a retry; the metric switch stays usable.
- Largest text size: the periods keep their order with their values and day counts, the key follows them and the difference sentence wraps; the frame does not grow past the screen height — the column is the same screen-height frame as the default, so the three periods are not split onto rows of their own.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent on the data marks; no filled block on the screen at all |
| DD-02 | One comparison per screen; the metric switch is a control, not a second subject |
| DD-03 | Every bar carries its value; the difference is stated in words under them |
| DD-06 | The scale key gives each level its word; a metric without data is named, never faked |
| DD-07 | The comparison is Plus as a whole; Free sees it blurred (CR-50) |

- Anti-goals respected: one accent family; zero filled blocks; no gradients or glows; at most four containers; no chart without numbers; mood colours only on mood marks.
- Signature motifs used: full-round bars with direct labels and no axis; orange marks sized by level; the period as the screen's largest word.
- Vocabulary: PRD §8 words only — the four levels of each scale, "Not recorded", and the period lengths as days.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); all level words from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind main; matches `_inventory.md`
- ✅ Every block traces to F-03
- ✅ Blocks ordered by value: the comparison, the metric, the key
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first time, empty, error, a lot of data
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- Free state drawn (101:14773): the bars card and the difference card carry the `Plus blur` overlay (background blur 6 on the card, 10 on the sentence, `surface/raised` tint 10%); the bars card holds the `Plus pill` (crown + "DUOMOOD Plus", `block/yellow`); a tap opens `SCR-19` (CR-50).

## States drawn or dropped (CR-09, 2026-10-23)

- Loading: the three values and words stay printed, each period's day count reads "…", and "Opening your entries…" is stated (55:14765).
- A period with no entries for the metric: its value reads "—" and "Not recorded", the bar is an empty dashed track, "0 recorded" (55:14929); when the 7-day period has nothing, the note reads "No stress was recorded in the last 7 days — those days are left out, never counted as Calm."

## Copy as built (CR-10, 2026-10-23)

- Header: "Compare" · the metric chips "Mood" · "Energy" · "Stress"
- Not enough days: "A comparison needs 3 days" · Stress note "…those days are left out, never counted as Calm."
- Not enough days, body: "You have 2 days recorded. Check in once more and the bars fill in." · action "Check in"
- No days at all, body: "No days recorded yet. Check in today and the bars start filling in."
- Loading: "Opening your entries…"
- Error: "This comparison couldn’t be computed" · "Your entries are safe. Try again, or switch to another metric." · action "Try again"
- Stress with gaps: "Stress wasn’t recorded on 3 of 7 days — those days are left out, never counted as Calm."
- Free: locked period reads "—" with "Plus" and "with Plus"
- Scale keys: "Scale" · "1 Heavy" · "2 Unsettled" · "3 Steady" · "4 Light" and "1 Calm" · "2 Mild" · "3 Tense" · "4 Overloaded"

## States drawn (columns, left→right)

CR-13 (2026-10-23): every state below is a column on the 📱 Screens page, in the order the file draws them left to right; the frame name in the table is the reference. The Retro Dark mood comparison is the default, and the Retro Light frame changes appearance only.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | Compare · Mood (Retro Dark) | Default, mood | Three mood periods with values and day counts, the difference sentence, the mood scale key |
| 2 | Compare · Stress · days not recorded (Retro Dark) | Stress with gaps | The stress scale and key; the note states that 3 of 7 days were not recorded and are left out, never counted as Calm |
| 3 | Compare · Not enough days (Retro Dark) | Fewer than three days | A message block under the switch ("A comparison needs 3 days", "You have 2 days recorded…", "Check in"); the bars stay drawn behind it |
| 4 | Compare · Error (Retro Dark) | Comparison failed | A message block under the switch ("This comparison couldn’t be computed") with "Try again"; the bars stay drawn behind it |
| 5 | Compare · Mood · Free (Plus blur) (Retro Dark) | Free | Bars and sentence blurred; one "DUOMOOD Plus" pill on the bars card |
| 6 | Compare · Loading (Retro Dark) | Loading | Values and words stay printed, each day count reads "…", "Opening your entries…" is stated |
| 7 | Compare · Stress · 7 days not recorded (Retro Dark) | 7 days with no stress | The 7-day period reads "—" / "Not recorded" / "0 recorded"; the note reads "No stress was recorded in the last 7 days…" |
| 8 | Compare · Mood · Largest text (AX adapted) · full scroll (Retro Dark) | Largest text size | The same three periods, values, day counts, difference sentence and key at the largest text size; the column is the same screen-height frame as the default (852), so it does not grow past the screen and the periods are not split onto rows of their own |
| 9 | Compare · Mood (Retro Light) | Mood, light appearance | Same content as column 1 in the light appearance |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-13, SCR-13.B01…B03 |
| 0.2 | 2026-10-23 | CR-07 · C: the 90-day bar is Plus; Free sees it locked and the difference line compares 7 with 30 days | SCR-13.B01 |
| 0.3 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-13 |
| 0.4 | 2026-10-23 | CR-09: states drawn / dropped | SCR-13 |
| 0.5 | 2026-10-23 | CR-10: copy as built in Figma | SCR-13 |
| 0.6 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-13, SCR-13.B01…B03 |
| 0.7 | 2026-10-23 | CR-13 review pass 2: DD-07 states 90 days are Plus and 7/30 free; B03 states the key is numbered worst→best as the CR-07 · G exception; edge copy is "A comparison needs 3 days"; largest-text column no longer claims growth; header "Compare" recorded | SCR-13, SCR-13.B03, DD-07 |
| 0.8 | 2026-10-24 | CR-21: tap-to-read popover; energy colour and gap note; scale key highlight | SCR-13.B01, SCR-13.B03 |
| 0.9 | 2026-10-25 | CR-36: the zero-day body invites the first check-in | SCR-13 |
| 1.0 | 2026-10-27 | CR-50: Compare is Plus as a whole; Free sees it blurred; the 90-day bar is no longer locked on its own | SCR-13.B01, DD-07 |
| 1.1 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
