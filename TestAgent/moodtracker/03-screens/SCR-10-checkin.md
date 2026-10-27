---
spec: 03-screens/SCR-10-checkin
version: 1.4
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-10 · Check-in

Trace: F-01
Kind: main
Surface: iphone
Status: active

## Goal

Record mood, energy and stress in three taps, with tags and a note available but never required.
Success metric: a full entry saved in ≤ 3 taps and ≤ 10 s when the user skips tags and note; ≥ 70 % of started check-ins are saved (KPI-01).
First Glance: the mood question with its four words, because the first tap is the one that decides whether the entry happens.
Value contract: mood alone is a complete entry; everything else is optional and none of it is required to save.

## Usage context

- Persona: PER-01 (11 p.m., tired, wants it done) and PER-02 (between meetings, standing)
- Moment and mood: low patience; the entry is a chore that must feel like a relief
- Comes from: `SCR-09` check-in action, a widget (`SCR-23`), the share sheet (`SCR-27` hand-off), the intent (`SCR-26`)
- Surface context: iPhone in hand, portrait, one-handed; presented as a sheet over whichever screen launched it

## Functional blocks

### SCR-10.B01 · Mood
Trace: F-01
Status: active

- Function: record the mood level — the one value every entry needs.
- Data: Light · Steady · Unsettled · Heavy (best first, CR-07 · G), each with its plain meaning on hold and its own face beside it (TOK-66), tinted with the level's colour at runtime.
- Actions: tap one word; its meaning shows in the row and the next question follows 1.2 s later, so the meaning can be read; a second tap on the marked word moves on at once, and another word restarts the wait (CR-59). The same holds for energy and stress; "Not now" moves on at once.
- Drawn: each stage is labelled with its place and its scale above the question ("1 / 3 · mood"), so the three taps are visible before the first one is taken; the hold hint sits under the question ("Hold a word to see what it means").

### SCR-10.B02 · Energy and stress
Trace: F-01
Status: active

- Function: record the other two scales, or leave either empty.
- Data: Charged · Steady · Low · Drained; Calm · Mild · Tense · Overloaded (best first); each with "Not now".
- Actions: tap a word or skip; an empty scale is stored empty and excluded from averages.
- Drawn: energy and stress repeat the mood stage's shape — the hold hint, four words and one skip action ("Not now — leave it empty"); energy's plain meanings include "Enough for the basics only" for Low and stress's "Tight and hard to settle" for Tense.

### SCR-10.B03 · Tags
Trace: F-01
Status: active

- Function: attach the day's drains from the user's own tag set, without needing the keyboard.
- Data: the user's tags with their usual order; recently used first; a count of tags on this entry.
- Actions: tap to toggle; add a tag by typing; rename an existing one; no tag is a valid entry.
- Drawn: the stage is headed "Done · add more?" and states the count already on the entry ("1 added"); the tag chips sit in one row (Work · Sleep · People · Study) with a "New" chip that opens the field for a new tag. The field is a system alert titled "New tag" with one field (placeholder "Name") and the actions "Add" and "Cancel" (FR-051, CR-15).

### SCR-10.B04 · Note, typed or spoken
Trace: F-10, F-23
Status: active

- Function: let the user add a short note, by typing or by dictating on device.
- Data: up to three lines shown, longer text scrolls; a dictation action; the transcript replaces speech with text.
- Actions: type, dictate, clear; the audio is always discarded (CR-07 · L).
- Drawn: the note carries its own label ("Note") and a character counter ("41 / 500"), so the limit is visible before it is reached.
- Drawn (CR-67): the field has a visible 1 pt boundary at rest and a 2 pt `text/primary` boundary while writing; an empty field shows the placeholder "Write a few words…"; a tap anywhere inside the field starts writing, and a tap outside it or a scroll of the sheet puts the keyboard away.

### SCR-10.B05 · Save
Trace: F-01
Status: active

- Function: commit the entry and close the sheet.
- Data: one primary action "Save"; what will be saved, stated as words ("Steady · low energy · no stress · Work").
- Actions: save to the shared store, close the sheet, hand back to the launching screen; the day's value updates immediately.
- Drawn: the save line restates the entry as it is built — "Steady · energy & stress optional" on the mood stage, "Steady · Low energy · stress next" on energy, "Steady · Low · Tense" on stress, "Steady · Low · Tense · Work" once a tag is added; with no mood chosen it reads "Pick a mood to save" and the save is unavailable; while the draft is read it reads "Opening your entries…".
- Drawn: a failed write keeps the sheet open on the tags and note stage with one inline line ("Couldn't save — try again. Your answers are kept.") and one "Try again" action in place of the save.
- Drawn: the answer chips over the tags ("Steady", "Low energy", "Tense") are tappable; a tap reopens that scale and picking a value returns to the tags and note stage (Figma node "Answers · tap to change").

### SCR-10.B06 · Edit an entry
Trace: F-02
Status: active

- Function: change one saved entry from `SCR-17` with the same sheet that recorded it (CR-58).
- Data: the entry's mood, energy, stress, tags and note; the sheet opens on the tags and note stage with no step progress.
- Actions: change any value (scales through their chips); "Save changes" writes onto the same entry and keeps its id, time and creation date; "Delete check-in" closes the sheet and deletes the entry on `SCR-17` with its undo toast; closing with unsaved changes asks first, and the sheet cannot be swiped away while changes are unsaved. Nothing is kept as a draft.
- Drawn: E-04 `107:20598` — title "Edit 21:05", hint "Wed 21 Oct · tap a value to change it", commit "Save changes", action "Delete check-in" in the error text colour. E-05 `107:20685` — `CMP-R21` KeepDiscard with the envelope (AST-253): "Discard changes?", "Your edits to the 21:05 check-in will be lost.", "Keep editing", "Discard".

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b5_01 (G1) | One question as the whole screen, answers as the dominant object, one commit | One question, one commit | Emoji faces; commit below the fold | No for the emoji encoding (DD-06); the single-commit device is taken |
| b4_04 Tiimo (G1) | The answer restated as a word beside the control | The word carries the level | A single slider for three scales | Yes — DD-06 |
| b8_07 Quick Journal (G1) | The page is empty but ready, one commit inside the keyboard bar | The note is an insert, not a required step | A toolbar of formatting options | Yes — DD-02 |

### Block SCR-10.B02

| Criterion | Option A: reveal the next question after each answer | Option B: show all three scales at once |
|---|---|---|
| Steps for the main task | 3 taps, one per scale | 3 taps |
| Fit with DD-01 | One accent row at a time; the commit stays the single filled block | Three accent rows compete with the commit |
| Informed by | b5 G1, b4 G1 | b5 01 |
| Risk / build cost | A staged sheet with a carried draft | One screen, three controls, more empty space handling |
| Accessibility | One focus group per question, easy at AX5 | Nine options in one focus order |

**Choice:** A — because DD-02 keeps one question in front of the user and the sheet must stay short enough to finish at 11 p.m.; showing every scale at once also invites the user to skip energy and stress before understanding that skipping is allowed.

## Delight moments

- The save line restates the entry in the user's own words, and the sheet closes without a celebration, so the entry feels recorded rather than rewarded (DD-03).

## Image need

- none — the four words per scale are the content and the sheet is a data-entry surface.

## Edge cases

- First launch: the sheet is reached after onboarding; pre-filled values do not exist.
- No data: the sheet opens on the mood question with nothing selected.
- A lot of data: tags beyond the row scroll horizontally; a long note scrolls inside its field.
- Error / lost permission: if the store cannot be written, the sheet stays open and states "Couldn't save — try again", keeping every answer; a dictation failure states that the text could not be transcribed and leaves typing available.
- Leaving halfway: closing the sheet keeps the draft for the current session; reopening resumes it once, then discards it.
- Largest text size: one question per stage keeps the sheet within the screen; the save action stays reachable.
- Widget hand-off: opening from `SCR-23` starts on `SCR-10.B01` with no other step forced.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | The chosen word carries the accent; the save is the only filled block |
| DD-02 | One question at a time; tags and note come after the three scales |
| DD-03 | The save line states the values as words; nothing is charted |
| DD-05 | The sheet holds one group of questions; the note is not nested in a container inside a container |
| DD-06 | Every level is a word with its meaning and its own face (TOK-66); the selected state is a word plus a face plus a mark, never hue alone |
| DD-07 | No streak, no "entry lost" language when a scale is skipped |

- Anti-goals respected: one accent family; one filled block; no gradients or glows; no nested cards; no chart; no orange text at body size.
- Signature motifs used: the ink pill for save; orange marks sized by level appear on the selected word.
- Vocabulary: PRD §8 words only — all three scales verbatim, "Not recorded" for an empty scale, tags from the PRD's starting set.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric (≤ 3 taps, KPI-01)
- ✅ Image need stated (none, with a reason); every scale uses PRD §8 words
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-05, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind main; matches `_inventory.md`
- ✅ Every block traces to an F (F-01, F-10, F-23)
- ✅ Blocks ordered by value: mood, then the other scales, then tags, then note
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first time, empty, error, leaving halfway
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD (F-23 is the PRD's voice note, F-10 the long note)

## Design decisions from Figma (CR-08, 2026-10-23)

- **Rename / hide a tag:** press and hold a tag → the iOS context menu (Rename · Hide from check-in); Rename opens an iOS alert — title "Rename “Work”", body "Past entries show the new name too.", field "Office", buttons "Cancel" / "Save" — and past entries show the new name (FBK-14, FBK-15) (#3).

## States drawn or dropped (CR-09, 2026-10-23)

- Largest text: words stay one per row; the selected option grows to show its meaning; the save summary wraps (55:17257).

## Copy as built (CR-10, 2026-10-23)

Quoted verbatim from the four stages as drawn on the 📱 Screens page.

**1 / 3 · mood**

- Step label "1 / 3 · mood" · question "How are you right now?" · hold hint "Hold a word to see what it means"
- Words "Light" · "Steady" · "Unsettled" · "Heavy"; the meaning drawn while Steady is held: "Level, able to meet the day"
- Save line "Steady · energy & stress optional" · commit "Save"
- Nothing chosen: "Pick a mood to save" · draft being read: "Opening your entries…"

**2 / 3 · energy**

- Step label "2 / 3 · energy" · question "How's your energy?"
- Words "Charged" · "Steady" · "Low" · "Drained"; the meaning drawn for Low: "Enough for the basics only"
- Skip action "Not now — leave it empty" · save line "Steady · Low energy · stress next" · commit "Save"

**3 / 3 · stress**

- Step label "3 / 3 · stress" · question "How tense do you feel?"
- Words "Calm" · "Mild" · "Tense" · "Overloaded"; the meaning drawn for Tense: "Tight and hard to settle"
- Skip action "Not now — leave it empty" · save line "Steady · Low · Tense" · commit "Save"

**Done · add more? (tags and note)**

- Heading "Done · add more?" · question "Anything else?" · sub-line "Optional — you can save any time"
- Summary line "Steady" · "Low energy" · "Tense" · section labels "Tags" and "Note"
- Tag count "1 added" · tag chips "Work" · "Sleep" · "People" · "Study" · new-tag action "New"
- New-tag alert (spec-level, system alert): title "New tag" · field placeholder "Name" · actions "Add" · "Cancel"
- Note placeholder "Write a few words…" (CR-67) · note text "Long day. The walk at lunch helped a bit." · counter "41 / 500" · save line "Steady · Low · Tense · Work" · commit "Save"
- Save error: "Couldn't save — try again. Your answers are kept." · action "Try again"

**Edit an entry (CR-58)**

- Title "Edit 21:05" · hint "Wed 21 Oct · tap a value to change it" · commit "Save changes" · action "Delete check-in"
- Note "Back-to-back meetings. The walk home helped, and dinner with Linh turned the evening around." · counter "92 / 500" · save line "Steady · Low · Tense · Work · People"
- Discard dialog: "Discard changes?" · "Your edits to the 21:05 check-in will be lost." · "Keep editing" · "Discard"

## States drawn (columns, left→right)

CR-13 (2026-10-23): every state below is a column on the 📱 Screens page, in the order the file draws them left to right; the frame name in the table is the reference, not the number. The mood stage in Retro Dark is the default, and "Retro Light" frames change appearance only. Each of the three scales is a stage, not a separate screen.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | Check-in · Mood (Retro Dark) | Mood, default | The default column: mood stage with Steady selected, its meaning shown, save line "Steady · energy & stress optional" |
| 2 | Check-in · Mood · Empty (Retro Dark) | Mood, nothing chosen | No word selected; save line reads "Pick a mood to save" and the save is unavailable |
| 3 | Check-in · Loading (Retro Dark) | Draft being read | Save line reads "Opening your entries…"; the four words are drawn but not yet armed |
| 4 | Check-in · Energy (Retro Light) | Energy stage, light appearance | Step label "2 / 3 · energy", question "How's your energy?", skip action, save line "Steady · Low energy · stress next" |
| 5 | Check-in · Mood · Largest text (AX adapted) (Retro Dark) | Mood at the largest text size | The frame grows past the screen height; the selected word grows to carry its meaning and the save line wraps |
| 6 | Check-in · Energy (Retro Dark) | Energy stage | Same content as column 4 in the default appearance |
| 7 | Check-in · Mood (Retro Light) | Mood, light appearance | Same content as column 1 in the light appearance |
| 8 | Check-in · Stress (Retro Light) | Stress stage, light appearance | Step label "3 / 3 · stress", question "How tense do you feel?", save line "Steady · Low · Tense" |
| 9 | Check-in · Stress (Retro Dark) | Stress stage | Same content as column 8 in the default appearance |
| 10 | Check-in · Tags & note (Retro Light) | Tags and note, light appearance | Heading "Done · add more?", one tag added, note with counter, save line "Steady · Low · Tense · Work" |
| 11 | Check-in · Tags & note (Retro Dark) | Tags and note | Same content as column 10 in the default appearance |
| 12 | Check-in · Save error (Retro Dark) | Save failed | Tags and note stay; the commit is replaced by "Couldn't save — try again. Your answers are kept." and "Try again" |
| 13 | Check-in · Tags & note · Writing (Retro Dark) | Writing the note | The empty note field is focused: 2 pt `text/primary` boundary, placeholder "Write a few words…", counter "0 / 500" |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-10, SCR-10.B01…B05 |
| 0.2 | 2026-10-20 | CR-02 applied: the mood level now also carries its face (TOK-66) beside the PRD §8 word | SCR-10, SCR-10.B01, DD-06, TOK-66 |
| 0.3 | 2026-10-23 | CR-07 · G: levels listed best-first | SCR-10.B01, B02 |
| 0.4 | 2026-10-23 | CR-07 · L: audio always discarded | SCR-10.B04 |
| 0.5 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-10 |
| 0.6 | 2026-10-23 | CR-09: states drawn / dropped | SCR-10 |
| 0.7 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-10, SCR-10.B01…B05 |
| 0.9 | 2026-10-23 | CR-15: the "New tag" alert copy (title, placeholder, actions) | SCR-10.B03 |
| 1.0 | 2026-10-27 | CR-58: edit mode for one entry; tappable answer chips; past-day entries saved at 12:00 | SCR-10.B05, SCR-10.B06 |
| 1.1 | 2026-10-27 | CR-59: 1.5 s reading time before the next step; a second tap moves on | SCR-10.B01, SCR-10.B02 |
| 1.2 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
| 1.3 | 2026-10-27 | CR-66: reading time before the next step is 1.2 s (was 1.5 s) | SCR-10.B01, SCR-10.B02 |
| 1.4 | 2026-10-27 | CR-67: the note field shows its boundary, a placeholder and a writing state; a tap outside puts the keyboard away | SCR-10.B04 |
