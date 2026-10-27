---
spec: 03-screens/SCR-04-first-checkin
version: 1.3
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-04 · First check-in

Trace: F-01
Kind: onboarding
Surface: iphone
Status: active

## Goal

Get one real check-in saved with the user's own mood, energy and stress — the value of the app, done once.
Success metric: a saved entry in ≤ 3 taps and ≤ 5 s per scale; ≥ 70 % of users who reach this step save it (KPI-01).
First Glance: the current question and its four words; everything else on the step is smaller than the answer.
Value contract: this is the whole check-in — three questions, three taps, saved without an account and without a network.

## Usage context

- Persona: PER-01 (evening, low energy) and PER-02 (a pause at work)
- Moment and mood: prompted to try the real thing, not a demo; the first time the app asks for data
- Comes from: `SCR-03`
- Surface context: iPhone in hand, portrait, one-handed; fourth step of ten; the step is not skippable

## Functional blocks

### SCR-04.B01 · Mood
Trace: F-01
Status: active

- Function: record the mood level as the first of three questions.
- Data: four words, best first from the top (CR-07 · G) — Light · Steady · Unsettled · Heavy — each with its one-line meaning when held, and each with its own face beside it (TOK-66), so the level is carried by word, shape and colour.
- Actions: tap one word to mark it, then **Continue** to advance to energy (CR-40); "Continue" is disabled until a word is chosen. The scale steps carry no commit (CR-14): **Save check-in** lives on the All-set? step, and mood alone is still a full check-in when energy and stress are left with "Not now".

### SCR-04.B02 · Energy
Trace: F-01
Status: active

- Function: record energy, or leave it empty.
- Data: four words, best first — Charged · Steady · Low · Drained; each word states its meaning when held ("Low — Enough for the basics only").
- Actions: tap one word to mark it, then **Continue** to advance (CR-40), or "Not now" to leave it empty and advance at once; an empty value is stored as empty and excluded from averages.

### SCR-04.B03 · Stress
Trace: F-01
Status: active

- Function: record stress, or leave it empty.
- Data: four words — Calm · Mild · Tense · Overloaded; each word states its meaning when held ("Tense — Tight and hard to settle").
- Actions: tap one word to mark it, then **Continue** to advance (CR-40), or "Not now" to leave it empty and advance at once; an empty value is stored as empty.

### SCR-04.B04 · Save
Trace: F-01
Status: active

- Function: commit the entry and confirm what was saved.
- Data: one primary action "Save check-in"; the entry as it will be stored — date, three words or "Not recorded".
- Actions: write the entry to the shared store, then advance to `SCR-05`. The action fires on release; a haptic confirms the save.

### SCR-04.B05 · All set?
Trace: F-01
Status: active

- Function: read the three answers back as one summary before the entry is written, so a wrong word can be changed without walking back through the scales.
- Data: three rows — MOOD, ENERGY, STRESS — each stating the chosen word with a **Change** action beside it; a skipped scale reads "Not recorded" and its sub-line states "Stress left empty — it stays “Not recorded”, never Calm."; the when-line "Thu 22 Oct · 21:10 · saved on this iPhone"; the sub-heading "Three words, no typing. Tap one to change it."
- Actions: **Change** returns to that scale with the word still selected; **Save check-in** commits the entry and advances to `SCR-05`; **Back** returns to the stress step with every answer kept.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b4_06 Freud (G1) | One scale per step, the answer stated in words | One scale at a time; a real step counter | Seven steps before any value; emoji scale | Yes — one question per step is DD-02 |
| b4_04 Tiimo (G1) | The value written as a word beside the control | The word carries the level | A single slider for three scales | Yes — DD-06 |
| b5_01 (G1) | One question as the whole screen, one commit | The question in the user's words | Oversized emoji faces; commit below the fold | No for the emoji encoding (DD-06), yes for the one-question screen |

### Block SCR-04.B01

| Criterion | Option A: three steps of one scale each | Option B: all three scales on one screen |
|---|---|---|
| Steps for the main task | 3 taps plus one save | 3 taps plus one save |
| Fit with DD-01 | One accent marks the chosen word on each step | Three accent rows compete; the save loses the single filled block |
| Informed by | b4 G1 (06, 04) | b5 G1 (01) |
| Risk / build cost | Three lightweight screens and a carried draft | One dense screen with three controls |
| Accessibility | Each step is one focus group; VoiceOver reads four options | Nine options in one focus order; the largest text size overflows |

**Choice:** A — because DD-02 says the second question moves one level down when it competes, and DD-06 needs each level spoken as a word; three short steps keep the five-second promise where one dense screen breaks it at AX5.

## Delight moments

- After the save, the words the user chose appear as their own sentence ("Steady, low energy, tense") — the app repeats their day back instead of congratulating them (DD-03).

## Image need

- none — the four words per scale are the content, and the screen itself is the proof that no typing is needed.

## Edge cases

- First launch: this is the only step that cannot be skipped, because it is the value being demonstrated.
- No data: if the store cannot be written, the flow does not continue as if it were saved — `SCR-05` opens in its "Not saved yet" state with the three answers still held, "Try again" and "Back to check-in" (CR-07 · I) — no silent loss.
- A lot of data: not applicable; a first entry has no history.
- Error / lost permission: no permission is needed to save locally; if the shared App Group is unavailable, the entry is written to the app's own store and merged when the group returns.
- Leaving halfway: the draft is kept in memory; returning to the flow resumes at the last answered scale.
- Largest text size: one scale per step still fits; the meaning line of the held word is announced rather than shown inline.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | The chosen word is the only accent on the step; the save is the single filled block in the final step |
| DD-02 | One question per step; energy and stress wait their turn |
| DD-03 | The confirmation repeats the values as words, never as a chart |
| DD-06 | Every level is a word plus its plain meaning, and the four levels carry their own faces (TOK-66) beside the word; the level is never carried by hue alone |
| DD-04 | The chosen word answers first (TOK-74, TOK-76), then the next question travels in from the right (TOK-75); Reduce Motion keeps a short crossfade; the save never animates away the result (CR-31) |

- Anti-goals respected: one accent family; at most one filled block per step; no gradients or glows; no emoji faces; no chart; no orange text at body size.
- Signature motifs used: the ink pill as the save action; the level words with their colour marks, sized by level, appear only after the save.
- Vocabulary: PRD §8 words only — Heavy · Unsettled · Steady · Light, Drained · Low · Steady · Charged, Calm · Mild · Tense · Overloaded, and "Not recorded" for an empty scale.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric (≤ 3 taps, KPI-01)
- ✅ Image need stated (none, with a reason); every scale uses PRD §8 words verbatim
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-04, DD-06, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone, matches `_inventory.md`
- ✅ Kind onboarding, iPhone surface, not skippable and the inventory says why (this is the value)
- ✅ Every block traces to F-01
- ✅ Blocks ordered by value (mood first), with data and actions
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first time, empty, error, leaving halfway
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- A fourth step **"All set?"** reads the three words back, each row with **Change**, the date and "saved on this iPhone"; **Save check-in** commits and **Back** returns (#14).

## States drawn or dropped (CR-09, 2026-10-23)

- Drawn: eleven frames — the mood step (dark and light), the energy step (dark and light), the stress step (dark and light), the All set? step (dark and light), All set? with a skipped scale, and two largest-text frames (mood step, All set? step).
- Energy and stress: each is its own frame in both themes; the skipped scale has no frame of its own — it is only drawn on All set? · Stress skipped.
- All set? with a skipped scale: the row turns neutral (surface, no colour block) and reads "Not recorded"; the sub-line says it never counts as Calm (55:16921).

## Copy as built (CR-10, 2026-10-23)

- Questions "How are you right now?" · "How's your energy?" · "How tense do you feel?" · hint "Hold a word to see what it means" · skip "Not now — leave it empty" · commit on the scale steps "Continue" (CR-40) · footers "Question 1 of 3 · pick a word, then Continue" / "Question 2 of 3 · pick a word, then Continue — or Not now" / "Question 3 of 3 · pick a word, then Continue — or Not now" · All set? sub "Three words, no typing. Tap one to change it." · All set? rows "MOOD" / "Energy" / "Stress" each with "Change" · when-line "Thu 22 Oct · 21:10 · saved on this iPhone" · commit "Save check-in" · back "Back".

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section 04 of the Figma file; the default state is the first column. A screen may therefore have several state screens.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-04 · Onboarding · First check-in (Retro Dark)` | default | — |
| 2 | `SCR-04 · Onboarding · First check-in · Largest text (AX adapted) · full scroll (Retro Dark)` | largest text, mood step | the four words stack and the screen scrolls; commit stays reachable |
| 3 | `SCR-04 · Onboarding · First check-in (Retro Light)` | light theme | same copy and layout on the light palette |
| 4 | `SCR-04 · Onboarding · First check-in · Energy (Retro Dark)` | energy step | "How's your energy?", four energy words, "Not now", footer "Question 2 of 3" |
| 5 | `SCR-04 · Onboarding · First check-in · Energy (Retro Light)` | energy step, light theme | same as the energy step on the light palette |
| 6 | `SCR-04 · Onboarding · First check-in · Stress (Retro Dark)` | stress step | "How tense do you feel?", four stress words, "Not now", footer "Question 3 of 3" |
| 7 | `SCR-04 · Onboarding · First check-in · Stress (Retro Light)` | stress step, light theme | same as the stress step on the light palette |
| 8 | `SCR-04 · Onboarding · First check-in · Save (Retro Dark)` | All set? | "All set?" with MOOD / ENERGY / STRESS rows, Change, when-line, Save check-in, Back |
| 9 | `SCR-04 · Onboarding · First check-in · Save · Stress skipped (Retro Dark)` | All set?, stress skipped | STRESS reads "Not recorded" and the sub-line says it never counts as Calm |
| 10 | `SCR-04 · Onboarding · First check-in · Save (Retro Light)` | All set?, light theme | same as All set? on the light palette |
| 11 | `SCR-04 · Onboarding · First check-in · Save · Largest text (AX adapted) · full scroll (Retro Dark)` | largest text, All set? | rows and when-line grow, the screen scrolls, both actions stack |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-04, SCR-04.B01…B04 |
| 0.2 | 2026-10-20 | CR-02 applied: the mood level now also carries its face (TOK-66) beside the PRD §8 word | SCR-04, SCR-04.B01, DD-06, TOK-66 |
| 0.3 | 2026-10-23 | CR-07 · G: levels listed best-first; CR-07 · I: a failed first save goes to SCR-05 "Not saved yet" | SCR-04.B01, B02, edge cases |
| 0.4 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-04 |
| 0.5 | 2026-10-23 | CR-09: states drawn / dropped | SCR-04 |
| 0.6 | 2026-10-23 | CR-10: copy as built in Figma | SCR-04 |
| 0.7 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-04, SCR-04.B02, B03, B05 |
| 1.0 | 2026-10-25 | CR-31: the scale steps acknowledge the tap, then travel right to left | SCR-04 |
| 1.1 | 2026-10-25 | CR-40: a word is marked in place and "Continue" advances; footers describe the new step | SCR-04, SCR-04.B01…B03 |
| 1.2 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
| 1.3 | 2026-10-27 | CR-63: onboarding is ten steps (widgets and watch added after the reminder) | — |
