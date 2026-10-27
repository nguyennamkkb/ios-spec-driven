---
spec: 03-screens/SCR-00-splash
version: 0.2
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-23
---

# SCR-00 · Splash

Trace: NFR-05
Kind: splash
Surface: iphone
Status: active

## Goal

Show the wordmark and the promise for exactly as long as the app needs to start, so the first frame the user sees already belongs to the product rather than to a blank launch screen.

Success metric: the splash never adds a wait of its own — it is gone when the store and the day's reading are ready, and a cold start reaches `SCR-01` (new user) or `SCR-09` (returning user) without an extra screen (NFR-05).

## Usage context

- Comes from: a cold start of the app, after the static launch screen; the launch screen carries no text and no logo.
- Goes to: `SCR-01` for a first run, `SCR-09` for a returning user whose state was restored.
- Surface: iPhone; the watch and the widgets never show it.
- Persona: PER-01 and PER-02, in the two seconds between tapping the icon and reading their day.

## Functional blocks

### SCR-00.B01 · The poster
Trace: NFR-05
Status: active

- Function: hold the first frame — a full-bleed poster (AST-224) that sets the product's tone before any data exists.
- Content: the poster art only; it is the same art in both themes, so the transition into the app is one cut, not a recolour.
- Behaviour: the art fills the screen edge to edge and is never scaled with Dynamic Type.
- Notes: the poster is the only image that may sit behind type on an iPhone screen (DD-02 keeps every other screen's type on a plain ground).

### SCR-00.B02 · The wordmark and the promise
Trace: NFR-05
Status: active

- Function: name the product and state the promise in one line.
- Content: wordmark "DUOMOOD" · promise "Know why today felt heavy."
- Style: wordmark in `TOK-28` type.title, promise in `TOK-29` type.body; both in `TOK-04` on the poster's own light area.
- Behaviour: the type block is centred vertically in the upper third and does not move.

### SCR-00.B03 · The starting ring
Trace: NFR-05
Status: active

- Function: say that the app is starting, without a percentage or a fake step.
- Content: `LOAD-01` — a 4 pt ink half-arc (`TOK-09` #161616) over a full ring of the same ink at 18 % opacity (#1616162E), 40 pt, the same in both appearances, turning 360° per second, linear (`TOK-70`).
- Behaviour: it appears only after the first 300 ms of start-up, so a fast launch never flickers; Reduce Motion freezes it as a static half-ring.
- It is not a progress bar: no percentage, no "step 1 of 3", no countdown.

## Implementation options

### Option A · Image-led splash with a loader

- One full-bleed image, the wordmark over it, the loader at the bottom.
- Chosen: it is what the build draws, it needs no second layout, and it survives both themes without a second asset.

### Option B · Static launch screen only

- Dropped: the launch screen cannot carry the poster on every device size, and the build asks for the brand moment (CR-05).

## Delight moments

- The poster is the one place where the app is allowed to be loud; the loader is the one loop that is meant to be watched for under a second.
- Returning users see the same poster, so the app opens the same way whether or not there is history.

## Edge cases

- Start-up finishes before 300 ms: the loader never appears; the poster is still the first frame.
- Start-up fails (store unreadable): the splash hands over to `SCR-09` in its Error state rather than staying on the poster.
- Reduce Motion: the half-ring is static; nothing rotates.
- Largest text: the wordmark and the promise do not scale past the poster's safe area; the promise wraps to two lines and keeps its distance from the loader.
- The splash is never held on purpose (no minimum display time), and it never shows a permission prompt.

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section 01 of the Figma file; the default state is the first column. A screen may therefore have several state screens.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-00 · Splash (Retro Dark)` | default, dark | — |
| 2 | `SCR-00 · Splash (Retro Light)` | light theme | same poster, wordmark, promise and ring on the light palette |

The splash has no empty, loading or error state of its own; a failed start hands over to `SCR-09`.

## Direction check

- Governing principles: DD-01 (the poster is the one filled image; nothing else is filled) · DD-02 (one message on the frame) · DD-04 (nothing moves except the starting ring).
- Tokens used: `TOK-01`, `TOK-04`, `TOK-28`, `TOK-29`, `TOK-70`.
- Signature motifs used: the retro poster, the single loader ring.
- Vocabulary: PRD §8 words only — the promise uses "heavy" as the PRD defines it and names no level the app has not measured.
- Informed-by: #GROUPING` (the splash frame in section 01).

## Self-check

- ✅ One purpose: show the brand while the app starts, and nothing else
- ✅ Every element traces to NFR-05 or a DD
- ✅ No permission, no account, no paywall, no question on the frame
- ✅ Both themes use the same art; the poster is identical in dark and light
- ✅ The splash adds no wait of its own

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | CR-13: the splash is written from the Figma frames (SCR-00 dark and light), closing the gap left when CR-05 added the screen to the inventory without a screen file | SCR-00, SCR-00.B01…B03 |
