---
spec: 04-wireframes/WF-SCR-17-entry-detail
version: 0.5
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-17-entry-detail@0.5
updated: 2026-10-27
---

# WF-SCR-17 · Wireframe Entry detail
Trace: SCR-17, DD-01, DD-02, DD-06
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-17` wins (Figma is the source of truth).

## References

- Screen: SCR-17 — re-read or edit one entry with everything that belongs to that day: its colour, its values, its note, its photo and its habits
- Surface: iphone
- Governing principles: DD-01 (one accent, the day's own mark; the rows and the text stay ink) · DD-02 (one day, read and edited, the summary leads and the entries follow) · DD-03 (values and words lead, the day's mean is a number with its word) · DD-06 (every level is a word, and the colour is never the only cue)
- Option chosen in step 3: A — one row per entry with its time and its values; a merged day card was refused because a day's colour is the mean of its entries, which only makes sense if the entries stay separable

## Layout regions

### R1 · The day and its colour
- Blocks: SCR-17.B01
- Priority: primary — First Glance is the day's own numbers and their words, because the user came to check one specific day
- Surface: L0 none — the date, the mean, its word and the day's colour mark are type and one mark on the ground; the mark is the value's own colour and never a fill behind the words
- Relation: R1 stays fixed above R2 while the day's rows are read; R1's mean and colour are recomputed when a save lands, so the headline is never stale
- Principle: DD-06

### R2 · The entries of the day
- Blocks: SCR-17.B02
- Priority: primary — a day can hold several entries, and each one is a separate record the user may read or correct
- Surface: L0 none — the entries are rows of type with a hairline separator (TOK-11), not cards; a container here would wrap each row in a card and nest them inside the day's group (DD-05)
- Relation: R2 scrolls under R1 and under R3; the rows run newest first, so the day's own timeline reads from the latest entry at the top down to the earliest
- Principle: DD-02

### R3 · Energy and stress of the day
- Blocks: SCR-17.B03
- Priority: secondary — the two scales the month field does not carry, read together against the same day
- Surface: L2 primary — one white card on TOK-42 holds the one group, the day's energy and stress; the card is not nested in anything and the two readings inside it are not cards
- Relation: R3 sits between the entries and the day's written content, so the values that come from the entries above are read before the content below
- Principle: DD-05

### R4 · Note, photo and habits
- Blocks: SCR-17.B04
- Priority: secondary — the day's written and ticked content; it is part of the day, not the subject of the screen
- Surface: L0 none — the note is type, the picture is the user's own and carries its own ground, and the habits are rows with a tick; none of them needs a frame
- Relation: R4 sits below R3 and above R5; the prompt above the note stays with the note it answered, so the answer is never separated from its question
- Principle: DD-03

### R5 · Edit the day
- Blocks: SCR-17.B05
- Priority: primary — one action changes the day, and it is the only filled orange thing on the screen
- Surface: L2 primary — the deep-orange pill on TOK-62 with its white label (TOK-64); the one filled block of this screen (DD-01)
- Relation: R5 stays reachable while the day scrolls, and it is the only action a past day offers besides deleting one entry
- Principle: DD-01

## Content slots

- **day-date** · text · source: the day being read · "Wed 21 Oct", one line · type TOK-26 · color TOK-04 · overflow: never truncates
- **day-mean** · numeral · source: the mean of the day's mood entries, one decimal, computed and never stored as an entry · "2.6", from 1.0 to 4.0 · type TOK-27 · color TOK-04 · overflow: never truncates
- **day-word** · text · source: the word of the level nearest the day's mean, ties rounding up · one of Heavy · Unsettled · Steady · Light · type TOK-30 · color TOK-04 · overflow: never truncates
- **day-colour** · mark · source: the day's own colour, the blend of the two neighbouring level colours by the decimal part · one disc beside the value, never a fill behind the words · color TOK-14…TOK-17 · overflow: not applicable
- **day-entry-count** · text · source: the number of entries the day holds · "2 entries", one line · type TOK-31 · color TOK-05 · overflow: never truncates
- **entry-time** · text · source: the time the entry was saved · "09:12", one line · type TOK-31 · color TOK-05 · overflow: never truncates
- **entry-words** · text · source: the three scale words of that entry, in the order mood, energy, stress · "Unsettled · Low · Mild", one line · type TOK-30 · color TOK-04 · overflow: wraps to two lines
- **entry-tags** · text · source: the tags of that entry, from the PRD tag set · "Work · Sleep", one line · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **energy-word** · text · source: the day's energy and its word · one of Drained · Low · Steady · Charged, or "Not recorded" when nothing was saved · type TOK-30 · color TOK-04 · overflow: never truncates
- **energy-mark** · mark · source: the energy mark, sized by its level · one bar of one to four filled steps in TOK-18…TOK-21 on a track in TOK-10 · overflow: not applicable
- **energy-count** · text · source: the number of entries behind the day's energy · "2 entries", one line, singular "1 entry" and "0 entries" · type TOK-31 · color TOK-05 · overflow: never truncates
- **stress-word** · text · source: the day's stress and its word · one of Calm · Mild · Tense · Overloaded, or "Not recorded" when nothing was saved · type TOK-30 · color TOK-04 · overflow: never truncates
- **stress-mark** · mark · source: the stress mark, sized by its level · one bar of one to four filled steps in TOK-22…TOK-25 on a track in TOK-10 · overflow: not applicable
- **stress-count** · text · source: the number of entries behind the day's stress · "2 entries", one line, singular "1 entry" and "0 entries" · type TOK-31 · color TOK-05 · overflow: never truncates
- **note-prompt** · text · source: the prompt the note answered · one line, at most 10 words · type TOK-31 · color TOK-05 · overflow: never truncates
- **note-text** · text · source: the check-in note of the day (the 500-character note from SCR-10; a journal page from SCR-11 holds up to 2000 and opens in SCR-11, CR-07 · J) · 0 to 500 characters, usually 0 to 80 · type TOK-29 · color TOK-04 · overflow: wraps and the region grows; the day's headline never moves
- **photo** · the user's own picture for that day · one picture, or none; the picture keeps its own proportions and the day never crops it
- **habit-name** · text · source: the habit's name, written by the user · "Walk after lunch", one line · type TOK-30 · color TOK-04 · overflow: wraps to two lines
- **habit-state** · text · source: whether the habit was done that day · spec-level and undrawn: no frame prints a state word, so the chips ("Water", "Walk", "Stretch", "Read") are the only habit text and the read-only line carries the past-day rule; "done" / "not done" (never "failed") survives as the chip's own ticked state and as the VoiceOver reading · type TOK-31 · color TOK-05 · overflow: never truncates
- **edit-label** · control label · source: the verb of the action, in place on the same screen · "Edit day" at rest, "Save changes" once the day is in its edit mode; no other screen opens · type TOK-30 · color TOK-64 · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| entry-row | tap | the entry opens in the day's in-place edit mode with its values loaded — the screen the user is on becomes the editor | haptic.select TOK-51 | a day can hold several entries, so the row is the unit the user opens (DD-02) |
| delete-entry | tap | the entry is removed, and a toast names it ("Entry deleted" over "21:05 · Steady") with one "Undo" | haptic.warning TOK-53 | removing one entry is reversible, and a day is never framed as a loss (DD-07) |
| habit-tick | tap | the habit is ticked or unticked for that day; on a past day the state stays read-only and says so | haptic.select TOK-51 | a habit is done or not done, and only today can be changed (DD-07) |
| note | tap | the note opens in the journal editor | motion.transition TOK-49 | writing stays one level down and is never the first thing the screen asks for (DD-02) |
| photo | tap | the system picture picker opens to replace the picture | none | the picture is the user's own, and replacing it is an ordinary edit, not a special flow |
| edit-label | tap | the same screen turns into its edit mode in place — the title becomes "Edit Wed 21 Oct" and the action becomes "Save changes"; nothing else opens, and the save recomputes the day's mean and colour | haptic.select TOK-51 | one action changes the day, in place, so the day the user was reading never leaves the screen (DD-03) |

## States

### WF-SCR-17.S-default · A day with its entries
- R1 states the day, its mean, the word of the nearest level and the day's colour; R2 lists the entries newest first, the latest reading at the top; R3 carries the day's energy and stress; R4 carries the note, the picture and the habits
- The values in R3 come from the entries in R2, so the screen never shows a number that is not in the day's own record
- A habit of a past day offers no tick and the chips carry the read-only line "Past day · habits can only be ticked for today"; the day is editable as a whole through R5, in place

### WF-SCR-17.S-empty · The day has no entry left
- R2's group is labelled "Entries · 0" and states "This day’s only check-in was deleted. The note and habits stay; add a reading with Edit day." — the note and the habits are kept, so the line says what survived instead of naming an absence
- R1 withdraws the mean, the word and the colour: the day block reads "Not recorded" with "—" and "/ 4 · 0 entries", because a day with no entry has no colour and must never read as Heavy
- R3 states "Not recorded" for both scales, each with "0 entries", and R4 keeps the habits and the note, because a habit can be ticked without a check-in
- R5 stays available, so the user can add the day's reading

### WF-SCR-17.S-error · A save or a picture failed
- A failed save leaves the edited values on screen with one retry, and the day keeps the values it had
- A missing picture shows a placeholder with a retry, never an empty frame that looks like a finished day
- The failed action is named in words, and the rest of the day stays readable while it is retried

## Adaptivity

- Largest Dynamic Type: the entry rows stack their words, their tags and their time; the day's numeral and its word stay on one line together, because the two together are the value
- Smallest supported screen: R1 and R5 are kept first, and R3's two readings stack into one column rather than losing their words
- Dark mode: the day's colour is the dark end of the mood palette (TOK-14…TOK-17), the rows keep TOK-04 on TOK-01, and the card in R3 uses the dark card ground TOK-02
- VoiceOver: reading order R1 → R2 → R3 → R4 → R5; the day's colour disc is decorative and hidden, the word carries the level; each entry row announces "09:12, Unsettled, Low, Mild, Work, Sleep"; a habit announces its name and whether it is ticked, since no state word is drawn
- Reduce Motion: entering and leaving edit mode cross-fades in place (TOK-49); the rows do not animate in

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One accent, the day's own colour mark beside its value; the rows, the note and the habits stay ink, and the one filled orange block is the Edit pill in R5 |
| DD-02 | One day, read and edited; the day's summary leads, its entries follow, and the written content stays one level below the values |
| DD-03 | The mean is a number with its word, the entry rows are type with their three words, and R3 prints the count of entries behind each scale |
| DD-05 | Each block is one group: the entries are rows and not cards, R3's two scales share one card, and nothing is nested inside anything |
| DD-06 | Every level carries its word, and the day's colour matches the level's colour without ever being the only cue |
| DD-07 | Editing is undoable, a habit of a past day is read-only rather than lost, and a day with no entry reads as empty rather than as a failure |

- Anti-goals respected: one accent family, the orange is the only hue besides the neutrals and the four mood colours, and the mood colours stay on mood marks only; one filled block on the screen; no gradient and no glow; no nested card and no card holding a lone label; two type families; no chart without numbers — this screen has no chart.
- Signature motifs used: the mood colour of the day beside its value; the number with a smaller unit; the period word as the largest word on the screen.
- Vocabulary: PRD §8 words only — the mood, energy and stress scales, the day mean, the habit done-or-not-done, and the tag labels.
- Anti-slop scan (style vocabulary section 5): none found — no card soup, the entries read as type rather than as a stack of tiles, no decorative icon on every row, no paper texture, and no formatting toolbar anywhere on the day.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the day's numbers and words are readable without scrolling at the default size, and the single edit action is unambiguous.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-17 and DD-01, DD-02, DD-06
- ✅ Every SCR-17.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3, B04 in R4, B05 in R5; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No image slot — the day's content is the user's own text, picture and values, and the picture is not a generated layer
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Entry detail (Retro Dark) | WF-SCR-17.S-default | baseline: R1 day colour, R2 entries, R3 energy, R4 note, R5 edit |
| 2 | Entry detail · Edit (past day) (Retro Dark) | — (not drawn) | R5's label becomes "Save changes" and the title reads "Edit Wed 21 Oct"; the day's values are editable in place, no other screen opens, and the regions above stay readable |
| 3 | Entry detail · Edit · Save failed (Retro Dark) | WF-SCR-17.S-error | R5 adds an error line and Retry under the save |
| 4 | Entry detail · No entry (note & habits kept) (Retro Dark) | WF-SCR-17.S-empty | R2 drops to zero entries and says the check-in was deleted |
| 5 | Entry detail · Photo missing · full scroll (Retro Dark) | WF-SCR-17.S-error | R4 photo swaps to a retry line, the page runs taller |
| 6 | Entry detail · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | entry rows stack, R4 and R5 sit below the fold |
| 7 | Entry detail (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-17, SCR-17.B01…B05 |
| 0.2 | 2026-10-23 | CR-07 · J: note length rule stated — check-in note 500, journal page 2000 | WF-SCR-17 |
| 0.3 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-17 supersede conflicting slots | WF-SCR-17 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-17, WF-SCR-17.S-default, WF-SCR-17.S-empty, WF-SCR-17.S-error |
| 0.4 | 2026-10-23 | CR-13 review pass 2: edit in place with "Edit Wed 21 Oct" / "Save changes" and no second screen; entries newest first; counts read "2 entries"/"1 entry"; habit state word marked spec-level; deleted-check-in line drawn | WF-SCR-17, WF-SCR-17.S-default, WF-SCR-17.S-empty |
| 0.5 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
