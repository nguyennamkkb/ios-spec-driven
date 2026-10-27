---
spec: 04-wireframes/WF-SCR-13-compare
version: 0.5
status: approved
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-13-compare@0.7
updated: 2026-10-23
---

# WF-SCR-13 · Wireframe Compare
Trace: SCR-13, DD-01, DD-02, DD-03, DD-06
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-13` wins (Figma is the source of truth).

## References

- Screen: SCR-13 — compare mood, energy and stress across 7, 30 and 90 days, so the user can say which period was heavier and by how much
- Surface: iphone · Kind: main
- Governing principles: DD-01 (one accent on the marks, and no filled block on the screen at all) · DD-02 (one comparison per screen; the metric switch is a control, not a second subject) · DD-03 (the number stays primary and the bars only support it) · DD-06 (each level keeps its word, and a metric with no data is named rather than faked) — the screen also has to live by DD-07, checked below
- Option chosen in step 3: A — three period bars with printed values, not a line chart across ninety days
- Screen chrome: the navigation bar and its back control are iOS conventions, named here and not drawn as regions

## Layout regions

### R1 · The metric
- Blocks: SCR-13.B02
- Priority: secondary — the switch that chooses what is compared, not the subject of the screen
- Surface: L0 none — three chips (TOK-41) on the ground, the chosen one filled with the accent; a card around a control would give it the weight of a result (DD-05)
- Relation: sits with the title at the top and stays visible while the comparison below is read; changing the metric keeps the three periods exactly as they were chosen
- Principle: DD-02

### R2 · The comparison
- Blocks: SCR-13.B01
- Priority: primary — the three numbers are the answer the screen exists for, and they are the largest type on it
- Surface: L0 none — the values are type on the ground (elevation.flat TOK-44, screen margin space.m TOK-35), the marks sit on the accent-soft track (TOK-10) directly beneath the value they belong to, and the closing sentence is type on the ground; the three parts are one reading, so no card separates them (DD-03, DD-05)
- Relation: reads before R3 and stays above it; the marks sit directly under the value they belong to, and the closing sentence names the period being compared
- Principle: DD-03

Inside this region, in reading order:
- the three period values, each printed with its own number and word
- one mark per value directly beneath it, scaled by that value
- the difference sentence, which rewrites itself while a mark is held

### R3 · The scale key
- Blocks: SCR-13.B03
- Priority: tertiary — the reference row that keeps the levels readable without hunting for a legend
- Surface: L0 none — the four words of the chosen scale in order, each beside its own mark, as type and marks on the ground
- Relation: sits under R2, once, and never repeats what R2's words already say; tapping a word highlights that level's days in the count line of R2
- Principle: DD-06

## Content slots

- **metric-chip** · control label · source: the three metrics compared · Mood · Energy · Stress · type TOK-30 · color TOK-09 on the chosen chip, TOK-04 on the others · overflow: never truncates
- **period-label** · text · source: the three period lengths · one line each, "7 days" · "30 days" · "90 days" (the 90-day period is Plus, CR-07 · C; on Free its value is replaced by a lock and the word "Plus", and a tap opens SCR-19) · type TOK-31 · color TOK-05 · overflow: never truncates
- **period-value** · number · source: the average of the chosen metric over that period · one decimal, 1.0–4.0 · type TOK-27 · color TOK-04 · overflow: never truncated; monospaced digits so the three values line up and a change does not shift them
- **period-word** · text · source: the word of the nearest level to that average · one of the four PRD §8 words of the chosen scale · type TOK-30 · color TOK-04 · overflow: never truncates
- **period-days** · text · source: the number of days behind that average · one line, "12 days", the number and the word space.xs (TOK-33) apart · type TOK-31 · color TOK-05 · overflow: never truncates
- **bar-mark** · data mark · source: the period's average, drawn as a mark sized by the value · one bar per period, full-round caps, on the accent-soft track (TOK-10) · color TOK-07 · overflow: the bar carries no number of its own; the value sits above it, and the pressed mark is TOK-07
- **difference-line** · text · source: the difference between two periods' averages, in words · one sentence, at most 16 words, "30 days average Steady 2.9 — steadier than the 90-day average 2.6" · type TOK-29 · color TOK-04 · overflow: wraps to two lines, never truncated
- **key-word** · text · source: the four words of the chosen scale, in order · one word each · type TOK-30 · color TOK-04 · overflow: never truncates
- **key-mark** · data mark · source: the level's mark beside its word · one mark per word, sized by the level · color TOK-07 · overflow: not applicable
- **not-recorded** · text · source: a metric with no entries in the period · one line, "Not recorded" · type TOK-31 · color TOK-05 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| metric-chip | tap | switches the metric; the three periods stay exactly as chosen | haptic.select TOK-51 | the period reading is never lost by changing the question (DD-02) |
| period-value | tap | reads the exact value and the count of days behind it | haptic.select TOK-51 | the number carries its own evidence, so no value hides in a tooltip (DD-03) |
| bar-mark | press and hold | holds the bar while the difference line rewrites itself for that period | haptic.select TOK-51 | comparing feels like touching the data rather than reading a report (DD-03) |
| bar-mark | tap | selects that period as the one the difference line names | haptic.select TOK-51 | the user chooses which comparison is stated, instead of being told (DD-03) |
| key-word | tap | highlights the days at that level in the count line of R2 | haptic.select TOK-51 | the word is the level's handle, not a decorative legend (DD-06) |

## States

### WF-SCR-13.S-default · Three periods compared
- R2 shows the three values with their words and their day counts, one mark beneath each value, and one sentence naming the difference
- R1 keeps the chosen metric, and switching it does not move the periods
- R3 states the four words of the chosen scale, in order
- A metric with no entries shows "Not recorded" in place of its values and its bar, while the other two metrics stay readable; an absent scale is never drawn as zero

### WF-SCR-13.S-empty · Not enough days yet
- With fewer than three days recorded, a message block under the metric switch states "A comparison needs 3 days" with "You have 2 days recorded. Check in once more and the bars fill in." and one action, "Check in", into SCR-10
- The periods, their values, their day counts, the marks and the difference sentence stay drawn behind that message, exactly as the default shows them — nothing is blanked and no average is recomputed from the two days
- The metric switch stays usable, so the user can still see which scale has data
- The user does one thing: records another day

### WF-SCR-13.S-loading · The periods are computed
- R1 keeps its shape while the averages are computed
- R2 keeps its place with the values, words and marks drawn and every day count showing "…" instead of a number, so the screen never shows a count that is older than the average beside it; "Opening your entries…" is stated with them
- Nothing animates in: the counts fill in when they are true

### WF-SCR-13.S-error · The comparison could not be computed
- The screen states in the failure colour (TOK-12) that the comparison could not be computed and offers one action to try again
- R1 stays usable, so the user can change the metric or the period while the failure is on screen
- No bar is drawn from partial data

## Adaptivity

- Largest Dynamic Type: the values keep the largest type and the periods of R2 keep their order with each mark beneath its value, the difference line wraps to two lines, and the metric chips wrap into two rows; the column stays within the screen height, as the drawn largest-text frame does
- Smallest supported screen: R2 is kept first — the numbers, the marks and the sentence that answers the question; R3 may be dropped, because it is a reference row and not the answer
- Dark mode: the marks use the accent's dark value on the accent-soft dark track (TOK-07, TOK-10); the values stay in the dark text colour (TOK-04) and no shadow appears anywhere on this screen
- VoiceOver: reading order R1 → R2 → R3; the values are read as three labelled numbers with their words and day counts, the marks are announced as the marks that belong to those numbers rather than as a series, and the difference sentence closes the reading
- Reduce Motion: holding a bar rewrites the difference line instantly, with no scale on the mark and no cross-fade; nothing on the screen animates on load

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One accent family on the marks, and no filled block anywhere on the screen; the chosen chip is a control, not a card |
| DD-02 | One comparison per screen; the metric switch in R1 is a control that keeps the period reading, never a second subject |
| DD-03 | The numbers in R2 are the largest type and the primary region; the marks in R2 only scale the values above them, carry no numbers of their own and have no axis; the difference is stated in words at the end of the same region |
| DD-06 | Each value carries its level's word, and R3 states the four words of the chosen scale with their marks; a metric without data is named, never faked |
| DD-07 | The 90-day comparison is Plus; the 7- and 30-day comparisons stay free, and no claim is made that the data does not support |

- Anti-goals respected: one accent family; zero filled blocks; no gradient and no glow; no card, so no nesting and no token explosion; no orange text below large size; two type families; the chart never appears without its numbers.
- Signature motifs used: the full-round bar with direct labels and no axis (R2); orange marks sized by level on the accent-soft track (R2, R3); the oversized numeral with monospaced digits (R2); the period named as type rather than in a card.
- Vocabulary: PRD §8 words only — Heavy · Unsettled · Steady · Light · Drained · Low · Steady · Charged · Calm · Mild · Tense · Overloaded · "Not recorded" for a metric without data · the periods as day counts.
- Anti-slop scan (style vocabulary section 5): none found — numbers, three marks and one sentence; no decorative icons, no axis, no legend card, no gradients and no shadow layer.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER and no HIGH finding; the values lead, the bars sit under the values they belong to, and the difference is stated rather than implied.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-13 and DD-01, DD-02, DD-03, DD-06
- ✅ Every SCR-13.Bxx block sits in exactly one region — B01 in R2, where the values, the marks and the sentence are one reading, B02 in R1, B03 in R3; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, loading, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No image slot — the screen has no Image need
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Compare · Mood (Retro Dark) | WF-SCR-13.S-default | baseline: R1 metric, R2 three periods, R3 scale key |
| 2 | Compare · Stress · days not recorded (Retro Dark) | — (not drawn) | R3 key swaps to the stress words, a footnote joins R2 |
| 3 | Compare · Not enough days (Retro Dark) | WF-SCR-13.S-empty | a message block under the metric switch ("A comparison needs 3 days" · "You have 2 days recorded…" · "Check in"); the periods stay drawn behind it |
| 4 | Compare · Error (Retro Dark) | WF-SCR-13.S-error | R1 swaps to a retry line; the periods keep their places |
| 5 | Compare · Mood · Free (90 days locked) (Retro Dark) | — (not drawn) | the 90-day period becomes a locked Plus row |
| 6 | Compare · Loading (Retro Dark) | WF-SCR-13.S-loading | R2 keeps the bars and the values; the recorded counts read as ellipses ("…") |
| 7 | Compare · Stress · 7 days not recorded (Retro Dark) | — (not drawn) | the 7-day period reads Not recorded, footnote below |
| 8 | Compare · Mood · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | the periods keep their order at the largest type within the same screen height; no rows are split out |
| 9 | Compare · Mood (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-13, SCR-13.B01…B03 |
| 0.2 | 2026-10-20 | SCR-13.B01 merged into one region (R2, the comparison — the values, the marks and the sentence); the region after it is renumbered and every cross-reference updated | WF-SCR-13, SCR-13.B01 |
| 0.3 | 2026-10-23 | CR-07 · C: the 90-day period is locked for Free users | WF-SCR-13 |
| 0.4 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-13 supersede conflicting slots | WF-SCR-13 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-13, WF-SCR-13.S-default, WF-SCR-13.S-empty, WF-SCR-13.S-loading, WF-SCR-13.S-error, TOK-07 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: DD-07 states 90 days are Plus and 7/30 free; empty state keeps the bars behind the message and quotes "A comparison needs 3 days"; loading keeps real values with "…" counts; largest text no longer claims stacked rows | WF-SCR-13, DD-07, WF-SCR-13.S-empty, WF-SCR-13.S-loading |
