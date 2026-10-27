---
spec: 03-screens/SCR-17-entry-detail
version: 0.9
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-17 · Entry detail

Trace: F-02
Kind: main
Surface: iphone
Status: active

## Goal

Re-read or edit one entry with everything that belongs to that day — its colour, its values, its note, its photo and its habits.
Success metric: a past entry opened in ≤ 2 taps from `SCR-12`; an edit saved in ≤ 3 taps; the day's values read without scrolling at the default text size.
First Glance: the day's own numbers and their words, because the user came to check one specific day.
Value contract: one entry is one day — every value shown is that day's own, and the day's colour is the mean of its entries.

## Usage context

- Persona: PER-03 (checking a memory against the record) and PER-01 (adding to yesterday before an exam)
- Moment and mood: reflective, sometimes doubtful, wants to correct a mistake
- Comes from: `SCR-12` (a day), `SCR-09` (today's reading), `SCR-27` (the share sheet), `SCR-18` (an export)
- Surface context: iPhone in hand, portrait; a push from History or a sheet when it comes from the share extension

## Functional blocks

### SCR-17.B01 · The day and its colour
Trace: F-16
Status: active

- Function: state the day as a whole — its mean, the word of the nearest level, and how many entries it holds.
- Data: the date, the day mean with one decimal and its word ("2.6 · Steady"), the number of entries; the day's colour as the mark beside it.
- Actions: none; the day's colour is the value's own colour, never a decorative fill.
- Drawn: the day block prints the date, the mean and the word, and its entry count with the unit ("/ 4 · 1 entry", "/ 4 · 2 entries"); a day with no reading keeps the same shape with "Not recorded" and "—" in place of the value and "/ 4 · 0 entries" under it.

### SCR-17.B02 · The entries of the day
Trace: F-02
Status: active

- Function: show the day's entries as a timeline, each with its own note, so it is clear which note belongs to which check-in (CR-58).
- Data: one card per entry with its face, its time, its three words, its tags and its note cut to two lines; cards newest first, so the latest entry sits at the top ("21:05 …" above "08:40 …"). A rail runs beside the cards: the newest dot in the primary text colour, older dots in the secondary colour, one unbroken line from the first dot to the last (a line above a dot when a card sits above, below it when a card sits below). The "•••" is a 44 pt circle.
- Actions: tap a card to open or close its full note in place; "•••" (or holding the card) opens a menu with "Edit" and "Delete"; swiping a card left reveals a coral "Delete"; "Edit" opens the entry in `SCR-10` (FR-075).
- Drawn: the group is labelled with its count ("Entries · 2"); each card reads "21:05", "Steady · Low · Tense", "Work · People" and the note (Figma E-01 `106:20203`, menu E-02 `106:20345`, swipe E-03 `106:20443`).
- Drawn: deleting an entry raises a toast — "Entry deleted" over the deleted entry's time and word ("21:05 · Steady") — with one "Undo" that puts it back.

### SCR-17.B03 · Energy and stress of the day
Trace: F-13
Status: active

- Function: show the day's other two scales, which the month field does not carry.
- Data: the day's energy and stress with their words and the number of entries behind each; "Not recorded" when nothing was saved.
- Actions: none; the values come from the entries above.
- Drawn: energy and stress are two rows, each with its label, its word, its level mark and the count behind it ("Energy Low 2 entries", "Stress Tense 2 entries").

### SCR-17.B04 · Note, photo and habits
Trace: F-10, F-22
Status: active

- Function: carry the day's written and ticked content.
- Release: the prompt and the photo come from the journal page (JournalPage, DM-09), which is v1.1 (F-10). From CR-58 the check-in notes live on their own cards in `SCR-17.B02`; this block is the day's journal page only, under the label "Journal", and is absent until JournalPage ships.
- Data: the note with its prompt above it, one photo, and the habits of that day with done or not done; a habit that was not ticked reads "not done", never "failed".
- Actions: edit the note in `SCR-11`; tick or untick a habit for that day; replace the photo.
- Drawn: the note card carries the prompt that drew it above the text ("What took most of your energy?" · "Back-to-back meetings. The walk home helped.") with the day's photo as a small thumbnail beside it; the four habits follow as chips ("Water · Walk · Stretch · Read") over the read-only line for a past day.

### SCR-17.B05 · Add a check-in
Trace: F-02
Status: active

- Function: add another reading to this day; editing one entry moved to its card (`SCR-17.B02`, CR-58).
- Data: one primary action under the content.
- Actions: open `SCR-10` for this day; the new entry is saved at the current time on today and at 12:00 on a past day.
- Drawn: the action reads "Add a check-in" with a plus (E-01 `106:20243`). The navigation bar carries no "•••".

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b6_09 (G3) | The period as the largest word; entries as plain rows with a name and a value | Rows that read as type, not as cards; the date as the subject | Colour-blocked rows with four hues | Yes — DD-03 |
| b8_08 Ritüel journal | The prompt above the text it answered; the date with the text | The prompt stays with its answer | Decorative paper texture as the only identity | Yes — DD-03 |
| b8_07 Quick Journal | A ready page with one commit | One commit inside the keyboard bar | A formatting toolbar | Yes — DD-02 |

### Block SCR-17.B02

| Criterion | Option A: one row per entry with its time and values | Option B: a merged day card with every value repeated |
|---|---|---|
| Steps to find the 09:12 entry | 1 read | Read a merged block, then guess which value belongs to which entry |
| Fit with DD-01 | One accent on the day's mark; the rows stay type | A merged card with several accent values competes for the accent |
| Informed by | b6 G3 (09) | none — no reference merges a multi-entry day into one card |
| Risk / build cost | A row list plus a delete action | A merge rule for conflicting values, which the PRD does not define |
| Accessibility | Each row is one focusable element with its time and values | A merged block forces a screen reader to read a paragraph |

**Choice:** A — because F-16 computes a day's colour as the mean of its entries, which only makes sense if the entries stay separable; DD-03 also wants the values read as type rather than as a composed card.

## Delight moments

- The day shows its own colour beside the value, so the user sees the same colour they saw in the month, and the mean explains itself (DD-06).

## Image need

- none — the day's content is the user's own text, photo and values.

## Edge cases

- First launch: the day exists because the entry was just saved; the screen opens from Today with one entry.
- No data: a day with no entry cannot be opened; a day whose only check-in was deleted keeps its note and its habits and states "This day’s only check-in was deleted. The note and habits stay; add a reading with Edit day."
- A lot of data: a day with many entries scrolls; the day's mean stays fixed at the top.
- Error / lost permission: a failed save leaves the edited values on screen with a retry; a missing photo shows a placeholder with a retry, not an empty frame.
- Habit on a past day: a habit can be ticked for today only; for a past day the state is read-only and says so.
- Largest text size: the rows stack their values; the day's number and word stay together.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent: the day's mark; rows and text stay ink |
| DD-02 | One day, read and edited; the day's summary leads and the entries follow |
| DD-03 | Values and words lead; the day's mean is a number with its word |
| DD-05 | Each block is one group; the rows are not wrapped in a container inside a container |
| DD-06 | Every level is a word; the day's colour matches the level's colour and is never the only cue |
| DD-07 | Editing is undoable; nothing about the day is framed as a loss |

- Anti-goals respected: one accent family; one filled block (the edit action); no gradients; no nested cards; no chart without numbers; mood colours only on mood marks.
- Signature motifs used: the mood colour of the day; the number with a smaller unit; the period word as the largest word.
- Vocabulary: PRD §8 words only — the three scales, the day mean, the habit done-or-not-done, the tag labels.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); all words from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-05, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind secondary; matches `_inventory.md`
- ✅ Every block traces to an F (F-02, F-16, F-13, F-10, F-22)
- ✅ Blocks ordered by value: the day, its entries, the other scales, the content, the edit
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-06
- ✅ Edge cases cover first time, empty, error, many entries
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- ~~**Edit** turns the screen into an in-place edit mode ("Edit Wed 21 Oct", **Save changes**) instead of reopening `SCR-10` (#15).~~ Replaced by CR-58: each entry is edited in `SCR-10`, opened on its last step.
- The note card shows the day's **photo as a 64-pt thumbnail** (radius 12) beside the text; a tap opens `SCR-11` (#7).
- On a past day the habit chips are **read-only** (dimmed) with the line "Past day · habits can only be ticked for today" (#8).
- The day block is filled with the day's colour (Retro block) and energy/stress carry the battery and wave level marks (CMP-R28) (#28). The Edit button floats over the scrolling content.

## States drawn or dropped (CR-09, 2026-10-23)

- No entry for the day: the day block turns neutral and reads "Not recorded", energy/stress read "Not recorded · 0 entries", the entries group is labelled "Entries · 0" and states "This day’s only check-in was deleted. The note and habits stay; add one with Add a check-in."; note, habits and "Add a check-in" stay (55:15531, copy changed by CR-58).
- Photo missing: the thumbnail becomes a neutral placeholder with a photo glyph and "Photo couldn’t load · tap to retry" (55:15630).

## Copy as built (CR-10, 2026-10-23)

Quoted verbatim from the Entry detail frames as drawn on the 📱 Screens page.

- Day block: "Wed 21 Oct" · "Steady" · "2.5" · "/ 4 · 1 entry" · "/ 4 · 2 entries" · no reading "Not recorded" · "—" · "/ 4 · 0 entries"
- Groups and labels: "Energy" · "Stress" · "Entries · 2" / "Entries · 0" · counts "2 entries" / "1 entry" / "0 entries"
- Delete (FBK-03 toast): "Entry deleted" · "21:05 · Steady" · action "Undo"
- Habits: "Water" · "Walk" · "Stretch" · "Read" · read-only line "Past day · habits can only be ticked for today"
- Note card: "What took most of your energy?" · "Back-to-back meetings. The walk home helped."
- Actions (CR-58): "Add a check-in" · menu "Edit" · "Delete" · swipe "Delete"
- Timeline card (CR-58): "21:05" · "Steady · Low · Tense" · "Work · People" · "Back-to-back meetings. The walk home helped, and dinner with Linh turned the evening around." · "08:40" · "Unsettled · Low · Mild" · "Slow start, too little sleep."
- Journal (CR-58, v1.1): "Journal"
- No reading: "This day’s only check-in was deleted. The note and habits stay; add one with Add a check-in."
- Photo missing: "Photo couldn’t load · tap to retry"

## States drawn (columns, left→right)

CR-13 (2026-10-23): every state below is a column on the 📱 Screens page, in the order the file draws them left to right; the frame name in the table is the reference. The Retro Dark reading is the default, and the Retro Light frame changes appearance only.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | Entry detail (Retro Dark) | Default | The day block with its colour, energy and stress rows, two entry rows, the note card, the habits and "Edit day" |
| 2 | Entry detail · Edit (past day) (Retro Dark) | Edit mode | The title gains "Edit", the commit becomes "Save changes" and the values are editable in place |
| 3 | Entry detail · Edit · Save failed (Retro Dark) | Edit save failed | The edit-mode screen plus one inline block: "Couldn’t save your changes", "Your edits are still here" and "Retry"; the edits stay |
| 4 | Entry detail · No entry (note & habits kept) (Retro Dark) | The day's only check-in deleted | Day block neutral with "Not recorded" and "—", both scales "Not recorded · 0 entries", the entries group labelled "Entries · 0" with the line explaining what was kept; note, habits and "Edit day" stay. The frame still prints the two entry strings under that zero label — a frame defect, because a deleted check-in leaves the group with no rows |
| 5 | Entry detail · Photo missing · full scroll (Retro Dark) | Photo missing | The thumbnail is a neutral placeholder with "Photo couldn’t load · tap to retry"; the frame grows past the screen height |
| 6 | Entry detail · Largest text (AX adapted) · full scroll (Retro Dark) | Largest text size | The frame grows past the screen height; rows stack their values and the day's number and word stay together |
| 7 | Entry detail (Retro Light) | Light appearance | Same content as column 1 in the light appearance |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft; the day carries its colour and its habits | SCR-17, SCR-17.B01…B05 |
| 0.2 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-17 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-17 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-17, SCR-17.B01…B05 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: edit is in place and never opens SCR-10; entries newest first; delete toast added; singular "1 entry"; deleted-check-in line corrected | SCR-17, SCR-17.B01, SCR-17.B02, SCR-17.B05 |
| 0.6 | 2026-10-23 | CR-15: in the MVP the note card shows the check-in note; prompt and photo come from JournalPage (v1.1) | SCR-17.B04 |
| 0.7 | 2026-10-24 | CR-20: edit opens chips inside the tapped row; no ellipsis menu; a failed delete restores the row | SCR-17.B02, SCR-17.B05 |
| 0.8 | 2026-10-27 | CR-58: timeline with notes on their entries, "•••" menu and swipe to delete; edit moves to SCR-10; "Add a check-in" replaces "Edit day"; in-place edit mode removed (columns 2 and 3 of the table are superseded) | SCR-17.B02, SCR-17.B04, SCR-17.B05 |
| 0.9 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
