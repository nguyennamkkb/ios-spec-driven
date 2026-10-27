---
spec: 02-design-direction
version: 1.4
status: review
built_from:
  - 01-prd@0.4
  - 00-market@0.1
updated: 2026-10-27
---

# Design Direction · DUOMOOD

## 1. Brand spirit

| Quality | Not | Serves |
|---|---|---|
| Quiet | dull — quiet still has one clear reading per screen, and the block of colour is how it speaks, not noise around it | PER-01 |
| Precise | clinical — precision is a legible number and a stated comparison, not a form or a diagnosis | PER-02 |
| Warm | cute — warmth comes from the retro poster type, one hand-drawn face per level and one mascot; never from urgency, streaks or a verdict about a bad day | PER-01 |
| Honest | blunt — the app states what the data shows and what it does not, and never moralises about a bad day | PER-03 |
| Composed | inert — the app responds within 100 ms and stops moving when the user stops | PER-02 |

## 2. Visual positioning

### Visual research

There is no photo research batch behind this direction. It is read directly from the built Figma file **namnl** (page 📱 Screens: 14 sections, 172 frames; page 🧩 Components: 42 sets), node by node with figma-agent on 2026-10-23. The node dump kept as evidence is `references/figma/namnl/FIGMA-DUMP.md`.

What the file settles, which no mood board could: the ink ground with a paper light appearance, the cream/ink primary control, the coral/yellow/violet/sky/mint blocks, Big Shoulders Display with SF Pro (CR-38), 28 pt cards, a hand-drawn face beside every level word, one mascot, and level discs sized rather than coloured.


### Competitors

| Competitor | Visual language | Weakness we answer (from reviews) | Gap |
|---|---|---|---|
| Daylio | emoji-face grid, colourful icons, streak calendar | no watch surface, trial-to-annual charge complaints, PIN lock behind premium (MKT-01, MKT-02) | a calm reading surface that exists on the wrist and never paywalls the record |
| How We Feel | saturated four-quadrant Mood Meter, 150 emotion words, editorial cards | forced pleasant/unpleasant framing, redesign hid the month, AI pushback (MKT-06, MKT-07) | a month visible without scrolling and insights that show their evidence |
| Bearable | dense clinical forms, many equal cards, correlation dashboards | thirty-day history paywall, account-bound data loss, no coping step (MKT-03, MKT-05) | local, complete history and an action offered at the moment of tension |
| Finch | pastel mascot, gamified pet, soft rounded cards | gamification that can feel like a chore, shallow tracking (MKT-08) | badges for real milestones, one mascot that never asks for care |
| Apple Journal + Health | system typography, white cards, flat health charts | no tag correlation, mood split from journaling, no watch journaling | one check-in that carries mood, energy, stress and tags together |

### Chosen direction

**Chosen direction:** Retro Bold — an ink ground with cream type blocks, oversized condensed display type, one cream or ink pill as the only filled control, coral/yellow/violet/sky/mint as data blocks, hand-drawn retro faces beside every level word, one mascot, and a light appearance built from a second variable collection.

Applied by the product owner on 2026-10-23 as the built design; recorded as CR-13, which supersedes the Quiet Instrument direction of 0.1–0.7.

### Identity Statement

DUOMOOD looks like a well-printed retro poster that happens to measure a day: ink ground, cream blocks, one big condensed number, a face drawn by hand next to its word. Nothing glows, nothing bounces, nothing congratulates.

### Direction brief

| ID | Arbitration sentence |
|---|---|
| DD-01 | Only the one primary control is filled — ink on light, cream on dark; coral is a data mark and never a button. |
| DD-02 | One screen answers one question; the second question moves one level down. |
| DD-03 | A number or a word leads, the chart supports it, and no chart is the only encoding. |
| DD-04 | Calm is a pace: nothing idles, nothing autoplays, every motion stops when the user stops. |
| DD-05 | A card (radius 28) holds one meaningful group; a tonal band holds a state; everything else sits on the ground. |
| DD-06 | Every level is word + face + colour; energy and stress add size; colour alone never carries a level. |
| DD-07 | The record belongs to the user: no streak pressure, no loss framing, no hidden export, no account. |

### What changed from 0.7

| Area | 0.7 | 1.0 (the build) |
|---|---|---|
| Ground | cream `#F6F3EE` with white cards | ink `#161616` with `#262626` surfaces; light appearance `#F4EFE6` / `#FFFFFF` |
| Filled control | deep-orange `#CF4A12` pill with a white label | cream `#F3EBDD` pill on dark, ink `#161616` pill on light |
| Data mark | one orange family for every mark | coral `#FF6F5E`, with yellow, violet, sky and mint as level and block colours |
| Type | system SF under Dynamic Type | SF Pro only, sentence case, mapped to Dynamic Type styles (CR-60; was Big Shoulders Display + SF Pro, CR-38) |
| Faces | four ink-line icons | hand-drawn retro faces in `CMP-R00` on a five-variant component, four in use |
| Character | none | one mascot in `CMP-R24`, mood-aware, never cheerful on a Heavy day |
| Cards | 24 radius, white, soft shadow | 28 radius, `#262626`, no shadow on dark |

## 3. Design principles

### DD-01 · One filled control, blocks for data
Trace: PER-02
Status: active

- When two elements compete for emphasis, only the primary control is filled: cream on the ink ground, ink on the paper ground (`TOK-62`).
- Coral (`TOK-07`) marks data — a selected level, a logged day, a mark on a row — and never fills a button.
- At most one filled control and one filled block per screen.

### DD-02 · One screen, one question
Trace: PER-01
Status: active

- When a second question competes with the screen's question, the second moves one level down.
- The sheet, the pushed screen and the tip are how a screen keeps one question.

### DD-03 · Numbers before charts
Trace: PER-02
Status: active

- When a chart and a number answer the same question, the number stays primary and the chart supports it.
- The chart always carries direct labels; no axis-only encoding.

### DD-04 · Calm is a pace
Trace: PER-01, NFR-08
Status: active

- When motion competes with the user's ability to stop, stillness wins.
- Nothing idles, nothing animates in on a timer, and the only loop in the app is the breathing guide, which starts on a tap.

### DD-05 · Cards hold groups
Trace: PER-02, NFR-04
Status: active

- When content does not form a meaningful group, it gets no card.
- A card is `TOK-02` at radius 28 with 16 pt padding; the state band uses the raised tone (`TOK-03`) and no card.
- Separators are 1 pt hairline in `TOK-11`, never a second border colour.

### DD-06 · Every level speaks its word
Trace: PER-01, NFR-04
Status: active

- A level is always word + face + colour (`TOK-14`…`TOK-17`); the face is the retro set inside `CMP-R00`, tinted with the level colour.
- Energy and stress show the level by disc size on cream (`TOK-18`…`TOK-25`), not by a second palette.
- When colour alone would carry a level, the word and the shape carry it too.

### DD-07 · The record belongs to the user
Trace: PER-03, NFR-03
Status: active

- When a growth mechanic competes with trust, trust wins: no streak, no points, no loss wording, no account, no ads.
- Export exists on every plan path and is never hidden; what Plus adds is stated on the free side first (CR-07 · B).

## 4. Design tokens

### Color palette

| Token | Role | Light | Dark | Against | Min |
|---|---|---|---|---|---|
| `color/bg/app` | page ground on every screen | `#F4EFE6` | `#161616` | — | — |
| `color/surface` | card and band above the ground | `#FFFFFF` | `#262626` | — | — |
| `color/surface/raised` | the raised band, chips in their resting state, sheet edge | `#EDE6D9` | `#303030` | — | — |
| `color/text/primary` | readings, titles, body copy | `#161616` | `#F5F1EA` | `color/bg/app` | 4.5 |
| `color/text/secondary` | units, dates, comparison lines, captions | `#5C574F` | `#A8A39A` | `color/bg/app` | 4.5 |
| `color/text/on-block` | any glyph placed on a block colour | `#161616` | `#161616` | `color/block/coral` | 4.5 |
| `color/block/coral` | the one data mark: selected level, logged day, mark on a row | `#FF6F5E` | `#FF6F5E` | — | — |
| `color/block/cream` | soft ground under pivoted content, the pill on the ink ground | `#FFFBF3` | `#F3EBDD` | — | — |
| `color/block/yellow` | the Steady block; same value as `color/mood/4-good` | `#F7C948` | `#F7C948` | — | — |
| `color/block/violet` | the Unsettled block; same value as `color/mood/2-low` | `#7B6CF6` | `#7B6CF6` | — | — |
| `color/border/subtle` | 1 pt hairline separators and input boundaries | `#5C574F` | `#A8A39A` | `color/bg/app` | 3 |
| `color/status/error` | failed save, destructive confirmation, error icon and stroke | `#BF3329` | `#E8364A` | `color/bg/app` | 4 |
| `color/status/error-text` | the words of an error on a card | `#A8211A` | `#FF8A94` | `color/surface` | 4.5 |
| `color/mood/1-rough` | Heavy, and the rough end of a day blend | `#C9C1D9` | `#C9C1D9` | — | — |
| `color/mood/2-low` | Unsettled on every mood encoding and in day blends | `#7B6CF6` | `#7B6CF6` | — | — |
| `color/mood/4-good` | Steady on every mood encoding and in day blends | `#F7C948` | `#F7C948` | — | — |
| `color/mood/5-great` | Light, and the great end of a day blend | `#FF6F5E` | `#FF6F5E` | — | — |
| `color/energy.1`…`color/energy.4` | the disc colour of an energy level (size carries the level) | `#FFFBF3` | `#F3EBDD` | — | — |
| `color/stress.1`…`color/stress.4` | the disc colour of a stress level (size carries the level) | `#FFFBF3` | `#F3EBDD` | — | — |
| `color/action/fill` | the fill of the one primary control: ink on light, cream on dark | `#161616` | `#F3EBDD` | `color/bg/app` | 3 |
| `color/action/label` | the label and glyph on that control | `#FFFBF3` | `#161616` | `color/action/fill` | 4.5 |
| `color/block/sky` | sky block, used on insight and recap art | `#A8DCEB` | `#A8DCEB` | — | — |
| `color/block/mint` | mint block, used on care and habit rows | `#9BE3B6` | `#9BE3B6` | — | — |

Mark colours carry the level beside the word and the face (DD-06), so they are not checked as text on the ground; every text colour above passes its minimum in both appearances.

### Type scale

| Token | Dynamic Type style | Font and size | Role |
|---|---|---|---|
| type.display (TOK-26) | title | SF Pro Bold · 28 / 34, sentence case (`Type/Display`) | the one question a screen answers |
| type.numeral (TOK-27) | largeTitle | SF Pro Bold · 34 / 41, tabular figures (`Type/Numeral`) | the hero reading or score |
| type.title (TOK-28) | title3 | SF Pro Semibold · 20 / 25, sentence case (`Type/Title`) | section titles and sheet titles |
| type.body (TOK-29) | body | SF Pro Regular · 17 / 24 (`Type/Body`) | notes, insight sentences, settings descriptions |
| type.label (TOK-30) | footnote | SF Pro Semibold · 13 / 16, tracked 0.4 (`Type/Label`) | level words, chips, buttons, eyebrows |
| type.caption (TOK-31) | footnote | SF Pro Regular · 13 / 18 (`Type/Footnote`) | dates, units, journal metadata |

### Spacing scale

The build applies a 4-pt grid through the `MT Space` collection (`space/4` … `space/48`, created 2026-10-23) and every value that is a step of the scale is bound to it — 3 923 bindings in total (3 829 gaps, paddings and radii + 94 block-colour fills and strokes), no value changed. Every step below is one that the file actually uses, measured across the Screens and Components pages.

| Token | Value | Role | Uses in the file |
|---|---|---|---|
| space.xxs (TOK-32) | 4 pt | a mark to its label; icon inset | 596 |
| space.xs (TOK-33) | 8 pt | a number and its unit; chips inside a row; the gap inside a chip group | 1 109 |
| space.s (TOK-34) | 12 pt | related lines inside one block; the gap between rows of one group | 693 |
| space.m (TOK-35) | 16 pt | screen margin, card padding, sheet padding | 273 |
| space.ml (TOK-71) | 20 pt | onboarding screen margin and the side padding of a wide row | 29 gaps · 126 side paddings (43 of them on all four sides) |
| space.l (TOK-36) | 24 pt | gap between blocks on one screen | 121 |
| space.xl (TOK-37) | 32 pt | gap between top-level sections | 37 |
| space.xl2 (TOK-72) | 40 pt | the air under an onboarding block and above the home indicator | 41 paddings |
| space.xxl (TOK-38) | 48 pt | air above an onboarding hero or an empty-state art | reserved, not yet used |

### Layout metrics

| Metric | Value | Note |
|---|---|---|
| Screen margin | 16 pt on main screens · 20 pt on onboarding | measured: main frames pad 56 / 16 / 0 / 16, onboarding frames pad 56 / 20 / 36 / 20 |
| Screen top | 56 pt | clears the status bar area on every iPhone frame |
| Screen bottom | 0–40 pt | 0 when a tab bar sits at the bottom, 36–40 on onboarding |
| Section gap | 24 pt between blocks · 32 pt between top-level sections | Today: header → band → actions → care → week all 24 pt apart |
| Card padding | 16 pt | inside a card or band; 12 pt vertical inside a compact row |
| Control height | 56 pt | primary pill; 44 pt for a secondary pill |
| Touch target | 44 pt | every tappable element, chips and segments included |
| Radius · card | 28 pt | `radius/card` |
| Radius · control | 20 pt | chips, options and rows with a filled ground |
| Radius · inner | 12 pt (`TOK-73`) | inputs and small inner wells; no variable in the file yet |
| Radius · pill | 999 pt | `radius/full`: the primary control and status pills |
| Row height | 56 pt | settings and entry rows; 64 pt when a row holds three readings |
| Status bar | 54 pt | `CMP-S01`; home indicator 5 pt (`CMP-S02`) |

### Spacing in the file

Measured with figma-agent on 2026-10-23 over both pages (5 855 auto-layout frames with no padding, 4 394 with no gap; the counts below are excluding those).

| Axis | Values in use (count) | Off the grid |
|---|---|---|
| Gap between children | 8 (1 109) · 12 (693) · 4 (596) · 16 (273) · 24 (121) · 32 (37) · 20 (29) · 40 (4) | 2 (375) · 6 (192) · 5 (82) · 10 (9) · 14 (6) · 28 (1) · −4 (4) |
| Padding, all sides equal | 16 (112) · 20 (43) · 40 (41) · 12 (142 as 12/16/12/16) · 8 (136 as 0/8/0/8) | 3 (66) · 2 (35) |
| Frame padding | 56/16/0/16 (51 main frames) · 56/20/36/20 (52 onboarding frames) | — (all four edges are steps) |

Reading of the numbers: 4/8/12 are the inside of a block, 16 is the card and screen margin, 20 is the onboarding margin, 24 is the gap between blocks, 32 the gap between sections, 40 the air above the home indicator. The 2/6/10/14/28 values come from optical nudges around icons and hairlines; they are not steps, and the follow-up is either to round them to the grid or to bind them as insets of a component (S→F).

`space/4`…`space/48` now exist: every value on the scale is bound, and the off-grid values stay raw until they are rounded or turned into component insets.

### Color

### TOK-01 · color/bg/app
Trace: DD-05
Status: active

- Role: page ground on every screen, behind bands and cards.
- Value: light `#F4EFE6`, dark `#161616`.
- Figma: `color/bg/app` in **MT Retro Light** / **MT Retro**.

### TOK-02 · color/surface
Trace: DD-05
Status: active

- Role: the card that holds one meaningful group; the month field's cell ground.
- Value: light `#FFFFFF`, dark `#262626`.
- Figma: `color/surface`.

### TOK-03 · color/surface/raised
Trace: DD-05
Status: active

- Role: the state band, resting chips, the sheet edge and any well above the ground.
- Value: light `#EDE6D9`, dark `#303030`.
- Figma: `color/surface/raised`.

### TOK-04 · color/text/primary
Trace: DD-03
Status: active

- Role: readings, titles, body copy, and every level word.
- Value: light `#161616`, dark `#F5F1EA`.
- Figma: `color/text/primary`.

### TOK-05 · color/text/secondary
Trace: DD-03
Status: active

- Role: units, dates, captions, comparison lines, placeholder text and disabled labels.
- Value: light `#5C574F`, dark `#A8A39A`.
- Figma: `color/text/secondary`. (This token replaces the deprecated tertiary; the build has two text tones only.)

### TOK-07 · color/block/coral
Trace: DD-01
Status: active

- Role: the data mark — selected level, logged day, the mark beside a chosen row, the accent tick.
- Not for: a button fill, a whole card, or a text colour below large size.
- Value: `#FF6F5E` in both appearances (same value as `color/mood/5-great`).
- Figma: `color/block/coral`.

### TOK-06 · color.text.tertiary
Trace: DD-03
Status: deprecated

- Dropped in `CR-13`: the build has two text tones (`color/text/primary`, `color/text/secondary`); placeholders and disabled labels use `TOK-05`. Kept so older references still resolve.

### TOK-08 · color.accent.pressed
Trace: DD-01
Status: deprecated

- Dropped in `CR-13`: the build defines no pressed colour; a pressed control uses the system's own dimming. Kept so older references still resolve.

### TOK-13 · color.status.success
Trace: DD-07
Status: deprecated

- Dropped in `CR-13`: the build confirms with a toast in `TOK-02` / `TOK-04` and no green. Kept so older references still resolve.

### TOK-63 · color.action.pressed
Trace: DD-01
Status: deprecated

- Dropped in `CR-13`: no pressed value in the file; use `TOK-62` and the system dimming. Kept so older references still resolve.

### TOK-09 · color/text/on-block
Trace: DD-06
Status: active

- Role: the glyph or word placed on a block colour, including a selected level option.
- Value: `#161616` in both appearances.
- Figma: `color/text/on-block`.

### TOK-10 · color/block/cream
Trace: DD-05
Status: active

- Role: the soft ground under pivoted content and the pill fill on the ink ground.
- Value: light `#FFFBF3`, dark `#F3EBDD`.
- Figma: `color/block/cream`.

### TOK-11 · color/border/subtle
Trace: DD-05
Status: active

- Role: 1 pt separators, input boundaries and the month grid's hairline.
- Value: light `#5C574F`, dark `#A8A39A`.
- Figma: `color/border/subtle` (added 2026-10-23) — the hairlines are bound to it where the stroke used this value; the rest still draw raw.

### TOK-12 · color/status/error
Trace: DD-07
Status: active

- Role: the error stroke, icon and destructive emphasis.
- Value: light `#BF3329`, dark `#E8364A`.
- Figma: `color/status/error`.

### TOK-14 · color/mood/1-rough
Trace: DD-06
Status: active

- Role: Heavy on the selector, the state band, the month and the year; the rough end of a day blend.
- Value: `#C9C1D9` in both appearances.
- Figma: `color/mood/1-rough`.

### TOK-15 · color/mood/2-low
Trace: DD-06
Status: active

- Role: Unsettled on every mood encoding and in day blends.
- Value: `#7B6CF6` in both appearances.
- Figma: `color/mood/2-low`.

### TOK-16 · color/mood/4-good
Trace: DD-06
Status: active

- Role: Steady on every mood encoding, in day blends and on the state band's default state.
- Value: `#F7C948` in both appearances.
- Figma: `color/mood/4-good`.

### TOK-17 · color/mood/5-great
Trace: DD-06
Status: active

- Role: Light on every mood encoding and the great end of day blends; shares its hex with `color/block/coral` on purpose.
- Value: `#FF6F5E` in both appearances.
- Figma: `color/mood/5-great`. The four mood variables cover the four product levels; the fifth face in `CMP-R00` (Okay) has no colour of its own and is never placed.

### TOK-18 · color/energy.1
Trace: DD-06
Status: active

- Role: Drained; the disc is the smallest on this scale.
- Value: light `#FFFBF3`, dark `#F3EBDD`.
- Figma: `CMP-R28 LevelMark` Style=Disc, cream fill; level is carried by disc size.

### TOK-19 · color/energy.2
Trace: DD-06
Status: active

- Role: Low; one size up from Drained.
- Value: light `#FFFBF3`, dark `#F3EBDD`.
- Figma: `CMP-R28` Style=Disc.

### TOK-20 · color/energy.3
Trace: DD-06
Status: active

- Role: Steady; the third disc size.
- Value: light `#FFFBF3`, dark `#F3EBDD`.
- Figma: `CMP-R28` Style=Disc.

### TOK-21 · color/energy.4
Trace: DD-06
Status: active

- Role: Charged; the largest disc on this scale.
- Value: light `#FFFBF3`, dark `#F3EBDD`.
- Figma: `CMP-R28` Style=Disc.

### TOK-22 · color/stress.1
Trace: DD-06
Status: active

- Role: Calm; the smallest disc on the stress scale.
- Value: light `#FFFBF3`, dark `#F3EBDD`.
- Figma: `CMP-R28` Scale=Stress, Style=Disc.

### TOK-23 · color/stress.2
Trace: DD-06
Status: active

- Role: Mild; one size up from Calm.
- Value: light `#FFFBF3`, dark `#F3EBDD`.
- Figma: `CMP-R28` Scale=Stress.

### TOK-24 · color/stress.3
Trace: DD-06
Status: active

- Role: Tense; the third disc size.
- Value: light `#FFFBF3`, dark `#F3EBDD`.
- Figma: `CMP-R28` Scale=Stress.

### TOK-25 · color/stress.4
Trace: DD-06
Status: active

- Role: Overloaded; the largest disc on the stress scale.
- Value: light `#FFFBF3`, dark `#F3EBDD`.
- Figma: `CMP-R28` Scale=Stress.

### TOK-62 · color/action/fill
Trace: DD-01
Status: active

- Role: the fill of the one primary control on the screen; cream on the ink ground, ink on the paper ground.
- Value: light `#161616`, dark `#F3EBDD`.
- Figma: `CMP-R05 PrimaryPill` State=Default, painted with `color/block/cream` on dark and `color/text/on-block` on light.

### TOK-64 · color/action/label
Trace: DD-01
Status: active

- Role: the label, glyph and type on the primary control.
- Value: light `#FFFBF3`, dark `#161616`.
- Figma: `CMP-R05 PrimaryPill` label.

### TOK-67 · color/status/error-text
Trace: DD-07
Status: active

- Role: the words of an error on a card or a banner (the stroke uses `TOK-12`).
- Value: light `#A8211A`, dark `#FF8A94`.
- Figma: `color/status/error-text`.

### TOK-68 · color/block/sky
Trace: DD-06
Status: active

- Role: sky block on insight and recap art; never a text ground below large size.
- Value: `#A8DCEB` in both appearances.
- Figma: `color/block/sky`.

### TOK-69 · color/block/mint
Trace: DD-06
Status: active

- Role: mint block on care and habit rows and on the mascot's props.
- Value: `#9BE3B6` in both appearances.
- Figma: `color/block/mint`.

### Typography

### TOK-26 · type.display
Trace: DD-02
Status: active

- Role: the one question a screen answers, set as its title.
- Value: SF Pro Bold · 28 / 34, sentence case, scales as `title` (CR-60).
- Not for: a second line of the same weight on one screen.

### TOK-27 · type.numeral
Trace: DD-03
Status: active

- Role: the hero reading or score.
- Value: SF Pro Bold · 34 / 41 with tabular figures, scales as `largeTitle` (CR-60).

### TOK-28 · type.title
Trace: DD-03
Status: active

- Role: section titles, sheet titles, card headings.
- Value: SF Pro Semibold · 20 / 25, sentence case, scales as `title3` (CR-60).

### TOK-29 · type.body
Trace: DD-02
Status: active

- Role: notes, insight sentences, settings descriptions, journal text.
- Value: SF Pro Regular · 17 / 24, scales as `body`.

### TOK-30 · type.label
Trace: DD-06
Status: active

- Role: level words, chips, buttons, eyebrows, tab labels.
- Value: SF Pro Semibold · 13 / 16, tracked 0.4, scales as `footnote`.

### TOK-31 · type.caption
Trace: DD-03
Status: active

- Role: units, dates, axis labels, comparison metadata.
- Value: SF Pro Regular · 13 / 18, scales as `footnote`.

### Spacing, shape and border

### TOK-32 · space.xxs
Trace: DD-05
Status: active

- Role: a mark to its label; icon inset inside a chip.
- Value: 4 pt.

### TOK-33 · space.xs
Trace: DD-05
Status: active

- Role: a number and its unit; chips inside a row.
- Value: 8 pt.

### TOK-34 · space.s
Trace: DD-05
Status: active

- Role: related lines inside one block.
- Value: 12 pt.

### TOK-35 · space.m
Trace: DD-05
Status: active

- Role: screen margin on main screens, card padding, sheet padding.
- Value: 16 pt.

### TOK-36 · space.l
Trace: DD-05
Status: active

- Role: gap between blocks on one screen.
- Value: 24 pt.

### TOK-37 · space.xl
Trace: DD-05
Status: active

- Role: gap between top-level sections.
- Value: 32 pt.

### TOK-38 · space.xxl
Trace: DD-05
Status: active

- Role: air above an onboarding hero or an empty-state illustration.
- Value: 48 pt.

### TOK-71 · space.ml
Trace: DD-05
Status: active

- Role: the onboarding screen margin and the side padding of a wide row.
- Value: 20 pt.
- Figma: `space/20` in **MT Space**.

### TOK-72 · space.xl2
Trace: DD-05
Status: active

- Role: the air under an onboarding block and above the home indicator.
- Value: 40 pt.
- Figma: `space/40` in **MT Space**.

### TOK-39 · shape.control
Trace: DD-05
Status: active

- Role: the radius of a chip, an option row or a filled row.
- Value: 20 pt (`radius/control`).

### TOK-73 · shape.inner
Trace: DD-05
Status: active

- Role: the radius of an input, a photo well and a small inner block.
- Value: 12 pt.
- Figma: drawn raw; no `radius/inner` variable exists yet (recorded in `### Spacing in the file`).

### TOK-40 · shape.container
Trace: DD-05
Status: active

- Role: cards, bands, the month field and the hero block.
- Value: 28 pt (`radius/card`), continuous.

### TOK-41 · shape.pill
Trace: DD-05
Status: active

- Role: the primary control, status pills and segmented containers.
- Value: 999 pt (`radius/full`).

### Material and elevation

### TOK-42 · material.tonal
Trace: DD-05
Status: active

- Role: a card at `TOK-02` with `TOK-40` and no border.
- Value: flat; on dark, the tonal step from `TOK-01` to `TOK-02` does the lifting.

### TOK-43 · material.overlay
Trace: DD-05
Status: active

- Role: sheet and dialog surfaces above content.
- Value: `TOK-02` with a 55 % scrim behind it (`CMP-R21` Sheet dialog).

### TOK-44 · elevation.flat
Trace: DD-05
Status: active

- Role: titles, rows, controls and charts sitting directly on the ground.
- Value: no shadow.

### TOK-45 · elevation.floating
Trace: DD-05
Status: active

- Role: a floating control that must clear content (the dictation control).
- Value: one soft shadow, y 8 / blur 24, 8 % ink.

### TOK-65 · elevation.card
Trace: DD-05
Status: active

- Role: the only named effect style.
- Value: `MT/Elevation/Card` — used on the paywall plan cards and the mascot card; not on ordinary cards.

### Imagery

### TOK-46 · imagery.onboarding-hero
Trace: DD-02
Status: active

- Role: onboarding illustrations (AST-01…AST-03), one per screen that needs one.
- Value: 4:3 or 1:1 art on the ground, text zone plain, never behind the question.

### TOK-47 · imagery.empty-state
Trace: DD-05
Status: active

- Role: first-run History and an empty insight week (AST-04).
- Value: 1:1, 40 % of the frame height, one line of copy under it.

### Imagery palette

| Name | Value | Use |
|---|---|---|
| Ground | `#F4EFE6` | the light page the art sits on |
| Ink ground | `#161616` | the dark page and every outline |
| Ink | `#161616` | line art, shadow shapes and type in art |
| Coral | `#FF6F5E` | the one colour inside art, and the marked day |
| Cream | `#F3EBDD` | the tint blob and the filled block in art |
| Vellum | `#FFFBF3` | highlights and the light pill in art |
| Yellow | `#F7C948` | the Steady block in art and in the badge medallions |
| Violet | `#7B6CF6` | the Unsettled block in the splash sunrise and the paywall field |
| Sky | `#A8DCEB` | the exhalation ribbon and the calm props in the reset art |
| Mint | `#9BE3B6` | leaves, sparks and the liked details in dialog art |
| Rough | `#C9C1D9` | the Heavy block, always the palest band |

Art rules: hand-drawn retro line work with solid shapes, grain allowed at 4 %, no gradient, no glow, no glow behind a card. A face is drawn once per level (the five variants of `CMP-R00`) and tinted at runtime with `TOK-14`…`TOK-17`; the mascot is drawn once per mood (the four variants of `CMP-R24`).

### Motion and haptics

### TOK-48 · motion.feedback
Trace: DD-04
Status: active

- Role: the response to a tap on a segment, chip or row.
- Value: spring 0.28 / 0.9; Reduce Motion: instant, no scale.

### TOK-49 · motion.transition
Trace: DD-04
Status: active

- Role: sheet presentation, push, range change.
- Value: easeOut 0.22 s; Reduce Motion: cross-fade 0.18 s.

### TOK-50 · motion.celebrate
Trace: DD-04
Status: active

- Role: a badge earned, once per session at most.
- Value: one 0.6 s reveal; Reduce Motion: opacity fade only.

### TOK-70 · motion.loader
Trace: DD-04
Status: active

- Role: the splash loader (`LOAD-01`, half-ring, 360° / 1 s linear) and the receiving state of a sheet.
- Value: 1 s linear rotation while work is pending; Reduce Motion: a static half-ring, no rotation.

### TOK-74 · motion.acknowledge
Trace: DD-04, CR-31
Status: active

- Role: the beat between a tap that changes an onboarding step and the step changing; taps are ignored during it.
- Value: commit 150 ms, select 320 ms, skip and Back 120 ms; the pill's arrow nudges 6 pt forward while pressed. Reduce Motion: the beat stays, the nudge does not.

### TOK-75 · motion.step
Trace: DD-04, CR-31
Status: active

- Role: an onboarding step travelling in (forward from the trailing edge, Back from the leading edge) and its blocks arriving.
- Value: enter 60 pt + fade, smooth 0.38 s; exit 60 pt + fade, easeIn 0.2 s; blocks 24 pt + fade, smooth 0.32 s, 60 ms lead, 40 ms apart, footer last. Reduce Motion: cross-fade 0.18 s, blocks in place.

### TOK-76 · motion.emphasis
Trace: DD-04, CR-31
Status: active

- Role: the chosen level's mark answering the tap, and a failed save.
- Value: pop 1 → 1.15 → 1 (spring 0.16 s, then 0.24 s); shake three swings of 8 pt in 0.36 s with TOK-53. Reduce Motion: neither.

### TOK-51 · haptic.select
Trace: DD-04
Status: active

- Role: moving between segments; scrubbing a day in a chart.

### TOK-52 · haptic.success
Trace: DD-04
Status: active

- Role: a check-in saved, a reset finished, an export written.

### TOK-53 · haptic.warning
Trace: DD-04
Status: active

- Role: a destructive confirmation, the crisis-resource card.

### Icons

### TOK-54 · icon.action
Trace: DD-03
Status: active

- Role: SF Symbols regular; filled only for the selected tab (`CMP-I Icon`, 31 names in the build).

### TOK-55 · icon.status
Trace: DD-07
Status: active

- Role: SF Symbols medium, always paired with a label.

### TOK-66 · icon.mood.level
Trace: DD-06
Status: active

- Role: the four mood faces drawn beside every level word.
- Value: hand-drawn retro faces, `CMP-R00 RetroFace`, five variants (Rough · Low · Okay · Good · Great), four in use — Heavy→Rough, Unsettled→Low, Steady→Good, Light→Great; tinted at runtime with `TOK-14`…`TOK-17`.
- Not for: replacing the word, or appearing without it.

### State token matrix

| State | Ground | Text | Mark | Motion |
|---|---|---|---|---|
| Default | `TOK-01` | `TOK-04` | `TOK-07` | `TOK-48` |
| Empty | `TOK-03` | `TOK-05` | `TOK-07` | `TOK-49` |
| Loading | `TOK-03` | `TOK-05` | `TOK-05` | `TOK-70` |
| Error | `TOK-03` | `TOK-04` | `TOK-12` | `TOK-49` |
| Success | `TOK-02` | `TOK-04` | `TOK-62` | `TOK-52` |
| Selected | `TOK-07` | `TOK-09` | `TOK-09` | `TOK-48` |
| Disabled | `TOK-02` | `TOK-05` | `TOK-05` | — |

### Figma variables

31 unique variable names in three collections. `MT Retro` (22) and `MT Retro Light` (20) carry the 19 colour names plus the radii, one mode each; the light collection has no `radius/card` and no `radius/full` (the light frames draw those radii raw). `MT Space` (9) carries the spacing steps in a single mode. In code the two colour collections map to one asset-catalog colour with Any/Dark appearances.

| Variable | Light | Dark | Token |
|---|---|---|---|
| `color/bg/app` | `#F4EFE6` | `#161616` | TOK-01 |
| `color/surface` | `#FFFFFF` | `#262626` | TOK-02 |
| `color/surface/raised` | `#EDE6D9` | `#303030` | TOK-03 |
| `color/text/primary` | `#161616` | `#F5F1EA` | TOK-04 |
| `color/text/secondary` | `#5C574F` | `#A8A39A` | TOK-05 |
| `color/text/on-block` | `#161616` | `#161616` | TOK-09 |
| `color/block/coral` | `#FF6F5E` | `#FF6F5E` | TOK-07 |
| `color/block/cream` | `#FFFBF3` | `#F3EBDD` | TOK-10 |
| `color/block/yellow` | `#F7C948` | `#F7C948` | TOK-16 |
| `color/block/violet` | `#7B6CF6` | `#7B6CF6` | TOK-15 |
| `color/block/sky` | `#A8DCEB` | `#A8DCEB` | TOK-68 |
| `color/block/mint` | `#9BE3B6` | `#9BE3B6` | TOK-69 |
| `color/mood/1-rough` | `#C9C1D9` | `#C9C1D9` | TOK-14 |
| `color/mood/2-low` | `#7B6CF6` | `#7B6CF6` | TOK-15 |
| `color/mood/4-good` | `#F7C948` | `#F7C948` | TOK-16 |
| `color/mood/5-great` | `#FF6F5E` | `#FF6F5E` | TOK-17 |
| `color/status/error` | `#BF3329` | `#E8364A` | TOK-12 |
| `color/status/error-text` | `#A8211A` | `#FF8A94` | TOK-67 |
| `radius/card` | 28 | 28 | TOK-40 |
| `radius/control` | 20 | 20 | TOK-39 |
| `color/border/subtle` | `#5C574F` | `#A8A39A` | TOK-11 |
| `radius/full` | 999 | 999 | TOK-41 |
| `space/4` … `space/48` | 4 · 8 · 12 · 16 · 20 · 24 · 32 · 40 · 48 | same | TOK-32…TOK-38, TOK-71, TOK-72 |

State of the file after the 2026-10-23 pass (recorded, not pending): 316 fills and strokes whose colour matches no variable, 50 corners of 20 pt ambiguous between the two collections, the off-grid spacing values (2/6/10/14/28), 147 text layers drawn without a text style, and no success colour — the app uses `TOK-02`/`TOK-04` for a confirmation instead.

### Text styles in the file

Since CR-60 (2026-10-27) every style is SF Pro in sentence case, the DUOMOOD wordmark included (the logo page keeps its own art). Before that, CR-38 (2026-10-25) used Big Shoulders Display for titles and big numbers. SF Pro carries every Vietnamese glyph, so no per-language font switch is needed.

| Style | Font | Size / line height | Used for |
|---|---|---|---|
| Type/Display | SF Pro Bold | 28 / 34 | the one question a screen answers, screen and card titles |
| Type/Numeral | SF Pro Bold, tabular figures | 34 / 41 | the hero reading and score |
| Type/Title | SF Pro Semibold | 20 / 25 | pill labels, sheet and section titles |
| Type/Heading | SF Pro Semibold | 20 / 25 | the one sentence a screen leads with |
| Type/Body | SF Pro Regular | 17 / 24 | notes, insight sentences, settings descriptions |
| Type/Body Strong | SF Pro Semibold | 17 / 24 | block headings inside a card |
| Type/Subhead | SF Pro Regular | 15 / 20 | supporting lines under a row title |
| Type/Subhead Strong | SF Pro Semibold | 15 / 20 | row titles, text buttons and inline links |
| Type/Footnote | SF Pro Regular | 13 / 18 | dates, counts, tab labels, journal metadata |
| Type/Label | SF Pro Semibold, tracked 0.4 | 13 / 16 | eyebrows, level words, chips, units |

## 5. Motion and feedback

- Numbers cross-fade; nothing bounces, nothing counts up.
- A sheet slides up over a 55 % scrim and is dismissed by swipe-down, except a destructive dialog (Cancel only).
- Toast: 4 s for success and info, 6 s for undo, error and badge; swipe down dismisses; Reduce Motion swaps the slide for a fade.
- The only loop is the breathing guide and the splash loader; both stop on a tap or when the app leaves the foreground.
- Haptics: selection on segments, success on a saved check-in, warning on a destructive confirmation.

## 6. Accessibility

- Dynamic Type: every text style scales; the build draws a "Largest text (AX adapted)" frame for every iPhone screen (32 frames) where rows grow, chips wrap and two-up figure cards stack.
- Contrast: every text token passes 4.5:1 on its ground; marks pass 3:1 where they carry meaning, and a mark is never the only cue (DD-06).
- Touch: 44 pt minimum; the build currently has two 32 pt rows in the check-in summary that need to grow — recorded in the research batch.
- VoiceOver: a level reads as word + value; a chart exposes its values as a list; a face is decorative and never gets a label.
- Reduce Motion: every scale and slide becomes instant or a cross-fade; the breathing guide swaps the ring for a text cue with one haptic per phase.

## 7. Platform targets

### Watch

### TOK-56 · watch.type.glance
Trace: DD-04
Status: active

- Role: the watch glance and session type.
- Value: SF Compact headline semibold, Dynamic Type on watch.

### TOK-57 · watch.color.face
Trace: DD-01
Status: active

- Role: the one accent on the watch face.
- Value: `TOK-07`; the rest of the face uses system labels.

### Widget

### TOK-58 · widget.type.readout
Trace: DD-03
Status: active

- Role: widget readout type.
- Value: title2 semibold rounded, never below 11 pt at 75 % scaling.

### TOK-59 · widget.color.locked
Trace: DD-05
Status: active

- Role: placeholder and redacted content in widgets.
- Value: `TOK-02` blocks with `TOK-05` placeholders; the write control uses `TOK-07`.

### Extension: intents

### TOK-60 · extension.color.accent
Trace: DD-01
Status: active

- Role: the single accent on a Siri or Shortcut result card.
- Value: `TOK-07`.

### TOK-61 · extension.type.body
Trace: DD-02
Status: active

- Role: body type in an extension, inheriting the host's Dynamic Type.
- Value: `body` regular.

## Open questions

None. The three that stood at 0.7 were closed on 2026-10-23 by taking the built file as the answer (CR-13):

- **The fifth face.** `CMP-R00` keeps five variants (Rough · Low · Okay · Good · Great); the product uses four (Heavy → Rough, Unsettled → Low, Steady → Good, Light → Great). The unused Okay face stays in the component as spare art and is never placed on a screen.
- **Releases.** F-06, F-21, F-22 and F-23 are drawn on the MVP screens; `01-prd.md@0.5` now puts them in MVP.
- **The binding pass.** Done for everything the tokens can carry: 3 923 bindings (gaps, paddings, radii, block colours) with no value changed. What cannot bind stays raw in the file and is recorded in `### Spacing in the file`: 316 colours with no matching variable, 50 corners of 20 pt ambiguous between the two collections, and the off-grid spacing values 2/6/10/14/28.

## Self-check

- ✅ Grounds, text, marks, action and status colours are named once and used by ID downstream
- ✅ Every colour row states both appearances; every text colour meets its contrast minimum in both
- ✅ Every `color.*` token has a row in the palette and a Figma variable or a stated gap
- ✅ Type rows name a Dynamic Type style and the font that carries it
- ✅ Spacing is the 4/8 grid, ascending; layout metrics name margin, section gap, card padding, control height and a 44 pt target
- ✅ Imagery palette draws only on palette hexes; art rules forbid gradients and glows
- ✅ The direction brief names all seven DD principles; the seven principles describe the built screens
- ✅ Research is the Figma build itself (`b10`), the batch the file was read from

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft: direction A, 3 research batches, 7 DDs, 61 TOKs | DD-01…DD-07, TOK-01…TOK-61 |
| 0.2 | 2026-10-20 | Research narrowed to b1/11, b1/20, b3/20; clay → vivid orange on a warm-neutral light ground; ink action pill; no glow | DD-01, DD-03, DD-06, TOK-01…TOK-25, TOK-27, TOK-41, TOK-62…TOK-64 |
| 0.3 | 2026-10-20 | Orange becomes the leading colour: deep-orange action, vivid-orange marks, cream ground, 24 pt cards | DD-01, DD-03, DD-05, DD-06, TOK-01…TOK-25, TOK-40, TOK-41, TOK-42, TOK-44, TOK-62…TOK-65 |
| 0.4 | 2026-10-20 | Each mood level gets a colour; a day shows the blend of its mean | DD-06, TOK-14…TOK-17 |
| 0.5 | 2026-10-20 | Imagery palette confirmed | TOK-46, TOK-47 |
| 0.6 | 2026-10-20 | CR-02: a four-level mood icon family sits beside the word | DD-06, TOK-66 |
| 0.7 | 2026-10-23 | CR-07 · B: export becomes a Plus feature; the trust rule forbids hiding it | DD-07 |
| 1.0 | 2026-10-23 | CR-13: the direction is rewritten from the built Figma file, and the spacing scale and layout metrics are measured from the file (`TOK-71`, `TOK-72` added) — Retro Bold, ink ground with a paper light appearance, cream/ink pill, coral/yellow/violet/sky/mint blocks, Big Shoulders + DM Mono + DM Sans, 28 pt cards, retro faces and one mascot; palette and variables read node by node; `TOK-06`, `TOK-08`, `TOK-13`, `TOK-63` deprecated; `TOK-67`…`TOK-70` added; research batch `b10-figma-build` | DD-01, DD-05, DD-06, TOK-01…TOK-17, TOK-32…TOK-38, TOK-40, TOK-42, TOK-62…TOK-72 |
| 1.1 | 2026-10-25 | CR-31: onboarding motion — acknowledgement beat, right-to-left step travel, mark pop and save shake | TOK-74, TOK-75, TOK-76 |
| 1.2 | 2026-10-25 | CR-38: two fonts — Big Shoulders Display for titles and big numbers, SF Pro for the rest; nine `Type/*` styles replace `Retro/*` and `MT/*`; DM Sans and DM Mono removed | TOK-26…TOK-31 |
| 1.4 | 2026-10-27 | CR-60: one font — SF Pro in sentence case for every style; Display 28/34 Bold, Numeral 34/41 Bold, Title 20/25 Semibold; uppercase titles removed | TOK-26, TOK-27, TOK-28 |
