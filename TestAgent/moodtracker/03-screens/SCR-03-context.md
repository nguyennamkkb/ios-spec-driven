---
spec: 03-screens/SCR-03-context
version: 0.8
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-03 · What usually drains you

Trace: F-01
Kind: onboarding
Surface: iphone
Status: active

## Goal

Let the user pick up to four drains that become their starting tag set, so the first check-in can be answered without typing.
Success metric: ≥ 80 % of users leave this step with one to four tags chosen; ≤ 12 s to choose; the chosen tags appear in the first check-in's tag row.
First Glance: the eight starting tags, with the four suggested ones already marked as chosen, because the cheapest answer is to accept.
Value contract: these are the words the app will reuse — the user can rename them or add more later.

## Usage context

- Persona: PER-01 and PER-02 (both need a tag row that fits their life), PER-03 (starts again from the same set)
- Moment and mood: deciding how much this app will ask of them; wary of a long form
- Comes from: `SCR-02`
- Surface context: iPhone in hand, portrait, one-handed; third step of ten

## Functional blocks

### SCR-03.B01 · The starting tag set
Trace: F-01
Status: active

- Function: offer the eight starting tags as a set the user can select from, with the four most common already selected.
- Data: Study, Work, Sleep, People, Exercise, Food, Health, Commute (CR-04); none selected on arrival (CR-39); a count line "0 of 4 chosen".
- Actions: tap to select or deselect; a fifth tap explains the limit instead of failing silently; the count updates immediately.

### SCR-03.B02 · Continue
Trace: F-01
Status: active

- Function: accept the chosen set as the starting tags.
- Data: one primary action "Continue with these 4"; the number is stated and updates with the selection.
- Actions: save `profile.tags[]`, advance to `SCR-04`.

### SCR-03.B03 · Skip
Trace: F-01
Status: active

- Function: keep the default four.
- Data: one secondary action "Skip — keep Study, Work, Sleep, People"; the default four are named in the action itself, as drawn.
- Actions: store the default, advance to `SCR-04`.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b4_06 Freud (G1) | Options with a plain explanation under each, one question per step | Per-option plain language; a visible step counter | Emoji faces as the scale | Yes — one question per step (DD-02) |
| b4_10 (G3) | Four topic chips as a low-cost first tap | Chips as one-tap answers | Implying a conversational assistant | No for the whole pattern; only the chip mechanic is taken, not the assistant framing (MKT-07) |
| b1_11 (G2) | Accent reserved for what is current | Accent only on the chosen state | Unlabelled icon dock | Yes — DD-01 |

### Block SCR-03.B01

| Criterion | Option A: a selectable set with a stated limit | Option B: a free-text field for the first tag |
|---|---|---|
| Steps for the main task | 0 taps (defaults) or 1–4 taps | Typing at least one word |
| Fit with DD-01 | The accent marks only the chosen tags | The field becomes the loudest object, competing with the commit |
| Informed by | b4 G1, b1 G2 | b4 06 (free text on the last step) |
| Risk / build cost | A static set plus selection state | Keyboard, validation and a duplicate check |
| Accessibility | Each tag is a toggle announcing its state | Typing is expensive at 11 p.m. for PER-01 (MKT-04) |

**Choice:** A — because MKT-04 says a heavy form causes abandonment, and DD-02 wants one question per step; a text field would make the cheapest answer the slowest one. Free tags stay available later from `SCR-10`.

## Delight moments

- The commit names the number the user chose ("Continue with these 4"), so the step ends with their own decision spoken back (DD-06).

## Image need

- none — eight words are the content; a picture would take the place of the answer.

## Edge cases

- First launch: no tag is preselected (CR-39); the commit stays disabled until one is chosen, and the skip action keeps the step passable with one tap.
- No data: skipping stores the same four defaults that the map row names.
- A lot of data: eight tags only; a user who wants more is offered the tag field on `SCR-10`, not here.
- Error / lost permission: if the tag set cannot be written, the step continues with the defaults in memory and the check-in row still shows them.
- Fifth selection: the count line states the limit ("4 of 4 — remove one to add another") rather than disabling taps without explanation.
- Largest text size: tags wrap to two lines each; the count and commit remain reachable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | The chosen tags carry the accent; the commit is the one filled block |
| DD-02 | One question — which drains — with no second question on the step |
| DD-03 | No number is presented as a result; the only number is the count of chosen tags, which is a state, not an insight |
| DD-05 | The tag set is one meaningful group; the set is not split into several containers |
| DD-06 | Each tag is a word; selection is shown by both state and count, never by hue alone |

- Anti-goals respected: one accent family; one filled block; no gradients or glows; no more than four containers on the step; no chart.
- Signature motifs used: the ink pill for the commit; the orange-tint track is not needed here.
- Vocabulary: PRD §8 words only — the eight starting tags in the PRD §8 order (Study, Work, Sleep, People first — CR-04).
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); tag words come from PRD §8 verbatim
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-05, DD-06, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone, matches `_inventory.md`
- ✅ Kind onboarding, iPhone surface, skippable with a stated default, no terms, no rating prompt
- ✅ Every block traces to F-01
- ✅ Blocks ordered by value, with data and actions
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-06
- ✅ Edge cases cover first time, empty, error and the limit
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## States drawn or dropped (CR-09, 2026-10-23)

- Drawn: four frames — the default step (count "4 of 4 chosen"), the limit-reached state, one Retro Light frame and one largest-text frame.
- Dropped: error state — the choice stays in memory (see SCR-01). The limit has one treatment: the count line (39:1390).

## Copy as built (CR-10, 2026-10-23)

- Question "What usually drains you?" · hint "Pick up to four. They become your tags — rename them any time." · count "4 of 4 chosen" / "4 of 4 — remove one to add another" · tags "Study" · "Work" · "Sleep" · "People" · "Exercise" · "Food" · "Health" · "Commute" · commit "Continue with these 4" · skip "Skip — keep Study, Work, Sleep, People".

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section 03 of the Figma file; the default state is the first column. A screen may therefore have several state screens.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-03 · Onboarding · Context (Retro Dark)` | default | — |
| 2 | `SCR-03 · Onboarding · Context · Limit reached (Retro Dark)` | limit reached | count line switches to "4 of 4 — remove one to add another" |
| 3 | `SCR-03 · Onboarding · Context (Retro Light)` | light theme | same copy and layout on the light palette |
| 4 | `SCR-03 · Onboarding · Context · Largest text (AX adapted) · full scroll (Retro Dark)` | largest text | tags wrap to two lines each; count and commit stay reachable |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-03, SCR-03.B01…B03 |
| 0.2 | 2026-10-23 | CR-04 accepted: tag order Study, Work, Sleep, People, Exercise, Food, Health, Commute | SCR-03.B01 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-03 |
| 0.4 | 2026-10-23 | CR-10: copy as built in Figma | SCR-03 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-03 |
| 0.6 | 2026-10-23 | CR-13 review pass 2: Skip states the four kept tags in one line, as drawn | SCR-03.B03 |
| 0.8 | 2026-10-27 | CR-63: onboarding is ten steps (widgets and watch added after the reminder) | — |
