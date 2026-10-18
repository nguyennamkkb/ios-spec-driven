---
spec: 03-screens/SCR-14-watch-checkin
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-14 · Watch check-in

Trace: F-09
Surface: watch
Status: active

## Goal

Answer how today felt in a few seconds from the wrist.
Success metric: a mood is saved in at most two interactions and within five seconds of a wrist raise; energy and tags each add at most one interaction and are skippable.
First Glance: the one question and its answer words — the wrist holds one idea at a time, so the question is the whole first view and the answer words are the only controls.
Value contract: one question, one answer, and the entry exists on the watch whether or not the phone is reachable.

## Usage context

- Persona: PER-02 (phone charging or in a bag, between two meetings), PER-01 (an evening without the phone in hand).
- Moment and mood: a wrist raise in the evening or between tasks; the answer is wanted, not a reading.
- Comes from: ENTRY:watch-launch, the Smart Stack, or a complication tap on SCR-15 while today has no entry.
- Surface context: the watch app, premium (F-09) with the entitlement evaluated on the watch itself (NFR-09); no complication of its own — the glance lives on SCR-15.
- Independence: works with no iPhone nearby. Answers are written to the shared store on the watch and sync through CloudKit later (NFR-06, NFR-09); the screen never waits for the phone.

## Functional blocks

### SCR-14.B01 · The question and the mood answer
Trace: F-09
Status: active

- Function: asks today's one question in the same words as SCR-04 and takes the answer in a single interaction, saving immediately.
- Data: the question "How did today feel?" and the four labelled words from `imagery.mood-mark`'s vocabulary ("rough", "low", "steady", "good"), each label at most three words (`watch.type.answer`). No one-line description: the wrist cannot hold a second line, so the word is the label (DD-05).
- Actions: tapping a word writes the entry, confirms with `watch.haptic.confirm` and moves to B02; the Digital Crown scrolls focus across the four words and is never the only way to answer.

### SCR-14.B02 · Energy, then the existing tags
Trace: F-09
Status: active

- Function: adds the detail the weekly sentence needs, after the answer and never before it (DD-03): the energy level, then the tags the user already has.
- Data: the energy level as labelled words; the existing tag list only — sleep, work, exercise, people, food and the user's own tags — with no typing, no dictation and no new tag creation on the wrist (F-02's tag management stays in SCR-11).
- Actions: tapping a level or a tag writes it to today's entry immediately; "Skip" is always present and ends the session; each tap is its own commit, acknowledged by `watch.haptic.select`.

### SCR-14.B03 · The saved state and the sync mark
Trace: F-09
Status: active

- Function: closes the session by stating what was saved, and says in words when the entry is still waiting for the phone.
- Data: "today has an entry" with the mood word and the energy word when set; the pending mark from `color.status.pending` plus "waiting to sync" while the write has not reached CloudKit; nothing at all when it has.
- Actions: "Done" returns to the watch face; no further question is asked and nothing counts up (DD-07).

## Implementation options

### Pattern research

informed-by: references/visual-research/b7-pattern-targets/ANALYSIS.md#Group-C

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| 36 (b7) | values keep their label at the smallest size | a label with every value, always | values distinguished by colour only | yes — DD-05, `watch.type.answer` |
| 26 (b7) | micro forms carry one value each | one value per control, one control per answer | a gauge without its label | partly — the label is the condition, so no gauge is used for an answer |
| 04 (b7) | families compared with their labels visible | the label survives the smallest rendering | previews without labels | partly — a condition on B01's labels, not a pattern for the screen |
| 30 (b7) | a glance built around one mark, everything else quiet | one idea at a time, secondary content dropped | several readings on one view | yes — DD-06, as overridden for the wrist |

### Block SCR-14.B01

| Criterion | Option A: four labelled answers, one tap commits | Option B: crown-scroll to an answer, then confirm |
|---|---|---|
| Steps for the main task | 1 interaction | 2 — scroll, then confirm |
| Fit with DD-03 | strong — the question is answered once | weak — the answer needs a second decision |
| Fit with `watch.type.answer` | four short labels, each one word | one label at a time, larger |
| Informed by | keeps 36 and 26, Group C | Digital Crown convention, not a pattern in the batch |
| Risk / build cost | low — one screen, one write | medium — a focus model, a confirm state and a cancel path |
| Accessibility | one action per answer, works with VoiceOver, Switch Control and AssistiveTouch | more precise for a shaky hand, but adds a step for everyone and a second confirmation to learn |

**Choice:** A — because the check-in must cost one interaction (DD-03) and each answer already carries its word (Group C); the crown stays as a scroll shortcut inside A, so precision is available without becoming mandatory.

## Delight moments

- The question is replaced by "today has an entry" the moment a word is touched, and `watch.haptic.confirm` lands with it — the wrist is done in one gesture and the phone never has to appear (DD-03).
- The pending mark appears only when the phone is out of reach, phrased as "waiting to sync" rather than as a failure, so a logged day never looks lost (DD-07).

## Edge cases

- First launch before the iPhone app has synced: mood and energy work; the tag step says "tags arrive with the first sync" and does not block the answer.
- Phone disconnected: the entry is written on the watch and marked as waiting to sync; nothing about the question changes (NFR-09).
- No data: today is empty by definition on the first visit, so the question is the empty state; once answered, B03 replaces it.
- A lot of data: only today's entry is read; the tag list is capped by the ten free tags plus the user's own, and long lists scroll instead of compressing.
- Error / lost permission: a failed write keeps the chosen word on screen with a labelled retry and the system warning haptic; the answer is not held in a queue the user cannot see.
- Always-On dimming: the check-in is not an Always-On view; when the wrist drops mid-session each answer already taken is saved, and the session resumes at the first unanswered step.
- Premium: the entitlement is read on the watch (NFR-09); without it the screen states in words that the watch check-in is part of premium and points to SCR-10, and no entry is written.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | Overridden per `02-design-direction` §7: the wrist has no page, so the app draws no ground and separates its three steps by spacing and weight only. |
| DD-02 | The accent is absent on the wrist: the chosen word is confirmed by weight, shape and `watch.haptic.confirm`, and no second element competes with it. |
| DD-03 | B01 is one question answered in one interaction; B02 arrives only after the answer, so the screen never asks two questions at once. |
| DD-05 | Every answer is a labelled word; there is no icon-only state and no unlabelled gauge. |
| DD-06 | Overridden per §7: the wrist is the check-in surface, not a reading surface, so one idea is shown per step and no history or week appears. |
| DD-07 | B03 states what was saved and nothing counts up; a missed day is never mentioned and there is no streak. |
| DD-08 | Overridden per §7: the dimmed Always-On treatment replaces tonal grouping, and no container is drawn. |

- Anti-goals respected: no chart without a sentence — no chart exists · at most one question per screen — one question in B01 and never two at once · at most two type families — system type only, at the answer scale (`watch.type.answer`) · at most one accent per view — none, since the wrist has no accent field · no numeral without a label — no numeral appears except a labelled energy level · no gradient — none · mood never carried by colour alone — word plus shape in B01 and B03.
- Target overrides restated: DD-01, DD-04, DD-06 and DD-08 are overridden exactly as §7 declares for the watch — no page, no sentence, no reading surface, no tonal grouping.
- Signature motifs used: the serif question is not used (no serif on the wrist); the mood shape carries today, and the today tint is replaced by weight because the wrist has no tint field.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` a finished batch); every pattern row says whether it fits the direction
- ✅ Direction check cites the governing DDs, every anti-goal, the target overrides and the signature motifs; verdict "on direction"
- ✅ `Surface: watch` is declared in `01-prd` `targets:` and matches `_inventory.md`
- ✅ No `Kind:` line, as required for a non-iPhone surface
- ✅ Served F-09 carries `Target: watch`; three blocks, glanceable, with SCR-10, SCR-11 and SCR-15 named as hand-off targets
- ✅ Every block has `Trace:` to F-09 and matches `_inventory.md`
- ✅ Blocks ordered by value, each with data and actions
- ✅ Comparison of two viable options with a choice and a DD-based reason
- ✅ Delight moments traced to DD
- ✅ Edge cases cover first launch before sync, phone disconnected, no data, error and Always-On dimming
- ✅ No words for position, size, colour or layout components; no typing and no second question
- ✅ No feature beyond the PRD; the tag list is read-only on the wrist and managed in SCR-11

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
