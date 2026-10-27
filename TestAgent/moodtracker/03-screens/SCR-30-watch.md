---
spec: 03-screens/SCR-30-watch
version: 0.2
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@1.1
updated: 2026-10-27
---

# SCR-30 · Check in from your wrist

Trace: F-01, F-04
Kind: onboarding
Surface: iphone
Status: active

## Goal

Tell a user who wears an Apple Watch that DUOMOOD runs on it, without asking for anything (CR-63); one heading and one symbolic picture, no instructions (CR-65).
Success metric: the step is left with one tap ("Continue"); it is never shown to a user without a paired watch.
First Glance: the sentence "Check in from your wrist." and, under it, the watch art, because the news here is that the check-in reaches the watch.
Value contract: the step only introduces the watch app; it appears only when a watch is paired, so it never advertises hardware the user does not have.

## Usage context

- Persona: PER-02 (wants a fixed mid-day pause)
- Moment and mood: has just read about the widgets; ready to finish the first run
- Comes from: `SCR-29`, only when an Apple Watch is paired with the iPhone
- Surface context: iPhone in hand, portrait; eighth step of ten (sub-step 11 of 15); informational, one action; shown only with a paired watch

## Functional blocks

### SCR-30.B01 · The watch art and the promise
Trace: F-01, F-04
Status: active

- Function: state what DUOMOOD does on the watch and show it symbolically.
- Data: title "Check in from your wrist."; subtitle "Three taps on Apple Watch, even when your iPhone is out of reach."; then the hero art AST-283 `onboarding-watch` (Figma image `122:13118` in the hero frame `114:20967`, 320 × 300): a hand-drawn retro Apple Watch with a coral strap, its violet screen showing the smiling yellow mood face, a gloved finger tapping it, with no text (CR-65).
- Actions: none; the art is decorative and hidden from VoiceOver, the title and subtitle carry the meaning.

### SCR-30.B02 · Find it on your watch
Trace: F-01, F-04
Status: deprecated

- Removed by CR-65: the numbered-steps card and its copy are gone; the heading stays so the registry ID resolves.

### SCR-30.B03 · Continue
Trace: F-01
Status: active

- Function: leave the step.
- Data: one primary action "Continue"; no secondary action.
- Actions: advance to `SCR-07` (pick); back returns to `SCR-29`.

## Implementation options

### Pattern research

None: the step was asked for by the product owner (CR-63), simplified by them (CR-65) and drawn in Figma (`114:20959`); no reference batch was read for it.

### Block SCR-30.B01

| Criterion | Option A: show the step only with a paired watch | Option B: show it to everyone |
|---|---|---|
| Steps for the main task | 1 tap for watch owners, 0 for everyone else | 1 tap for everyone |
| Fit with DD-02 | One relevant idea | An idea that does not apply to most users |
| Informed by | CR-63 | — |
| Risk / build cost | One WatchConnectivity check (`isPaired` on an activated session) | none |
| Accessibility | Same | Same |

**Choice:** A — because a user without a watch gains nothing from the step, and the pairing check is already available.

### Block SCR-30.B02

Retired by CR-65: the product owner chose a symbolic introduction (one heading and one hero) over listing the steps.

## Delight moments

- None drawn: the art itself is the warm moment — the retro mood face on the watch, tapped by the gloved finger.

## Image need

- hero (AST-283, `onboarding-watch`) — generated with Gemini, placed in Figma and exported from there; the art carries no text, so one image serves every language (CR-63, CR-65); 320 × 300 pt, directly under the heading and centred horizontally.

## Edge cases

- First launch: the step is shown once, during onboarding only; it never returns afterwards and is not part of "Replay the intro" (CR-25, CR-63).
- No Apple Watch paired: the step is never shown, neither going forward from `SCR-29` nor going back from `SCR-07`.
- No data: not applicable; the step stores nothing.
- Error / lost permission: not applicable; the step asks for no permission.
- Skipped halfway: there is no skip; "Continue" is the only way on and back returns to `SCR-29`.
- Largest text size: the screen scrolls; the art keeps its 300 pt height under the heading and "Continue" stays reachable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | "Continue" is the one filled control |
| DD-02 | One idea — the watch app exists — said by one heading and one picture |
| DD-05 | No card: the heading and the art sit on the page ground, nothing needs grouping |
| DD-07 | Nothing is asked for; the step is not shown to someone who cannot use it |

- Anti-goals respected: one filled control; no gradient, no glow; no nested cards.
- Signature motifs used: the cream pill for the one action; the retro mood face in the art.
- Vocabulary: PRD §8 words only; the art carries no words.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (hero, AST-283)
- ✅ Direction check cites DD-01, DD-02, DD-05, DD-07; verdict on direction
- ✅ `Surface:` iphone, matches `_inventory.md`
- ✅ Kind onboarding, informational, no permission, no rating prompt
- ✅ Every active block traces to F-01 or F-04; B02 is deprecated (CR-65)
- ✅ Blocks ordered by value: the promise, then the way on
- ✅ Edge cases cover first time, no watch and largest text

## Layout as built (Figma `114:20959`)

- The onboarding scaffold of `SCR-06`: top bar with back and the progress track (`CMP-R25`, 11/15); a body (gap 20) holding first the heading (`Type/Display` title, `Type/Body` subtitle in `text/secondary`, gap 8), then the hero frame (hug), which holds the 320 × 300 image centred horizontally directly under the heading; the empty space falls below the hero; and a footer with only the `PrimaryPill` (`CMP-R05`) "Continue" (CR-65).

## Copy as built (CR-63, CR-65, 2026-10-27)

- Title "Check in from your wrist." · subtitle "Three taps on Apple Watch, even when your iPhone is out of reach." · action "Continue".

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section `9:4365` of the Figma file; the default state is the first column.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-30 · Onboarding · Apple Watch (Retro Dark)` | default | — |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-27 | CR-63: first draft from the Figma frame `114:20959` and the build | SCR-30, SCR-30.B01…B03 |
| 0.2 | 2026-10-27 | CR-65: heading first, then one symbolic hero (AST-283, 320 × 300) directly under the heading (top-aligned, CR-65); the numbered-steps card B02 is deprecated and its copy removed | SCR-30.B01, SCR-30.B02 |
