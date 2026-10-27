---
spec: 03-screens/SCR-01-welcome
version: 0.5
status: approved
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-23
---

# SCR-01 · Welcome

Trace: NFR-05
Kind: onboarding
Surface: iphone
Status: active

## Goal

Start the first run with one decision — begin the check-in or leave — in under five seconds.
Success metric: ≥ 90 % of first launches reach the first check-in step; the intro step itself takes ≤ 5 s median before the continue action.
First Glance: the promise in the user's words wins first — "know why today felt heavy" — because a tired user decides in seconds whether this app is for them.
Value contract: this costs nothing yet — no account, no permission, no payment, three taps.

## Usage context

- Persona: PER-01 (student, late evening) and PER-02 (office worker, first quiet moment)
- Moment and mood: curious but guarded; has installed after a bad week, expects either a form or a paywall
- Comes from: first launch after the App Store
- Surface context: iPhone in hand, portrait, one-handed; the first screen the launch screen resolves into

## Functional blocks

### SCR-01.B01 · The promise
Trace: NFR-05
Status: active

- Function: state what the app will do for the user in one sentence, in their situation.
- Data: one sentence, ≤ 12 words; one supporting line naming the three inputs (mood, energy, stress) and the cost (three taps).
- Actions: none.

### SCR-01.B02 · Begin
Trace: NFR-05
Status: active

- Function: start the first step with a labelled verb.
- Data: one primary action, "Start my first check-in"; the label states the outcome, not the gesture.
- Actions: continue to `SCR-02`. The action fires on release.

### SCR-01.B03 · Leave
Trace: NFR-05
Status: active

- Function: let the user exit without a penalty and return to this step later.
- Data: one secondary action, "Not now"; no confirm dialog.
- Actions: close the flow; the next launch resumes at `SCR-01`, since nothing has been answered.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b4_04_Tiimo (G1) | One question or statement, one control, the value stated as a word | One idea per step; the commit stays available | No visible skip | Yes — one commit is DD-02 |
| b4_13 (G2) | A receipt states what just happened and offers one continue | The receipt names the action, not the app | Gradient celebration | Yes — information over decoration, DD-03 |
| b1_11 (G2) | Today is the only accent; everything else is quiet | Accent reserved for the one action | Unlabelled icon dock | Yes — DD-01 |

### Block SCR-01.B01

| Criterion | Option A: promise plus three tap labels | Option B: illustration-first welcome |
|---|---|---|
| Steps for the main task | 1 tap to continue | 1 tap to continue |
| Fit with DD-01 | One accent on the continue action only | An illustration competes with the action for the first glance |
| Informed by | b4 G1, b1 G2 | b4 G2 (receipt imagery) |
| Risk / build cost | Copy and one hero image | A hero image plus a caption that has to carry the promise |
| Accessibility | Text carries the promise; the image is decorative with an empty label | The promise lives in an image, which fails at AX5 and in Increase Contrast |

**Choice:** A — because DD-01 keeps the single accent for the verb, and the promise must survive Dynamic Type at AX5 rather than be confined to artwork; the hero image stays as support, not as the argument.

## Delight moments

- The promise uses the user's own situation ("today felt heavy", not "your wellness journey"); the recognition is the feeling (DD-02).

## Image need

- hero (onb-hero) — carries the calm of the first check-in without promising a helper or a pet: one hand setting a disc into a row of four.

## Edge cases

- First launch: this is the first launch; no data exists and nothing is restored.
- No data: the promise must not cite statistics — no numbers the app has not measured.
- A lot of data: not applicable on a first-run step.
- Error / lost permission: no permission is requested here; if the app cannot read the shared store, the step still renders and the next step reports the failure.
- Leaving halfway: "Not now" closes the flow and the next launch restarts at this step.
- Largest text size: the promise wraps to three lines; the continue action stays reachable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | The only accent is the continue action (SCR-01.B02); the hero image uses the ink and accent of the imagery palette, not a second accent |
| DD-02 | One statement, one question, one commit; the leave action is secondary in weight |
| DD-03 | The promise is type, not a chart; the supporting line names the three inputs as words |
| DD-06 | The three inputs are named, never implied by an icon alone |

- Anti-goals respected: one accent family only, one filled accent block (the commit), no gradient or glow, no orange text below large size, no nested cards, no chart.
- Signature motifs used: the disc row from the imagery metaphor, and the ink pill as the one verb button.
- Vocabulary: PRD §8 words only — mood, energy and stress are named but no level word is used on this step.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (hero, onb-hero); no scale is used, so §8 is respected by absence
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` is iphone and matches `_inventory.md`
- ✅ Kind is onboarding on the iPhone surface, skippable (SCR-01.B03), no terms, no rating prompt, no iOS how-to
- ✅ Every block traces to NFR-05, matching `_inventory.md`
- ✅ Blocks ordered by value (promise → begin → leave), with data and actions
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-02
- ✅ Edge cases cover first time, empty, error
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## States drawn or dropped (CR-09, 2026-10-23)

- Drawn: three frames — the default step, its largest-text adaptation and one Retro Light frame.
- Dropped: loading and error states — nothing is stored on this step (answers stay in memory until the first check-in saves; a failed save is handled on SCR-05).
- Largest text: the promise and the supporting line both wrap; the commit label wraps to two lines ("Start my first / check-in") and only the hero art is dropped (39:1585).

## Copy as built (CR-10, 2026-10-23)

- Promise "Know why today felt heavy." · support "Mood, energy and stress — three taps, about five seconds. No account. No ads." · commit "Start my first check-in" · leave "Not now" (no separate leave-note line).

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section 01 of the Figma file; the default state is the first column. A screen may therefore have several state screens.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-01 · Onboarding · Welcome (Retro Dark)` | default | — |
| 2 | `SCR-01 · Onboarding · Welcome · Largest text (AX adapted)` | largest text | promise and support wrap, commit label breaks to two lines, hero art dropped |
| 3 | `SCR-01 · Onboarding · Welcome (Retro Light)` | light theme | same copy and layout on the light palette |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-01, SCR-01.B01…B03 |
| 0.2 | 2026-10-23 | CR-09: states drawn / dropped | SCR-01 |
| 0.3 | 2026-10-23 | CR-10: copy as built in Figma | SCR-01 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-01 |
