---
spec: 06-logic/FR-data
version: 0.1
status: approved
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-23
---

# FR · Stored entities and what their reads return

Group scope: the persistence behaviour of the five entities no requirement names today — the day cache (`DM-02 · DaySummary`), the entry–tag join (`DM-04 · EntryTag`), the habit tick (`DM-06 · HabitTick`), the journal page (`DM-09 · JournalPage`) and the reset session (`DM-10 · ResetSession`). Fields and constraints are the ones in `data-model.md`; the blocks named on each requirement are where the row is written or read.

## Requirements

### FR-251 · The day summary is rebuilt on every entry write
Trace: SCR-09.B01, SCR-12.B01, SCR-23.B01
Status: active

WHEN an entry is saved, edited or deleted for a day THE SYSTEM SHALL rebuild that day's `DM-02 · DaySummary` row from every entry of the day — the mean to one decimal, the nearest level's word with ties rounding up, the blended colour, the entry count and the two optional means set to null when no entry carries a value — and SHALL return the rebuilt row to every read of that day.

#### FR-251.AC1 · Two entries rebuild the row
Status: active

- Given the day holds one Steady entry and one Unsettled entry
- When the second entry is saved
- Then the row reads mean 2.5, word Steady, entryCount 2, and Today states "Steady · 2.5"

#### FR-251.AC2 · A missing row is an empty day
Status: active

- Given a day has no entry
- When Today, History or the widget reads that day
- Then no DaySummary row is created, Today states "Not recorded yet today", the widget states "Not recorded" and History draws an empty slot for the day

#### FR-251.AC3 · Deleting the only entry removes the row
Status: active

- Given the day's only entry is deleted
- When the next read of that day runs
- Then the DaySummary row is gone and the same empty states are returned, with no stale mean, word or colour

### FR-252 · An entry tag is a join row that survives a rename
Trace: SCR-10.B03, SCR-17.B02
Status: active

WHEN a check-in is saved with one or more tags THE SYSTEM SHALL write one `DM-04 · EntryTag` row per tag with that entry's id, the tag's id and the save time, and SHALL keep the same row when the tag is renamed, so a read of any past entry returns the tag's current name.

#### FR-252.AC1 · Tags are written with the entry
Status: active

- Given the user attaches Work and People to a check-in
- When the entry is saved
- Then two EntryTag rows exist for that entry, and the entry's row on Entry detail lists Work and People under its time and values

#### FR-252.AC2 · A renamed tag reaches past entries
Status: active

- Given an entry from 12 Sep carries the tag Work
- When Work is renamed to Office
- Then that entry keeps its EntryTag row and its row now reads Office, matching "Past entries show the new name too."

#### FR-252.AC3 · A missing row means no tags
Status: active

- Given an entry has no EntryTag row
- When its row is read on Entry detail
- Then the entry's time and three words are still shown and no tag label is drawn

### FR-253 · A habit tick is one row per habit per day
Trace: SCR-09.B04, SCR-17.B04
Status: active

WHEN the user ticks a habit on Today THE SYSTEM SHALL write one `DM-06 · HabitTick` row for that habit and today's date with done true, WHEN the user ticks the same habit again THE SYSTEM SHALL delete that row, and a read of a day with no row for a habit SHALL return the habit as not done.

#### FR-253.AC1 · Ticking writes the day's row
Status: active

- Given four habits exist and today has no ticks
- When the user ticks Water
- Then one HabitTick row exists for Water and today, and the care count reads "1 of 4"

#### FR-253.AC2 · Unticking removes the row
Status: active

- Given Water's tick exists for today
- When the user ticks Water again
- Then its HabitTick row is deleted, the care count returns to "0 of 4", and nothing records a failure

#### FR-253.AC3 · A missing row reads as not done
Status: active

- Given a past day has no HabitTick row for Walk
- When Entry detail reads that day
- Then Walk reads as not done and the day's ticks remain read-only

### FR-254 · A journal page keeps its text and at most one photo
Trace: SCR-11.B01, SCR-11.B03, SCR-11.B04
Status: active

WHEN a journal page is saved THE SYSTEM SHALL write one `DM-09 · JournalPage` row with its date, the prompt when one was answered, a body of at most 2000 characters, at most one relative photo path and the created and updated timestamps, SHALL never store dictation audio, and a day with no JournalPage row SHALL read as having no note.

#### FR-254.AC1 · The saved page is bounded
Status: active

- Given the user writes a page and attaches one photo
- When the page is saved
- Then the row holds the text up to 2000 characters, the one photo path and its date, and Entry detail shows the note with the prompt above it and the photo beside it

#### FR-254.AC2 · Dictation leaves no audio
Status: active

- Given the user dictated part of the page
- When the page is saved
- Then only the transcript is stored in the body, and no audio file or audio path exists on the row

#### FR-254.AC3 · A missing page means no note
Status: active

- Given the day has an entry but no JournalPage row
- When Entry detail is opened
- Then no note card is drawn, and adding a note later creates the row with the day's date

### FR-255 · A reset session records its start, its end and its two stress readings
Trace: SCR-15.B02, SCR-15.B04, SCR-25.B01
Status: active

WHEN a reset session starts THE SYSTEM SHALL write one `DM-10 · ResetSession` row with a new id that is also the Live Activity id, the reset's kind, the start time and the stress level before when one was recorded; WHEN the session ends THE SYSTEM SHALL set the end time and store the after level only if the session ran ten seconds or more, marking a session under ten seconds as ended early with no after level.

#### FR-255.AC1 · Starting writes the running row
Status: active

- Given the user starts Breathe at 21:10 with stress Tense
- When the session opens
- Then the row reads kind Breathe, startedAt 21:10, beforeStress 3, endedAt null, afterStress null and endedEarly false, and the Live Activity uses its id

#### FR-255.AC2 · A full session stores the after level
Status: active

- Given the session ran 30 seconds and the user picks Mild
- When the after level is saved
- Then the row has its end time and afterStress 2 with endedEarly false, and the result reads "Tense → Mild · a little calmer"

#### FR-255.AC3 · A session under ten seconds is ended early
Status: active

- Given the session is stopped at 8 seconds
- When the result opens
- Then the row has its end time, endedEarly true and afterStress null, and the result reads "8 seconds" and "Breathe · stopped early"

## Self-check

- ✅ Every FR names the entity it writes and the block that writes it
- ✅ Every FR states what a missing row returns, so a read never invents data
- ✅ Fields and limits match `data-model.md` (500 / 2000 characters, one photo, no audio)
- ✅ No Swift, no store API names, no implementation detail

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft: persistence behaviour for DaySummary, EntryTag, HabitTick, JournalPage and ResetSession | DM-02, DM-04, DM-06, DM-09, DM-10 |
