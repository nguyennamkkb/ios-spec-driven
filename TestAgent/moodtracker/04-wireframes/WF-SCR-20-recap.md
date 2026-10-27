---
spec: 04-wireframes/WF-SCR-20-recap
version: 0.4
status: approved
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-20-recap@0.5
updated: 2026-10-23
---

# WF-SCR-20 · Wireframe Recap
Trace: SCR-20, DD-01, DD-02, DD-03, DD-06
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-20` wins (Figma is the source of truth).

## References

- Screen: SCR-20 — show the month or year back to the user as a short record of their own, and let them share it
- Surface: iphone
- Governing principles: DD-01 (one accent, the dominant colour; the figures and the field stay quiet) · DD-02 (one period, one record; the period switch is a control, not a second subject) · DD-03 (every figure is a number with its word, and every figure opens the entries behind it) · DD-06 (the dominant level, the lightest day and the tags all carry their words)
- Option chosen in step 3: A — four figures, each linking to the entries behind it; one long summary sentence was refused because a claim the user cannot check is a claim the app should not make

## Layout regions

### R1 · The period, its headline and the colour field
- Blocks: SCR-20.B01
- Priority: primary — First Glance is the period's dominant colour and its count, because that is the one-line summary of a month; the field is the evidence for that headline, kept small so it never becomes the subject
- Surface: L0 none — the period named once, the dominant level's word, the count and the colour mark sit on the ground, and the field of day cells is drawn natively on the ground below them; no axis, no grid and no second accent
- Relation: R1 stays fixed while the figures in R2 are read, and the period switch in it stays reachable so the period never changes under the reader's feet (DD-02); the field sits directly under the headline, so the number has its own evidence one read below it, and the field is never scrolled away from the figure it explains (DD-03)
- Principle: DD-03

Inside this region, in reading order:
- the period named once, with the period switch that changes it
- the dominant level's word, the count of the days it holds and its colour mark
- the field of day cells, one cell per day, drawn under the headline it explains

### R2 · The figures of the record
- Blocks: SCR-20.B02
- Priority: primary — the four figures are the record; each one is its own element with its own action
- Surface: L2 primary — one white card on TOK-42 holds the one group, the four figures, as plain rows with a hairline separator (TOK-11); the rows are not cards, so nothing nests (DD-05)
- Relation: R2 scrolls under R1, which stays put; every row prints a number and opens the entries behind it, and the change against the previous period is the last row of the group
- Principle: DD-03

### R3 · The share and what it carries
- Blocks: SCR-20.B03
- Priority: secondary — the user sees exactly what will be shared before anything is shared
- Surface: L1 tonal — a quiet tonal ground (TOK-10) behind the app-rendered image, so the preview reads as a separate object that is about to leave the phone; the toggles and the share action sit on the ground under it and stay type
- Relation: R3 sits below R2 and updates the moment a toggle in it changes; the preview carries the field, the period and the figures, and nothing else until the user asks for it; the share control is a quiet text action rather than a filled block, because this screen's single accent belongs to the dominant colour (DD-01)
- Principle: DD-07

Inside this region, in reading order:
- the preview — the app's own rendering of the period, on its own quiet ground
- the two toggles and the line that states in words what the image carries right now
- the share action, a text action that hands the image to the system sheet

## Content slots

- **period-name** · text · source: the period being recapped, named once on the screen · "April 2026", one line · type TOK-26 · color TOK-04 · overflow: never truncates
- **period-switch** · control · source: the two periods the recap covers · two labelled values, Month and Year, the current one marked with a check in TOK-07 and the word "Chosen", never by colour alone (DD-06) · type TOK-30 · color TOK-04 · overflow: never truncates
- **dominant-word** · text · source: the level that holds the most days in the period · one of Heavy · Unsettled · Steady · Light · type TOK-30 · color TOK-04 · overflow: never truncates
- **dominant-count** · numeral with unit · source: the number of days the dominant level holds · "11 days" · type TOK-27 · color TOK-04 · overflow: the unit drops under the number at the largest text size
- **dominant-mark** · mark · source: the dominant level's own colour, drawn as one disc beside the word · color TOK-14…TOK-17 · overflow: not applicable
- **field-cells** · mark · source: one cell per day of the period, each in that day's own colour · 28 to 31 cells for a month, one per day for a year; a day with no entry stays an empty slot and never reads as Heavy; today is ringed in TOK-07 · overflow: the field shrinks before any cell is dropped
- **figure-lightest** · text · source: the lightest day of the period, with its date and its word · "8 April · Light", one line · type TOK-30 · color TOK-04 · overflow: wraps to two lines
- **figure-tag** · text · source: the tag most often present on Light days, and the number of days it appears on · "Work on Light days · 4 days", one line · type TOK-30 · color TOK-04 · overflow: wraps to two lines
- **figure-count** · numeral with unit · source: the number of check-ins in the period · "24 check-ins" · type TOK-27 · color TOK-04 · overflow: the unit drops under the number at the largest text size
- **figure-change** · text · source: the change against the previous period, in words · "steadier than March", one line · type TOK-29 · color TOK-05 · overflow: wraps to two lines
- **preview-image** · the app's own rendering of the period on the device · the same field, period and figures the screen shows; no generated layer and no private text until the toggles are on
- **toggle-notes** · switch · source: whether the day's notes go into the image · "Include notes", off by default · type TOK-30 · color TOK-04 · overflow: never truncates
- **toggle-tags** · switch · source: whether the tags go into the image · "Include tags", off by default · type TOK-30 · color TOK-04 · overflow: never truncates
- **inclusion-state** · text · source: what the image carries right now · "Share as an image" · "The image shows the field, the month and these four figures." · "Include notes" · "Include tags" · "Preview & share", one line · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **share-label** · control label · source: the verb of the action · "Share as an image" · type TOK-30 · color TOK-04 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| period-switch | tap | the period changes and the headline, the field and all four figures are recomputed for it | haptic.select TOK-51 | one period at a time, so the figures never mix two periods (DD-02) |
| figure-lightest | tap | that day's entries open in History and in the entry detail | haptic.select TOK-51 | every figure can be checked, so no figure is a summary without a way to check it (DD-03) |
| figure-tag | tap | the entries with that tag on Light days open | haptic.select TOK-51 | the same, for the tag figure |
| figure-count | tap | the period's entries open in History | haptic.select TOK-51 | the same, for the check-in count |
| figure-change | tap | the previous period opens, so the comparison itself can be checked | haptic.select TOK-51 | the comparison is a claim about the user's record, and a claim can be checked (DD-03) |
| toggle-notes | tap | the preview adds the day's notes | haptic.select TOK-51 | the user's own text only leaves the phone when they ask for it (DD-07) |
| toggle-tags | tap | the preview adds the tags | haptic.select TOK-51 | the same, for the tags |
| share-label | tap | the image is rendered and the system share sheet opens with it | haptic.success TOK-52 when the image is ready | nothing leaves the phone until the user confirms the share (DD-07) |

## States

### WF-SCR-20.S-default · A period with entries
- R1 names the period, states the dominant level with its count, and shows the field of day colours as the evidence of that headline
- R2 holds the four figures, each with a number and each opening the entries behind it; the change against the previous period is the last of them, in words
- R3 shows the image as it would be shared and states in words what the image carries
- The recap is opened from a period that has entries, so the first state is never an empty field

### WF-SCR-20.S-empty · Nothing recorded in this period
- R1 states that there is no dominant level, and the field shows empty slots only
- R2 states that no figure can be computed for this period, and offers the previous period
- R3's share control is not tappable and carries the word "Unavailable", because there is nothing to share; the free wording of the day is never a zero

### WF-SCR-20.S-error · The image could not be made
- R3 states that the image could not be made and offers one retry
- A figure that cannot be computed names the period it failed on instead of showing a zero, so the user knows which month is missing
- The rest of the record stays readable, and the share control stays reachable

### WF-SCR-20.S-success · The image is ready to be shared
- The rendered image is handed to the system share sheet, and the recap states that the file was made and what it carries
- The notes and tags stay as the user set them; turning a toggle on is the only way the private text leaves the phone
- The recap closes to the place it came from, and no celebration follows the share

## Adaptivity

- Largest Dynamic Type: the four figures stack one per line, the field stays small, and the share control stays reachable without scrolling the toggles away
- Smallest supported screen: R1 and R2 are kept first — the headline and the figures — and the field shrinks to the width it has
- Dark mode: every day cell uses the dark end of its level's colour (TOK-14…TOK-17), an empty slot stays an empty slot, and the figures keep TOK-04 and TOK-05 on TOK-01
- VoiceOver: reading order R1 → R2 → R3; the field is announced as one summary, "the field of April, 24 days with an entry, Steady most often", and each figure announces its number and that it opens the entries behind it
- Reduce Motion: the field never animates in, the preview updates instantly when a toggle changes, and the share sheet cross-fades (TOK-49)

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One accent, the dominant level's own colour on the disc in R1; the figures and the field stay quiet, and the share control is a text action, so this screen fills no block at all |
| DD-02 | One period and one record; the period switch is a control in R1 that stays reachable, and the four figures never describe two periods at once |
| DD-03 | Every figure is a number with its word, the change against the previous period is stated in words, and every figure opens the entries behind it |
| DD-06 | The dominant level, the lightest day and the tag all carry their words; the day colours never carry a level on their own |
| DD-07 | The reward is the user's own record, not a mascot or a points total, and the shared image carries no note or tag until the user turns it on (MKT-09) |

- Anti-goals respected: one accent family, the orange is the only hue besides the neutrals, and the four mood colours appear on the mood marks only; no filled block on the screen; no gradient and no glow on the field; no nested card, and the four figures are rows inside one group card; two type families; no chart without numbers — the field has no axis and no scale, and the number beside it is the reading.
- Signature motifs used: the mood colour field; the number with a smaller unit; the period as the largest word on the screen.
- Vocabulary: PRD §8 words only — the four mood levels, the day mean, and the tag labels.
- Anti-slop scan (style vocabulary section 5): none found — no confetti, no trophy, no percentage bar, no generic praise, the field is drawn from the user's own days, and the share preview is the record itself rather than a poster about it.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the headline and the figures are readable in one glance, each figure is checkable, and the share image is visibly the same record the screen shows.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-20 and DD-01, DD-02, DD-03, DD-06
- ✅ Every SCR-20.Bxx block sits in exactly one region — B01 in R1, where the headline and the colour field are one block, B02 in R2, B03 in R3, where the preview and the toggles are one block; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, error, success)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No image slot — the shared image is rendered on the device from the same data, so it is not a generated layer
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Recap · Month · full scroll (Retro Dark) | WF-SCR-20.S-default | baseline: R1 period and headline, R2 figures, R3 share |
| 2 | Recap · Year · full scroll (Retro Dark) | — (not drawn) | R1 period swaps to the year; the figures keep their places |
| 3 | Recap · Empty (month not finished) (Retro Dark) | WF-SCR-20.S-empty | R1 gains an arrives-on-the-first line above the headline |
| 4 | Recap · Error (Retro Dark) | WF-SCR-20.S-error | R1 gains a retry line; the figures stay |
| 5 | Recap · Month · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | headline and figures stack, R3 below the fold |
| 6 | Recap · Month · full scroll (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-20, SCR-20.B01…B03 |
| 0.2 | 2026-10-20 | SCR-20.B01 merged into one region (R1, the period, its headline and the colour field) and SCR-20.B03 into one region (R3, the share and what it carries); the regions are renumbered and every cross-reference updated | WF-SCR-20, SCR-20.B01, SCR-20.B03 |
| 0.3 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-20 supersede conflicting slots | WF-SCR-20 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-20, WF-SCR-20.S-default, WF-SCR-20.S-empty, WF-SCR-20.S-error |
