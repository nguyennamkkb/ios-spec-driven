---
spec: 04-wireframes/WF-SCR-09-today
version: 0.6
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-09-today@0.7
updated: 2026-10-24
---

# WF-SCR-09 · Wireframe Today
Trace: SCR-09, DD-01, DD-02, DD-03
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-09` wins (Figma is the source of truth).

## References

- Screen: SCR-09 — read today's state and check in again in one tap, without scrolling to find either
- Surface: iphone · Kind: home
- Governing principles: DD-01 (one filled block only, and every other orange is a data mark) · DD-02 (the screen answers one question — how today is) · DD-03 (the value and its word lead, the week strip supports them) — the screen also has to live by DD-05, DD-06 and DD-07, checked below
- Option chosen in step 3: A — the state band with the day's word and delta, not a chart of the last seven days
- Screen chrome: the system tab bar (Today · History · Tools) is the only chrome on this screen; it persists with Today selected, its icons are icon.action (TOK-54), and it is named here as a convention, not drawn as a region

## Layout regions

> The launch screen is the system splash (`SCR-00`), not a region of this screen: `SCR-09` is drawn as seven state columns, and nothing of it is drawn at launch.

### R1 · The state band
- Blocks: SCR-09.B01
- Priority: primary — the screen's one question is answered here, and the answer must land before anything is asked of the user
- Surface: L2 primary — a card (shape.container TOK-40) filled with the colour of the day's nearest level (TOK-14…TOK-17), carrying that level's mascot pose (CMP-R24) at its trailing edge; empty, loading and error use the raised surface (CR-19). The check-in in R2 stays the only filled action, so the band carries no action fill (DD-01, DD-05)
- Relation: reads first and stays visible without scrolling while R2, R4 and R5 stack below it; the week's strip in R5 never pushes the band out of reach, and the band never duplicates what R5 shows
- Principle: DD-03 (the number and the word answer the question; nothing here is a chart)

### R2 · Check in
- Blocks: SCR-09.B02
- Priority: primary — the one action, always within thumb reach and never behind a scroll
- Surface: L2 primary — the deep-orange pill (TOK-62 fill, TOK-64 label, shape.pill TOK-41), the only filled block on the screen (DD-01); its pressed state is TOK-62
- Relation: sits directly under R1 so the reading and the act of recording are one gesture apart; it stays visible at the largest text size, and R3, R4 and R5 may move below the fold but R2 may not
- Principle: DD-01

### R3 · The reset offered after a hard reading
- Blocks: SCR-09.B03
- Priority: secondary — it appears only after a Tense or Overloaded save and must not take the screen from the check-in
- Surface: L1 tonal — a soft tinted strip (TOK-10) with no container of its own; a card here would make one line look like a subject (DD-05)
- Relation: appears between R2 and R4, and only while the last saved stress level is Tense (TOK-24) or Overloaded (TOK-25); it is absent when the level is Calm (TOK-22) or Mild (TOK-23) or was not recorded, and it never returns for an entry that was dismissed
- Principle: DD-02

### R4 · Today's care
- Blocks: SCR-09.B04
- Priority: secondary — the care tick is deliberately one level below the check-in, so the check-in keeps three taps
- Surface: L0 none — the habit rows sit on the ground as type and chips, grouped by spacing (space.l TOK-36) with the section gap (TOK-37) and the screen margin (TOK-35); a card would add a container to a short list (DD-05)
- Relation: below R3, above R5; the count line sits with the rows it counts, and the whole block is absent until the user has at least one habit
- Principle: DD-02

### R5 · This week at a glance
- Blocks: SCR-09.B05
- Priority: tertiary — the smallest period view, a way in rather than a reading of its own
- Surface: L0 none — the seven day cells sit directly on the ground so the week reads as a strip of the user's own days, not a second card
- Relation: the last block on the screen; its count line and its way into the week's read travel together, and the strip never repeats the count that R1 already gives for today
- Principle: DD-03

## Content slots

- **day-word** · text · source: the word of the nearest level to today's mean mood (PRD §8) · one word — Heavy · Unsettled · Steady · Light · type TOK-30 · color TOK-04 · overflow: never truncates
- **day-value** · number · source: today's mean mood across the day's entries · one decimal, 1.0–4.0 · type TOK-27 · color TOK-04 · overflow: never truncated; monospaced digits so a second entry does not shift the numeral
- **day-face** · icon · source: the TOK-66 face of the nearest level, tinted at runtime with that level's colour · one of four · color TOK-14…TOK-17 · overflow: not applicable; decorative for VoiceOver
- **day-mark** · data mark · source: today's mean, drawn as the band's fill in the colour of the nearest level, with the ↗ control that opens the day (CR-19) · color TOK-14…TOK-17 · overflow: not applicable
- **entry-count** · text · source: the number of check-ins saved today and the time of the last one, as one meta line under the value · one line, 1–6, "2 check-ins · last 09:12" · type TOK-31 · color TOK-05 · overflow: never truncates
- **delta-line** · text · source: today's mean against the mean of the last seven days, in words · one sentence, at most 12 words, "a little steadier than last week" · type TOK-29 · color TOK-05 · overflow: wraps to two lines, never truncated
- **not-recorded** · text · source: the day before its first entry · one line, "Not recorded yet" · type TOK-28 · color TOK-04 · overflow: never truncates
- **checkin-label** · control label · source: the verb of the action · "Check in" or "Check in again" · type TOK-28 · color TOK-64 · overflow: never truncates
- **checkin-last** · text · source: the time of the last entry saved today · one line, "last at 09:12", printed under the reset offer only at the largest text size, where the band's meta line no longer fits beside the value · type TOK-31 · color TOK-05 · overflow: never truncates
- **reset-offer** · text · source: the user's own reset, chosen for the level just saved · one line, at most 10 words, "Tense — a 30-second reset?" · type TOK-29 · color TOK-04 · overflow: one line, wraps to two
- **habit-name** · text · source: the user's own habit names · 1–3 words each, up to five rows · type TOK-29 · color TOK-04 · overflow: one line per habit, wraps to two
- **habit-tick** · control state · source: the habit's state for today · done or not done; "not done" is never shown as "failed" · type TOK-30 · color TOK-04 · overflow: not applicable; an unticked habit is an empty chip outline (TOK-11) and a ticked one carries the accent mark (TOK-07)
- **habit-count** · text · source: the number of habits ticked today · one line, "2 of 4" · type TOK-31 · color TOK-05 · overflow: never truncates
- **week-cell** · data mark · source: each day of the current week · seven weekday labels ("Mon · Tue · Wed · Today · Fri · Sat · Sun"), each recorded cell carrying the face of that day's nearest level on a cream chip, today's chip ringed and labelled "Today" in place of its weekday; a day with no entry is a dashed empty ring and never reads as Heavy (CR-19) · color TOK-14…TOK-17 · overflow: the cell carries no number and no day word; the date and the word are read on demand, and the largest text size replaces the strip with seven rows of day name and word
- **week-count** · text · source: the number of days recorded this week · one line, "4 of 7 days" · type TOK-31 · color TOK-05 · overflow: never truncates
- **week-link** · control label · source: the way into the week's read · "See the week" · type TOK-30 · color TOK-04 on the accent-soft chip ground (TOK-10) · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| day-mark | tap | opens SCR-17 for today, when an entry exists | haptic.select TOK-51 | the reading leads to the entries behind it, so the number is never a dead end (DD-03) |
| checkin-label | tap | opens SCR-10 with the mood question ready | haptic.select TOK-51 | the check-in is the product's real job, so it costs one tap from anywhere (DD-01) |
| reset-offer | tap | starts the user's own reset in SCR-15 | haptic.select TOK-51 | the app offers the reset the user chose, not advice (F-04, DD-07) |
| reset-offer | dismiss | the offer does not return for that entry | none | a declined offer is declined once, never repeated as a nag (DD-07) |
| habit-row | tap | ticks the habit for today, or unticks it | haptic.select TOK-51, motion.feedback TOK-48 | care happens outside the check-in, so the check-in keeps its three taps (DD-02) |
| week-cell | tap | opens SCR-17 for that day | haptic.select TOK-51 | a day in the strip is a door into that day, not a chart to read (DD-02) |
| week-link | tap | opens SCR-14 with the week's read | haptic.select TOK-51 | the strip is a way in; the analysis itself stays one level down (DD-02) |

## States

### WF-SCR-09.S-default · The day is recorded
- R1 carries the day's word, value, face, the meta line "2 check-ins · last 09:12" and the delta line; the day's mark is the only accent inside it
- R2 reads "Check in again" — the verb only; the last entry's time is carried by R1's meta line, not by the action
- R3 is absent unless the last saved stress level is Tense or Overloaded
- R4 shows only if the user has at least one habit
- R5 shows the current week, today's cell ringed in the accent rather than filled

### WF-SCR-09.S-empty · Nothing recorded yet today
- R1 keeps its shape and states "Not recorded yet" instead of a word and a value; no value is invented and no zero is shown
- R2 reads "Check in" and stays the only action that matters
- R5 shows seven empty cells, because a day without an entry is an absence and never reads as Heavy (PRD §8)
- The user does one thing: taps the check-in

### WF-SCR-09.S-loading · The shared store opens
- R1, R2, R4 and R5 keep their shape while the store opens
- R2 stays tappable while the store opens: the check-in opens and saves as on every other state (FR-230, CR-15); only the band's meta line says the store is still opening
- No value animates in and no skeleton flashes; the screen is briefly quiet

### WF-SCR-09.S-error · The entries could not be read
- R1 states "Couldn’t read your entries" in the failure colour (TOK-12), with "Your check-in still works." and a status glyph (TOK-55) that never carries the meaning alone, and one "Try again" action
- R2 stays available, because a new entry is still the user's own and must never be blocked by a read failure
- R5 is empty rather than wrong: no day is guessed

## Adaptivity

- Largest Dynamic Type: R1 becomes three full-width rows — the word with its face, the value, then the delta line — and the delta line wraps to two lines; R2 stays visible and within reach; R5's seven cells become a stacked list of labelled days, each keeping the full touch target
- Smallest supported screen: R1 and R2 are kept first; R4 and R5 move below the fold and R3 is dropped rather than squeezed
- Dark mode: the band card uses the dark card ground (TOK-02) and carries no shadow, the card ground itself lifting it (TOK-65); the day's mark and the week's cells use the dark mood colours; the check-in pill uses the dark action fill with the dark action label (TOK-62, TOK-64)
- VoiceOver: reading order R1 → R2 → R3 → R4 → R5; R1 reads as one sentence — "Steady, 2.5, 2 check-ins, last 09:12, a little steadier than last week"; the day face is decorative and the word carries the level; R2 reads "Check in again"; each habit reads its name and done or not done; R5 reads "Week, 4 of 7 days recorded" and then each day with its weekday and word
- Reduce Motion: the day's value changes instantly when a second entry is saved, with no scale and no cross-fade; the week strip never animates

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | R2 is the only filled orange block; R1's accent is one mark, R5's today is ringed rather than filled, and no text is set in orange |
| DD-02 | The screen answers one question — how today is; the reset offer, the habits and the week strip sit below it in that order |
| DD-03 | R1 leads with the value and its word; R5 supports it with seven cells that carry no numbers of their own |
| DD-05 | One card on the screen (R1); R3 is a tinted strip, R4 and R5 are type and marks on the ground; nothing is nested |
| DD-06 | Every level carries its word, and the day additionally carries its face (TOK-66) and the blended colour of its mean |
| DD-07 | No streak, no points; the unticked habit reads "not done" and a dismissed reset offer does not come back |

- Anti-goals respected: one accent family plus the four mood colours, and the mood colours sit only on mood marks; one filled block (R2); no gradient and no glow; two containers at most and no nesting; no orange text below large size; two type families; no chart anywhere, so no chart without its numbers.
- Signature motifs used: the state band with its period delta (R1); the day's blended mood colour and its face (R1, R5); the deep-orange pill as the one verb button (R2); the accent-soft ground behind a chip (R5); today ringed rather than filled (R5).
- Vocabulary: PRD §8 words only — Heavy · Unsettled · Steady · Light · Calm · Mild · Tense · Overloaded · "Not recorded yet" for the empty day · habits as done or not done.
- Anti-slop scan (style vocabulary section 5): none found — one card, one filled action, no decorative icons, no centred-everything, no badges, no second shadow layer, and no colour outside the palette.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER and no HIGH finding; the band and the check-in are both reachable in the first glance, and the strips read as groups rather than as card soup.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-09 and DD-01, DD-02, DD-03
- ✅ No launch region: the splash is `SCR-00`, and `SCR-09`'s seven columns hold no launch frame
- ✅ Every SCR-09.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3, B04 in R4, B05 in R5; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, loading, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Today · Default (Retro Dark) | WF-SCR-09.S-default | baseline: R1 band, R2 check in, R3 reset, R4 care, R5 week |
| 2 | Today · Default (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |
| 3 | Today · Heavy day (Retro Dark) | — (not drawn) | R1 word, value and comparison change; R3 offered at Overloaded |
| 4 | Today · Empty (Retro Dark) | WF-SCR-09.S-empty | R1 drops value and comparison; R3 hides, R2 takes its place |
| 5 | Today · Loading (Retro Dark) | WF-SCR-09.S-loading | R1 and R4 hold their places, no number until the store opens |
| 6 | Today · Error (Retro Dark) | WF-SCR-09.S-error | R1 swaps to a retry line; R2 and R5 stay usable |
| 7 | Today · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | R5 becomes a seven-row list, one day and its word per row; a second line "last at 09:12" sits under the reset offer and the content scrolls inside the screen height |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-09, SCR-09.B01…B05 |
| 0.2 | 2026-10-23 | VoiceOver example uses a reachable value (2.5 for two entries) | WF-SCR-09 |
| 0.3 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-09 supersede conflicting slots | WF-SCR-09 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-09, WF-SCR-09.S-default, WF-SCR-09.S-empty, WF-SCR-09.S-loading, WF-SCR-09.S-error, TOK-62 |
| 0.4 | 2026-10-23 | CR-13 review pass 2: launch region dropped, band meta "2 check-ins · last 09:12" on R1, weekday-only strip labels, quoted error line, VoiceOver reads the meta not the action | WF-SCR-09, WF-SCR-09.S-default, WF-SCR-09.S-error |
| 0.5 | 2026-10-23 | CR-15: the check-in stays tappable while the store opens (FR-230) | WF-SCR-09.S-loading |
| 0.6 | 2026-10-24 | CR-19: the band fill, the day mark and the week cells read from the Figma build | WF-SCR-09, R1, R5 |
