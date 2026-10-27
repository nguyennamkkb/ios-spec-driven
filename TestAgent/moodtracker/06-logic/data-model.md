---
spec: 06-logic/data-model
version: 0.3
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
updated: 2026-10-24
---

# Data Model · DUOMOOD

## Entities


### DM-01 · Entry
Trace: FR-041
Status: active

| Field | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| id | UUID | yes | unique | created on device |
| date | Date | yes | day granularity, local time zone | the day the entry belongs to |
| createdAt | Date | yes | UTC timestamp | drives the newest-first order |
| updatedAt | Date | yes | UTC timestamp, ≥ createdAt | set on every edit; the watch merge keeps the copy with the later `updatedAt` (FR-128) |
| mood | Int 1…4 | yes | 1 Heavy · 2 Unsettled · 3 Steady · 4 Light | the only required scale |
| energy | Int 1…4? | no | empty means not recorded | excluded from averages |
| stress | Int 1…4? | no | empty means not recorded | excluded from averages |
| note | String | no | ≤ 500 characters, empty means no note | the check-in note |
| photoPath | String? | no | relative path in the container | journal pages only |
| source | Enum | yes | `iphone` · `watch` · `widget` · `intent` · `share` | where the entry was written; stored as the raw string (`iphone` is the phone column of this table) |
| localId | UUID | yes | unique per device | the watch queue's idempotency key; the entry `id` is its own localId, so both hold the same value (CR-18) |

Relations: many Tags through EntryTag; many HabitTicks are per day, not per entry; one optional JournalPage per day

A mood-only entry is complete (CR-07 · H).


### DM-02 · DaySummary
Trace: FR-061
Status: active

| Field | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| date | Date | yes | unique | the day |
| mean | Double | yes | 1.0…4.0, one decimal | computed from the day's entries |
| level | Int 1…4 | yes | the nearest level's raw value; ties round up | the word is resolved from it at read (CR-18) |
| entryCount | Int | yes | ≥ 1 |  |
| energyMean | Double? | no | null when every entry is empty |  |
| stressMean | Double? | no | null when every entry is empty |  |

Relations: one per Entry date; rebuilt from Entry on every write

A cache, never the source of truth; a day with no entry has no row. The day colour is not stored: it is derived from `mean` when drawn, as the blend between the two neighbouring levels (CR-15).


### DM-03 · Tag
Trace: FR-047
Status: active

| Field | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| id | UUID | yes | unique |  |
| name | String | yes | 1…24 characters, unique case-insensitively | renameable |
| hiddenFromCheckIn | Bool | yes | default false |  |
| order | Int | yes | the starting order Study · Work · Sleep · People · Exercise · Food · Health · Commute |  |

Relations: many EntryTag rows; deleting a tag keeps the entries

Renaming a tag renames it in past entries (the entry keeps the reference).


### DM-04 · EntryTag
Trace: FR-047
Status: active

| Field | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| entryId | UUID | yes | foreign key |  |
| tagId | UUID | yes | foreign key |  |
| createdAt | Date | yes | UTC |  |

Relations: join row between Entry and Tag; cascade on entry delete

A tag that is renamed keeps the same row, so past entries show the new name.


### DM-05 · Habit
Trace: FR-057
Status: active

| Field | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| id | UUID | yes | unique |  |
| name | String | yes | 1…24 characters |  |
| shownOnToday | Bool | yes | default true |  |
| order | Int | yes | 0…4 | at most five live habits (`removedAt` null) exist |
| removedAt | Date? | no | null while live | soft delete: the row and its ticks stay, the habit leaves the list (CR-18) |

Relations: many HabitTick rows; removing a habit keeps its ticks for past days

The count line on Today is `done of total` for today.


### DM-06 · HabitTick
Trace: FR-057
Status: active

| Field | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| habitId | UUID | yes | foreign key |  |
| date | Date | yes | day granularity |  |
| done | Bool | yes | one row per habit per day |  |

Relations: join row between Habit and a day

Unticking removes the row; nothing records a failure.


### DM-07 · Badge
Trace: FR-096
Status: active

| Field | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| id | String | yes | the eight identifiers | First check-in · First week · First reset · 25 check-ins · Five light days · Ten resets · A full month · 100 check-ins |
| earnedAt | Date? | no | null while locked | the day it was earned |
| progress | Int | yes | 0…threshold, a cache | recomputed on every read by the badge service; the stored value is never the source (a full month's threshold is the month's own length) (CR-18) |

Relations: one row per badge; never deleted

Locked rows read their progress; earned rows read their date.


### DM-08 · Profile
Trace: FR-105
Status: active

| Field | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| context | Enum | yes | Study · Work · Both | from onboarding, default Both |
| reminderTime | Date? | no | one of 08:00 · 12:30 · 18:00 · 21:00 | null when declined |
| goalDaysPerWeek | Int? | no | 3…7 or null | null means no goal shown |
| resetPreference | String | yes | Breathe by default | the reset offered after a Tense save |
| onboardingCompleted | Bool | yes | default false |  |
| plan | Enum | yes | free · monthly · oneTime | the entitlement as last verified |
| entitlementCheckedAt | Date? | no | UTC | last StoreKit check |

Relations: one row; the tags' defaults live in Tag.order

The profile is the only entity the widget and the watch read besides DaySummary.


### DM-09 · JournalPage
Trace: FR-055
Status: active

| Field | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| id | UUID | yes | unique |  |
| date | Date | yes | the day it belongs to |  |
| prompt | String? | no | the prompt it answered |  |
| body | String | yes | ≤ 2000 characters |  |
| photoPath | String? | no | one photo, relative path |  |
| photoCaption | String? | no | the caption under the photo | FR-059 ("Riverside, after work") |
| isDraft | Bool | yes | default false | true for a kept draft ("Keep draft", FR-060.AC3) until it is saved |
| createdAt | Date | yes | UTC |  |
| updatedAt | Date | yes | UTC |  |

Relations: one or more per day; a check-in Entry is separate

A dictation never stores audio (CR-07 · L).


### DM-10 · ResetSession
Trace: FR-091
Status: active

| Field | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| id | UUID | yes | unique | also the Live Activity id |
| kind | String | yes | Breathe · Ground · Reset walk · Reframe |  |
| startedAt | Date | yes | UTC |  |
| endedAt | Date? | no | null while running |  |
| beforeStress | Int? | no | 1…4 |  |
| afterStress | Int? | no | 1…4 |  |
| endedEarly | Bool | yes | true under 10 seconds |  |
| seconds | Int | yes | active seconds, pauses excluded | the result's "8 seconds" reads this (CR-18) |
| completed | Bool | yes | false for a stopped session | no completion is claimed by a stop (CR-18) |

Relations: one per session; the Live Activity reads it while running

The result screen reads before/after from this row.


## Storage

- **Technology:** SwiftData in the app's own container — because the PRD keeps every entry on the device with no account (NFR-02) and the read paths are simple fetches by day.
- **Encryption / protection:** the store and the photo folder use the protection class `completeUntilFirstUserAuthentication` — because Lock Screen widget commits, intents and Live Activity updates write while the device is locked, which complete protection would refuse; the files stay encrypted until the first unlock after a restart, and NFR-07's lock-state privacy is kept by what is shown, not by the file class: widgets and the Live Activity read only `DaySummary` fields and never note text (CR-15).
- **Schema migration:** lightweight migration with a versioned schema; a migration that cannot run keeps the previous store readable and reports the error on SCR-09's Error state instead of erasing data.
- **Backup / export:** export writes CSV and PDF from `Entry`, `JournalPage`, `HabitTick` and `DaySummary`; import is out of scope for MVP (CR-07 · B).
- **Shared App Group container:** `DaySummary`, the level words and the timestamps live in the App Group store so `SCR-23`, `SCR-24` and the Live Activity can read them; the widget and the extension write only new `Entry` and `JournalPage` rows, never `Profile`.
- **Watch-local data:** the watch keeps the last `DaySummary` (word, value, time, day marks) and a queue of at most 20 unsent check-ins; queued rows carry their `localId` so a re-delivery cannot duplicate an entry, and they are dropped after seven days.

## Self-check

- ✅ Every DM traces to an FR that needs it
- ✅ Every field has a type, a required flag and constraints
- ✅ Storage choice matches NFR-02, NFR-03, NFR-07 and NFR-10
- ✅ Shared App Group entities and watch-local data are named, with who writes and who reads
- ✅ A migration strategy exists and never erases data

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft: ten entities, local SwiftData with an App Group subset for widgets and the watch | DM-01…DM-10 |
| 0.2 | 2026-10-23 | CR-15: Entry gets `updatedAt` (later wins in the watch merge) and `source` reads phone · watch · widget · intent · share; DaySummary colour derived, not stored; JournalPage gets `photoCaption` and `isDraft`; file protection `completeUntilFirstUserAuthentication` | DM-01, DM-02, DM-09 |
| 0.3 | 2026-10-24 | CR-18: note non-optional, source raw values (`iphone`), entry id is its localId, DaySummary stores `level`, Habit soft delete, badge progress is a cache, ResetSession `seconds`/`completed` | DM-01, DM-02, DM-05, DM-07, DM-10 |
