---
spec: 03-screens/SCR-15-watch-glance
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-15 · Today glance

Trace: F-09
Surface: watch
Status: active

## Goal

See whether today already has an entry, and the day's mark, without opening anything.
Success metric: the state is read within one second of a wrist raise in all four complication families; the mark stays legible in the dimmed Always-On state and on tinted faces; one tap opens the matching destination.
First Glance: one dominant object — the day's state mark — with everything else at caption size, because a wrist raise answers one question before it reads anything.
Value contract: the complication answers "does today have an entry"; it never asks anything.

## Usage context

- Persona: PER-02 (a glance between tasks, deciding whether to check in), PER-01 (the evening without the phone in hand).
- Moment and mood: a wrist raise on an existing watch face, not a session in an app.
- Comes from: the watch face — complications in the circular (`accessoryCircular`), `accessoryCorner`, rectangular (`accessoryRectangular`) and inline (`accessoryInline`) families.
- Surface context: premium (F-09) with the entitlement evaluated on the watch (NFR-09); the state itself is always shown, and only the check-in path states the premium requirement.
- Independence: reads the watch's own copy of the shared store and never waits for the phone; a state that has not synced says so in words on the rectangular family.

## Functional blocks

### SCR-15.B01 · The day's state as one mark
Trace: F-09
Status: active

- Function: answers "does today have an entry" as one dominant object in the circular and `accessoryCorner` families, with everything else at caption size.
- Data: the mood shape from `imagery.mood-mark` when the day has an entry, an empty outline when it does not, and the state word at caption size ("logged" or "no entry") where the family holds a caption; no count and no gauge (`watch.mark.glance`).
- Actions: tapping opens today's page (SCR-03) when the day has an entry, and the check-in question (SCR-14) when it has none.

### SCR-15.B02 · The labelled state line
Trace: F-09
Status: active

- Function: the same state where the family is a line of words rather than an object — the rectangular and inline families — with the label never dropped.
- Data: one line, "logged · steady" or "no entry · log", where the inline family carries the words alone and the rectangular family carries the shape with them; "waiting for the phone" in words when the last write has not synced.
- Actions: tapping opens SCR-03 when the day has an entry and SCR-14 when it has none.

### SCR-15.B03 · The week at caption size
Trace: F-09
Status: active

- Function: the optional third reading — how much of the week has an entry — present only where there is room, and the first thing dropped when luminance or room runs out.
- Data: "5 of 7 days" as a labelled count with seven small shapes, the numeral always with its label (DD-05); rectangular family only.
- Actions: not separately tappable; a tap anywhere opens B01's destination for the day.

## Implementation options

### Pattern research

informed-by: references/visual-research/b7-pattern-targets/ANALYSIS.md#Group-B, references/visual-research/b7-pattern-targets/ANALYSIS.md#Group-C

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| 03 (b7) | one dominant reading plus a tiny caption on a watch face | one dominant element, everything else at caption size | two equal elements competing | yes — DD-06 |
| 30 (b7) | a face built around one mark, everything else quiet | the face as a single glance object | a busy face with several readings | yes — DD-06, `watch.mark.glance` |
| 40 (b7) | a single dial as the face's identity | one object, one caption | a dial that needs a legend | yes — as the lower bound of density |
| 36 (b7) | complications keep a label with every value, legible at the smallest size | a label with every value, always | values distinguished by colour only | yes — DD-05, and the condition on B02 |
| 26 (b7) | micro forms carry one value each | one value per family | an unlabelled gauge | partly — the label is the condition, so no gauge is used |

### Block SCR-15.B01

| Criterion | Option A: one composition, the family changes the room | Option B: a family-specific composition for each family |
|---|---|---|
| Steps for the main task | 1 tap to the matching destination | 1 tap to the matching destination |
| Fit with DD-06 | strong — one reading everywhere, by construction | weak — the rectangular family drifts to three readings |
| Fit with `watch.mark.glance` | one mark and its dimmed variant to prove | four compositions to prove in dimmed and tinted states |
| Informed by | keeps 03, 30 and 40, Group B | keep 36, Group C |
| Risk / build cost | low — one composition, four room budgets | high — four compositions, four tint and dimming tests |
| Accessibility | one VoiceOver sentence at every family ("today has an entry, steady") | the sentence changes per family and is harder to learn |

**Choice:** A — because the wrist's budget is one dominant object (DD-06, Group B) and the label requirement of Group C is met inside the same composition; the families then differ only in room, never in meaning, so a user who changes faces does not have to relearn the complication.

## Delight moments

- The mark is already filled when the wrist turns, so the question "did I check in" is answered before it is finished being asked; nothing moves on its own and there is no count (DD-06).
- After a check-in made on the wrist, the complication is filled the next time it renders — the same mark the user just chose, with no notification that it happened (DD-07).

## Edge cases

- First launch before the iPhone app has synced: the complication says "waiting for the phone" instead of claiming "no entry", so it never contradicts the phone.
- Phone disconnected: the state is read from the watch's store and stays correct for everything logged on the wrist; a pending write keeps the "waiting for the phone" line (NFR-09).
- No data: an empty outline with "no entry" — the honest first state, with the tap going to the check-in (SCR-14).
- A lot of data: the mark is one day; volume only decides whether B03 fits, and it drops before anything else.
- Error / read failure: the last stored state is shown and no error mark appears on the face — a failed read is reported in the app, never as a warning where the user cannot act on it.
- Always-On dimming: the mark keeps its shape and loses fill; the state word and B03 drop; the dimmed rendering is designed, not derived (`watch.mark.glance`).
- Tinted faces: the shape carries the state alone, with no hue; the label stays at the family's caption where the family has one.
- Premium: the state is always shown (the user's own data is never hidden by a lapse, NFR-10); the check-in destination states the requirement in words and points to SCR-10.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | Overridden per `02-design-direction` §7: the watch face is the ground, so the app draws nothing but the mark and its label and separates them by spacing and weight. |
| DD-02 | No accent is introduced: there is one mark and one label, so nothing competes for attention and no second colour-level is implied. |
| DD-05 | Every family keeps its label (B02) and B03's count always carries "of 7 days"; the inline family is the proof that no state is ever shape-only. |
| DD-06 | Overridden per §7 and applied as the screen's spine: one dominant object per family, the week only where room survives, everything else at caption size. |
| DD-07 | The complication shows a state, never a streak or a missed day; an empty day reads "no entry" and never "you missed". |
| DD-08 | Overridden per §7: the system's dimmed treatment replaces tonal grouping, and the app adds no container. |

- Anti-goals respected: no chart without a sentence — no chart on the face · at most one question per screen — the complication asks nothing · at most two type families — system type at two roles, the mark's caption and the family's own value · at most one accent per view — none · no numeral without a label — "5 of 7 days" only · no gradient — none · mood never carried by colour alone — shape plus word in every family and in the dimmed state.
- Target overrides restated: DD-01, DD-04, DD-06 and DD-08 are overridden exactly as §7 declares for the watch — no page, no sentence, no reading surface, no tonal grouping.
- Signature motifs used: the mood shape (B01) stands in for the today tint, which the face does not have; the dot row appears only as B03's seven small shapes, at caption size; no serif.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` a finished batch); every pattern row says whether it fits the direction
- ✅ Direction check cites the governing DDs, every anti-goal, the target overrides and the signature motifs; verdict "on direction"
- ✅ `Surface: watch` is declared in `01-prd` `targets:` and matches `_inventory.md`
- ✅ No `Kind:` line, as required for a non-iPhone surface
- ✅ Served F-09 carries `Target: watch`; three blocks, glanceable, with SCR-03, SCR-10 and SCR-14 named as hand-off targets
- ✅ Every block has `Trace:` to F-09 and matches `_inventory.md`
- ✅ Blocks ordered by value, each with data and actions
- ✅ Comparison of two viable options with a choice and a DD-based reason
- ✅ Delight moments traced to DD
- ✅ Edge cases cover first launch before sync, phone disconnected, no data, error, Always-On dimming and tinted faces
- ✅ No words for position, size, colour or layout components; the four complication families are the only family vocabulary
- ✅ No feature beyond the PRD; the week count reuses the dot-row motif and adds no history surface on the wrist

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
