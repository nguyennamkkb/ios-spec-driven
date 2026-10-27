---
spec: 04-wireframes/WF-SCR-30-watch
version: 0.2
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@1.1
  - 03-screens/SCR-30-watch@0.2
updated: 2026-10-27
---

# WF-SCR-30 · Wireframe Check in from your wrist
Trace: SCR-30, DD-01, DD-02, DD-05, DD-07
Status: active

## References

- Screen: SCR-30 — tell a user who wears an Apple Watch that DUOMOOD runs on it, without asking for anything; one heading and one symbolic picture (CR-65)
- Surface: iphone
- Kind: onboarding, step 8 of 10 (sub-step 11 of 15); informational, one action; shown only when an Apple Watch is paired
- Governing principles: DD-02 (one idea — the watch app exists) · DD-05 (no card: nothing needs grouping) · DD-07 (nothing asked for; never shown without a watch)
- Option chosen in step 3: A — show the step only with a paired watch
- Step frame: "Continue" is the only way on and back is always available. The top bar carries the progress track (`CMP-R25`) filled to n/15 at sub-step n, with no number on it (CR-14, CR-63)
- Image: AST-283 `onboarding-watch`, the image `122:13118` in the hero frame `114:20967` (CR-65)

## Layout regions

- Screen margins: `space.ml` (TOK-71) on both sides, as on the other onboarding frames.
### R1 · The watch art and the promise
- Blocks: SCR-30.B01
- Priority: primary — the heading states the news, the art shows it
- Surface: L0 none — the heading and the art sit on the page ground
- Relation: sits at the top of the body; the heading first, the hero directly below it; the empty space falls between the hero and the footer
- Principle: DD-02

Inside this region, in reading order:
- the title and the subtitle (gap `space.xs` TOK-33), at the top
- the hero art, 320 × 300, centred horizontally directly under the heading, the gap between them `space.ml` (TOK-71); the hero is top-aligned, not centred in the remaining height (the centred variant was rejected, CR-65)

### R2 · Find it on your watch
- Blocks: SCR-30.B02 (deprecated)
- Retired by CR-65: the region and its card are removed; the ID is kept so references resolve

### R3 · Continue
- Blocks: SCR-30.B03
- Priority: primary — the one action on the step
- Surface: L2 primary — the `PrimaryPill` (`CMP-R05`), the only filled control (DD-01)
- Relation: pinned in the footer, reachable at every text size
- Principle: DD-01

## Content slots

- **title** · text · "Check in from your wrist." · type TOK-26 · color TOK-04 · overflow: wraps, never truncated
- **subtitle** · text · "Three taps on Apple Watch, even when your iPhone is out of reach." · type TOK-29 · color TOK-05 · overflow: wraps
- **hero** · image · AST-283 · hero · 320:300 · exported from Figma `122:13118`, no text in the art, one image for every language (CR-65) · decorative, hidden from VoiceOver · keeps 320 × 300, centred horizontally directly under the heading
- **continue-label** · control label · "Continue" · `CMP-R05` · overflow: never truncates

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| continue-label | tap | advances to SCR-07 (pick) | the commit beat TOK-74, then the step travel TOK-75 | one tap on, no question asked (DD-07) |
| back | tap on the back control | returns to SCR-29 | none | every step has a way back (onboarding rule) |

## States

### WF-SCR-30.S-default · The watch app is introduced
- R1 shows the title and the subtitle, then the art directly below; R3 offers "Continue"
- There is no empty, loading, error or permission state: the step stores nothing and asks for nothing; without a paired watch the step is not shown at all

## Adaptivity

- Largest Dynamic Type: the heading grows, the screen scrolls, the art keeps 300 pt under the heading and R3 stays reachable
- Smallest supported screen: when the heading and the art do not fit above the footer, the body scrolls and the art is not cropped
- Dark mode: drawn on the dark palette (Retro Dark); the art is exported as drawn with a transparent background
- VoiceOver: the art is hidden; reading order title → subtitle → "Continue"
- Reduce Motion: the step travel becomes the cross-fade of TOK-75 and the pill's nudge of TOK-74 is dropped; nothing else moves

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | "Continue" is the one filled control |
| DD-02 | One idea, one picture of it |
| DD-05 | No card: one heading and one picture need no grouping |
| DD-07 | Nothing is asked for; the step is not shown to someone without a watch |

- Anti-goals respected: one filled control; no gradient and no glow; no nested card.
- Vocabulary: PRD §8 words only; the art carries no words.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-30 and DD-01, DD-02, DD-05, DD-07
- ✅ (Onboarding) one idea on the step, a primary action whose label names what happens, and a way back; the step counter is the continuous progress track (n/15), which carries no number (CR-14)
- ✅ Every active SCR-30.Bxx block sits in exactly one region — B01 in R1, B03 in R3; B02 is deprecated (CR-65)
- ✅ The image slot names AST-283, its source node and its alt treatment (decorative)
- ✅ Color, type and spacing referenced by TOK ID or Figma style name

## States (columns, left→right)

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Onboarding · Apple Watch (Retro Dark) | WF-SCR-30.S-default | baseline: R1 heading then the art below it, R3 Continue |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-27 | CR-63: first draft from the Figma frame `114:20959` | WF-SCR-30, SCR-30.B01…B03, AST-283 |
| 0.2 | 2026-10-27 | CR-65: R1 is the heading then the 320:300 hero directly below it (top-aligned); R2 and its card are retired; the card-title and step-line slots and the card padding are removed; VoiceOver reads title → subtitle → Continue | WF-SCR-30, SCR-30.B01, SCR-30.B02, AST-283 |
