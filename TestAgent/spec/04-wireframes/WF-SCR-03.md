---
spec: 04-wireframes/WF-SCR-03
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-03-today@0.1
updated: 2026-10-18
---

# WF-SCR-03 · Wireframe Today
Trace: SCR-03, DD-06
Status: active

## References

- Screen: SCR-03 — see today's state, this week's sentence and the way to check in
- Surface: iphone
- Governing principles: DD-06 (one reading per view — today leads and the week follows), DD-04 (the sentence is the product), DD-07 (continuity as a record, never a streak), DD-01 (grouping by spacing, today marked by the warm tint)
- Option chosen in step 3: B01 — today as its own reading with the week following; B02 — the sentence lives on the home surface (option A)

## Layout regions

### R0 · Launch screen
- Keeps: the page ground `TOK-01` and the system status area drawn over it — the app draws no navigation bar on this screen (single stack, no tab bar), so the launch screen has no bar to keep
- Drops: the today strip, the sentence, the week's marks and every word of copy (a launch image cannot be localised)
- Matches: light and dark appearance, and the current orientation
- Relation: replaced by R1 with no visible change of ground — the same `TOK-01` — so there is no flash of a different field on handover
- Note: new users land on `WF-SCR-01`, whose launch region keeps the same ground; one static launch image therefore serves both, per `_inventory.md` §Splash and onboarding

### R1 · Today's state and the one answer
- Blocks: SCR-03.B01
- Priority: primary — the screen's first glance is whether today already has an entry and the single answer that resolves it (DD-06 gives today the first reading)
- Surface: L1 tonal — one tonal strip `TOK-19` with the soft container corner `TOK-16`, warm-tinted by `TOK-02`, because this is the one object that persists while the page moves; grouping around it stays at L0 (`TOK-21`, DD-01, DD-08)
- Relation: read first and visible without scrolling at every text size; its reading scrolls with the page while its answer control is a persistent bottom action within one-handed reach (a platform convention) that never scrolls away
- Principle: DD-06

### R2 · This week's sentence
- Blocks: SCR-03.B02
- Priority: secondary — the product's own reading, one step after today's unresolved state, and it must not compete with the one answer
- Surface: L0 none on the page — the sentence is type on the ground (`TOK-10`); the disclosure it owns opens as the app's one presented layer (L3, `TOK-20`, `TOK-22`, DD-08)
- Relation: follows R1 in reading order; the expansion stays inside that single layer (sentence → drivers → entries) and never opens a second sheet
- Principle: DD-04

### R3 · How much of the week has an entry
- Blocks: SCR-03.B03
- Priority: tertiary — the continuity record, read when the user wants it
- Surface: L0 none — the count is a labelled line and the week is a row of marks, separated by `TOK-14` spacing; no strip, because the week's shape is the marks and the word, not a surface (DD-01, DD-08)
- Relation: last reading on the page; nothing here grows with history — the longer arc lives one step away in the days view
- Principle: DD-07

## Content slots

- **today-mark** · text plus mark · source: today's stored entry · one mood word, at most 12 characters ("steady"), always beside its `TOK-24` shape · type `TOK-12` · color `TOK-03`, mark `TOK-06` · overflow: the word never truncates; the shape follows it and is never the only carrier
- **today-energy** · labelled value · source: today's stored entry · the reading's one large value (`TOK-09`) with its label kept beside it — the exact energy scale is unresolved, see CR-05 · type `TOK-09` value, `TOK-12` label · color `TOK-03` · overflow: wraps under the word; a bare numeral is never shown
- **today-driver** · text · source: the week's computed result · one driver phrase, at most 24 characters ("sleep over 7h") · type `TOK-13` · color `TOK-04` · overflow: drops first when the strip runs out of room
- **no-entry-line** · text · source: fixed copy · one line, at most 40 characters ("no entry yet today") · type `TOK-12` · color `TOK-04` · overflow: never truncates
- **pending-mark** · mark plus text · source: the sync state · `TOK-08` with "waiting to sync" · type `TOK-13` · color `TOK-08` · overflow: never truncates
- **check-in-control** · control · source: fixed copy · "Check in" · type `TOK-12` · color `TOK-05` (the screen's commit) · overflow: the label stays; never an icon alone
- **rough-day-answer** · control · source: fixed copy · "Rough day — record it, no mood asked", at most 44 characters; the plain alternative in the same control, present only while today has no entry · type `TOK-12` · color `TOK-04` · overflow: the label stays
- **sentence** · text · source: the week's computed result · one sentence, at most 14 words ("your better days were the 6 days you slept over 7h") · type `TOK-10` · color `TOK-03` · overflow: wraps to at most three lines at the largest size, never truncates and is never shortened here
- **sentence-count** · text · source: the week's computation · "6 of 7 days logged" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **sentence-period** · text · source: the week's window · "15–21 Oct · changed 21 Oct", at most 30 characters · type `TOK-13` · color `TOK-04` · overflow: the "changed" part drops first
- **pre-sentence-line** · text · source: fixed copy plus the week's state · one line naming what is still missing and when a sentence can appear, at most 90 characters · type `TOK-13` · color `TOK-04` · overflow: at most two lines; the condition is never truncated
- **pre-sentence-image** · image · source: `TOK-23` (the app's single admitted illustration) · one flat illustration · color family `TOK-06` · overflow: removed first when the surface is small; the line stays
- **driver-row** (up to 3) · control, inside the presented disclosure · source: the week's computation · one driver phrase, at most 24 characters, carried by its words — no symbol is introduced (DD-05) · type `TOK-12` · color `TOK-03` · overflow: never truncates
- **entry-row** · control, the disclosure's third step · source: the entries behind one driver · a day label plus that entry's word, at most 40 characters · type `TOK-12` · color `TOK-03` · overflow: scrolls inside the one presented layer
- **week-marks** · control row · source: the last seven days · seven `TOK-24` marks, each carrying its mood word to VoiceOver; a day with no entry has a neutral mark and no failure state · color `TOK-06` · overflow: at the largest size the marks become a labelled list instead of seven squeezed marks
- **week-count** · text · source: the continuity record · "8 of the last 10 days have an entry" · type `TOK-12` · color `TOK-03` · overflow: never truncates
- **longer-record** · control · source: fixed copy · "All days" · type `TOK-12` · color `TOK-04` · overflow: not applicable

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| check-in-control | tap | starts the check-in question (`WF-SCR-04`) from today | `TOK-26` | today's unresolved state resolves in one tap (DD-03, DD-06) |
| rough-day-answer | tap | records the day with no mood word demanded and no note; today's strip then carries the same kind of mark as any day | `TOK-29`, `TOK-25` | a low day costs nothing and stays honest (DD-07) |
| today strip reading | tap | opens today's day page (`WF-SCR-06`) | `TOK-26` | the detail is one step from the reading (DD-06) |
| sentence | tap | opens the presented layer with the drivers behind the sentence | `TOK-26` | the sentence is the product and opens to its evidence (DD-04) |
| driver-row | tap | shows the entries that produced that driver, in the same layer — never a second sheet | `TOK-26` | progressive disclosure: sentence → drivers → entries (DD-04, DD-08) |
| week-mark | tap | opens that day's page (`WF-SCR-06`) | `TOK-28`, `TOK-26` | a day is one step from the week's row (DD-07) |
| week-count / longer-record | tap | opens the days view (`WF-SCR-07`) | `TOK-26` | the longer record lives one step away (DD-07) |
| retry (only after a failed write) | tap | writes once and clears the failure line | `TOK-29` | a failed write never blocks the answer (NFR-06) |

## States

### WF-SCR-03.S-default · Today has an entry
- R1's strip reads today's word with its shape, today's energy with its label and the day's driver when the week knows one; the check-in control is present throughout
- R2 carries this week's sentence with the count behind it; R3 states how much of the week has an entry, with the marks and today marked by `TOK-02`
- When nothing is logged this same strip states it in one line and the rough-day alternative appears in the same control; when the evening reminder was declined only the notification's one-tap actions are absent, the strip is unchanged
- What the user does next: read the week, open a day, or check in again

### WF-SCR-03.S-empty · The pre-sentence state
- Regions that change: R1 and R2
- Replacement content: R1's strip states in one plain line that today has no entry and offers the one answer with the rough-day alternative beside it; R2 replaces the sentence with one line naming what is still missing and when a sentence can appear, plus the single admitted illustration `TOK-23`; R3 is absent rather than shown as a zero, because an empty record is not a failure
- What the user does next: take the one answer — start the check-in, or record a rough day in the same control

### WF-SCR-03.S-offline · Written on the device, waiting to sync
- Regions that change: R1
- Replacement content: today's strip carries the `TOK-08` pending mark with the one line "waiting to sync"; the reading, the sentence and the week stay as they were and the answer stays usable
- What the user does next: carry on — the entry exists on the device and syncs later (NFR-06)

### WF-SCR-03.S-error · The entry could not be written
- Regions that change: R1
- Replacement content: today's strip keeps the reading it had and adds one line in `TOK-07` stating what failed and that nothing was written ("not saved · try again"), with a retry
- What the user does next: retry, or answer again; nothing is lost and no success haptic plays

### WF-SCR-03.S-permission · The evening reminder was declined
Status: deprecated
- Folded into `S-default` after the lowfi review: nothing on this screen changes when the reminder is declined, so as a separate state it was indistinguishable from the default. Kept in place so the ID is not reused.

## Adaptivity

- Largest Dynamic Type: R1's strip reflows into labelled lines (word, energy, driver) instead of one line while the check-in control keeps its place at the foot; R2's sentence wraps to at most three lines and never truncates; R3's marks become a labelled list, never seven squeezed marks; the persistent control never scrolls away
- Smallest supported screen: R1's driver drops first, then R3's "All days" label; the today reading, the one answer and the sentence stay
- Dark mode: every slot follows its `TOK` pair; the tonal strip uses the derived dark `TOK-19` and the today tint stays, because it carries meaning rather than an effect
- VoiceOver: reading order R1 → R2 → R3; today's strip is one element (word, energy, driver, pending state if any); the sentence is one element that reads the sentence and then the count behind it; the week's row announces the range ("this week, 5 of 7 days logged") with today's mark labelled inside it; the presented layer takes focus and returns it to the sentence when it closes
- Reduce Motion: the sentence's expansion becomes an in-place cross-fade with no directional slide; the weekly reveal (`TOK-27`) becomes an in-place cross-fade with no assembly; the rough-day mark appears without scale

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-06 | R1 answers the screen's own question (has today an entry) and alone; R2 and R3 follow in that order; the trend line is deliberately absent, because it lives in the week insight. |
| DD-04 | R2 holds the app's one weekly sentence in `TOK-10`, at most 14 words with the count behind it, and it opens to its drivers then its entries; no chart stands beside it. |
| DD-07 | R3 states continuity as a record in words, never a streak; a day with no entry is unmarked; `S-empty` shows no zero; the rough-day answer asks for no explanation. |
| DD-01 | R1, R2 and R3 are separated by `TOK-14` spacing; today is marked by the warm tint `TOK-02` on one tonal strip, not by an enclosing border. |
| DD-08 | Exactly two surfaces with a named reason — the tonal today strip and the one presented layer for the drivers; everything else stays at L0 (`TOK-21`). |
| DD-02 | One accent, on the check-in control (the screen's commit); the rough-day alternative is plain; a stepped-to day in R3 is marked by shape and `TOK-18`, not by the accent. |
| DD-03 | The screen asks no question; the answer control starts the one question on its own view. |
| DD-05 | Every value is a labelled word — today's energy beside its label, the driver as a phrase, the week's count in words; no value appears as a bare numeral. |

- Anti-goals respected: no chart without a sentence — this screen shows no chart, only a sentence, a count in words and a row of day marks · at most 1 question per screen — none is asked here; the question opens on `WF-SCR-04` · at most 2 type families — `TOK-10` carries the sentence while every label and value stays in the neutral system family (`TOK-11`–`TOK-13`) · at most 1 accent per view — `TOK-05` sits on the check-in control alone, and the today tint `TOK-02` carries meaning rather than attention · no numeral without a label — the energy, the sentence count and the week's count each stand beside their words · no gradient anywhere · mood never carried by colour alone — every mark pairs a `TOK-24` shape with its word
- Signature motifs used: the serif sentence (`TOK-10`, R2) · the today tint (`TOK-02`, R1 and today's mark in R3) · the dot row for the week (R3) · one weekly reveal (`TOK-27`, the sentence arriving) · the page-shaped day (entered from R1 and R3)
- Anti-slop scan (style vocabulary section 5): no card stack — one tonal strip and spacing (DD-01); no equal-weight blocks; no decorative icon; no gradient; no badge — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — 2 HIGH fixed (the driver rows invited a symbol where DD-05 wants words; `S-permission` was indistinguishable from `S-default`, so the declined reminder is now stated inside `S-default`); no BLOCKER
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-03 and to DD-06, DD-04, DD-07, DD-01
- ✅ (Splash/onboarding/first screen) Meets section 6 of onboarding-wireframes.md: R0 keeps only the page ground `TOK-01`, drops all copy, matches light/dark and orientation, and hands over with no change of ground; R0 sits only on the screen `_inventory.md` names as the launch screen's resemblance
- ✅ Every SCR-03.Bxx block sits in exactly one region (B01 in R1, B02 in R2, B03 in R3); no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict "on direction"
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has `S-default` and every state its edge cases require (empty/pre-sentence state, offline, error); the declined reminder changes nothing here and is stated inside `S-default`
- ✅ Adaptivity complete for iPhone (Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion)
- ✅ (Widget) not applicable — this screen is on the iPhone surface
- ✅ (Watch) not applicable — this screen is on the iPhone surface
- ✅ (Extension) not applicable — this screen is on the iPhone surface
- ✅ No ASCII, coordinates, pixel or point sizes, colour codes or "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
