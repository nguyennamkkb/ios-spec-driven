---
spec: 03-screens/SCR-02-goal
version: 0.6
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-02 · Where the day gets heavy

Trace: F-05
Kind: onboarding
Surface: iphone
Status: active

## Goal

Have the user name where their days usually get heavy (study, work, or both) so later insights speak about their own context.
Success metric: ≥ 85 % of users who reach this step answer it; ≤ 6 s to answer; the answer is present in `profile.context` for the first insight.
First Glance: the question is the screen; the three answers are the only objects competing for the tap.
Value contract: this one answer changes the words later — the insight will name study or work days instead of "days".

## Usage context

- Persona: PER-01 and PER-02 (the answer separates them) and PER-03 (a returning user picks their old context)
- Moment and mood: still evaluating; wants to reach the check-in
- Comes from: `SCR-01`
- Surface context: iPhone in hand, portrait, one-handed; the second step of ten

## Functional blocks

### SCR-02.B01 · The question and its three answers
Trace: F-05
Status: active

- Function: ask one question and offer three mutually exclusive answers, each with its plain meaning.
- Data: "Where does the day get heavy?"; answers Study ("Lectures, deadlines, exams") · Work ("Meetings, commute, overtime") · Both ("A bit of each").
- Actions: tap one answer; the chosen answer states itself as a word and the continue action becomes available. The default when skipped is Both.

### SCR-02.B02 · Continue
Trace: F-05
Status: active

- Function: accept the answer and move on.
- Data: one primary action "Continue"; when an answer is already chosen it states the word ("Continue with Work").
- Actions: save `profile.context`, advance to `SCR-03`.

### SCR-02.B03 · Skip
Trace: F-05
Status: active

- Function: let the user keep the default without deciding.
- Data: one secondary action "Skip"; the default is stated ("We'll assume both").
- Actions: store the default, advance to `SCR-03`.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b4_06 Freud (G1) | A numbered assessment, one question per step, a plain line under each option | A real step counter; a plain explanation per option | Emoji scale, rainbow gauge | Yes — one scale per step is DD-02 |
| b4_04 Tiimo (G1) | One question with the answer restated as a word | The answer written as a word | A single slider for three scales | Yes — the word carries the state, DD-06 |
| b4_10 (G3) | Topic chips as a low-cost first tap | Chips as one-tap answers | Implying a conversational assistant | No — the assistant metaphor promises generative help the PRD excludes (MKT-07) |

### Block SCR-02.B01

| Criterion | Option A: three answer rows with a plain meaning | Option B: one continuous control (slider) |
|---|---|---|
| Steps for the main task | 1 tap | 1 drag, then read the word |
| Fit with DD-01 | One accent marks the chosen answer | The accent becomes a track, competing with the commit |
| Informed by | b4 G1 (06, 04) | b4 04 |
| Risk / build cost | Three static option rows | A custom control and its accessibility actions |
| Accessibility | Three buttons, each 44 pt, each labelled | A slider needs adjustable actions and a stated value |

**Choice:** A — because the answer is a set of three named contexts, not a position on a scale; DD-06 requires the word to carry the level, and DD-02 keeps one question on the step.

## Delight moments

- After the tap, the continue action repeats the chosen word back ("Continue with Work"), so the user sees the app has understood before the next screen (DD-06).

## Image need

- none — the question and the three answers are the whole screen; an illustration would compete with the answer that has to be chosen.

## Edge cases

- First launch: the step is part of the first run; no prior answer exists.
- No data: the default Both is honest and is stated, not hidden.
- A lot of data: not applicable; three answers only.
- Error / lost permission: if `profile.context` cannot be written, the answer is kept in memory and the step continues; the insight falls back to neutral words.
- Skipped halfway: skipping stores the default and the map row records it as the default.
- Largest text size: the three answers stack; the meanings wrap under each word.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | The chosen answer is the only accent in the answer set; the commit is the single filled block |
| DD-02 | One question, one answer set, one commit; the explanation of what this changes is a single line, not a block |
| DD-06 | Every answer is a word; the default is written, never implied by a preselected control |
| DD-03 | No numbers or chart appear on this step; the only values are the three words |

- Anti-goals respected: one accent family; one filled block (the commit); no gradients, no nested cards, no chart without numbers, no orange text at body size.
- Signature motifs used: the ink pill for the commit; no data mark appears yet because no data exists.
- Vocabulary: PRD §8 words only — this step uses the tag words Study and Work, which are the starting tags of the vocabulary, and no mood, energy or stress level.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); the words used come from PRD §8's tag set
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone, matches `_inventory.md`
- ✅ Kind onboarding, iPhone surface only, skippable with a stated default, no terms, no rating prompt
- ✅ Every block traces to F-05, matching the inventory
- ✅ Blocks ordered by value, with data and actions
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-06
- ✅ Edge cases cover first time, empty and error
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## States drawn or dropped (CR-09, 2026-10-23)

- Drawn: four frames — the default step (commit "Continue with Work"), the nothing-chosen state, one Retro Light frame and one largest-text frame.
- Nothing chosen: all three options unselected, the commit reads "Continue" and is disabled (55:16852).
- Dropped: error state — the choice stays in memory (see SCR-01).

## Copy as built (CR-10, 2026-10-23)

- Question "Where does the day get heavy?" · hint "Pick one. Insights will name these days." · Study "Lectures, deadlines, exams" · Work "Meetings, commute, overtime" · Both "A bit of each" · commit "Continue with <choice>" · skip "Skip — we'll assume both".

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section 02 of the Figma file; the default state is the first column. A screen may therefore have several state screens.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-02 · Onboarding · Goal (Retro Dark)` | default | — |
| 2 | `SCR-02 · Onboarding · Goal · Nothing chosen (Retro Dark)` | nothing chosen | no answer marked, commit drops the word and reads "Continue" |
| 3 | `SCR-02 · Onboarding · Goal (Retro Light)` | light theme | same copy and layout on the light palette |
| 4 | `SCR-02 · Onboarding · Goal · Largest text (AX adapted) · full scroll (Retro Dark)` | largest text | rows grow and the screen scrolls; commit and skip stay below the answers |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-02, SCR-02.B01…B03 |
| 0.2 | 2026-10-23 | CR-09: states drawn / dropped | SCR-02 |
| 0.3 | 2026-10-23 | CR-10: copy as built in Figma | SCR-02 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-02 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: question drops "usually"; Work and Both carry their drawn meanings | SCR-02.B01 |
| 0.6 | 2026-10-27 | CR-63: onboarding is ten steps (widgets and watch added after the reminder) | — |
