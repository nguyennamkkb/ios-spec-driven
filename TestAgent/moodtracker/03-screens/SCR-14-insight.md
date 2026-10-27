---
spec: 03-screens/SCR-14-insight
version: 1.2
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-14 · Insight

Trace: F-05
Kind: main
Surface: iphone
Status: active

## Goal

Read the week or month as one score, one comparison and the tags that travel with lighter days, so the user learns what to repeat.
Success metric: the week's score and comparison read in ≤ 5 s; ≥ 30 % of insight views open a tag's days; the score is present the first time three days are recorded.
First Glance: the score and its comparison sentence, because a single number with a comparison is what the user came for.
Value contract: every figure is computed from the user's own entries, on device, with the days behind each line shown.

## Usage context

- Persona: PER-01 (wants to see whether the week was really bad) and PER-02 (wants to know what lifts a work week)
- Moment and mood: reflective, sometimes vulnerable; can read a number as a verdict if the words are careless
- Comes from: `SCR-09` week line, `SCR-12` counts, `SCR-05` (the first reading)
- Surface context: iPhone in hand, portrait; range switch month and week

## Functional blocks

### SCR-14.B01 · The score and its comparison
Trace: F-05
Status: active

- Function: state the period's mood as one score with its word, and compare it with the previous period in words.
- Data: the mean with one decimal plus the nearest level's word ("2.9 · Steady") and its face (TOK-66), the previous period's value, the difference ("steadier than last week"), and the count of days behind it.
- Actions: switch the period; press and hold to read the exact value and the number of entries; tap the comparison line to open `SCR-13`.
- Drawn: the period is named once with its range and its day count ("This week", "19–25 Oct · 4 days recorded"); the previous period's value sits under the comparison sentence with its own word ("Last week 2.4 · Unsettled").
- The entry to `SCR-13` is never hidden by missing data (FR-083.AC4): while a comparison sentence exists it is that line; when the current or the previous period is under three days, the failed state or the loading state, the block ends with a row reading "Compare" and a trailing arrow, drawn like the comparison line (body text, the same tap target) and opening `SCR-13` for the mood metric. The threshold block (`SCR-14.B04`), the error message and the loading line keep their own copy and sit above that row.

### SCR-14.B02 · What lifts you
Trace: F-17
Status: active

- Function: rank the user's own tags by the average mood of the days they appear on, with the day count behind each line.
- Data: an ordered list — tag, the day's average word and value, the number of days ("Exercise — Light on average · 9 days"); tags with fewer than three days shown as "not enough days yet" instead of a rank. The ranking window is stated beside the block title: the Week view ranks over the last 30 days ("Last 30 days"), because a single week rarely gives a tag its 3 days; the Month view ranks over that month ("In October").
- Actions: open the days behind a tag in `SCR-12` with those days highlighted; no action changes data here.
- Drawn: each ranked row reads its place, its tag, the average as a word and a value, and the days behind it ("1 Exercise Light on average · 3.4 9 days"); an unranked tag is drawn with a dash in place of its place ("– Commute Not enough days yet 2 days").

### SCR-14.B03 · Sleep and steps beside the mood
Trace: F-13
Status: active

- Function: show the HealthKit values the user allowed, beside the period's mood, so the week can be read with context.
- Data: average sleep hours ("7.1 h") and average steps ("6,420"), each with its day count ("avg sleep · 6 days", "avg steps · 7 days"); when the permission is off both figures stay on screen exactly as read and no figure is blanked or replaced, because the two numbers are the record the user already allowed to be read.
- Actions: open Settings to change the permission; nothing is written back to Health.
- Drawn: with Health off, the two figures stay on screen and one line under them states "Sleep and steps are off — allow Health in Settings to see them here." with a "Settings" action.

### SCR-14.B04 · The threshold for an insight
Trace: F-05
Status: active

- Function: say plainly when there is not enough data to make a claim.
- Data: "Three days make a week readable; you have 2" with the days recorded; no partial score is invented.
- Actions: open the check-in.
- Drawn: the threshold block replaces the score block only; the period line stays and a rule line is added under it ("This week" above "This week · 2 days recorded"), the block states "Not readable yet" and "Three days make a week readable; you have 2. No score is guessed until then.", and the tag block carries its own rule line ("Tags are ranked once each has 3 days. Work has 2, Sleep has 1.").

### SCR-14.B05 · The tip on what lifts you
Trace: F-17
Status: active

- Function: say once, before the ranking is read as a verdict, what the order means and what it takes to enter it.
- Data: the tip title "Ranked from your own tags" and its body "Tags that came with lighter days rise to the top — each needs 3 days."
- Actions: "Got it" or the ✕ dismisses the tip and the screen stays on Insight (CR-33); the tip shows until it is seen (dismissed through an action or the ranking used; leaving the screen does not count, CR-15) and never blocks a primary action (CR-12).
- Drawn: a TipKit popover floating over the What lifts you block, with the two actions beside it; the score, the tag rows and the sleep and steps figures stay readable behind it, and nothing on the screen changes while it is shown.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b5_02 Insight Timer (G1) | Two named analysis sections, one chart per section, a period control beside each title | Named sections with a one-line explanation; period beside the title | Emoji on a chart; colour-only series | Partly: the section split and explanation fit; the encoding does not (DD-06) |
| b3_20 (G2) | The comparison stated in words under the number | Words carry the comparison | A second colour for a second metric | Yes — DD-03 |
| b6_01 (G1) | A counts row above the field and an explicit hand-off to deeper analysis | The explicit hand-off to the days behind a figure | Emoji faces | Yes — DD-03 |

### Block SCR-14.B02

| Criterion | Option A: a ranked list with day counts | Option B: a correlation score per tag with a chart |
|---|---|---|
| Steps to answer "what lifts me" | 1 glance at the order | Read a score, then interpret what it means |
| Fit with DD-01 | One accent on the leading tag's mark | A chart adds a second accent surface to a text-led screen |
| Informed by | b6 G1, b3 G2 | F-15's experiment surface, which is a later release |
| Risk / build cost | Sort by mean with a minimum-day rule | A correlation computation plus a chart plus a caveat |
| Accessibility | Rows of words and numbers | A chart needs a table equivalent and a bigger caveat |

**Choice:** A — because F-17 asks for a ranking with the number of days behind each line, and a correlation score is F-15's later, separate surface; DD-03 also keeps a number with its words ahead of any chart.

## Delight moments

- The leading tag line ends with the days behind it ("Exercise — Light on average · 9 days"), so the user can trust the claim and see it is theirs (DD-03).

## Image need

- none — every block on this screen is computed from the user's record.

## Edge cases

- First launch: until three days exist the threshold block replaces the score block only; the period line, What lifts you with its own rule line and the sleep and steps figures stay (FR-076.AC2).
- No data: no score is shown; the threshold block stands where the score was, with "Check in", and the other blocks stay drawn with their own empty or rule lines (FR-076.AC2).
- Milestone line: when the period earned a badge a milestone line on this screen pushes `SCR-16` with that badge open (FR-178). The line is spec-level: no frame draws it yet, and it needs a frame in the file (CR-13 rule 3, CR-15). Its words are the badge's own — the name from `SCR-16` ("First week") then its reason ("7 days with a check-in") — for the most recently earned badge of the visible period, with a chevron; a failed badge read draws no line (CR-26).
- A lot of data: a month or a year of tags still lists at most the user's own set; the list is ordered, not paginated.
- Error / lost permission: HealthKit denied → the two figures stay as read and a line under them states they are off, with a Settings action; an aggregation failure states it and keeps the period switch usable.
- A tag with too few days: stated as "not enough days yet", never ranked last as if it were worst.
- Largest text size: the score wraps under its word; tag rows stack their count line.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent: the leading tag's mark and the score's mark; no filled block |
| DD-02 | One subject — the period's read; tags and context follow it in value order |
| DD-03 | The score, its word and the comparison sentence lead; no chart carries the meaning alone |
| DD-06 | Every figure carries a word, a day count and the level's face (TOK-66); "not enough days yet" replaces a false rank |
| DD-07 | No generated advice, no invented correlation, and the read is free |

- Anti-goals respected: one accent family; zero filled blocks; no gradients; at most four containers; no chart without numbers.
- Signature motifs used: the oversized numeral with a smaller unit; the comparison in words; the period as the screen's largest word.
- Vocabulary: PRD §8 words only — the four mood levels, tag labels, and "Not recorded" for absent values.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); every level word from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind main; matches `_inventory.md`
- ✅ Every block traces to an F, and B05 to its tip id (F-05, F-17, F-13, TIP-05)
- ✅ Blocks ordered by value: score, tags, context, threshold, then the one-time tip on the ranking
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first time, empty, error, a lot of data
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD (correlation experiments remain F-15, a later release)

## Design decisions from Figma (CR-08, 2026-10-23)

- "Not enough days" replaces **only the score block**; What lifts you (with its 3-day rule line) and sleep/steps stay visible (#23).

## States drawn or dropped (CR-09, 2026-10-23)

- Loading: the score, its word and the comparison stay printed, "Opening your entries…" stands at the top of the read, the tag rows are not yet drawn and the sleep and steps figures stay (55:15015).
- Error: the failure is stated above the score ("This week couldn’t be read") with "Try again"; the score, comparison, tag rows and figures stay drawn under it (55:15120).

## Copy as built (CR-10, 2026-10-23)

Quoted verbatim from the Insight frames as drawn on the 📱 Screens page.

- Header: "Insight" with the period tabs "Week" · "Month"; period line "This week" · "19–25 Oct · 4 days recorded" · month "October" · "1–25 Oct · 19 days recorded"
- Comparison: "Steadier than last week" · "Last week 2.4 · Unsettled" · month score "3.0 · Steady" · "A little lighter than September" · "September 2.8 · Steady"
- What lifts you: "What lifts you" · window "Last 30 days" · "In October" · rows week "1" "Exercise" "Light on average · 3.4" "9 days" · "2" "People" "Steady on average · 3.0" "6 days" · "3" "Sleep" "Steady on average · 2.8" "5 days" · month "14 days" / "11 days" / "9 days" · unranked "–" "Commute" "Not enough days yet" "2 days"
- What lifts you, tip (TIP-05): "Ranked from your own tags" · "Tags that came with lighter days rise to the top — each needs 3 days." · "Got it" · ✕ ("Open today" removed, CR-33)
- Health: "7.1 h" "avg sleep · 6 days" · "6,420" "avg steps · 7 days" · month "avg sleep · 19 days" · "avg steps · 25 days" (steps cover 25 days where 19 were recorded)
- Not enough days: "This week · 2 days recorded" · "Not readable yet" · "Three days make a week readable; you have 2. No score is guessed until then." · action "Check in" · "Tags are ranked once each has 3 days. Work has 2, Sleep has 1."
- Health off: "Sleep and steps are off — allow Health in Settings to see them here." · action "Settings"
- Loading: "Opening your entries…"
- Error: "This week couldn’t be read" · "Your entries are safe. Try again, or open History to see each day." · action "Try again"
- Error on the Month view (spec-level, CR-15): "This month couldn’t be read", with the same body and "Try again"

## States drawn (columns, left→right)

CR-13 (2026-10-23): every state below is a column on the 📱 Screens page, in the order the file draws them left to right; the frame name in the table is the reference. The Retro Dark week is the default, and the Retro Light frame changes appearance only.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | Insight · Week (Retro Dark) | Default, week | Score 2.9 with "Steadier than last week", the ranking over the last 30 days (Exercise 3.4 · 9 days, People 3.0 · 6 days, Sleep 2.8 · 5 days, Commute unranked), sleep and steps over 6 and 7 days |
| 2 | Insight · Month (Retro Dark) | Month | Period reads "October" and "1–25 Oct · 19 days recorded"; the score is 3.0 · Steady with "A little lighter than September"; the tag window reads "In October" and its counts are 14, 11 and 9 days; sleep covers 19 days and steps 25 |
| 3 | Insight · Not enough days (Retro Dark) | Fewer than three days | Only the score block is replaced: "Not readable yet" with the three-day rule and "Check in", under the period line and its new rule; the What lifts you title and its own rule line stay, and the sleep and steps figures stay |
| 4 | Insight · Health access off (Retro Dark) | Health access off | The same week with both figures unchanged, plus a line under them stating they are off and a "Settings" action |
| 5 | Insight · Loading (Retro Dark) | Loading | The score and comparison are printed, "Opening your entries…" stands in the read, the tag rows are absent, the figures stay |
| 6 | Insight · Error (Retro Dark) | Read failed | A message above the score ("This week couldn’t be read") with "Try again"; every block stays drawn below it |
| 7 | Insight · Week · Largest text (AX adapted) · full scroll (Retro Dark) | Largest text size | The frame grows past the screen height; the score wraps under its word and each tag row stacks its count line |
| 8 | Insight · Week (Retro Light) | Week, light appearance | Same content as column 1 in the light appearance |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft; What lifts you added as a block per F-17 | SCR-14, SCR-14.B01…B04 |
| 0.2 | 2026-10-20 | CR-02 applied: the mood level now also carries its face (TOK-66) beside the PRD §8 word | SCR-14, SCR-14.B01, DD-06, TOK-66 |
| 0.3 | 2026-10-23 | Ranking window of What lifts you stated: last 30 days on Week, the month on Month | SCR-14.B02 |
| 0.4 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-14 |
| 0.5 | 2026-10-23 | CR-09: states drawn / dropped | SCR-14 |
| 0.6 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-14, SCR-14.B01…B04 |
| 0.7 | 2026-10-23 | CR-13 review pass 2: TIP-05 added as SCR-14.B05 with its copy; People and Sleep rows, the Month score "3.0 · Steady" and the Month health counts recorded; Health off keeps its figures; the upper-case period rule is added rather than replacing the period line; header "Insight" recorded | SCR-14, SCR-14.B05, TIP-05, SCR-14.B03, SCR-14.B04 |
| 0.8 | 2026-10-23 | CR-15: the threshold replaces the score block only (FR-076.AC2); the milestone line (FR-178) recorded as needing a frame; the Month error copy; TIP-05 shows until seen | SCR-14, SCR-14.B04, SCR-14.B05 |
| 0.9 | 2026-10-24 | CR-21: difference words and arrow; month threshold copy; hold-to-read popover; Health off and error keep the figures and blocks | SCR-14.B01, SCR-14.B03, SCR-14.B04 |
| 1.0 | 2026-10-25 | CR-33: TIP-05 offers "Got it" and ✕; "Open today" removed | SCR-14.B05 |
| 1.1 | 2026-10-25 | CR-36: the Compare entry is never hidden by missing data; the row reads "Compare" when no comparison sentence exists | SCR-14.B01 |
| 1.2 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
