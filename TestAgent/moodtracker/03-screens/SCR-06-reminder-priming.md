---
spec: 03-screens/SCR-06-reminder-priming
version: 0.8
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-06 · A reminder, if you want one

Trace: F-07
Kind: onboarding
Surface: iphone
Status: active

## Goal

Let the user pick a reminder time and, only if they pick one, open the system notification alert once.
Success metric: ≥ 60 % choose a time; ≤ 1 system alert shown; a denial never blocks the flow (the app continues with the feature off).
First Glance: the four times and the sentence "one reminder a day, nothing else", because the fear here is being nagged.
Value contract: the app will ask once; a "no" is remembered and never repeated from this screen.

## Usage context

- Persona: PER-01 (forgets by evening) and PER-02 (wants a fixed mid-day pause)
- Moment and mood: content after seeing their own reading; protective of their attention
- Comes from: `SCR-05`
- Surface context: iPhone in hand, portrait; sixth step of ten; skippable with the default 21:00

## Functional blocks

### SCR-06.B01 · The reminder time
Trace: F-07
Status: active

- Function: choose one of four times.
- Data: 08:00 Morning · 12:30 Midday · 18:00 Evening · 21:00 Night · suggested; the default 21:00 marked as suggested. Declining the whole step is the secondary action "Not now" (CR-10): the frame draws no separate "No reminder" row, and the hidden `Option · No reminder` layers were deleted on 2026-10-23 (CR-13).
- Actions: tap a time; the choice is stated as a word and a clock value.

### SCR-06.B02 · Open the system alert once
Trace: F-07
Status: active

- Function: ask for notification permission at the moment it is understood, not at launch.
- Data: one primary action "Turn on the 21:00 reminder"; the system alert is the only modal. For FBK-13 the alert is entirely the system's own — iOS gives the app no field for its title or body (CR-14) — so the promise is stated on this step before the alert: "One reminder a day." / "Nothing else. We'll ask iOS once."
- Actions: trigger the system alert; on allow, schedule one daily reminder; on deny, store the denial and continue without the feature.

### SCR-06.B03 · Continue without asking
Trace: F-07
Status: active

- Function: leave the step with no permission request at all.
- Data: one secondary action "Not now — turn it on later in Settings"; the later-on note is carried inside the action, one line as drawn.
- Actions: advance to `SCR-29`; no system alert is shown.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b4_06 Freud (G1) | One question per step with the cost stated plainly | A plain line stating the cost | Seven steps before value | Yes — one question, DD-02 |
| b5_07 (G3) | The reminder offered inline where it is relevant, with a "Set now" action | The reminder offered as a choice, not a demand | Points and multicolour progress bars | Partly: the inline-reminder device fits; the gamified dashboard does not (DD-07) |
| b4_13 (G2) | A receipt states what happened and offers a defer path | A secondary defer action | Gradient celebration | Yes — DD-03 |

### Block SCR-06.B02

| Criterion | Option A: prime here with one labelled time | Option B: call `requestAuthorization` at launch |
|---|---|---|
| Steps for the main task | 1 tap with the reason already on screen | 0 taps, but the reason is unknown |
| Fit with DD-01 | The accent sits on the one action that triggers the alert | A launch alert interrupts the first screen and has no accent owner |
| Informed by | b4 G1, b5 07 | none — no reference shows a launch-time permission |
| Risk / build cost | One scheduling call after the result | The same call, but a denial cannot be recovered from |
| Accessibility | The alert is system-rendered and announced | Same, but with no context to explain the value |

**Choice:** A — because a denial at launch costs the feature permanently, while a labelled request at the moment the user picked a time can be understood; the system allows one prompt and this is the place to spend it.

## Delight moments

- If the user picks a time, the next line states the exact next occurrence ("Today at 21:00") rather than "daily", so they know when the first one lands (DD-03).

## Image need

- spot (onb-spot) — one small picture beside the sentence "one reminder a day", carrying the meaning "a single quiet nudge"; the times themselves stay native.

## Edge cases

- First launch: the permission has never been requested; this is the one place it is asked.
- No data: not applicable; the step stores a preference, not an entry.
- A lot of data: a user who already has reminders sees the chosen time preselected.
- Error / lost permission: a denied or revoked permission draws the banner "Reminders are off" with the body "Notifications are turned off for DUOMOOD in iOS Settings." and a way to open Settings; the flow continues.
- Skipped halfway: "Not now" leaves the default time stored but no permission requested; `SCR-18` offers the same action later.
- Largest text size: the four times stack in two rows and the deferral stays reachable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | The accent sits on the single action that triggers the alert; the deferral stays quiet |
| DD-02 | One question — when, if at all |
| DD-03 | The first occurrence is stated as a time, not implied |
| DD-07 | Trust wins: no pre-checked permission, no repeated prompt, no dark-pattern urgency |

- Anti-goals respected: one accent family; one filled block; no gradient, no glow; no nested cards; no orange text at body size.
- Signature motifs used: the ink pill for the labelled action; the number with a smaller unit appears in the time line.
- Vocabulary: PRD §8 words only — no scale is used here; times are written as clock values.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (spot, onb-spot); no scale appears, so §8 is respected by absence
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone, matches `_inventory.md`
- ✅ Kind onboarding, skippable with the default 21:00, no terms, no rating prompt, no iOS how-to
- ✅ Every block traces to F-07
- ✅ Blocks ordered by value: the time, then the ask, then the defer
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first time, empty, error and denial
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## States drawn or dropped (CR-09, 2026-10-23)

- Drawn: five frames — the default step, the permission-denied state, the set (success) state, one Retro Light frame and one largest-text frame.
- Reminder set: the 21:00 option stays chosen, the line reads "✓ Reminder set · today at 21:00" (receipt colour), the commit becomes "Continue" (55:15972).
- Permission denied: an inline banner "Reminders are off" states that notifications are turned off for DUOMOOD in iOS Settings, with "Open"; the commit becomes "Continue anyway" and the defer reads "Turn on later in Settings".
- Dropped: a separate "editing the time later" state — the same four times are reachable from `SCR-18`.

## Copy as built (CR-10, 2026-10-23)

- Question "One reminder a day." · support "Nothing else. We'll ask iOS once." · times "08:00 Morning" · "12:30 Midday" · "18:00 Evening" · "21:00 Night · suggested" · state line "Next: today at 21:00" · commit "Turn on the 21:00 reminder" · skip "Not now — turn it on later in Settings" · denied banner "Reminders are off" / "Notifications are turned off for DUOMOOD in iOS Settings." / "Open" · denied commit "Continue anyway" · denied defer "Turn on later in Settings".

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section 06 of the Figma file; the default state is the first column. A screen may therefore have several state screens.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-06 · Onboarding · Reminder (Retro Dark)` | default | — |
| 2 | `SCR-06 · Onboarding · Reminder · Permission denied (Retro Dark)` | permission denied | "Reminders are off" banner with Open, commit "Continue anyway", defer "Turn on later in Settings", no "Next: …" status line (CR-17) |
| 3 | `SCR-06 · Onboarding · Reminder (Retro Light)` | light theme | same copy and layout on the light palette |
| 4 | `SCR-06 · Onboarding · Reminder · Set (success) (Retro Dark)` | reminder set | line reads "✓ Reminder set · today at 21:00", commit becomes "Continue" |
| 5 | `SCR-06 · Onboarding · Reminder · Largest text (AX adapted) · full scroll (Retro Dark)` | largest text | times and actions grow and the screen scrolls; the deferral stays reachable |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-06, SCR-06.B01…B03 |
| 0.2 | 2026-10-23 | CR-09: states drawn / dropped | SCR-06 |
| 0.3 | 2026-10-23 | CR-10: copy as built in Figma | SCR-06 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-06 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: no reminder row or hidden layer, period words on the times, the alert title and body stated, skip as one drawn line | SCR-06.B01, SCR-06.B02, SCR-06.B03 |
| 0.7 | 2026-10-24 | CR-17: banner wording corrected and no status line in the denied column | SCR-06.B02 |
| 0.8 | 2026-10-27 | CR-63: sixth step of ten; every way out ("Continue", "Continue anyway", "Not now") now leads to `SCR-29` | SCR-06.B03 |
