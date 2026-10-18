---
spec: 04-wireframes/WF-SCR-08
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-08-week-insight@0.1
updated: 2026-10-18
---

# WF-SCR-08 · Wireframe Week insight
Trace: SCR-08, DD-04
Status: active

## References

- Screen: SCR-08 — understand what moved the mood over a week
- Surface: iphone
- Governing principles: DD-04 (the sentence is the product and its count comes with it), DD-06 (one reading per view: the sentence, its drivers, the period), DD-05 (every driver is a word with its count and its direction), DD-08 (one tonal object, everything else by spacing)
- Option chosen in step 3: the sentence leads with its drivers behind it (B01 option A); each driver is a labelled word with its count (B02 option A)

## Layout regions

### R1 · The period

- Blocks: SCR-08.B03
- Priority: tertiary — it is the frame the sentence speaks about and the way to another period, never a finding, so it is the lightest element on the page
- Surface: L0 none — the period name is a line of words in `TOK-12`; a hairline `TOK-18` marks the selected period as a selection, and nothing else is bordered
- Relation: sited above the sentence as its one-line frame (the period control with the standouts of the chosen period, per the pattern research), so the period is known before the sentence names it, and the sentence keeps its evidence directly beneath it with nothing interposed
- Principle: DD-05 (the period is named in words, never left implicit)

### R2 · The sentence for the period, with the count behind it

- Blocks: SCR-08.B01
- Priority: primary — the sentence is the product of the screen and the only reading that leads it; it holds the page's attention directly under the frame
- Surface: L1 tonal (`TOK-19`) — the sentence with its count is the screen's one object, grouped by tone so the rest of the page reads as its evidence; nothing else on the screen takes a surface
- Relation: visible without scrolling at the default size; R3 opens directly under it once the sentence is tapped, so the finding and its evidence are adjacent
- Principle: DD-04

### R3 · The drivers behind the sentence

- Blocks: SCR-08.B02
- Priority: secondary — the evidence the claim can be checked against; it appears below the sentence and never above it
- Surface: L0 none — each driver is a word with its count and its direction, separated by `TOK-14`; no container and no strength chart (DD-01, DD-05)
- Relation: opened from the sentence; the whole list stays short by tier, so the page never becomes a list of metrics; the tier line sits where the free window stops and is read as a statement, with no offer made from this screen
- Principle: DD-06

## Content slots

- **sentence** · text · source: the computation over the user's own check-ins · at most 14 words ("your better days were the 6 days you slept over 7h") · type `TOK-10` in its sentence role · color `TOK-03` on `TOK-19` · overflow: at most three lines at the largest size, never truncated
- **count-behind** · text · source: the same computation · "6 of 7 days logged" · type `TOK-13` · color `TOK-04` · overflow: never truncates; read as the same element as the sentence
- **computed-from** · text · source: the check-ins the computation read · "computed from 27 check-ins" · type `TOK-13` · color `TOK-04` · overflow: one line; it drops before the sentence when space runs out
- **last-changed** · text · source: the sentence's own record · "changed on 12 October" · type `TOK-13` · color `TOK-04` · overflow: drops before `computed-from`
- **pre-sentence-line** · text · source: the period's state · "this week holds 3 entries — a few more and this can say what moved your mood" — at most 120 characters · type `TOK-12` · color `TOK-03` · overflow: two lines, never truncated; no invented finding stands in its place
- **period-name** · text · source: the chosen period · "this week · 5–11 October" · type `TOK-12` · color `TOK-03` · overflow: never truncates
- **period-step** · control · source: the sequence of periods · "last week" and "next week" as plain words with their dates, and a way back to the current week, each at a full-size target · type `TOK-12` · color `TOK-04`, selected period `TOK-18` · overflow: two labels, never wrapping
- **period-entries** · text · source: the period · "9 entries" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **driver-row** · control · source: the computation · tag name up to 22 characters ("work after 20:00"), its count ("6 of 7 better days"), and the direction in words ("on better days"), at a full-size target · type `TOK-12` for the tag name, `TOK-13` for the count and the direction · color `TOK-03` / `TOK-04` · overflow: the count drops to a second line before the tag name truncates
- **tier-line** · text · source: the plan state (`SCR-10.B01`) · "one driver a week is free; every driver is premium" — at most 62 characters · type `TOK-13` · color `TOK-04` · overflow: one line, then a second; it is read as a statement and carries no action of its own

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| sentence | tap | expands into the drivers in R3 directly beneath it; a second tap closes them, and the sentence carries the same affordance as a spoken hint | `TOK-25` motion.feedback | the claim opens into its evidence (DD-04) |
| driver-row | tap | opens the entries behind that driver, each of which opens its day page (`WF-SCR-06`) | `TOK-28` haptic.select, `TOK-26` motion.transition | the claim can be checked against the user's own week (DD-04) |
| period-step | tap | reads that period and recomputes its sentence | `TOK-28` | weeks read as a sequence, not as one number (DD-06) |
| period-name | tap | returns to the current week with its sentence | `TOK-28` | a way back never costs anything (DD-07) |
| pre-sentence-line | tap | opens the check-in question (`WF-SCR-04`) to add an entry to the period | `TOK-26` | the state hands over to the question instead of promoting premium (DD-07) |

## States

### WF-SCR-08.S-default · The period's sentence

- R1 names the period and lets the user step to another one
- R2 reads the sentence with its count behind it, plus what the computation read and the day the sentence last changed
- R3 holds the drivers behind the sentence, each a word with its count and its direction, with the tier line where the free window stops

### WF-SCR-08.S-empty · Before the sentence exists

- Regions that change: R2 and R3
- Replacement content: R2's tonal object keeps its shape and reads the pre-sentence line — the period in words, the entries it holds, and what is still missing; the count behind the sentence is absent rather than a zero, and no driver list stands in for a finding that does not exist yet; the single admitted empty-state illustration (`TOK-23`) may sit here, and this state is not an error (DD-04, DD-07)
- What the user does next: the line opens the check-in question (`WF-SCR-04`); nothing is invented and nothing is sold

### WF-SCR-08.S-loading · Reading another period

- Regions that change: R2
- Replacement content: the sentence's tonal object keeps its height and one line says what is being read ("reading last week's entries") in `TOK-13`; the period name in R1 already carries the new period and its entry count
- What the user does next: nothing is blocked; stepping back or returning to the current week stays available

### WF-SCR-08.S-offline · Part of the period is still syncing

- Regions that change: R2 and R3
- Replacement content: R2 states how many check-ins the sentence actually read and that more may follow ("computed from 21 of 24 check-ins — the rest are still syncing"); the affected entries carry the pending mark `TOK-08` where they open, and the driver list is not silently recomputed to a different driver
- What the user does next: nothing; the sentence updates in place when the remaining check-ins arrive (NFR-06)

## Adaptivity

- Largest Dynamic Type: the sentence wraps to at most three lines inside its tonal object and never truncates; the count behind it moves to its own line but stays inside the same object; the period line stacks above its two steps; each driver row stacks its count and direction under the tag name; R1 stays above the sentence and R3 scrolls beneath it
- Smallest supported screen: `last-changed` drops first, then `computed-from`, then the driver counts to a second line; the period name, the sentence, the count behind it and at least two drivers stay
- Dark mode: every slot follows its `TOK` pair; the tonal object uses the inverted `TOK-19` value; no region draws its own ground, so nothing else changes
- VoiceOver: reading order R1 → R2 → R3; the period reads "this week, 5 to 11 October, 9 entries" and each step reads as a labelled action; the sentence and its count read as one element (the sentence, then the count behind it) with the expansion offered as a hint on that element; each driver reads its tag name, then its count, then its direction; the tier line reads as a statement, not as a locked state
- Reduce Motion: the sentence's arrival keeps the one weekly `TOK-27` beat and becomes a cross-fade in place; expanding the drivers becomes an opacity change rather than `TOK-25`

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-04 | R2 is the sentence with the count behind it and is the only reading that leads the content; R1 is the frame above it and R3 opens behind it, with the entries behind that; no shape anywhere carries the finding |
| DD-06 | The screen answers one question — what moved the mood over this period; R3's drivers stay inside that question, the reading choice on `SCR-07` never appears here, and no average or second metric is added beside the sentence |
| DD-05 | Every driver is a plain word with its count and its direction in words; the period is named with its dates; the tier line states the boundary instead of showing a lock, and carries no action |
| DD-01 | Spacing `TOK-14` separates the period, the sentence and the drivers; nothing on the screen except R2 takes a surface, and no container is drawn around a part that spacing already groups |
| DD-08 | R2's tonal object is the screen's one surface and its reason is that the sentence is a single reading that must hold together; every other region sits at L0 and the only border is the selected period |

- Anti-goals respected: no chart without a sentence — the screen carries no chart at all, and the drivers are words with counts · at most 1 question per screen — the screen asks none, the question belongs to the check-in · at most 2 type families — `TOK-10` carries R2's sentence alone and every driver, count and period name stays in neutral system type · at most 1 accent colour per view — there is no commit action here, so `TOK-05` is absent rather than borrowed for emphasis (DD-02) · no numeral without a label — the count behind the sentence, each driver's count, the check-in count and the period's entry count each stand beside their word · no gradient anywhere · mood never carried by colour alone — no mood level is drawn on this screen, and where the entries behind a driver are opened every mark carries its word (`TOK-24`)
- Signature motifs used: the serif sentence (R2) · one weekly reveal (`TOK-27`, the sentence assembling when a new period's result arrives, at most once a week) · the page-shaped day (an entry opens its day page from R3) · the today tint is not used — nothing on this screen is today, and tinting a period would claim it is
- Anti-slop scan (style vocabulary section 5): no card stack, no badge, no strength chart, no decorative icon, no equal-weight blocks — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — 1 HIGH fixed: the period line was interposed between the sentence and its evidence while declared tertiary, so R1 now carries the period as a one-line frame above the sentence and the drivers keep their adjacency to the sentence; 1 MEDIUM fixed: the tier line was a tap target with no visible affordance and no action in the screen file, so it is read-only words. Also fixed: driver rows keep full-size targets, and the sentence's expansion is offered as a spoken hint
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-08 and to DD-04, DD-06, DD-05, DD-01, DD-08
- ✅ Meets section 6 of onboarding-wireframes.md: not applicable — this is a main iPhone screen, and R0 belongs to `WF-SCR-01` alone
- ✅ Every SCR-08.Bxx block sits in exactly one region (B03 in R1, B01 in R2, B02 in R3); no element outside a block
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states its edge cases require (pre-sentence state, reading another period, partly unsynced entries)
- ✅ Adaptivity complete for iPhone (Dynamic Type, smallest screen, dark mode, VoiceOver, Reduce Motion)
- ✅ Slots are sized to real data (a 14-word sentence, a 22-character tag name, a count with its period, a tier line)
- ✅ No ASCII, no coordinates, no pixel or point sizes, no colour codes, no "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
