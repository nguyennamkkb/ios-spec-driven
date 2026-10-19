---
spec: 02-design-direction
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 00-market@X.Y
updated: YYYY-MM-DD
---

<!-- Drop the `00-market@X.Y` line when 01-prd says `market: skipped`; delete this comment. -->

# Design Direction · <App name>

## 1. Brand spirit

| Quality | Not | Serves |
|---|---|---|
| <calm> | <dull> | PER-01 |

## 2. Visual positioning

### Visual research

| Batch | Queries | Keeps | GROUPING verdict |
|---|---|---|---|
| `references/visual-research/b1-direction-<slug>/` | <q1>, <q2> | <n> | <group chosen + thesis> |

### Competitors

| Competitor | Visual language | Weakness we answer (from reviews) | Gap |
|---|---|---|---|
| | | <cite MKT, or `Assumption:` when market is skipped> | |

### Chosen direction

**Chosen direction:** <name> — chosen by the user on YYYY-MM-DD. Reason: <user's why>

#### Direction <letter> · <name that describes the idea>
informed-by: references/visual-research/b1-direction-<slug>/ANALYSIS.md#G1

- Mental model:
- Gesture vocabulary (signature gestures):
- Information pacing:
- Motion personality:
- Navigation bet:
- Entry path (cold start → first value):
- Structural bet (assumes / sacrifices):
- Anti-goal(s): <measurable prohibition>
- Personality levers: density … · geometry … · contrast … · typography … · imagery … · whitespace … · layering … · motion …
- Fits best: PER-.. · Serves best / worst: F-.. / F-..
- On other targets:

### Identity Statement

<One paragraph: with the logo hidden, what is unlike any competitor?>

1. Visual signature:
2. Interaction signature:
3. Structural signature:

### Direction brief

<!-- Fill last, after DD and TOK. Downstream steps and subagents re-read this block before every screen and wireframe. Keep it ≤ 20 lines. -->

- Direction: <name> — <one line>
- Signatures: visual <…> · interaction <…> · structural <…>
- Principles (one line per DD, with its arbitration sentence):
  - DD-01 — <When … competes with …, … wins.>
  - DD-02 — <…>
- Anti-goals: <measurable prohibitions>
- Motifs: <signature motifs>
- Tokens: <TOK names by group>

### Directions archive

| Direction | Why rejected | Why the winner wins |
|---|---|---|
| <name> | | |

## 3. Design principles

### DD-01 · <principle name>
Trace: PER-01
Status: active

**Arbitration:** When … competes with …, … wins.

- Do: <concrete example>
- Don't: <concrete example>

## 4. Design tokens

Strategy: <Adopt — system styles + brand layer | Derive — new system>

<!-- Foundations: the concrete values every screen, wireframe and line of SwiftUI is built from. Proposed here,
     shown to the user, confirmed by the user's approval of this file. ios-trace computes the contrast.
     The values below only show the format: replace every one from the chosen direction and its research. -->

### Color palette

| Token | Role | Light | Dark | Against | Min |
|---|---|---|---|---|---|
| color.surface.primary | page ground | #FFFFFF | #101014 | — | — |
| color.surface.secondary | grouped card ground | #F4F2EF | #1C1C20 | — | — |
| color.text.primary | body and titles | #1C1C1E | #F5F5F7 | color.surface.primary | 4.5 |
| color.text.secondary | captions, metadata | #5E5B57 | #A8A6A3 | color.surface.primary | 4.5 |
| color.accent.primary | primary action, selection | #A4602A | #E2A06A | color.surface.primary | 3 |
| color.accent.on | text on the accent | #FFFFFF | #1C1C1E | color.accent.primary | 4.5 |
| color.border.subtle | separators, input boundary | #8E8A85 | #6E6B67 | color.surface.primary | 3 |
| color.status.error | errors only | #C0362C | #FF7A6E | color.surface.primary | 4.5 |

<!-- Every color.* TOK has a row. Neutrals first, then accent, then status and scale colours (PRD §8 scales).
     Against = the ground the colour sits on; Min = 4.5 for text, 3 for large text and non-text. -->

### Type scale

| Token | Text style | Weight | Design | Use |
|---|---|---|---|---|
| type.display | largeTitle | bold | default | screen titles |
| type.title | title2 | semibold | default | section titles |
| type.body | body | regular | default | reading text |
| type.label | subheadline | medium | default | controls, chips |
| type.caption | footnote | regular | default | metadata |

<!-- Text style = a Dynamic Type style (sizes scale with the user's setting); Design = default | rounded | serif | monospaced, or a custom font with its Dynamic Type mapping. -->

### Spacing scale

| Token | pt | Use |
|---|---|---|
| space.xxs | 4 | icon to label |
| space.xs | 8 | inside chips, tight stacks |
| space.s | 12 | between related lines |
| space.m | 16 | card padding, screen margin |
| space.l | 24 | between groups |
| space.xl | 32 | between sections |
| space.xxl | 48 | top of a hero, empty-state air |

### Layout metrics

| Metric | Value | Token | Note |
|---|---|---|---|
| Screen margin | 16 pt | space.m | 20 pt from 430 pt wide screens up |
| Section gap | 32 pt | space.xl | |
| Card padding | 16 pt | space.m | |
| Control height | 50 pt | — | primary buttons; secondary 44 pt |
| Touch target | 44 pt | — | minimum for every tappable element |
| List row min height | 52 pt | — | |
| Corner radius · control | 12 pt | shape.control | continuous |
| Corner radius · container | 20 pt | shape.container | continuous |
| Icon size | 20 / 24 pt | — | inline / standalone SF Symbols |

### Color

### TOK-01 · color.surface.primary
Trace: DD-01
Status: active

- Role:
- Not for:
- Contrast: <≥ 4.5:1 text | ≥ 3:1 non-text> against <TOK> in light and dark
- Value: see ### Color palette

### Typography

### Spacing, shape and border

### Material and elevation

### Imagery

<!-- imagery.* roles for onboarding and in-app images: hero, illustration, empty-state, success, background. -->

### Imagery palette

<!-- Hex values the USER has confirmed for generated images. Asset prompts (04-wireframes/_assets.md) may use only these; ios-trace checks it. -->

- Style: <S1–S9 from generating-oneshot-image-prompts style-library.md §2> · style block: <the filled sentence pasted into every prompt>
- Character: <mascot or recurring figure with its sheet: shape, proportions, colours by hex, face, signature prop — or none>
- Metaphors: <core action → picture · progress → picture · calm or empty → picture>
- References: <2–3 KEEP images from spec/references/visual-research/ that show this style>
- Ground: <#RRGGBB = light screen background, e.g. color.surface.primary> · Ink: <#RRGGBB> · Accent: <#RRGGBB> — every hex taken from ### Color palette, confirmed by the user on YYYY-MM-DD

### Motion and haptics

### Icons

### State token matrix

| Role | Rest | Pressed | Focus | Disabled | Loading |
|---|---|---|---|---|---|
| <color.accent.primary> light | | | | | |
| <color.accent.primary> dark | | | | | |

## 5. Motion and feedback

- When things move:
- When things stay still:
- Motion kinds: <motion.feedback, motion.transition, motion.celebrate TOKs>
- Haptics per action: <reference haptic TOKs>
- With Reduce Motion on:

## 6. Accessibility

- Contrast: text ≥ 4.5:1, large text ≥ 3:1, non-text ≥ 3:1 — checked in light, dark and Increase Contrast
- Touch targets: ≥ 44 × 44 pt
- Dynamic Type: supported up to <…>; at the largest sizes <what reflows>
- Reduce Motion / Reduce Transparency: <fallbacks>
- Color is never the only carrier of meaning: <how>
- VoiceOver: <labelling principle>

## 7. Platform targets

<!-- Fill only when 01-prd `targets:` declares optional targets: one subsection per target.
Delete this section's body and write `iPhone only.` when targets is just iphone — the heading itself stays. -->

### <Watch | Widget | Extension: type>

- DDs that apply: DD-01, …
- DDs overridden: DD-0x — <how and why on this target>

### TOK-NN · <watch.type.glance>
Trace: DD-0x
Status: active

- Role:
- Not for:
- Value: <concrete value, or the ### Color palette / Type scale row it uses>

## Open questions

-

## Self-check

- ⬜ Visual research ran first: ≥ 1 finished batch (KEEP rows + GROUPING verdict) is cited with `informed-by:`
- ⬜ ≥ 3 structurally different directions were proposed, each with a structural bet, ≥ 1 quantified anti-goal and a research cite
- ⬜ The user chose the direction (recorded with their reason); losers are in the archive; only the winner's card remains
- ⬜ The Identity Statement has three signatures (visual, interaction, structural)
- ⬜ The Direction brief lists the direction, signatures, every DD with its arbitration sentence, the anti-goals, motifs and TOK names
- ⬜ Visual positioning cites MKT / competitor weaknesses, or is marked `Assumption:` when market is skipped
- ⬜ Every `DD` has `Trace:`, an arbitration sentence, Do and Don't; one covers surfaces and depth
- ⬜ Every `TOK` has a `Trace:` to a DD and a semantic name; strategy recorded; state token matrix present
- ⬜ Foundations hold concrete values: Color palette (light + dark, contrast passes), Type scale (Dynamic Type styles), Spacing scale (4-pt grid), Layout metrics (margin, gaps, padding, control height, 44 pt targets, radii); the user saw and approved them
- ⬜ Imagery: roles defined; style (style library), character, metaphors, references and the Imagery palette are confirmed by the user (hex values only here)
- ⬜ Accessibility states numbers: 4.5:1 / 3:1 contrast in light and dark, 44 pt targets, Dynamic Type range, Reduce Motion and Reduce Transparency
- ⬜ No specific screen is described
- ⬜ No vague words without evidence
- ⬜ (optional targets only) Each optional target has a subsection stating which DDs apply or are overridden
- ⬜ (optional targets only) Every target-specific `TOK` traces a DD; watch/widget tokens cover small-size legibility and tinted/accented rendering

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
