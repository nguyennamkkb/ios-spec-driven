---
spec: 04-wireframes/WF-SCR-14-insight
version: 0.5
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-14-insight@0.7
updated: 2026-10-27
---

# WF-SCR-14 · Wireframe Insight
Trace: SCR-14, DD-01, DD-02, DD-03, DD-06, DD-07
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-14` wins (Figma is the source of truth).

## References

- Screen: SCR-14 — read the week or month as one score, one comparison and the tags that travel with lighter days, so the user learns what to repeat
- Surface: iphone · Kind: main
- Governing principles: DD-01 (one accent on the score's mark and the leading tag's mark, and no filled block) · DD-02 (one subject — the period's read; the tags and the context follow it) · DD-03 (the score, its word and the comparison sentence lead; no chart carries the meaning alone) · DD-06 (every figure carries a word, a day count and the level's face) · DD-07 (no generated advice, no invented correlation, and the read is free)
- Option chosen in step 3: A — a ranked list with day counts, not a correlation score with a chart
- Screen chrome: the navigation bar and its back control are iOS conventions, named here and not drawn as regions

## Layout regions

### R1 · The score and its comparison
- Blocks: SCR-14.B01
- Priority: primary — the score and the sentence that compares it are the whole reason the screen is opened
- Surface: L0 none — the score is the largest type on the screen (TOK-27) with its word and face, and the comparison sentence is body type directly under it, both on the ground (elevation.flat TOK-44, screen margin space.m TOK-35); a card would box a number that has to read as the answer (DD-03, DD-05)
- Relation: reads before R2 and R3 and stays visible while they scroll, because the tags and the context are only meaningful against this score; the score's mark is the one accent in this region
- Principle: DD-03

### R2 · What lifts you
- Blocks: SCR-14.B02
- Priority: secondary — the next question after the score: what repeats with the lighter days
- Surface: L0 none — the user's own tags as rows of type on the ground, each row a name, a word with its value and a day count; the list is text, so it gets no card (DD-05)
- Relation: directly under R1, and each row ends with the days behind it, so a claim always shows its evidence; the title row carries the ranking window on the right — "Last 30 days" on Week, "In October" on Month — so the day counts never exceed what the window can hold; tapping a row opens SCR-12 with those days highlighted
- Principle: DD-03

### R3 · Sleep and steps beside the mood
- Blocks: SCR-14.B03
- Priority: tertiary — context that helps the user read the week, one level below the claim
- Surface: L0 none — two values with their day counts as type on the ground
- Relation: under R2; when the permission is off the two values stay as read and one line under them states they are off, so the context is never faked and never silently dropped
- Principle: DD-07

### R4 · The threshold for an insight
- Blocks: SCR-14.B04
- Priority: primary — the honest limit, and the only thing in R1 until the user has enough days
- Surface: L0 none — one sentence and one action on the ground; the statement needs no container to be believed (DD-05)
- Relation: replaces R1's score block only; R2, R3 and the period line stay as they are, and it is never shown next to a partial score
- Principle: DD-07

## Content slots

- **period-label** · text · source: the period shown · one line, "This week" or "March" · type TOK-26 · color TOK-04 · overflow: never truncates
- **score-value** · number · source: the period's mean mood, one decimal · 1.0–4.0 · type TOK-27 · color TOK-04 · overflow: never truncated; monospaced digits, so the value does not shift when the period changes
- **score-word** · text · source: the word of the nearest level to the score · one of Heavy · Unsettled · Steady · Light · type TOK-30 · color TOK-04 · overflow: never truncates
- **score-face** · icon · source: the TOK-66 face of the nearest level, tinted at runtime with that level's colour · one of four · color TOK-14…TOK-17 · overflow: not applicable; decorative for VoiceOver
- **score-mark** · data mark · source: the score, drawn as a mark sized by the value · one bar on the accent-soft track (TOK-10) · color TOK-07 · overflow: not applicable
- **score-days** · text · source: the number of days behind the score · one line, "5 of 7 days" · type TOK-31 · color TOK-05 · overflow: never truncates
- **comparison-line** · text · source: the difference against the previous period, in words · one sentence, at most 12 words, "steadier than last week" · type TOK-29 · color TOK-04 · overflow: wraps to two lines, never truncated
- **previous-value** · text · source: the previous period's mean · one line, "last week 2.4" · type TOK-31 · color TOK-05 · overflow: never truncates
- **tag-name** · text · source: the user's own tag · 1–3 words · type TOK-29 · color TOK-04 · overflow: one line, wraps to two
- **tag-mean** · text · source: the average mood of the days the tag appears on, with its word · one line, "Light on average" · type TOK-29 · color TOK-04 · overflow: wraps to two lines
- **tag-days** · text · source: the number of days behind the tag · one line, "9 days" · type TOK-31 · color TOK-05 · overflow: never truncates
- **tag-not-enough** · text · source: a tag with fewer than three days · one line, "not enough days yet" · type TOK-31 · color TOK-05 · overflow: never truncates
- **sleep-value** · number · source: the average sleep hours of the period · one decimal, 4.0–9.0 · type TOK-30 · color TOK-04 · overflow: never truncated
- **steps-value** · number · source: the average steps of the period · an integer, 2,000 to 15,000, written with a thousands separator · type TOK-30 · color TOK-04 · overflow: never truncated
- **context-days** · text · source: the number of days behind each context value · one line, "5 days" · type TOK-31 · color TOK-05 · overflow: never truncates
- **threshold-line** · text · source: how many days a readable week needs, and how many the user has · one sentence, "Three days make a week readable; you have 2" · type TOK-29 · color TOK-04 · overflow: wraps to two lines, never truncated

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| period-label | tap | switches the period between the week and the month, and the score, the comparison and the tag list follow it | haptic.select TOK-51, motion.transition TOK-49 | the period is the only thing that changes, so the read stays a read (DD-02) |
| score | press and hold | reads the exact value and the number of entries behind it | haptic.select TOK-51 | the number carries its own evidence instead of hiding in a tooltip (DD-03) |
| tag-row | tap | opens SCR-12 with that tag's days highlighted | haptic.select TOK-51 | every claim shows the days behind it, and the user can check them (DD-03) |
| sleep-value or steps-value | tap | opens Settings to change the HealthKit permission | haptic.select TOK-51 | the context is the user's to allow or refuse, and it is never written back to Health (DD-07) |
| threshold action | tap | opens SCR-10 for a check-in | haptic.select TOK-51 | the screen asks for the missing days instead of inventing a partial score (DD-07) |

- Milestone line: drawn under the score block when the visible period earned a badge, naming that badge and its reason, tapping through to `SCR-16` with it open (FR-178, CR-26).

## States

### WF-SCR-14.S-default · A readable period
- R1 carries the score, its word, its face, the days behind it and the comparison sentence, with the previous period's value beside that sentence
- R2 lists the user's own tags, ordered by the average of the days they appear on, each row ending with its day count
- R3 keeps both figures and their day counts, and adds the off line with its Settings action
- The leading tag's mark is the one accent in R2, and nothing on the screen is filled orange

### WF-SCR-14.S-empty · Not enough days yet
- R4 replaces R1's score block only: the period line stays, a rule is added under it ("This week · 2 days recorded"), and one block states "Not readable yet" with "Three days make a week readable; you have 2. No score is guessed until then." and one action, "Check in", into SCR-10
- R2 keeps its title and its own rule line ("Tags are ranked once each has 3 days. Work has 2, Sleep has 1.") and ranks nothing yet; R3 keeps both figures with their day counts
- No score is shown, not even a partial one, and no tag is ranked
- The user does one thing: records another day

### WF-SCR-14.S-loading · The period is computed
- R1 keeps its shape with a placeholder value while the score is computed, and R2 holds its rows empty
- The period switch stays usable, and no number animates in
- Nothing is shown that is not yet true

### WF-SCR-14.S-error · The period could not be computed
- The screen states in the failure colour (TOK-12) that the read could not be computed and offers one action to try again
- The period switch stays usable, so the user can try another period
- No score and no tag is guessed from partial data

### WF-SCR-14.S-permission · HealthKit was not allowed
- R3 keeps both values and their day counts and adds one line under them stating that the permission is off, with a way into Settings
- R1 and R2 stay complete, because the user's own record is theirs whatever the context is
- Declining the context costs the context and nothing else (DD-07)

## Adaptivity

- Largest Dynamic Type: the score wraps under its word and the mark stays beside it; the tag rows stack their count line under the row; the period label and the score stay in view while the list scrolls
- Smallest supported screen: R1 and R2 are kept first — the score and the user's own tags; R3 may be dropped before the tag list
- Dark mode: the score's mark uses the accent's dark value on the accent-soft dark track (TOK-07, TOK-10); the faces are tinted with the dark mood colours; the type stays in the dark text colour and no shadow appears
- VoiceOver: reading order R1 → R2 → R3; R1 reads as one sentence — "This week, 2.9, Steady, 5 of 7 days, steadier than last week, last week 2.4"; the face is decorative and the word carries the level; each tag row reads "Exercise, Light on average, 9 days"
- Reduce Motion: the score changes instantly when the period changes — the number cross-fades at most, and the mark never scales; nothing animates in on load

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One accent on the score's mark and the leading tag's mark; no filled block anywhere, and no type set in orange |
| DD-02 | One subject — the period's read; the tags and the context follow it in value order, and the period switch is the only control that changes the screen |
| DD-03 | The score is the largest type, its word and its comparison sentence lead, and no chart carries the meaning alone — the tag list is text with day counts, not a plot |
| DD-06 | Every figure carries a word, a day count and the level's face (TOK-66), and "not enough days yet" replaces a false rank |
| DD-07 | No generated advice, no invented correlation, no partial score; the read is free and the HealthKit context is the user's to allow |

- Anti-goals respected: one accent family plus the four mood colours, and the mood colours sit only on the mood mark; zero filled blocks; no gradient and no glow; no card, so no nesting; no orange text below large size; two type families; no chart without numbers.
- Signature motifs used: the oversized numeral with monospaced digits (R1); the comparison stated in words (R1); the period as the screen's largest word (R1); orange marks sized by level on the accent-soft track (R1, R2).
- Vocabulary: PRD §8 words only — Heavy · Unsettled · Steady · Light · the PRD's tag labels · "Not recorded" for an absent value · "not enough days yet" for a tag with too few days.
- Anti-slop scan (style vocabulary section 5): none found — a number, a sentence, a ranked text list and one tinted context line; no decorative icons, no badge shelf, no gradients, no legend card and no shadow layer.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER and no HIGH finding; the score leads, the tag rows show their evidence, and the threshold replaces only the score block instead of sitting under a made-up number.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-14 and DD-01, DD-02, DD-03, DD-06, DD-07
- ✅ Every SCR-14.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3, B04 in R4; B05 is the one-time tip, a popover over R2 rather than a region; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, loading, error, permission)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No image slot — the screen has no Image need
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Insight · Week (Retro Dark) | WF-SCR-14.S-default | baseline: R1 score, R2 what lifts you, R3 sleep and steps |
| 2 | Insight · Month (Retro Dark) | — (not drawn) | R1 period and comparison swap; the regions do not move |
| 3 | Insight · Not enough days (Retro Dark) | WF-SCR-14.S-empty | R1's score block swaps to "Not readable yet"; the period line and its upper-case rule, R2's rule line and R3 stay |
| 4 | Insight · Health access off (Retro Dark) | WF-SCR-14.S-permission | R3 keeps both values and gains the off line with its Settings action |
| 5 | Insight · Loading (Retro Dark) | WF-SCR-14.S-loading | R1 and R2 hold their places, R3 keeps its values |
| 6 | Insight · Error (Retro Dark) | WF-SCR-14.S-error | R1 swaps to a retry line above the score |
| 7 | Insight · Week · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | the rank rows stack taller, R3 below the fold |
| 8 | Insight · Week (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-14, SCR-14.B01…B04 |
| 0.2 | 2026-10-23 | R2 states its ranking window (last 30 days on Week, the month on Month) | WF-SCR-14 R2 |
| 0.3 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-14 supersede conflicting slots | WF-SCR-14 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-14, WF-SCR-14.S-default, WF-SCR-14.S-empty, WF-SCR-14.S-permission, WF-SCR-14.S-loading, WF-SCR-14.S-error |
| 0.4 | 2026-10-23 | CR-13 review pass 2: Not-enough-days replaces the score block only; Health off keeps its figures and adds the line; R4 scope, states table and the lowfi review note corrected | WF-SCR-14, WF-SCR-14.S-empty, WF-SCR-14.S-permission, SCR-14.B04 |
| 0.5 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
