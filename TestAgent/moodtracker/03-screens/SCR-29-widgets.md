---
spec: 03-screens/SCR-29-widgets
version: 0.2
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@1.1
updated: 2026-10-27
---

# SCR-29 · Check in without opening the app

Trace: F-01, F-20
Kind: onboarding
Surface: iphone
Status: active

## Goal

Tell the user that DUOMOOD has Home Screen and Lock Screen widgets, without asking for anything (CR-63); one heading and one symbolic picture, no instructions (CR-65).
Success metric: the step is left with one tap ("Continue"); no permission and no system prompt are shown.
First Glance: the sentence "Check in without opening the app." and, under it, the widget art, because the news here is that the check-in lives outside the app too.
Value contract: the step only introduces the widget; iOS cannot add a widget for the user, so nothing is promised that the app cannot do.

## Usage context

- Persona: PER-01 (forgets by evening) and PER-02 (wants a fixed mid-day pause)
- Moment and mood: has just set (or declined) a reminder; ready to finish the first run
- Comes from: `SCR-06`, whichever way it was left ("Continue", "Continue anyway" or "Not now — turn it on later in Settings")
- Surface context: iPhone in hand, portrait; seventh step of ten (sub-step 10 of 15); informational, one action

## Functional blocks

### SCR-29.B01 · The widget art and the promise
Trace: F-01, F-20
Status: active

- Function: state what the widgets do and show them symbolically.
- Data: title "Check in without opening the app."; subtitle "Add the widget to your Home Screen or Lock Screen."; then the hero art AST-282 `onboarding-widgets` (Figma image `122:13117` in the hero frame `114:20941`, 320 × 300): a hand-drawn retro cream widget card with a smiling yellow mood face, a violet "+" button, coral and sky app tiles and a gloved hand tapping it, with no text (CR-65).
- Actions: none; the art is decorative and hidden from VoiceOver, the title and subtitle carry the meaning.

### SCR-29.B02 · Add it in three steps
Trace: F-01, F-20
Status: deprecated

- Removed by CR-65: the numbered-steps card and its copy are gone; the heading stays so the registry ID resolves.

### SCR-29.B03 · Continue
Trace: F-01
Status: active

- Function: leave the step.
- Data: one primary action "Continue"; no secondary action.
- Actions: advance to `SCR-30` when an Apple Watch is paired with the iPhone, otherwise to `SCR-07` (pick); back returns to `SCR-06`.

## Implementation options

### Pattern research

None: the step was asked for by the product owner (CR-63), simplified by them (CR-65) and drawn in Figma (`114:20933`); no reference batch was read for it.

### Block SCR-29.B02

Retired by CR-65: the product owner chose a symbolic introduction (one heading and one hero) over listing the steps, so no option is compared.

## Delight moments

- None drawn: the art itself is the warm moment — the retro mood face on a widget, tapped by the gloved hand.

## Image need

- hero (AST-282, `onboarding-widgets`) — generated with Gemini, placed in Figma and exported from there; the art carries no text, so one image serves every language (CR-63, CR-65); 320 × 300 pt, directly under the heading and centred horizontally.

## Edge cases

- First launch: the step is shown once, during onboarding only; it never returns afterwards and is not part of "Replay the intro" (CR-25, CR-63).
- No data: not applicable; the step stores nothing.
- A lot of data: not applicable.
- Error / lost permission: not applicable; the step asks for no permission.
- Skipped halfway: there is no skip; "Continue" is the only way on and back returns to `SCR-06`.
- No Apple Watch paired: "Continue" goes straight to `SCR-07`, and back from `SCR-07` returns here.
- Largest text size: the screen scrolls; the art keeps its 300 pt height under the heading and "Continue" stays reachable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | "Continue" is the one filled control |
| DD-02 | One idea — the widget exists — said by one heading and one picture |
| DD-05 | No card: the heading and the art sit on the page ground, nothing needs grouping |
| DD-07 | Nothing is asked for and nothing is promised that the app cannot do |

- Anti-goals respected: one filled control; no gradient, no glow; no nested cards.
- Signature motifs used: the cream pill for the one action; the retro mood face in the art.
- Vocabulary: PRD §8 words only; the art carries no words.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (hero, AST-282)
- ✅ Direction check cites DD-01, DD-02, DD-05, DD-07; verdict on direction
- ✅ `Surface:` iphone, matches `_inventory.md`
- ✅ Kind onboarding, informational, no permission, no rating prompt
- ✅ Every active block traces to F-01 or F-20; B02 is deprecated (CR-65)
- ✅ Blocks ordered by value: the promise, then the way on
- ✅ Edge cases cover first time, no watch and largest text

## Layout as built (Figma `114:20933`)

- The onboarding scaffold of `SCR-06`: top bar with back and the progress track (`CMP-R25`, 10/15); a body (gap 20) holding first the heading (`Type/Display` title, `Type/Body` subtitle in `text/secondary`, gap 8), then the hero frame (hug), which holds the 320 × 300 image centred horizontally directly under the heading; the empty space falls below the hero; and a footer with only the `PrimaryPill` (`CMP-R05`) "Continue" (CR-65).

## Copy as built (CR-63, CR-65, 2026-10-27)

- Title "Check in without opening the app." · subtitle "Add the widget to your Home Screen or Lock Screen." · action "Continue".

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section `9:4365` of the Figma file; the default state is the first column.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-29 · Onboarding · Widgets (Retro Dark)` | default | — |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-27 | CR-63: first draft from the Figma frame `114:20933` and the build | SCR-29, SCR-29.B01…B03 |
| 0.2 | 2026-10-27 | CR-65: heading first, then one symbolic hero (AST-282, 320 × 300) directly under the heading (top-aligned, CR-65); the numbered-steps card B02 is deprecated and its copy removed | SCR-29.B01, SCR-29.B02 |
