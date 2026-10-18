---
spec: 04-wireframes/WF-SCR-07
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-07-days@0.1
updated: 2026-10-18
---

# WF-SCR-07 · Wireframe Days
Trace: SCR-07, DD-06
Status: active

## References

- Screen: SCR-07 — move through past days and see how much of the period has an entry
- Surface: iphone
- Governing principles: DD-06 (one reading per view: the count, the days, the trend), DD-07 (continuity is a labelled record of days, never a streak that breaks), DD-04 (the sentence is the product — the trend arrives with its sentence), DD-01 (spacing before containers)
- Option chosen in step 3: the count stated in words with the week as a row of day marks (B01 option A); the sentence carries the finding with the movement as its optional disclosure (B03 option A)

## Layout regions

### R1 · How much of the period has an entry

- Blocks: SCR-07.B01
- Priority: primary — the count is this screen's answer and must be read first (First Glance), with the week's marks as the record standing beside it
- Surface: L0 none — the answer is a line of words plus a row of marks; spacing and the type scale group them, and the only colour is the today tint on today's mark (DD-01, DD-08)
- Relation: visible without scrolling at the default size; R2 sits directly beneath the count so the period's sentence is read in the same glance, and R3 follows as the record; R1 keeps its place while R2 and R3 scroll
- Principle: DD-07

### R2 · The trend over the period

- Blocks: SCR-07.B03
- Priority: secondary — the period's one sentence and its count are read directly under the count of days, because the screen's reader must be able to state the trend without first moving through the whole record
- Surface: L0 none — the sentence and its count are type on the page; the movement is its disclosure and carries no container of its own (DD-08)
- Relation: immediately after R1, one line above the day list, so it needs no scrolling at the default size; the movement opens in place under the sentence and never pushes the count away; when the period holds too few entries the sentence says so in words and the movement is absent rather than empty, and the movement is never present without its sentence
- Principle: DD-04

### R3 · The days themselves

- Blocks: SCR-07.B02
- Priority: secondary — the record at day resolution, which the user moves through; it takes the most space and the longest scroll, so it is deliberately quieter than the count and the sentence above it
- Surface: L0 none for the list — rows grouped by spacing, with a hairline only on the day last opened (a selection, `TOK-17`) and the today tint on today's own row (`TOK-02`)
- Relation: after R1 and R2; rows arrive in successive readings as the user moves back, and the tier line of R1 governs how far the free span reaches rather than a lock shown here
- Principle: DD-06

## Content slots

- **continuity-line** · text · source: the local record for the chosen period · "26 of the last 30 days have an entry" — at most 48 characters, the period always named · type `TOK-12` · color `TOK-03` · overflow: wraps to two lines; the count and the period are never separated across the wrap. Read-only: the count is one element and carries no action of its own
- **week-row** · control row · source: the last seven days · seven marks, each carrying its mood word and its mark shape when read aloud, each keeping a full-size target; today carries the today tint; a day with no entry carries no mark at all · mark `TOK-24`, color `TOK-06`, today tint `TOK-02`, day initials `TOK-13` · overflow: the row keeps its seven positions and never wraps
- **tier-line** · text · source: the plan state (`SCR-10.B01`) · "the last 90 days are free; everything before that is premium" — at most 70 characters · type `TOK-13` · color `TOK-04` · overflow: one line, then it holds a second line; it stays a statement in words and is never a locked row
- **continue-history** · control · source: fixed copy plus the tier · "Continue into the full history" as a labelled action at a full-size target, with the tier line beside it · type `TOK-12` · color `TOK-03` · overflow: the label never truncates, the tier line follows it onto a second line
- **day-row** · control · source: the local record at day resolution · day label ("Tue 13 Oct"), mood word ("steady"), energy as a labelled value ("energy 4 of 5"), the driver when known ("sleep over 7h"), the entry count ("3 entries") · type `TOK-12` for the word and the driver, `TOK-13` for the label and the counts · color `TOK-03` / `TOK-04` · selected state `TOK-17` · overflow: the driver line drops first, then the entry count; the day label and the mood word never truncate
- **pending-mark** · mark plus words · source: entries written on the device and not yet synced · "waiting to sync" beside its day · mark `TOK-08` · type `TOK-13` · color `TOK-04` · overflow: never drops
- **trend-sentence** · text · source: the period's computed result · at most 14 words ("your mood eased upward through the last three weeks") · type `TOK-10` in its sentence role · color `TOK-03` · overflow: at most three lines at the largest size, never truncated
- **trend-count** · text · source: the entries behind the sentence · "21 entries" · type `TOK-13` · color `TOK-04` · overflow: never truncates; read as the same element as the sentence
- **reading-choice** · control · source: the two readings the period holds · "mood" / "energy", one labelled as the current reading at a time · type `TOK-12` · selected state `TOK-18` · overflow: two labels, never wrapping
- **period-name** · text · source: the chosen period · "the last 30 days", "5–11 October" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **trend-movement** · disclosure · source: the same reading over the period · the one chosen reading, one mark per day with the day labels behind it, never a second reading beside it · mark `TOK-06`, stroke `TOK-06`, labels `TOK-13` · overflow: with too few entries it is absent; it never becomes a wall of marks on the screen itself

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| continue-history | tap | continues into the full history; when the span goes beyond the free window the tier line beside it is read in words first | none | the deeper period is stated, never implied by a lock (DD-05, DD-07) |
| week-row mark | tap | opens that day's page (`WF-SCR-06`) | `TOK-28` haptic.select, `TOK-25` motion.feedback | any listed day in one tap (the screen's success metric) |
| day-row | tap | opens the day page (`WF-SCR-06`) and marks that row as the opened one | `TOK-28`, `TOK-25` | the day is the unit of the record (DD-06) |
| reading-choice | tap | switches the single reading; the movement recomputes for the same period | `TOK-28` | one reading at a time (DD-06) |
| trend-sentence | tap | expands into the movement directly beneath it; a second tap closes it, and the sentence carries the same affordance as a spoken hint | `TOK-25` | the sentence leads and the movement follows it (DD-04), as the direction's signature gesture |
| trend-movement day | tap | opens the day behind that mark | `TOK-28`, `TOK-26` motion.transition | sentence to day in two steps (F-04) |

## States

### WF-SCR-07.S-default · The period's record

- R1 reads the count with its period, the week's marks with today tinted, and the tier line in words with the labelled way into the full history beside it
- R2 reads the sentence with its count, the reading choice, and the movement behind the sentence when it is opened
- R3 lists the days that hold an entry, newest first, each opening its day page

### WF-SCR-07.S-empty · No days in the period

- Regions that change: R1 and R2; R3 is absent rather than an empty list
- Replacement content: R1's count is replaced by a labelled action at a full-size target ("log the first entry"), with one line above it ("days will appear here once the first entry exists") — never a bare tap on a line; the count is absent, never a zero; R2's sentence says in words that there is not yet enough to show a movement, and the movement is absent rather than drawn empty
- What the user does next: the labelled action opens the check-in question (`WF-SCR-04`); no premium promotion is made in this state

### WF-SCR-07.S-loading · Reading further back

- Regions that change: R3
- Replacement content: the rows already read keep their place; below them one line says what is being read ("reading further back") in `TOK-13`, with the row skeleton held at its final height
- What the user does next: nothing is blocked — the days already read stay tappable, and the count in R1 is unchanged

### WF-SCR-07.S-offline · Days waiting to sync

- Regions that change: R1 and the affected R3 rows
- Replacement content: the count states how many days are still waiting ("26 of the last 30 days have an entry · 3 waiting to sync"); each affected day carries the pending mark `TOK-08` and the words "waiting to sync"
- What the user does next: nothing; the entries are on the device and become readable as they sync (NFR-06)

## Adaptivity

- Largest Dynamic Type: the continuity line wraps to two lines and keeps its count with its period; the week row keeps its seven positions with the day initials; R2's sentence wraps to at most three lines and never truncates, and the movement falls back to a labelled list of the same days when the marks no longer fit; each day row in R3 stacks its label, word and values
- Smallest supported screen: the tier line is dropped first, then each day row's driver line; the count, the week row, the sentence with its count, the day label and the mood word stay
- Dark mode: every slot follows its `TOK` pair; the today tint `TOK-02` stays because it carries meaning rather than effect; marks hold their contrast against the page ground
- VoiceOver: reading order R1 → R2 → R3; the continuity line reads as one element ("the last 30 days, 26 have an entry, 3 waiting to sync") and the full-history action reads as its own labelled action; the week row announces its range once ("this week, 5 of 7 days have an entry") instead of reading seven marks one by one; the sentence reads the sentence and then the count behind it as one element, with the expansion offered as a hint on that element; each day row reads its label, mood word, energy, driver and entry count; the reading choice reads which reading is current
- Reduce Motion: the day selection keeps an opacity change instead of `TOK-25`; when a new period's result arrives, the sentence cross-fades in place instead of the `TOK-27` reveal

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-07 | R1 states continuity as a labelled count with its period and never as a streak; R3 leaves a day with no entry out of the record and gives it no failure state; the tier line states the boundary in words beside a labelled action rather than as a locked row |
| DD-06 | R1 answers the screen's question, R2 shows one chosen reading at a time (mood and energy never share the view), and R3 is the record at day resolution |
| DD-04 | R2's movement exists only behind its sentence and its count, the sentence is never absent while the movement is present, and with too few entries the sentence states that and nothing is drawn |
| DD-01 | R1's count and row, R2's sentence and R3's days are separated by `TOK-14`; the only tonal material on the screen is the today tint, which is meaning rather than grouping |
| DD-05 | The count, the energy value, the entry count and the count behind the sentence each stand beside their word; the week's marks carry their mood word when read aloud; the way into the full history is a labelled action and not an unlabelled line |

- Anti-goals respected: no chart without a sentence — the only shape on the screen is R2's movement, which is opened from its sentence and comes with the count behind it · at most 1 question per screen — the screen asks none, the question belongs to the check-in · at most 2 type families — `TOK-10` carries R2's sentence alone and every label, value and day name stays in neutral system type · at most 1 accent colour per view — there is no commit action here, so `TOK-05` is absent, and the only colour meanings are the today tint and the mood mark · no numeral without a label — the day count, the entry count, the energy value and the count behind the sentence each stand beside their word · no gradient anywhere · mood never carried by colour alone — every mark is a word with its shape, and each day row carries the word beside the mark (`TOK-24`)
- Signature motifs used: the dot row for the week (R1) · the today tint (today's mark in R1 and today's row in R3) · the serif sentence (R2) · the page-shaped day (a day row opens the day page) · one weekly reveal (`TOK-27`, when a new period's result arrives at most once a week)
- Anti-slop scan (style vocabulary section 5): no card stack, no equal-weight blocks, no gradient, no decorative icon, no badge — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — 2 HIGH fixed: the trend sentence was stranded behind the whole day list, so R2 (the sentence) now sits directly under the count with the days in R3 and the VoiceOver order follows; the count line was a tap target with no visible affordance, so the way into the full history is now a labelled action (`continue-history`) with the tier line beside it. Also fixed: the week's marks and the day rows keep full-size targets, and the sentence's expansion is offered as a spoken hint
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-07 and to DD-07, DD-06, DD-04, DD-01
- ✅ Meets section 6 of onboarding-wireframes.md: not applicable — this is a main iPhone screen, and R0 belongs to `WF-SCR-01` alone
- ✅ Every SCR-07.Bxx block sits in exactly one region (B01 in R1, B03 in R2, B02 in R3); no element outside a block
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states its edge cases require (empty record, further readings, days waiting to sync)
- ✅ Adaptivity complete for iPhone (Dynamic Type, smallest screen, dark mode, VoiceOver, Reduce Motion)
- ✅ Slots are sized to real data (a labelled count with its period, a long driver name, a 14-word sentence, an entry count)
- ✅ No ASCII, no coordinates, no pixel or point sizes, no colour codes, no "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
