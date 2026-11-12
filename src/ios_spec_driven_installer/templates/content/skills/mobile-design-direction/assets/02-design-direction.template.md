---
spec: 02-design-direction
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 00-market@X.Y
figma: <file key> · <file name>
# reference: <file key> · <file name> · <node ids>  (only when the direction was read from a reference file; delete the line otherwise)
updated: YYYY-MM-DD
---

<!-- Drop the `00-market@X.Y` line when 01-prd says `market: skipped`; delete this comment.
     `figma:` is the product's own file, the one this spec is drawn into. `reference:` is the read-only file
     whose style it inherits, with the node ids that carried the evidence — conventions 13.1 and 13.2 rule 5. -->

# Design Direction · <App name>

## 1. Brand spirit

| Quality | Not | Serves |
|---|---|---|
| <calm> | <dull> | PER-01 |

## 2. Visual positioning

### Competitors

| Competitor | Visual language | Weakness we answer (from reviews) | Gap |
|---|---|---|---|
| | | <cite MKT, or `Assumption:` when market is skipped> | |

### Direction

**Direction:** <name> — confirmed by the user on YYYY-MM-DD from <n> screens in <file name>. Reason: <user's why>

- Observations (node ids): <fact> (`12:40`, `18:2`) · <fact> (`12:51`, `20:7`)
- Mental model:
- Gesture vocabulary (signature gestures):
- Information pacing:
- Motion personality:
- Navigation bet:
- Structural bet (assumes / sacrifices):
- Anti-goal(s): <measurable prohibition>
- Personality levers: density … · geometry … · contrast … · typography … · imagery … · whitespace … · layering … · motion …
- Fits best: PER-..
- On other targets:

### Identity Statement

<One paragraph: with the logo hidden, what is unlike any competitor?>

1. Visual signature: <…> (`node id`, `node id`)
2. Interaction signature: <…> (`node id`)
3. Structural signature: <…> (`node id`)

### Interaction rules

| Rule | How it looks and behaves | Example node |
|---|---|---|
| Tappable text | <weight / colour / chevron that marks a text that acts> | <node id, or the 00-figma-todo row> |
| Hit targets | ≥ 44 × 44 px, also for icon-only and inline controls | |
| Navigation chrome | <which screens show a tab bar, a navigation bar, back, close> | |
| Dismissal | <how a sheet, the keyboard and a dialog close> | |
| Paid lock | <how a locked feature looks to a free user and what a tap does — drop the row when nothing is sold> | |

### Rejected patterns

| Pattern | Seen at | Why rejected |
|---|---|---|
| <pattern the user disowned> | <node ids> | <user's reason> — fix in 00-figma-todo.md |

### Direction brief

<!-- Fill last, after DD and TOK. Downstream steps and subagents re-read this block before every screen and wireframe. Keep it ≤ 20 lines. -->

- Direction: <name> — <one line>
- Signatures: visual <…> · interaction <…> · structural <…>
- Principles (one line per DD, with its arbitration sentence):
  - DD-01 — <When … competes with …, … wins.>
  - DD-02 — <…>
- Anti-goals: <measurable prohibitions>
- Interaction rules: tappable text <…> · targets ≥ 44 px · chrome <…> · dismissal <…> · lock <…>
- Motifs: <signature motifs>
- Tokens: <TOK names by group>
- Components: <CMP-NN names>

### Direction proof

<!-- Three key screens drawn in Figma with only the draft variables and styles, before the system is locked (proof-screens.md): section `Direction proof` on 06 · Explore (WIP),
     frames `Proof · <Name> · <State>[ · <Dark|Light>]` (conventions 13.3). Names, IDs, node ids and results only — never a layout description.
     Every DD appears in Proves at least once. mobile-trace checks the rows. -->

| Screen | Role | Serves | Proves | Light | Dark | Review |
|---|---|---|---|---|---|---|
| <Today> | daily anchor | F-01, PER-01 | DD-01 · structural signature | <node id> | <node id> | <pass · what the proof changed> |
| <Check-in> | core action | F-02 | DD-02 · interaction signature | <node id> | <node id> | |
| <First Insight> | emotional peak | F-03 | DD-03 · visual signature · style anchor image | <node id> | <node id> | |

## 3. Design principles

### DD-01 · <principle name>
Trace: PER-01
Status: active
Evidence: <node id>, <node id>

**Arbitration:** When … competes with …, … wins.

- Do: <concrete example>
- Don't: <concrete example>

## 4. Design tokens

Strategy: <Adopt — system styles + brand layer | Derive — new system>

<!-- Foundations: the concrete values every screen, wireframe and line of code is built from. Read from the Figma
     file (clustered, confirmed by the user, written back as variables and styles). mobile-trace computes the contrast.
     The values below only show the format: replace every one with the file's values and variable ids. -->

### Color palette

| Token | Role | Light | Dark | Against | Min | Figma |
|---|---|---|---|---|---|---|
| color.surface.primary | page ground | #FFFFFF | #101014 | — | — | color/surface/primary · VariableID:1:2 |
| color.surface.secondary | grouped card ground | #F4F2EF | #1C1C20 | — | — | color/surface/secondary · VariableID:1:3 |
| color.text.primary | body and titles | #1C1C1E | #F5F5F7 | color.surface.primary | 4.5 | color/text/primary · VariableID:1:4 |
| color.text.secondary | captions, metadata | #5E5B57 | #A8A6A3 | color.surface.primary | 4.5 | color/text/secondary · VariableID:1:5 |
| color.accent.primary | primary action, selection | #A4602A | #E2A06A | color.surface.primary | 3 | color/accent/primary · VariableID:1:6 |
| color.accent.on | text on the accent | #FFFFFF | #1C1C1E | color.accent.primary | 4.5 | color/accent/on · VariableID:1:7 |
| color.border.subtle | separators, input boundary | #8E8A85 | #6E6B67 | color.surface.primary | 3 | color/border/subtle · VariableID:1:8 |
| color.status.error | errors only | #C0362C | #FF7A6E | color.surface.primary | 4.5 | color/status/error · VariableID:1:9 |

<!-- Every color.* TOK has a row. Neutrals first, then accent, then status and scale colours (PRD §8 scales).
     Against = the ground the colour sits on; Min = 4.5 for text, 3 for large text and non-text;
     Figma = the semantic variable name and id (one mode per value of appearances:). -->

### Type scale

| Token | Text style | Weight | Design | Use |
|---|---|---|---|---|
| type.display | largeTitle | bold | default | screen titles |
| type.title | title2 | semibold | default | section titles |
| type.body | body | regular | default | reading text |
| type.label | subheadline | medium | default | controls, chips |
| type.caption | footnote | regular | default | metadata |

<!-- Text style = a text role (sizes scale with the user's setting); Design = default | rounded | serif | monospaced, or a custom font with its `text-scaling` mapping. -->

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
| Screen margin | 16 px | space.m | 20 px from 430 px wide screens up |
| Section gap | 32 px | space.xl | |
| Card padding | 16 px | space.m | |
| Control height | 50 px | — | primary buttons; secondary 44 px |
| Touch target | 44 px | — | minimum for every tappable element |
| List row min height | 52 px | — | |
| Corner radius · control | 12 px | shape.control | continuous |
| Corner radius · container | 20 px | shape.container | continuous |
| Icon size | 20 / 24 px | — | inline / standalone `system-icons` |

### Color

### TOK-01 · color.surface.primary
Trace: DD-01
Status: active
Figma: color/surface/primary · VariableID:1:2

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

<!-- Hex values the USER has confirmed for generated images. Asset prompts (04-wireframes/_assets.md) may use only these; mobile-trace checks it. -->

- Style: <S1–S9 from asset-generator style-library.md §2> · style block: <the filled sentence pasted into every prompt>
- Character: <mascot or recurring figure with its sheet: shape, proportions, colours by hex, face, signature prop — or none>
- Metaphors: <core action → picture · progress → picture · calm or empty → picture>
- References: <node ids of 2–3 images already in the Figma file that show this style, or none yet>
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
- With `reduced-motion` on:

## 6. Accessibility

- Contrast: text ≥ 4.5:1, large text ≥ 3:1, non-text ≥ 3:1 — checked in light, dark and `increased-contrast`
- Touch targets: ≥ 44 × 44 px
- `text-scaling`: supported up to <…>; at the largest sizes <what reflows>
- `reduced-motion` / `reduced-transparency`: <fallbacks>
- Color is never the only carrier of meaning: <how>
- `screen-reader`: <labelling principle>

## 7. Platform targets

<!-- Fill only when 01-prd `targets:` declares optional targets: one subsection per target.
Delete this section's body and write `phone only.` when targets is just phone — the heading itself stays. -->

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

- ⬜ The Figma file was connected and read; `figma:` is in the frontmatter
- ⬜ The draft held only variables and styles; the user confirmed the proof screens, foundations, merges, gap values and components before any drawn screen was bound or any component set created
- ⬜ Figma holds the variables (one mode per declared appearance), styles and component sets; `audit_design` reports no raw value on the drawn screens
- ⬜ Every Color palette row and colour `TOK` names its Figma variable and id
- ⬜ Every `DD` has `Trace:`, `Evidence:` with ≥ 2 node ids, an arbitration sentence, Do and Don't; one covers surfaces and depth
- ⬜ The Identity Statement has three signatures with node ids
- ⬜ Interaction rules cover tappable text, hit targets, navigation chrome, dismissal and (paid plan) the lock
- ⬜ The Direction brief lists the direction, signatures, every DD with its arbitration sentence, the anti-goals, interaction rules, motifs, TOK and CMP names
- ⬜ Visual positioning cites MKT / competitor weaknesses, or is marked `Assumption:` when market is skipped
- ⬜ Every `TOK` has a `Trace:` to a DD and a semantic name; strategy recorded; state token matrix present
- ⬜ Foundations hold concrete values: Color palette (light + dark, contrast passes), Type scale (text roles), Spacing scale, Layout metrics (margin, gaps, padding, control height, 44 px targets, radii)
- ⬜ Imagery: roles defined; style (style library), character, metaphors and the Imagery palette are confirmed by the user (hex values only here)
- ⬜ Accessibility states numbers: 4.5:1 / 3:1 contrast in light and dark, 44 px targets, `text-scaling` range, `reduced-motion` and `reduced-transparency`
- ⬜ Three proof screens (daily anchor, core action, emotional peak), confirmed by the user, are drawn from the draft variables and styles only in Light and Dark, then bound to the locked system; every DD shows on one; audit_design, stress_test, mobile-ui-master highfi review and the scorecard are clean; the system changes they caused are recorded
- ⬜ No screen layout is described (the Direction proof table lists only names, IDs, node ids and results)
- ⬜ No vague words without evidence
- ⬜ Every open gap is a row in `00-figma-todo.md`
- ⬜ (optional targets only) Each optional target has a subsection stating which DDs apply or are overridden
- ⬜ (optional targets only) Every target-specific `TOK` traces a DD; watch/widget tokens cover small-size legibility and tinted/accented rendering

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
