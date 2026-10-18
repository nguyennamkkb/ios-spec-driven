---
spec: 03-screens/SCR-05-checkin-context
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-05 · Check-in context

Trace: F-01, F-02
Kind: main
Surface: iphone
Status: active

## Goal

Add energy, context tags and an optional note to the entry just made, so the week has something to explain without the check-in becoming a form.
Success metric: ≥ 60% of saved check-ins add energy, ≥ 35% add at least one tag, and the step is finished in ≤ 4 interactions or passed over entirely (KPI-02, and the data F-03 needs).
First Glance: the entry that already exists must be legible first — today, its mood word, the time it was saved — and the energy level must read as the one thing still missing; tags and the note must not compete.
Value contract: the mood is already saved; everything on this screen is an addition to that entry, each addition can be omitted, and closing now keeps the entry.
Information budget: focal — the entry as it stands and the energy it still lacks; supporting — the ten tag words, each a plain label; contextual — the note, optional and last; deferred — custom tags (premium, managed in SCR-11) and every reading of the week; suppressed — the mood answers (already given), any count of days, and any prompt to explain a low day.

## Usage context

- Persona: PER-01 and PER-02, on the same path; PER-01 has the evening in front of her, PER-02 has seconds before the next meeting (PRD §3).
- Moment and mood: immediately after the mood commit, with the day still in mind; the user may have 10 more seconds or none, and the entry is already valid either way.
- Comes from: SCR-04, after "Save today"; the same step follows a check-in started from SCR-03, a notification or another surface when the app is opened to finish the entry.
- Surface context: iPhone in hand; a widget or intent check-in that finished in place does not reach this step, because the entry is already written there (NFR-07).

## Functional blocks

### SCR-05.B01 · Energy for the day

Trace: F-01
Status: active

- Function: complete the other part of the check-in — the one value still missing — and attach it to the entry that already exists.
- Data: the entry line "Today · Low — heavy and flat; today cost more than it gave · saved 22:04"; the prompt "How much did today take?"; three levels, each a word plus one plain line (Spent — "the day took more than it gave"; Enough — "got through it with nothing to spare"; Full — "there is still something in reserve"); no level is preselected.
- Actions: choose one level (`haptic.select`); change it; leave it unanswered, which is a complete state.

### SCR-05.B02 · What the day held

Trace: F-02
Status: active

- Function: record the context the weekly sentence will read (F-03) — the tags for sleep, work, exercise, people, food and the rest of the day — from the user's own existing tags.
- Data: the ten free tags as plain words: sleep, work, exercise, people, food, travel, deadline, time alone, outdoors, family; a selected tag is staged for the entry and choosing it again removes it before Done; custom and further tags are part of F-02's premium edge and belong to SCR-11 — this screen neither creates them nor sells them.
- Actions: select and deselect any number of tags, including none; open SCR-11 only when the user asks for tag management.

### SCR-05.B03 · An optional note

Trace: F-02
Status: active

- Function: let the day be kept in the user's own words when there is something worth keeping, with no requirement and no prompt on a hard day.
- Data: a short free-text note — a sentence, or a paragraph on a hard day — offered as optional; the note is saved with the entry and read on SCR-06; the line "A note is never required, least of all on a hard day." (UI copy)
- Actions: write, edit, clear; pass without writing.

### SCR-05.B04 · Finish the entry

Trace: F-01, F-02
Status: active

- Function: commit the additions and close the check-in in one action, so the entry reads as a finished day rather than an unfinished form.
- Data: a summary line of the entry as it will read, e.g. "Today · Low · spent · sleep, work"; the saved time; one line that the week will use these entries once there are enough of them (F-03).
- Actions: "Done" (`haptic.success`) writes energy, tags and the note to the entry and returns to SCR-03; "Keep as it is" leaves with the mood entry intact and writes none of the staged additions.

## Implementation options

### Pattern research

informed-by: references/visual-research/b4-pattern-checkin/ANALYSIS.md#Group-C

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b4 KEEP 12 | factors edited in place after the answer, with no editor screen | each addition attaches to the entry it belongs to | six or more factor lines at once | yes — DD-01, DD-06 |
| b4 MAYBE 15 | intensity first, context afterwards | the order: the answer, then the context | two answer layers before the mood is logged | yes for the order — the mood is already logged before this screen begins |
| b4 MAYBE 23 | a level control as the answer to an energy question | one level control whose value is always named | a level with no visible value label | yes — DD-05; the level is a word |
| b4 KEEP 32 | every option carries a word | the tags are words, not icons | an unlabelled icon set | yes — DD-05 |
| b4 KEEP 19 | a concise labelled choice set | five or fewer choices for the energy level | a long palette on one view | yes — DD-06 |

### Block SCR-05.B01

| Criterion | Option A: additions edited on the entry, no separate editor | Option B: a dedicated entry editor opened from the day page |
|---|---|---|
| Steps for the main task | one choice per addition, then Done — no navigation | open the editor, change fields, confirm, come back — two extra steps for every later change |
| Fit with DD-01 | grouping by spacing and tone around the entry; no second surface is introduced for it | the entry is copied into a form and loses the context it belongs to |
| Informed by | b4 Group C (KEEP 12, MAYBE 15, MAYBE 23) | the editor shape the category's reviews describe as the long logging path (MKT-01) |
| Risk / build cost | additions must write to the entry that already exists, and each must be undoable by choosing it again | familiar and cheaper to reason about, but duplicates SCR-06's job and splits one entry across two places |
| Accessibility | an inline level and a labelled tag set, each announcing its state; Done is the only commit | more controls to traverse, and the entry's current values must be re-read before changing anything |

**Choice:** A — because DD-01 prefers spacing over a new surface and DD-06 keeps one reading on the view: energy and tags are attributes of the entry, so they belong on it; an editor would make the entry a form and add a second place where the same day is edited (SCR-06 already owns amendment).

## Delight moments

- When Done is pressed, the summary line rewrites itself as the finished entry and today's strip takes the energy level and, once known, the day's driver — the feeling is that the day has become a page rather than a record (DD-06, DD-01).
- A tag can be chosen with one touch and removed with the same touch, with no confirmation and no comment — the feeling is of marking a day, not being scored on it (DD-07).

## Edge cases

- First launch: impossible — the screen only exists after a mood is committed; opening it without an entry sends the user to SCR-04 and says why.
- No data: no energy, no tags and no note yet; the entry is already valid, and all three additions are optional.
- A lot of data: all ten tags selected and a long note → every tag keeps its word, the note is capped with the rest readable on SCR-06, and nothing is truncated without being reachable.
- Error / lost permission: no permission is required. If an addition fails to write, the mood entry is unaffected, the failed addition is named, the staged values stay, and Done does not claim success; a retry writes once.
- Skipping halfway: "Keep as it is" leaves with the mood entry intact and writes none of the staged additions; the label makes the outcome explicit before it is used.
- Opening the app again before finishing: the entry shows what was already written; additions staged but not committed are not stored, and the check-in is not asked to start again.
- The largest text size: the ten tags become a longer reading, the note grows, the entry line wraps without losing its mood word, and Done stays reachable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-06 | one reading: the entry as it stands — mood, energy and tags together — and the note is text, not a second reading; no week, no count, no history. |
| DD-01 | the additions are separated by spacing around the entry; no new surface is introduced for editing, and no container is added merely to group them. |
| DD-05 | every tag and every energy level is a labelled word with a plain line; no icon set carries a tag and no emoji stands alone. |
| DD-02 | only "Done" carries the accent; the chosen energy level and the chosen tags are marked by word, shape and state. |
| DD-07 | the note is never required, a low day asks for no explanation, and nothing counts days or warns about a gap. |

- Anti-goals respected: no chart appears and the only summary is a sentence of words (`DD-04`); no question is asked of the user except the energy level, which is the check-in's own second half (`DD-03`); only system type is used — the serif stays with the question already asked and the weekly sentence (`DD-05`, TOK-10); one accent, on Done (`DD-02`); every numeral is labelled — the saved time and the entry line (`DD-06`); no gradient (`DD-08`); the mood and the tags are carried by words and shapes, never by colour alone (`DD-05`).
- Signature motifs used: the today tint on the entry being completed (TOK-02) and the hairline only at the note's input boundary (TOK-17); no dot row and no serif, because the question was already asked on SCR-04 and the week is not read here.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` a finished batch); every pattern row says whether it fits the direction
- ✅ Direction check cites the governing DDs, every anti-goal and the signature motifs; verdict "on direction"
- ✅ `Surface:` is iphone and matches `_inventory.md`
- ✅ (Splash/onboarding) not applicable — Kind is main
- ✅ (Non-iPhone surface) not applicable — this is an iPhone screen
- ✅ Every block has `Trace:` to an F or NFR, matching `_inventory.md`
- ✅ Blocks ordered by value, with data and actions
- ✅ Comparison of 2 options with a choice and a DD-based reason
- ✅ Delight moment traced to DD
- ✅ Edge cases: first time, empty, error, plus a day with every tag chosen, skip and the largest text size
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
