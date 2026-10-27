---
spec: 03-screens/SCR-05-insight-receipt
version: 0.8
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-05 · Your first reading

Trace: F-05
Kind: onboarding
Surface: iphone
Status: active

## Goal

Show the user their own check-in read back as a sentence and as the start of a month of colour, so they see what a week of entries will buy.
Success metric: ≥ 80 % of users continue past this step; ≥ 60 % can state, when asked, that the month fills with their own days.
First Glance: their own words ("Steady, low energy, tense") and the day's colour, because that is the payoff of the step before.
Value contract: nothing here was invented — every word comes from the entry they just saved; the empty days are shown as empty.

## Usage context

- Persona: PER-01 (wants to see it was worth the taps) and PER-02 (sceptical of insights that sound generic)
- Moment and mood: just saved the first entry; open to being convinced, quick to detect flattery
- Comes from: `SCR-04` after a save
- Surface context: iPhone in hand, portrait; fifth step of ten; skippable

## Functional blocks

### SCR-05.B01 · The reading of their own entry
Trace: F-05
Status: active

- Function: state the entry back in one sentence that names the levels the user chose and nothing they did not.
- Data: one sentence built from the saved entry, for example "Steady, low energy, tense — a level day with some tension"; the three words kept visible beside it.
- Actions: none; the sentence is static for this entry.

### SCR-05.B02 · The month this starts
Trace: F-16
Status: active

- Function: show the current month as a field of days, with the saved day filled and every other day an empty slot.
- Data: the month with one filled day at the level's colour and 30 empty slots; the month name above the weekday initials; a count line "1 day recorded"; the day's word beside its value.
- Actions: none on this step; the field is a preview of `SCR-12`.

### SCR-05.B03 · What the week will show
Trace: F-05
Status: active

- Function: state what the next days will add and when the first comparison appears.
- Data: one line naming the next milestone ("After 3 days you'll see your first comparison"); no invented statistics.
- Actions: none.

### SCR-05.B04 · Continue
Trace: F-05
Status: active

- Function: move on to the practical steps.
- Data: one primary action "Continue"; one secondary "Skip the rest".
- Actions: advance to `SCR-06`; the skip leaves the remaining steps for later from Settings.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b4_13 (G2) | A receipt names the action just taken and states the next step | The receipt names the user's action, not the app's feature | Gradient celebration, generic praise | Yes — a receipt is information, DD-03 |
| b1_20 (G2) | A number with its unit, one accent for every data mark | Number with a smaller unit; one accent family | A block per metric; a filled accent block competing with the marks | Yes — DD-03 and DD-01 |
| b3_20 (G2) | A comparison stated in words under the number | The sentence carries the comparison | A second colour for a second metric | Yes — the words carry the meaning (DD-06) |

### Block SCR-05.B02

| Criterion | Option A: the month field with one filled day | Option B: a seven-day strip with one filled day |
|---|---|---|
| Steps to understand the payoff | 1 glance — the field is the signature | 1 glance, but the payoff reads as a streak |
| Fit with DD-01 | One accent day inside an otherwise quiet field | The accent becomes a progress bar, competing with the save |
| Informed by | b6 G1, b4 G2 | b5 G2 |
| Risk / build cost | Reuses the month component built for `SCR-12` | A separate strip component with a second meaning |
| Accessibility | Empty slots are announced as "no entry", never as a level | A strip needs a spoken explanation of what is missing |

**Choice:** A — because the month is the app's structural signature (DD-01 and the direction's motif) and empty slots are honest information rather than a streak that implies loss; the strip would also duplicate a second period component before the main screen exists.

## Delight moments

- The sentence reads their own three words back in their own order, so the first insight feels like a mirror rather than a verdict (DD-06).

## Image need

- illustration (onb-spot) — shows what a filled month looks like over time, carrying the meaning "your days stack"; the actual field above it stays native so no data is faked.

## Edge cases

- First launch: exactly one entry exists by construction.
- No data: if the save failed, the step opens without the reading and states "Your first check-in wasn't saved — try again" with a way back to `SCR-04`.
- A lot of data: not applicable at this point; a returning user never sees this step.
- Error / loss: if the month cannot be computed, the sentence and the count still show and the field draws one line in place of the grid: "This month can't be shown right now." (CR-17).
- Skipped halfway: "Skip the rest" stops the flow here without losing the saved entry.
- Largest text size: the sentence wraps to four lines and the count line moves below the field.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One filled day is the only accent in the field; the continue action is the one filled block |
| DD-02 | One idea: this is what your entry means; the next step is named but not asked here |
| DD-03 | The count and the sentence are the primary reading; the field supports them |
| DD-06 | The day's level is stated as a word beside the mark; empty days read as absence, not as Heavy |
| DD-07 | Nothing is gamified: no streak, no points, no badge for the first entry |

- Anti-goals respected: one accent family; one filled block; no gradients or glows; no nested cards; no chart without numbers; mood colours only on mood marks.
- Signature motifs used: the mood colour field with its empty slots; the number with a smaller unit ("1 day recorded"); the ink pill for continue.
- Vocabulary: PRD §8 words only — the three scale words chosen, "Not recorded" for an empty scale, and "no entry" for an empty day.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (illustration, onb-spot); every scale word is from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone, matches `_inventory.md`
- ✅ Kind onboarding, skippable, no terms, no rating prompt, no iOS how-to
- ✅ Every block traces to F-05 or F-16
- ✅ Blocks ordered by value: their reading first, the month second
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-06
- ✅ Edge cases cover first time, empty, error, skip
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD (the month field is F-16, which is in the first release)

## Design decisions from Figma (CR-08, 2026-10-23)

- A failed first save replaces the **whole screen** with "Not saved yet" — the three rows, the reason, **Try again** and **Back to check-in** (#25).

## Copy as built (CR-10, 2026-10-23)

- Eyebrow "Saved · Thu 22 Oct" · reading "Steady, low energy, tense — a level day with some tension." · month "October" · count "1 day recorded" · milestone "After 3 days you'll see your first comparison." · commit "Continue" · skip "Skip the rest" · Not saved: "Not saved yet." / "Your first check-in wasn’t saved — try again. Your three words are still here." / rows "MOOD" · "Energy" · "Stress" each with "Change" / reason "Couldn’t write to this iPhone’s storage" / "Try again" / "Back to check-in".

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section 05 of the Figma file; the default state is the first column. A screen may therefore have several state screens.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-05 · Onboarding · Insight receipt (Retro Dark)` | default | — |
| 2 | `SCR-05 · Onboarding · Insight receipt · Not saved (Retro Dark)` | not saved | whole screen replaced: "Not saved yet.", three rows with Change, reason, Try again, Back to check-in |
| 3 | `SCR-05 · Onboarding · Insight receipt (Retro Light)` | light theme | same copy and layout on the light palette |
| 4 | `SCR-05 · Onboarding · Insight receipt · Largest text (AX adapted) · full scroll (Retro Dark)` | largest text | sentence and field grow and the screen scrolls; count moves below the field |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-05, SCR-05.B01…B04 |
| 0.2 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-05 |
| 0.3 | 2026-10-23 | CR-10: copy as built in Figma | SCR-05 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-05, SCR-05.B02 |
| 0.6 | 2026-10-24 | CR-17: the month-unavailable line is named in the error state | SCR-05.B02 |
| 0.7 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
| 0.8 | 2026-10-27 | CR-63: onboarding is ten steps (widgets and watch added after the reminder) | — |
