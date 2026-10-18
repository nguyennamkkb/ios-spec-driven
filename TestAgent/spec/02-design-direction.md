---
spec: 02-design-direction
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 00-market@0.1
updated: 2026-10-18
---

# Design Direction · MoodTracker

## 1. Brand spirit

| Quality | Not | Serves |
|---|---|---|
| steady | clinical | PER-01 — the app holds a low evening without examining it |
| plain-spoken | dumbed-down | PER-02 — the weekly sentence names a cause in ordinary words (MKT-02) |
| warm | cute | PER-01 — warmth comes from the tint, the serif question and the greeting, never from a mascot |
| disciplined | empty-for-style | PER-01, PER-02 — one accent, one question, at most two type families; every removed thing must be replaced by information |
| private by default | secretive | NFR-03 — nothing leaves the device, and the app says so in one line instead of a policy screen |

## 2. Visual positioning

### Visual research

| Batch | Queries | Keeps | GROUPING verdict |
|---|---|---|---|
| `references/visual-research/b1-direction-quiet-signal/` | 4 (dark-first) | 4 | Group A "Quiet typographic surface" + Group B "Instrument panel" taken for structure only; Group C archived; the batch palette is out of scope after the 2026-10-18 white-ground instruction |
| `references/visual-research/b2-direction-warm-ritual/` | 4 | 11 | Group A "One page, one day" and Group B "Warm data" taken; Group C "State in one word" taken as the check-in component only |
| `references/visual-research/b3-direction-light-ground/` | 4 (white ground) | 10 | all three taken: Group A "White ground, no surfaces" is the ground rule, Group C "One question at a time" is the check-in, Group B "One reading, one object" is history |

### Competitors

| Competitor | Visual language | Weakness we answer (from reviews) | Gap |
|---|---|---|---|
| Daylio | colourful emoji bubbles, playful icon grid, calendar-as-signature | the advanced statistics that would explain a pattern sit behind premium, and its year grid cannot show two variables at once (MKT-03) | a plain sentence on a white page, with the count behind it |
| Bearable | dense multi-colour metric rows, dark-heavy, long customisable lists | users report a full day of logging taking over 10 minutes and feeling overwhelming (MKT-01 weakness column) | one question per screen, no metric list on the entry path |
| How We Feel | bright full-bleed colour fields, emoji grid, science-forward copy | strong emotion vocabulary but no user-defined context layer and no reading of the user's own pattern (MKT-09, MKT-07) | tags feed the sentence, so the explanation is about the user's own week |
| Apple Health · State of Mind | system grey/blue, form-like, chart history | a fixed vocabulary with no tags and no explanation of a pattern (MKT-09) | the explanation layer the OS deliberately does not provide |

### Chosen direction

**Chosen direction:** "Sentence first, day as page" — chosen by the user on 2026-10-18. Reason: the user asked for the explanation spine together with the day-as-page history and the glanceable reading of the other two options (a blend: C as the spine, A's day page as the history unit, B's today reading and week dots at the top of Home).

#### Direction C · Sentence first, day as page
informed-by: references/visual-research/b3-direction-light-ground/ANALYSIS.md#Group-C, references/visual-research/b2-direction-warm-ritual/ANALYSIS.md#Group-A, references/visual-research/b3-direction-light-ground/ANALYSIS.md#Group-B, references/visual-research/b1-direction-quiet-signal/ANALYSIS.md#Group-A

- Mental model: the spine of the app is one sentence about what moves the user's mood; the diary is raw material and the sentence is the product. History is a stack of days, each day a page.
- Gesture vocabulary (signature gestures): the weekly sentence expands on tap into the drivers behind it, and again into the entries that produced it (progressive disclosure); the day page is reached by scrolling the sentence stack or by a visible day stepper — the horizontal day gesture is a shortcut, never the only path.
- Information pacing: outcome-first — sentence, then drivers, then entries; the check-in is one question at a time.
- Motion personality: restrained, with exactly one expressive beat — the sentence assembling when a new week's result arrives.
- Navigation bet: single stack (no tab bar): Home (today reading + sentence) → day pages → entry, plus a persistent bottom "Check in" control.
- Entry path (cold start → first value): first launch shows the pre-sentence state — today's reading with an empty mark, a question card that starts the first check-in, and a one-line note saying what the app will show after a week. No onboarding carousel, no permission request (CloudKit needs none).
- Structural bet (assumes / sacrifices): assumes explanation is why people return and that a check-in is a five-second interruption, so a single question is acceptable; sacrifices browsability — someone who only wants to see yesterday takes one extra step, and there is no dashboard to admire.
- Anti-goal(s): never a chart without a sentence (≤ 1 chart per screen); at most 1 question per screen; the week sentence ≤ 14 words and ≤ 3 lines at the largest Dynamic Type; at most 2 type families; at most 1 accent colour per view; no numeral without a label on any target.
- Personality levers: density sparse · geometry precise-to-soft (inputs precise, cards soft) · contrast quiet, with one heightened moment (the sentence) · typography expressive in exactly two roles · imagery functional, admitted only in the evening empty state · whitespace spacious · layering flat with tonal grouping · motion restrained with one weekly beat.
- Fits best: PER-01 (the sofa moment is answered by the sentence) and PER-02 (the check-in fits between meetings; the sentence is what he brings to therapy). Serves best: F-01, F-03 (its whole point), F-05, F-10 (the export is the sentence set). Serves worst: F-04 (history is a stack of pages, not a chart wall) and F-06 (a sentence does not miniaturise; see section 7).
- On other targets: Widget — the today reading in one line plus a one-tap log control, and the sentence's declared short form, never a truncation of the long one; Apple Watch — the check-in (three answers, one question) plus a complication that shows whether today has an entry; Extension:intents — answers with the sentence or the today reading, and logs one answer.
- Risk: with little data the sentence layer does not exist yet, and the product must own that state rather than fill it with onboarding promotion.

### Identity Statement

With the logo hidden, the app is recognisable as a white page that says one thing a week about you, and asks one thing a day. Where the competition shows colour-coded grids and metric rows, this app shows a serif sentence with a count underneath, and one question at a time on a plain ground.

1. Visual signature: white page ground; one serif used in exactly two roles (the weekly sentence and the daily question) while everything else stays in neutral system type; one warm tint that marks today and nothing else.
2. Interaction signature: the sentence assembles once a week and the check-in is a single answer — the whole loop is one sentence in, one question out.
3. Structural signature: a one-line today strip (today's mark, today's energy, the day's driver when known) that stays with the user while they move from the sentence to a day page to the entries.

### Direction brief

- Direction: Sentence first, day as page — the app says one thing a week about what moves your mood, and asks one thing a day.
- Signatures: visual — white page, one serif in two roles, one warm tint for today · interaction — one answer check-in, one weekly sentence that expands to drivers then entries · structural — a persistent one-line today strip.
- Principles: DD-01 spacing before containers · DD-02 one accent, on the commit only · DD-03 the question is the interface · DD-04 the sentence is the product (≤14 words) · DD-05 words before chrome · DD-06 one reading per view · DD-07 no guilt mechanics · DD-08 surfaces only with a reason.
- Anti-goals: no chart without a sentence · ≤1 question per screen · ≤2 type families · ≤1 accent per view · no numeral without a label (any target) · no gradient anywhere · mood never carried by colour alone.
- Motifs: the serif sentence · the today tint · hairline only at input boundaries · dot row for the week · page-shaped day · one weekly reveal.
- Tokens: color.surface.page, color.surface.today, color.text.primary/secondary, color.accent.commit, color.mark.mood, color.status.error/pending · type.display/sentence/title/body/caption · space.step · shape.control/container · border.input/state · material.tonal/overlay · elevation.flat/floating · imagery.empty/mood-mark · motion.feedback/transition/reveal · haptic.select/success · icon.system · plus watch.*, widget.*, extension.* in section 7.

### Directions archive

| Direction | Why rejected | Why the winner wins |
|---|---|---|
| A · The daily page | The pager was the whole navigation and hairline geometry was the only grouping; the stress test found the rough-day path gesture-only (blocker), no visible day control, and the least portable geometry for tinted widgets and the largest Dynamic Type | Its day page survives as the history unit inside the winner, where the sentence stays the spine and the day gesture is only a shortcut |
| B · Readings | Three readings across four targets doubles the product per surface; the dial becomes a second mood vocabulary beside words-and-shapes; the stress test warned it collapses into a dashboard plus a form, repeating the competitor weaknesses | Its today reading and week-dot row survive at the top of Home, without the tab structure and without the dial |

## 3. Design principles

### DD-01 · Spacing before containers
Trace: PER-01, NFR-04
informed-by: references/visual-research/b3-direction-light-ground/ANALYSIS.md#Group-A
Status: active

**Arbitration:** When a grouping could be expressed by a container or by spacing, spacing wins; a container needs a named reason from the surface levels.

- Do: separate the day page's sections with `space.l`, and mark today with `material.tonal` instead of a card edge.
- Don't: wrap the check-in in a card, or hold three equally important blocks in three bordered cards. (An anti-goal from the chosen direction.)

### DD-02 · One accent, one meaning
Trace: PER-02, MKT-08
informed-by: references/visual-research/b2-direction-warm-ritual/ANALYSIS.md#Group-C
Status: active

**Arbitration:** When two elements compete for attention in one view, only the commit action may carry the accent.

- Do: the mood shapes are neutral until the user commits; the accent appears on "Save" and on the today tint.
- Don't: accent on a selected mood shape and on the save control in the same view, and never an accent used as decoration on the paywall (billing trust is an open complaint, MKT-08).

### DD-03 · The question is the interface
Trace: PER-01, PER-02
informed-by: references/visual-research/b3-direction-light-ground/ANALYSIS.md#Group-C
Status: active

**Arbitration:** When a screen could show both the question and the data that will result from it, the question wins and the data moves to the next view.

- Do: the evening check-in is one question — "how did today feel?" — with one answer; the tags appear after the answer, never before it.
- Don't: a form with mood, energy, tags, note and a sleep field on one screen (the failure the competitor reviews describe, MKT-01).

### DD-04 · The sentence is the product
Trace: PER-02, MKT-02
informed-by: references/visual-research/b2-direction-warm-ritual/ANALYSIS.md#Group-B
Status: active

**Arbitration:** When a chart and a sentence could carry the same finding, the sentence wins and the chart becomes optional disclosure behind it.

- Do: the weekly insight is a sentence with the count behind it ("your best days were the 4 days you logged sleep over 7h"), and it stays ≤ 14 words.
- Don't: a line chart with a caption, or a sentence longer than three lines at the largest Dynamic Type.

### DD-05 · Words before chrome
Trace: PER-01, MKT-07
informed-by: references/visual-research/b2-direction-warm-ritual/ANALYSIS.md#Group-C
Status: active

**Arbitration:** When a state could be shown as a labelled word or as an icon, the labelled word wins.

- Do: every mood option carries one plain-language line so a user who cannot name the feeling still finds their word (MKT-07), and the day page lists values as labelled rows.
- Don't: an emoji grid with no words, or an icon-only toolbar as the way into history.

### DD-06 · One reading per view
Trace: PER-02, MKT-05
informed-by: references/visual-research/b3-direction-light-ground/ANALYSIS.md#Group-B
Status: active

**Arbitration:** When two metrics could share a view, the one that answers that view's question wins and the other moves to the next view.

- Do: Home leads with today's mark and energy; the week appears as a dot row; the trend line lives in history.
- Don't: a metric grid, a monthly average, or a calendar heatmap used as a summary (the aggregated shapes the study participants rejected, MKT-05).

### DD-07 · No guilt mechanics
Trace: PER-01, MKT-06
Status: active

**Arbitration:** When continuity could be shown as a counter or as a record, the record wins.

- Do: show "8 of the last 10 days have an entry"; a day with no entry is simply not there.
- Don't: a streak that breaks, a red missed-day state, or a required note on a low entry (users avoid recording bad moods, MKT-06).

### DD-08 · Surfaces only with a reason
Trace: NFR-04, NFR-05
informed-by: references/visual-research/b3-direction-light-ground/ANALYSIS.md#Group-A
Status: active

**Arbitration:** When a section could be grouped by tone or by a bordered card, tone wins; a border is allowed only for an input boundary, a selection or a state.

- Do: the insight card and the today strip use `material.tonal`; hairline borders appear only around inputs and the selected day.
- Don't: three stacked cards with the same radius and shadow, or a card inside a card; at most one floating layer (a sheet) is visible at a time.

## 4. Design tokens

Strategy: Adopt — Apple system styles, Dynamic Type scales and system materials as the base, plus a brand layer of exactly one accent, one warm tint family and one serif role. Every value below is proposed by the drawing agent and stays unconfirmed until the user checks it, per `01-prd` NFR-04.

### Color

### TOK-01 · color.surface.page
Trace: DD-01
Status: active

- Role: the white page ground for every screen; the default background of the whole app.
- Not for: sheets and popovers (use `material.overlay`), or the widget surface (the system owns it).
- Contrast: not applicable (ground).
- Value: drawing agent proposes per DD-01 (not confirmed).

### TOK-02 · color.surface.today
Trace: DD-01
Status: active

- Role: the single warm tint that marks today, the current day page and the today strip; the only background tint family in the app.
- Not for: section grouping, achievements, or premium content.
- Contrast: ≥ 3:1 against `color.text.primary` when text sits on it (non-text ground).
- Value: drawing agent proposes per DD-01 (not confirmed).

### TOK-03 · color.text.primary
Trace: DD-01
Status: active

- Role: headings, the sentence, the question, values and labels.
- Not for: disabled text (use the disabled state of the same token at reduced contrast) or placeholder copy.
- Contrast: ≥ 4.5:1 against `color.surface.page` and against `color.surface.today`, in light and in the derived dark appearance.
- Value: drawing agent proposes per DD-01 (not confirmed).

### TOK-04 · color.text.secondary
Trace: DD-05
Status: active

- Role: the one-line description under a mood word, supporting labels, counts behind a sentence.
- Not for: the primary value of any reading.
- Contrast: ≥ 4.5:1 against the surface it sits on; if a design cannot hold 4.5:1 it must promote the text to `color.text.primary` rather than lower the ratio.
- Value: drawing agent proposes per DD-05 (not confirmed).

### TOK-05 · color.accent.commit
Trace: DD-02
Status: active

- Role: the single accent, reserved for the commit action of the current screen (save a check-in, start a check-in, confirm a purchase).
- Not for: selection states, links, badges, chart marks, decorative icons, or paywall highlights.
- Contrast: ≥ 4.5:1 as text and ≥ 3:1 as a filled control against `color.surface.page`; must also hold inside `material.overlay`.
- Value: drawing agent proposes per DD-02 (not confirmed).

### TOK-06 · color.mark.mood
Trace: DD-05, DD-06
Status: active

- Role: the mood mark used in the dot row, the day page, the calendar of days and the exported summary.
- Not for: error or warning states (use `color.status.*`); a low mood is not an error.
- Contrast: ≥ 3:1 against `color.surface.page` (non-text) in light and dark.
- Value: drawing agent proposes per DD-05/DD-06 (not confirmed). One role, at most three steps of fill; a mark is never the only carrier of the state — shape and word accompany it.

### TOK-07 · color.status.error
Trace: DD-08
Status: active

- Role: an action that failed (save failed, sync failed) and its recovery affordance.
- Not for: a mood level, a missed day, or a validation hint on an optional field.
- Contrast: ≥ 4.5:1 as text, ≥ 3:1 as a border or icon.
- Value: drawing agent proposes per DD-08 (not confirmed).

### TOK-08 · color.status.pending
Trace: DD-08
Status: active

- Role: an entry written on the device and not yet synced, shown in the today strip and on the day page.
- Not for: loaders on content the user has not requested yet.
- Contrast: ≥ 3:1 as a non-text mark.
- Value: drawing agent proposes per DD-08 (not confirmed).

### Typography

### TOK-09 · type.display
Trace: DD-06
Status: active

- Role: the one large value of a reading (today's energy or the number of days logged) and the count behind a sentence.
- Not for: headings, buttons, or a second number in the same view.
- Contrast: inherits `color.text.primary`.
- Value: a Dynamic Type style at the largest sizes, tabular figures, drawing agent proposes per DD-06 (not confirmed).

### TOK-10 · type.sentence
Trace: DD-04
Status: active

- Role: the weekly sentence and the daily question — the only two places the serif appears.
- Not for: labels, values, buttons, navigation titles, or any sentence produced per screen instead of per week.
- Contrast: inherits `color.text.primary`.
- Value: one serif family with a Dynamic Type-compatible scale; ≤ 3 lines at the largest size, drawing agent proposes per DD-04 (not confirmed).

### TOK-11 · type.title
Trace: DD-01
Status: active

- Role: screen titles and section headers.
- Not for: the sentence (that is `type.sentence`) or row values.
- Contrast: inherits `color.text.primary`.
- Value: a system title style, drawing agent proposes per DD-01 (not confirmed).

### TOK-12 · type.body
Trace: DD-05
Status: active

- Role: the labelled rows, mood words, tag names and the plain-language description under a mood option.
- Not for: values that need tabular alignment (use `type.display` figures).
- Contrast: inherits `color.text.primary` and `color.text.secondary`.
- Value: a system body style, drawing agent proposes per DD-05 (not confirmed).

### TOK-13 · type.caption
Trace: DD-05
Status: active

- Role: the count behind a sentence, the day label on a page, the source of a reading.
- Not for: any text a user must read to act (that is `type.body` or larger).
- Contrast: inherits `color.text.secondary` at ≥ 4.5:1.
- Value: a system caption style, never below the platform minimum, drawing agent proposes per DD-05 (not confirmed).

### Spacing, shape and border

### TOK-14 · space.step
Trace: DD-01
Status: active

- Role: the single spacing scale used for padding, gaps and section separation (five steps from xs to xl), with the page margin as the largest of them.
- Not for: unique values invented per screen; a new step requires a new reason and a new token.
- Value: drawing agent proposes a 4-point-based scale per DD-01 (not confirmed).

### TOK-15 · shape.control
Trace: DD-02
Status: active

- Role: the corner family of interactive controls (mood answer, chip, button).
- Not for: content containers.
- Value: drawing agent proposes one radius for the family, continuous corners, per DD-02 (not confirmed).

### TOK-16 · shape.container
Trace: DD-08
Status: active

- Role: the corner family of the insight card, the today strip and a day page's tonal block.
- Not for: controls, or a nested container inside another container.
- Value: drawing agent proposes one radius for the family, per DD-08 (not confirmed).

### TOK-17 · border.input
Trace: DD-08
Status: active

- Role: the hairline boundary of a text field or an input row, and the separation of a selected day.
- Not for: grouping sections, or decorating a card.
- Contrast: ≥ 3:1 against its ground (non-text).
- Value: drawing agent proposes a single hairline width per DD-08 (not confirmed).

### TOK-18 · border.state
Trace: DD-02, DD-08
Status: active

- Role: the boundary that marks focus, selection or a validation state on an interactive element.
- Not for: decoration; if two elements are selected in one view, one of them is a mistake (DD-02).
- Contrast: ≥ 3:1 against the surrounding surface.
- Value: drawing agent proposes per DD-02 (not confirmed).

### Material and elevation

### TOK-19 · material.tonal
Trace: DD-08
Status: active

- Role: tonal grouping — the insight card, the today strip, a day page's tonal block (surface level L1/L2).
- Not for: the page ground, and never stacked two deep.
- Value: a system tonal fill, drawing agent proposes per DD-08 (not confirmed).

### TOK-20 · material.overlay
Trace: DD-08
Status: active

- Role: the sheet surface for the check-in, the day page picker and the drivers behind a sentence (level L3).
- Not for: the check-in's own content area if it can live on the page, and never two sheets at once.
- Value: a system material with a Reduce Transparency fallback to `color.surface.page` + `border.state`; drawing agent proposes per DD-08 (not confirmed).

### TOK-21 · elevation.flat
Trace: DD-08
Status: active

- Role: the default depth for everything on the page; grouping is tonal or spatial.
- Not for: controls, which get contrast instead of depth.
- Value: no shadow, drawing agent proposes per DD-08 (not confirmed).

### TOK-22 · elevation.floating
Trace: DD-08
Status: active

- Role: exactly one floating layer at a time (a presented sheet).
- Not for: cards, banners or buttons in the scroll view.
- Value: system sheet elevation; drawing agent proposes per DD-08 (not confirmed).

### Imagery

### TOK-23 · imagery.empty
Trace: DD-04
Status: active

- Role: the single illustration admitted in the app — the evening empty state before the first check-in, and the pre-sentence state.
- Not for: data screens, success states after a save, or the paywall.
- Value: one flat illustration, one per flow, drawing agent proposes per DD-04 (not confirmed).

### TOK-24 · imagery.mood-mark
Trace: DD-05, DD-06
Status: active

- Role: the shape family that carries mood beside the word (circle, half, square, chevron…), used in the dot row, the day page, the calendar and the export.
- Not for: status, priority, or any meaning other than mood level; never used without its word outside a dense month grid.
- Value: shapes chosen by the drawing agent per DD-05 (not confirmed); at most four levels.

### Motion and haptics

### TOK-25 · motion.feedback
Trace: DD-03
Status: active

- Role: the acknowledgement of one answer (the mood mark filling, the row selecting) in ≤ 200 ms.
- Not for: data refresh, sync completion or list scrolling.
- Value: a short spring, drawing agent proposes per DD-03 (not confirmed).
- Reduce Motion variant: opacity change only, no scale.

### TOK-26 · motion.transition
Trace: DD-08
Status: active

- Role: moving between the sentence, a day page and the entries, and presenting the check-in sheet, in ≤ 300 ms.
- Not for: the weekly reveal (that is `motion.reveal`), or any decorative movement.
- Value: a system transition, drawing agent proposes per DD-08 (not confirmed).
- Reduce Motion variant: a cross-fade with no directional slide.

### TOK-27 · motion.reveal
Trace: DD-04
Status: active

- Role: the one expressive beat of the app — the weekly sentence assembling when a new result arrives, at most once per week.
- Not for: any other arrival of content (a check-in save is feedback, not a reveal).
- Value: a single ≤ 600 ms choreography, drawing agent proposes per DD-04 (not confirmed).
- Reduce Motion variant: the sentence cross-fades in place with no assembly.

### TOK-28 · haptic.select
Trace: DD-03
Status: active

- Role: the light feedback on choosing one answer, and on stepper detents for the day.
- Not for: every scroll, or the save confirmation (use `haptic.success`).
- Value: the system selection feedback.

### TOK-29 · haptic.success
Trace: DD-02
Status: active

- Role: the confirmation that a check-in is saved.
- Not for: a second confirmation on the same action, or a "celebration" for a first entry.
- Value: the system success feedback.

### Icons

### TOK-30 · icon.system
Trace: DD-05
Status: active

- Role: SF Symbols at a single weight; filled only for a selected state; icons never carry meaning on their own.
- Not for: mood levels (that is `imagery.mood-mark`), decorative illustration, or a toolbar that replaces labelled navigation.
- Value: symbol names chosen by the drawing agent per DD-05 (not confirmed).

### State token matrix

| Role | Rest | Pressed | Focus | Disabled | Loading |
|---|---|---|---|---|---|
| `color.accent.commit` light | TOK-05 | TOK-05 + `motion.feedback` | TOK-18 ring | TOK-05 at reduced contrast + a visible label | TOK-05 with a label kept beside the progress |
| `color.accent.commit` dark | TOK-05 | TOK-05 + `motion.feedback` | TOK-18 ring | TOK-05 at reduced contrast + a visible label | TOK-05 with a label kept beside the progress |
| `color.mark.mood` light | TOK-06 | TOK-06 + `haptic.select` | TOK-18 ring | TOK-06 at reduced contrast | TOK-08 pending mark |
| `color.mark.mood` dark | TOK-06 | TOK-06 + `haptic.select` | TOK-18 ring | TOK-06 at reduced contrast | TOK-08 pending mark |
| `material.tonal` light/dark | TOK-19 | TOK-19 | TOK-18 ring when tappable | TOK-19 with `color.text.secondary` only | TOK-19 with a skeleton bar at the same height |
| `material.overlay` light/dark | TOK-20 | not applicable (a presentational surface) | focus moves into the sheet | not applicable | TOK-20 with the content area at final height |

Disabled is never expressed by colour alone: a disabled control keeps its label and changes its state explicitly.

## 5. Motion and feedback

- When things move: one answer being acknowledged (`motion.feedback`), a view or sheet change (`motion.transition`), and the weekly sentence arriving (`motion.reveal`, at most once a week).
- When things stay still: data refresh, sync, scrolling, list reordering, and the appearance of a new day page — nothing animates on its own, and nothing pulses to attract attention.
- Motion kinds: `motion.feedback` (≤ 200 ms spring), `motion.transition` (≤ 300 ms), `motion.reveal` (≤ 600 ms, once a week).
- Haptics per action: `haptic.select` when an answer is chosen or a day detent is passed; `haptic.success` when a check-in is saved; the system warning haptic when a save fails, paired with `color.status.error` and a retry.
- With Reduce Motion on: feedback becomes opacity, transitions become cross-fades, and the reveal becomes an in-place cross-fade; no directional slide and no assembly anywhere.
- With Reduce Transparency on: `material.overlay` and `material.tonal` fall back to a solid surface with `border.state`; the today tint stays, since it carries meaning rather than effect.
- No motion is used to disguise latency: a slow read shows the skeleton at final height, and a slow computation says what it is doing in words.

## 6. Accessibility

- Contrast: text ≥ 4.5:1 and large text ≥ 3:1; non-text (marks, borders, focus rings, chart strokes) ≥ 3:1 — checked in the light appearance, in the derived dark appearance, and with Increase Contrast on.
- Touch targets: ≥ 44 × 44 pt; a mood answer is ≥ 56 pt in both dimensions, and adjacent answers are separated by at least `space.s` so a mis-tap cannot select a neighbouring mood.
- Dynamic Type: supported to the largest accessibility size. At AX3 and above the mood answers stack vertically, the weekly sentence wraps to at most three lines, the today strip collapses to a single line, and a day page scrolls while the day stepper stays visible.
- Reduce Motion: as in section 5 (no directional transitions, no assembly). Reduce Transparency: solid fallbacks for both materials.
- Colour is never the only carrier of meaning: every mood state is a word plus a shape (`imagery.mood-mark`), a pending entry is a mark plus text, an error is a border plus a sentence.
- VoiceOver: each mood answer reads label, value and hint; the weekly sentence is one element that reads the sentence and then the count behind it; the dot row announces the range ("this week, 5 of 7 days logged") instead of reading seven marks one by one; focus returns to the check-in control when a sheet closes.
- Increase Contrast and Bold Text must not break the intended hierarchy: the accent stays on the commit action only, and no element gains a second accent under these settings.

## 7. Platform targets

### Widget — Home Screen, Lock Screen, Live Activity

- DDs that apply: DD-02, DD-03, DD-05, DD-06, DD-07.
- DDs overridden: DD-01 — the system owns the widget surface and a photo wallpaper sits behind it, so the widget cannot carry the white page ground; legibility comes from system vibrancy, a fixed content order and the app's own type scale rather than from a white field. DD-08 — tonal grouping is unavailable in the tinted and accented renderings, so the widget separates content by spacing and weight only. DD-04 — a sentence does not fit: the widget shows the declared short form or the check-in control, never a truncated long sentence.
- Content order is fixed so the widget reads the same on every wallpaper: today's mark (shape plus word), then either "add today" or today's energy, then the maker mark.
- Tapping always deep-links to the surface the user was looking at: today's mark opens the day page; the check-in control starts the check-in question, not the app's home.

### TOK-31 · widget.color.vibrant
Trace: DD-08
Status: active

- Role: the mark and text colours that must survive tinted (monochrome) and accented renderings and sit on any wallpaper.
- Not for: expressing mood level by hue alone — the shape carries the level in every rendering.
- Value: drawing agent proposes per DD-08 (not confirmed).

### TOK-32 · widget.type.glance
Trace: DD-06
Status: active

- Role: the widget's own type scale (at or above the platform minimum) with at most two sizes per family.
- Not for: the app's `type.sentence`; a widget never shows the sentence.
- Value: drawing agent proposes per DD-06 (not confirmed).

### Apple Watch (premium)

- DDs that apply: DD-02, DD-03, DD-05, DD-07.
- DDs overridden: DD-01, DD-04, DD-06 — the wrist has room for one idea and no sentence, so the watch is the check-in surface and a state complication, not a reading surface: the complication answers "does today have an entry" and the check-in asks its one question with the crown or touch (never the crown alone). DD-08 — tonal grouping is replaced by the system's dimmed Always-On treatment, which keeps the primary content and drops the secondary.
- The watch check-in covers mood, energy and existing tags only, works standalone, and syncs later (`01-prd` NFR-09).

### TOK-33 · watch.type.answer
Trace: DD-03
Status: active

- Role: the type scale for a single answer on the wrist, sized for a glance at arm's length; at most three words per label.
- Not for: the sentence, a transcript of history, or a second question on the same view.
- Value: drawing agent proposes per DD-03 (not confirmed).

### TOK-34 · watch.mark.glance
Trace: DD-06
Status: active

- Role: the complication's mark and its dimmed Always-On variant, legible in every complication family the app supports and in tinted watch faces.
- Not for: a progress ring, a percentage, or any value that needs a legend.
- Contrast: ≥ 3:1 against the watch face in the full-luminance state; shape alone must still identify the state when luminance is reduced.
- Value: drawing agent proposes per DD-06 (not confirmed).

### TOK-35 · watch.haptic.confirm
Trace: DD-03
Status: active

- Role: the wrist confirmation that an answer was saved, distinct from the system's alert haptics.
- Not for: every crown detent or scroll.
- Value: the system success haptic on watchOS.

### App extension — intents (Siri, Shortcuts, Control Center)

- DDs that apply: DD-03, DD-05, DD-07.
- DDs overridden: DD-01, DD-02, DD-08 — the host owns the chrome and the control surface, so the extension shows no ground, no accent of its own and no tonal grouping; it returns a line of text or performs one logged answer.
- The intent set is fixed: log a mood, log an energy level, and answer with the short form of this week's sentence. It never browses history and never opens the app to finish an answer (`01-prd` NFR-08).

### TOK-36 · extension.answer.text
Trace: DD-05
Status: active

- Role: the string returned to Siri, a Shortcut or the Control Center control — a labelled value, never a bare number, and never the whole sentence if the host truncates.
- Not for: prompts, marketing copy, or anything longer than the host's display budget for the declared intent.
- Value: drawing agent proposes per DD-05 (not confirmed).

### TOK-37 · extension.intent.answer
Trace: DD-03
Status: active

- Role: the fixed intent vocabulary (log mood, log energy, answer with the week's short form) and their confirmation strings.
- Not for: an intent that needs a second step, or an intent that requires reading the app's history.
- Value: drawing agent proposes per DD-03 (not confirmed).

## Open questions

- The day page keeps a horizontal day gesture as a shortcut and a visible day stepper as the primary control; `ios-wireframe` decides the exact stepper shape and where it sits at the largest Dynamic Type.
- The accent hue and the warm today tint are still unconfirmed values: the drawing agent proposes both, and the user confirms them before the wireframes name a colour.
- Whether the Lock Screen widget records a mood directly (an App Intent in place) or deep-links into the check-in — this depends on the widget intent budget, and it changes `01-prd` F-06 only in effort, not in scope.
- If the pre-sentence state proves to be more than two weeks for a slow logger, may `ios-screens` give it a dedicated surface rather than a state of Home?

## Self-check

- ✅ Visual research ran first: ≥ 1 finished batch (KEEP rows + GROUPING verdict) is cited with `informed-by:`
- ✅ ≥ 3 structurally different directions were proposed, each with a structural bet, ≥ 1 quantified anti-goal and a research cite
- ✅ The user chose the direction (recorded with their reason); losers are in the archive; only the winner's card remains
- ✅ The Identity Statement has three signatures (visual, interaction, structural)
- ✅ The Direction brief lists the direction, signatures, every DD with its arbitration sentence, the anti-goals, motifs and TOK names
- ✅ Visual positioning cites MKT / competitor weaknesses, or is marked `Assumption:` when market is skipped
- ✅ Every `DD` has `Trace:`, an arbitration sentence, Do and Don't; one covers surfaces and depth
- ✅ Every `TOK` has a `Trace:` to a DD and a semantic name; strategy recorded; state token matrix present
- ✅ No concrete value the user has not confirmed
- ✅ Accessibility states numbers: 4.5:1 / 3:1 contrast in light and dark, 44 pt targets, Dynamic Type range, Reduce Motion and Reduce Transparency
- ✅ No specific screen is described
- ✅ No vague words without evidence
- ✅ (optional targets only) Each optional target has a subsection stating which DDs apply or are overridden
- ✅ (optional targets only) Every target-specific `TOK` traces a DD; watch/widget tokens cover small-size legibility and tinted/accented rendering

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
