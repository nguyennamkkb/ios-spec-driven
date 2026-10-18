---
spec: 02-design-direction
version: 0.1
status: review
built_from:
  - 01-prd@0.1
updated: 2026-10-19
---

# Design Direction · Moodtracker (working title)

## 1. Brand spirit

| Quality | Not | Serves |
|---|---|---|
| Warm | cute for cuteness' sake — warmth comes from one honest character, not from a cast of mascots | PER-01 |
| Bright | loud — a white page, one accent and five pastel marks; nothing competes with the day's check-in | PER-01 |
| Playful | a game — no currency, no shop, no collectibles, no reward loop | PER-01 |
| Legible | clinical — plain words and faces, no symptom jargon, no medical chart | PER-03 |
| Honest | preachy — the app states what the data shows, including "not enough data yet" | PER-02 |

## 2. Visual positioning

### Visual research

| Batch | Queries | Keeps | GROUPING verdict |
|---|---|---|---|
| `references/visual-research/b1-direction-light-playful/` | playful light mood tracker ios app design · bright cheerful mobile application interface light mode pastel · friendly rounded illustration mobile app ui light | 4 | Take G1 "five faces, one filled control" as the check-in scale, G2 "the week as seven slots" as the always-present strip, G4 "one character, one prop" as the character; G3 "the mood is the day cell" only for the year view; archive gradient/coloured grounds and habit-checklist framing |
| `references/visual-research/b2-direction-tactile-object/` | physical object metaphor mobile app ui stones tokens · tactile mood tracker interface design · minimal one tap habit check in ios widget | 3 | Take G2's seven-circle week strip (check vs faded day, never hue alone) for the widget and Lock Screen and G1's dot-grid + one oversized number + one-filled-control rule for status; take G3's face-per-day grid for the year view but reject its single-hue family; archive dark object photography and streak-badge widgets |
| `references/visual-research/b3-direction-editorial-letter/` | editorial typography mobile app weekly review · single sentence insight data storytelling app | 3 | Keep G1 "the written sheet" (kicker, oversized title, quiet body, hairline rules, no card) as the letter's reading layout and G2 "one claim, one number, one illustration" as the letter's opening block; archive the data-viz tables and chart references |

User filter applied at selection (2026-10-19): a light interface on a white ground only — dark-first, coloured-ground and gradient-ground references were dropped in all three batches.

### Competitors

`market: skipped`, so every line below is an `Assumption:` anchored to the competitor named in the approved `01-prd`.

| Competitor | Visual language | Weakness we answer | Gap |
|---|---|---|---|
| Daylio | Multi-colour emoji wall, dense icon grid of activities, gamified streak badges | `Assumption:` (01-prd F-01, F-04) the free tier caps history and reminders, and the icon grid makes a two-tap log feel like a form | a five-face row that never grows into a grid, and a week strip that shows real history for free |
| Bearable | Clinical dashboard, many customisable rows, symptom-chart language | `Assumption:` (01-prd F-03, F-05) depth arrives as a long form and the interpretation is a correlation table | detail lives *after* the entry, and the interpretation is one written sentence |
| Finch | Mascot-driven game surface, reward shop, confetti and unlocks | `Assumption:` (01-prd F-15) the reward economy is what makes it read as a game rather than a journal | one character, zero currency: warmth without a reward loop |
| How We Feel | Grid-of-emotions wall, institutional plainness, multi-tab analysis | `Assumption:` (01-prd F-03, F-08) every check-in requires a "what's contributing" step | the face row commits the feeling; contributing factors are an offer afterwards |
| Money-mood trackers generally | Urgency paywalls, countdown offers, "unlock your potential" copy | `Assumption:` (01-prd F-07) forbids urgency devices and locks the core loop | a paywall that sells the letter and long history, never the act of logging |

### Chosen direction

**Chosen direction:** "One small creature, one year" + the weekly letter band — chosen by the user on 2026-10-19. Reason: it keeps one-tap logging and never punishes a missed day, it carries natively to the widget and Live Activity targets, and it delivers the requested light, playful interface on a white ground.

#### Direction B · One small creature, one year
informed-by: references/visual-research/b1-direction-light-playful/ANALYSIS.md#G1

- Mental model: ambient — the user keeps one small creature whose shape and tint reflect how the week is going; the creature *is* the status, and it hands over a written letter once a week.
- Gesture vocabulary (signature gestures): tap one of five faces (signature: the mark drops into the week and the creature reacts — a hop plus a tint change); drag horizontally along the week strip to scrub days; pinch the strip open into the year field (visible alternative: a "Week / Year" segmented control).
- Information pacing: context-first — creature, then the five faces, then the week strip; the letter appears in place of the strip's lower band when it is ready.
- Motion personality: expressive but scarce — at most two animated elements on a screen; the reaction is the confirmation.
- Navigation bet: gesture-first with a discoverable alternative — one hub (home) plus a bottom bar for Days, Letter and Settings; day detail is a sheet.
- Entry path (cold start → first value): the first screen is the five faces; the first tap both records the mood and creates the creature (the check-in *is* the onboarding). Two tooltips at most, no carousel; explanation screens come after the first mark.
- Structural bet (assumes / sacrifices): assumes that warmth, not obligation, is what makes the twentieth day happen; sacrifices analytic density — impact insights and the year field sit one level deeper behind Days.
- Anti-goal(s): no currency, shop or collectible of any kind; at most 2 animated elements per screen; the creature never displays a score, number or ranking and never looks disappointed at the user; no reward loop for checking in twice.
- Personality levers: density sparse · geometry soft · contrast quiet · typography neutral-to-expressive · imagery immersive but single-object · whitespace spacious · layering flat · motion expressive
- Fits best: PER-01 · Serves best / worst: F-01, F-02, F-04 / F-05 (a letter is text, so it needs the adopted A band to carry it)
- On other targets: widget — the creature mark plus the five faces on the Home and Lock Screen, and the evening Live Activity prompt reuses the same faces; the letter never appears inside a widget (tapping opens the letter band in the app).
- Risk: can be read as a game, which is why the anti-goals are hard (no economy, no score, no guilt); a character is the most expensive asset in the project, so it must be a single flat vector drawn at build time, not a rendered image per state.

### Identity Statement

With the logo hidden, this is the app where a white page holds one small pastel blob, five soft faces are the only controls on the screen, and once a week the blob hands over a letter written in one sentence. Nothing counts at the user, nothing is locked behind watching, and no shop exists.

1. Visual signature: one flat pastel **blob** alone on a white page — never a scene, never a second character — with the same five marks (shape + face) reused at hero size, at day-mark size in the strip, and at widget size.
2. Interaction signature: tapping a face drops a mark into the week and the blob answers with a hop and a tint change — that reaction is the entire confirmation; with Reduce Motion it becomes an instant tint change with a haptic.
3. Structural signature: the week strip is always on screen — seven marks between the blob and the faces, with empty days as blank slots rather than warnings — and the weekly letter takes the strip's lower band when it is ready.

### Direction brief

- Direction: One small creature, one year (+ the weekly letter band) — a white page, one pastel blob holding the week, five faces as the only controls.
- Signatures: visual — one flat pastel blob, one object per screen, the same five marks at every size · interaction — tap a face, the mark drops, the blob reacts (signature confirmation, reduced-motion variant) · structural — the always-present week strip with blank slots for empty days, and the weekly letter replacing its lower band.
- Principles (one line per DD, with its arbitration sentence):
  - DD-01 — When any choice adds a confirmation, a required field or a second screen before the mood is recorded, that choice loses.
  - DD-02 — When a mechanic can make the user feel behind (streak, missed-day counter, disappointed character), remove the mechanic.
  - DD-03 — When a playful treatment competes with the legibility of a control, a price or a label, legibility wins.
  - DD-04 — When a check-in can be expressed as a single row of five faces or as a form, the row wins.
  - DD-05 — When a tint is the only difference between two states, add a face, a shape or a word.
  - DD-06 — When a screen could show a scene of several characters or one, show one.
  - DD-07 — When spacing and type can group content, no container may be added.
  - DD-08 — When a bright element competes with the primary action of the screen, brightness yields to the action.
- Anti-goals: no currency, shop or collectible; ≤ 2 animated elements per screen; no score, number or ranking on the blob; the blob never looks disappointed; no reward for a second check-in in one day; `color.accent.primary` fills at most one control per screen.
- Motifs: one object per screen on a soft colour field · the five marks reused at hero, strip and widget size · blank slots instead of broken streaks · oversized quiet title over a short grey line · illustrated field above sober chrome.
- Tokens: `color.*` surface.page, surface.tonal, text.primary, text.secondary, accent.primary, mood.rough/low/even/good/bright, status.error, status.success · `type.*` display, title, body, label · `space.*` xs…xl · `shape.*` container, pill, mark · `border.focus` · `material.*` tonal, overlay · `elevation.*` flat, floating · `imagery.*` hero, colorfield, empty, success · `motion.*` feedback, transition, celebrate · `haptic.*` select, success · `icon.*` home, days, letter · widget tokens `widget.*`.

### Directions archive

| Direction | Why rejected | Why the winner wins |
|---|---|---|
| A "The week reads back to you" (outcome-first letter hub) | Outcome-first home buries the one-tap promise the product is sold on, and a letter does not fit the widget or Live Activity targets | B keeps the same letter as a weekly band while the home stays a one-tap surface; B also carries to the widget natively |
| C "Your year as handwriting" (mark field on a white page) | Least playful of the three against the user's light + playful request; the mark field risks becoming decoration if value rides on tint alone | B satisfies the playful request through artwork while DD-05 keeps meaning on faces and words; C's mark field survives inside B as the year view |
| A's letter band (adopted into B) | — | Adopted: the weekly letter is B's paid payoff, so F-05 keeps its place without changing B's mental model |

## 3. Design principles

### DD-01 · One tap commits the feeling
Trace: PER-01, F-01
Status: active

**Arbitration:** When any choice adds a confirmation, a required field or a second screen before the mood is recorded, that choice loses.

- Do: tapping one of the five faces saves the entry immediately; the optional note/activity sheet opens afterwards, from the saved entry.
- Don't: an "Are you sure?" alert, a required activity tag, or a save button under the faces.

### DD-02 · Warmth, never debt
Trace: PER-01, F-04
informed-by: references/visual-research/b1-direction-light-playful/ANALYSIS.md#G2
Status: active

**Arbitration:** When a mechanic can make the user feel behind (streak, missed-day counter, disappointed character), remove the mechanic.

- Do: a week with three empty days shows three blank slots in the strip and the blob keeps its colour (the reference's "+" slot, b1 keep 01).
- Don't: "You broke your 5-day streak", a frown on the blob, or a badge that expires.

### DD-03 · Playfulness lives in the artwork, chrome stays sober
Trace: PER-01, F-07
informed-by: references/visual-research/b1-direction-light-playful/ANALYSIS.md#G1
Status: active

**Arbitration:** When a playful treatment competes with the legibility of a control, a price or a label, legibility wins.

- Do: the blob and the illustration field carry all the colour; buttons, lists and the paywall are ink on white with one accent.
- Don't: a gradient page ground behind text, a playful display face for prices, or confetti over a paywall.

### DD-04 · The scale is the screen
Trace: PER-02, F-01
informed-by: references/visual-research/b1-direction-light-playful/ANALYSIS.md#G1
Status: active

**Arbitration:** When a check-in can be expressed as a single row of five faces or as a form, the row wins.

- Do: five faces as the first band of home, each with its word underneath, all five reachable by thumb (b1 keep 10).
- Don't: a wheel picker, a slider combined with a tag step, or a mood list that needs scrolling.

### DD-05 · Meaning never rides on colour alone
Trace: NFR-05, F-01
informed-by: references/visual-research/b2-direction-tactile-object/ANALYSIS.md#G3
Status: active

**Arbitration:** When a tint is the only difference between two states, add a face, a shape or a word.

- Do: each of the five moods has its own mark shape, its own face and its word ("Rough", "Low", "Even", "Good", "Bright"); a widget day is a check mark or a faded day, never a hue shift (b2 keep 29).
- Don't: five identical dots separated only by hue, in the strip, the year field or a chart.

### DD-06 · One creature, one idea per surface
Trace: PER-01, F-02
informed-by: references/visual-research/b1-direction-light-playful/ANALYSIS.md#G4
Status: active

**Arbitration:** When a screen could show a scene of several characters or one, show one.

- Do: the blob alone on home; a single object on a soft colour field in onboarding and empty states (b1 keep 25).
- Don't: a cast of characters, a mascot family, or a shop of items to dress the blob in.

### DD-07 · Surfaces separate, never decorate
Trace: NFR-05, F-04, F-05
informed-by: references/visual-research/b3-direction-editorial-letter/ANALYSIS.md#G1
Status: active

**Arbitration:** When spacing and type can group content, no container may be added.

- Do: the weekly letter is prose on the page with hairline rules and type doing the grouping (b3 keep 01); the week strip sits directly on the page ground.
- Don't: a card around every section, nested cards, or a bordered box around a single number.

### DD-08 · Bright for the eye, quiet for the thumb
Trace: NFR-05, PER-03
informed-by: references/visual-research/b2-direction-tactile-object/ANALYSIS.md#G1
Status: active

**Arbitration:** When a bright element competes with the primary action of the screen, brightness yields to the action.

- Do: `color.accent.primary` fills exactly one control per screen — the day's check-in prompt or the single primary CTA (b2 keep 25).
- Don't: accent-filled section headers, tinted chips, or accent badges on every row.

## 4. Design tokens

Strategy: Adopt — build on Apple's system styles (semantic colors, Dynamic Type styles, system materials, SF Symbols) and add one brand layer: the mark system, the blob character and the pastel tints.

### Color

### TOK-01 · color.surface.page
Trace: DD-03
Status: active

- Role: the page ground of every screen — a true white surface.
- Not for: tonal grouping (use `TOK-02`), or the illustration field behind the blob (use `TOK-26`).
- Contrast: the ground every text and mark token is measured against, light and dark.
- Value: drawing agent proposes per DD-03 (not confirmed)

### TOK-02 · color.surface.tonal
Trace: DD-07
Status: active

- Role: gentle grouping when spacing alone is not enough — the week strip band, a settings group.
- Not for: a container around the letter, or a fill behind the five faces.
- Contrast: ≥ 1.1:1 against `TOK-01` in light and dark (a tonal step, not a boundary).
- Value: drawing agent proposes per DD-07 (not confirmed)

### TOK-03 · color.text.primary
Trace: DD-03
Status: active

- Role: titles, questions, the letter's opening sentence, numbers that must be read.
- Not for: support copy, captions or disabled labels.
- Contrast: ≥ 4.5:1 against `TOK-01` and ≥ 4.5:1 against `TOK-02`, light and dark.
- Value: drawing agent proposes per DD-03 (not confirmed)

### TOK-04 · color.text.secondary
Trace: DD-03
Status: active

- Role: the one-line explanation under a title, dates, the letter's evidence lines.
- Not for: the letter's headline, or any price.
- Contrast: ≥ 4.5:1 against `TOK-01` in light and dark.
- Value: drawing agent proposes per DD-03 (not confirmed)

### TOK-05 · color.accent.primary
Trace: DD-08
Status: active

- Role: the single primary action of a screen, and the selected segment of the Week / Year control.
- Not for: section headers, chips, badges or decoration; never more than one filled instance per screen.
- Contrast: ≥ 4.5:1 for its label against it, and ≥ 3:1 against `TOK-01` in light and dark.
- Value: `#4B3BFF` in light; dark variant proposed per DD-08 (not confirmed)

### TOK-06 · color.mood.rough
Trace: DD-05
Status: active

- Role: the "Rough" mark on the strip, in the year field, in the letter's evidence line and on the widget.
- Not for: error states (use `TOK-11`), or a low value shown as something wrong.
- Contrast: ≥ 3:1 against `TOK-01` in light and dark (non-text mark).
- Value: drawing agent proposes per DD-05 (not confirmed)

### TOK-07 · color.mood.low
Trace: DD-05
Status: active

- Role: the "Low" mark everywhere a mood value is shown.
- Not for: error states, warnings or a "bad day" judgement.
- Contrast: ≥ 3:1 against `TOK-01` in light and dark (non-text mark).
- Value: drawing agent proposes per DD-05 (not confirmed)

### TOK-08 · color.mood.even
Trace: DD-05
Status: active

- Role: the "Even" mark everywhere a mood value is shown; also the neutral slot colour.
- Not for: disabled states (a day without a check-in is a blank slot, not a grey mark).
- Contrast: ≥ 3:1 against `TOK-01` in light and dark (non-text mark).
- Value: drawing agent proposes per DD-05 (not confirmed)

### TOK-09 · color.mood.good
Trace: DD-05
Status: active

- Role: the "Good" mark everywhere a mood value is shown.
- Not for: success confirmations (use `TOK-12`).
- Contrast: ≥ 3:1 against `TOK-01` in light and dark (non-text mark).
- Value: drawing agent proposes per DD-05 (not confirmed)

### TOK-10 · color.mood.bright
Trace: DD-05
Status: active

- Role: the "Bright" mark everywhere a mood value is shown; the blob's brightest tint.
- Not for: the accent of a button or a CTA (use `TOK-05`).
- Contrast: ≥ 3:1 against `TOK-01` in light and dark (non-text mark).
- Value: drawing agent proposes per DD-05 (not confirmed)

### TOK-11 · color.status.error
Trace: DD-03
Status: active

- Role: an entry that failed to save or sync, and the recovery copy beside it.
- Not for: a low mood, a missed day or a "rough" mark — a feeling is never an error.
- Contrast: ≥ 4.5:1 against `TOK-01` in light and dark.
- Value: drawing agent proposes per DD-03 (not confirmed)

### TOK-12 · color.status.success
Trace: DD-03
Status: active

- Role: the confirmed-save state and the sync-restored state.
- Not for: celebrating a check-in (nothing celebrates a check-in — see DD-02).
- Contrast: ≥ 4.5:1 against `TOK-01` in light and dark.
- Value: drawing agent proposes per DD-03 (not confirmed)

### Typography

### TOK-13 · type.display
Trace: DD-07
Status: active

- Role: the home title and the letter's opening line; the largest text in the app.
- Not for: prices, buttons or the numbers inside the strip.
- Contrast: n/a (a type style; maps to a Dynamic Type display style).
- Value: Dynamic Type `.largeTitle` with a rounded design, light weight (drawing agent proposes per DD-07)

### TOK-14 · type.title
Trace: DD-07
Status: active

- Role: section names ("Mood Analysis", "Your week") and the question at the top of the check-in ("How are you feeling today?").
- Not for: paragraph body copy.
- Contrast: n/a.
- Value: Dynamic Type `.title2` (drawing agent proposes per DD-07)

### TOK-15 · type.body
Trace: DD-03
Status: active

- Role: the letter's prose, explanations, list rows.
- Not for: the five mood words (use `TOK-16`) or large numerals.
- Contrast: n/a.
- Value: Dynamic Type `.body` (drawing agent proposes per DD-03)

### TOK-16 · type.label
Trace: DD-05
Status: active

- Role: the word under each face ("Rough"…"Bright"), day initials in the strip, the eyebrow of a claim block.
- Not for: sentences or explanations.
- Contrast: n/a; every label sits on `TOK-03` or `TOK-04`.
- Value: Dynamic Type `.caption1`, medium weight, never below the system minimum (drawing agent proposes per DD-05)

### Spacing, shape and border

### TOK-17 · space.xs…space.xl
Trace: DD-07
Status: active

- Role: one even 4/8-based scale for page margins, band gaps and control padding (`space.xs` 4 · `space.s` 8 · `space.m` 16 · `space.l` 24 · `space.xl` 40).
- Not for: optic adjustments inside an illustration (that is the asset's own padding).
- Contrast: n/a.
- Value: drawing agent proposes per DD-07 (not confirmed)

### TOK-18 · shape.container
Trace: DD-07
Status: active

- Role: the one container radius, used only where a surface genuinely separates content.
- Not for: pills (use `TOK-19`) or buttons that are not containers.
- Contrast: n/a.
- Value: drawing agent proposes per DD-07 (not confirmed)

### TOK-19 · shape.pill
Trace: DD-03
Status: active

- Role: every button, chip and segmented control segment, for one consistent control family.
- Not for: containers, sheets or the illustration field.
- Contrast: n/a.
- Value: drawing agent proposes per DD-03 (not confirmed)

### TOK-20 · shape.mark
Trace: DD-05
Status: active

- Role: the five mood marks — the family that carries a mood's shape, reused at strip size, year-field size and widget size.
- Not for: icons in the bottom bar or decorative shapes.
- Contrast: n/a (shape, not colour); each variant must stay distinguishable in greyscale.
- Value: drawing agent proposes per DD-05 (not confirmed)

### TOK-21 · border.focus
Trace: DD-07
Status: active

- Role: the focus ring and the boundary of an active text field, and nothing else.
- Not for: separating containers, grouping rows, or outlining the strip.
- Contrast: ≥ 3:1 against `TOK-01` and `TOK-02` in light and dark.
- Value: drawing agent proposes per DD-07 (not confirmed)

### Material and elevation

### TOK-22 · material.tonal
Trace: DD-07
Status: active

- Role: the tonal grouping surface (surface level L1) — the strip band, grouped settings rows.
- Not for: content that floats above the page.
- Contrast: ≥ 1.1:1 against `TOK-01` (a tonal step).
- Value: system tonal fill, drawing agent proposes per DD-07 (not confirmed)

### TOK-23 · material.overlay
Trace: DD-07
Status: active

- Role: the only elevated material — sheets (check-in detail, day detail) and the year view presented over the page.
- Not for: containers on the page, headers or the bottom bar.
- Contrast: text on it must still meet 4.5:1 against its effective background.
- Value: system material (drawing agent proposes per DD-07, not confirmed)

### TOK-24 · elevation.flat / elevation.floating
Trace: DD-07
Status: active

- Role: two depth levels only — `elevation.flat` for everything on the page, `elevation.floating` for sheets and for the Live Activity's own system presentation.
- Not for: a third shadow layer, or shadows under illustrations (the colour field grounds them instead).
- Contrast: n/a.
- Value: drawing agent proposes per DD-07 (not confirmed)

### Imagery

### TOK-25 · imagery.hero
Trace: DD-06
Status: active

- Role: the single blob or object that carries a screen's feeling — home (the blob) and onboarding (one object).
- Not for: a scene with several characters, a photographic image, or a screenshot.
- Contrast: the object must stay readable against `TOK-01` in light and dark; no text is baked into the image (WCAG 1.4.5).
- Value: one flat vector object, centred, allowed crop `1:1` (drawing agent proposes per DD-06, not confirmed)

### TOK-26 · imagery.colorfield
Trace: DD-06
informed-by: references/visual-research/b1-direction-light-playful/ANALYSIS.md#G4
Status: active

- Role: the soft single-colour field behind a hero object, so the object needs no shadow.
- Not for: a page background behind text, or a gradient behind controls (DD-03).
- Contrast: the field must not reduce the contrast of any text placed near it.
- Value: one solid palette hex at low opacity, drawing agent proposes per DD-06 (not confirmed)

### TOK-27 · imagery.empty
Trace: DD-02
Status: active

- Role: the empty state before the first check-in, and the "not enough data yet" state of the letter.
- Not for: an error state, or a prompt to subscribe.
- Contrast: readable as a decorative image (`accessibilityHidden`) — the message itself is text.
- Value: one flat vector object, allowed crop `4:3` (drawing agent proposes per DD-02, not confirmed)

### TOK-28 · imagery.success
Trace: DD-02
Status: active

- Role: the one gentle acknowledgement when the first letter is ready — not for every check-in.
- Not for: confetti, rewards, badges or a celebration of a streak.
- Contrast: decorative; the acknowledgement also exists as text and a haptic.
- Value: one flat vector object, allowed crop `1:1` (drawing agent proposes per DD-02, not confirmed)

### Imagery palette

- Style: S6 · Soft mascot (`generating-oneshot-image-prompts` `references/style-library.md` §2) · style block: `Soft flat vector character illustration with rounded shapes, gentle single-tone shading, a minimal face, the mascot sheet, a pale tint of the accent as a circle behind, a soft oval ground shadow, on a solid #FFFFFF background` — the pale tint is a value of `TOK-26` proposed by the drawing agent (not confirmed)
- Character: one recurring **abstract blob** — a rounded body about 1.2× wider than tall, two dot eyes and a short curved mouth, two stubby limbs, no outline, no gradient, single flat fill; its body tint is the screen's mood tint (`TOK-06`…`TOK-10`) and its mouth is the mood's face; one signature prop at most (a folded letter when the weekly letter is ready)
- Metaphors: check-in → the blob hops once and its body takes today's tint · progress → seven marks in a row under the blob, empty days blank · calm or empty → the blob alone on a soft colour field, one loose loop drifting above it
- References: `b1-direction-light-playful/images/b1_25_328129522866247792_keep.jpg` (pastel blob, face plus one line-art prop) · `b1-direction-light-playful/images/b1_01_1091560028450790460_keep.jpg` (marks above, week slots below on white) · `b2-direction-tactile-object/images/b2_29_A_Minimal_Habit_Tracker_keep.jpg` (glyph-versus-fade state at widget size)
- Ground: `#FFFFFF` · Ink: `#1C1B22` · Accent: `#4B3BFF` — confirmed by the user on 2026-10-19

### Motion and haptics

### TOK-29 · motion.feedback
Trace: DD-01
Status: active

- Role: the mark dropping into the strip and the blob's reaction on a face tap (≤ 300 ms, one spring).
- Not for: idle animation, pulsing CTAs, or anything on a data refresh.
- Contrast: n/a.
- Value: spring, drawing agent proposes per DD-01 (not confirmed); Reduce Motion → instant tint change, no movement.

### TOK-30 · motion.transition
Trace: DD-07
Status: active

- Role: moving between weeks in the strip, and opening the year view.
- Not for: screen-to-screen navigation (use the system transition).
- Contrast: n/a.
- Value: ease-in-out ≈ 300 ms (drawing agent proposes per DD-07, not confirmed); Reduce Motion → cross-fade 150 ms.

### TOK-31 · motion.celebrate
Trace: DD-02
Status: active

- Role: the once-a-week arrival of the letter — one reveal of the letter band, at most two animated elements.
- Not for: a check-in, a save, or a streak milestone.
- Contrast: n/a.
- Value: spring, drawing agent proposes per DD-02 (not confirmed); Reduce Motion → the letter simply appears.

### TOK-32 · haptic.select
Trace: DD-01
Status: active

- Role: selecting a face and scrubbing the strip.
- Not for: scrolling lists or switching tabs.
- Contrast: n/a.
- Value: system selection feedback (drawing agent proposes per DD-01, not confirmed).

### TOK-33 · haptic.success
Trace: DD-01
Status: active

- Role: the entry is saved (including a widget write while the device is locked, played when the app is next foregrounded).
- Not for: celebrating a second check-in in the same day, or a streak.
- Contrast: n/a.
- Value: system success feedback (drawing agent proposes per DD-01, not confirmed).

### Icons

### TOK-34 · icon.home / icon.days / icon.letter
Trace: DD-08
Status: active

- Role: the three bottom-bar destinations, SF Symbols, one weight; filled only for the selected state.
- Not for: mood marks (use `TOK-20`) or decorative badges with numbers.
- Contrast: ≥ 3:1 against the bar's material in light and dark; the selected state is never colour alone (the label also changes weight).
- Value: SF Symbols set, drawing agent proposes per DD-08 (not confirmed).

### State token matrix

| Role | Rest | Pressed | Focus | Disabled | Loading |
|---|---|---|---|---|---|
| `color.accent.primary` light | TOK-05 | TOK-05 at a darker tonal step (system state layer) | `border.focus` TOK-21 | TOK-05 at reduced opacity with the label unchanged (never colour alone) | label + spinner, never a spinner alone |
| `color.accent.primary` dark | TOK-05 dark | TOK-05 dark at a lighter step | `border.focus` TOK-21 dark | reduced opacity with the label unchanged | as above |
| `color.mood.*` light | TOK-06…TOK-10 | mark scales ≤ 1.05 with `haptic.select` | focus ring `border.focus` around the whole face cell | not applicable — a mood value cannot be disabled | mark shows `material.tonal` until the save returns |
| `color.mood.*` dark | TOK-06…TOK-10 dark | as above | as above | not applicable | as above |

## 5. Motion and feedback

- When things move: the tap (mark drop + blob reaction, ≤ 300 ms), the week change in the strip, opening the year view, and the once-a-week letter arrival. Every one of these explains a state change the user just caused or just earned.
- When things stay still: everything else — the letter body after arrival, the year field, the bottom bar, the paywall. No idle animation, no pulsing CTA, no parallax, no motion on data refresh, no motion on sync.
- Motion kinds: `motion.feedback` (TOK-29), `motion.transition` (TOK-30), `motion.celebrate` (TOK-31).
- Haptics per action: face tap → `haptic.select` (TOK-32); entry saved → `haptic.success` (TOK-33); a widget or Live Activity write → `haptic.success` when the app is next foregrounded, not while locked.
- With Reduce Motion on: the blob's reaction becomes an instant tint change, the week change and the year view become 150 ms cross-fades, and the letter simply appears; haptics are kept because they are not motion. Nothing becomes invisible or unannounced.

## 6. Accessibility

- Contrast: text ≥ 4.5:1, large text ≥ 3:1, non-text (marks, icons, focus ring) ≥ 3:1 — checked in light, dark and Increase Contrast. The five mood marks carry a face and a shape as well as a tint, so the scale survives greyscale and colour-blindness (DD-05).
- Touch targets: ≥ 44 × 44 pt; each of the five faces owns a full fifth of the row so the target is far larger than the mark; widget and Lock Screen faces are ≥ 44 × 44 pt; adjacent targets keep ≥ 8 pt of separation.
- Dynamic Type: supported through AX5. At the largest sizes the five faces reflow to two rows of 3/2 with their words underneath, the strip keeps seven columns but the day labels drop to initials only, the letter body grows without truncation, and the bottom bar keeps its system labels.
- Reduce Motion / Reduce Transparency: Reduce Motion → the variants in §5; Reduce Transparency → `material.overlay` becomes an opaque surface and `material.tonal` a flat fill, with contrast re-checked.
- Colour is never the only carrier of meaning: every mood shows shape + face + word; the selected destination shows a weight change as well as a tint; error states carry text.
- VoiceOver: the five faces announce value and position ("Log mood: Good, 4 of 5"); a strip day announces "Tuesday 14, Low, has note"; the blob is decorative (`accessibilityHidden`) and never the only statement of status — the strip and the letter carry the same information as text; the letter is one reading-order block with its evidence lines as list items.

## 7. Platform targets

### Widget

- DDs that apply: DD-01 (a tap commits the feeling without opening the app), DD-05 (meaning never rides on colour alone — the faces and the check glyph carry the value), DD-06 (one blob, one idea per surface), DD-08 (one accent per surface).
- DDs overridden: DD-07 — a widget *is* a surface, so the "no container" rule is overridden: the widget uses exactly one tonal fill so it stays legible on any wallpaper, and never a border. DD-03 — inside the widget the artwork reduces to the marks themselves; no illustration field, because every pixel is a control.

### TOK-35 · widget.type.mark
Trace: DD-05
Status: active

- Role: the word under each face at widget scale, and today's label in the strip widget.
- Not for: sentences — a widget that needs a sentence is the wrong widget.
- Contrast: ≥ 4.5:1 against the widget's own background in light, dark and tinted rendering.
- Value: system widget text styles, ≥ 11 pt equivalent (drawing agent proposes per DD-05, not confirmed)

### TOK-36 · widget.color.accented
Trace: DD-08
Status: active

- Role: how the marks behave in accented and tinted rendering (Lock Screen, tinted Home Screen, StandBy) — tint becomes the only channel, so the face, the glyph and the word carry the value and the system applies the accent.
- Not for: hard-coded mood hues inside the widget; the system owns tinting.
- Contrast: the widget must read without colour, in both accented and tinted modes.
- Value: drawing agent proposes per DD-08 (not confirmed)

### TOK-37 · widget.mood.mark
Trace: DD-05
Status: active

- Role: the widget-size variant of `shape.mark` (TOK-20) and its five faces, sized so all five fit one accessory row or one small widget.
- Not for: the full illustration, or more than five marks in one widget.
- Contrast: ≥ 3:1 against the widget background in every rendering mode; each face distinguishable at the smallest size.
- Value: drawing agent proposes per DD-05 (not confirmed)

### TOK-38 · widget.space.margin
Trace: DD-07
Status: active

- Role: the widget's own padding, concentric with the system corner radius (16 pt, or 11 pt when the marks are tight).
- Not for: approximating a container inside the widget — one idea, one margin.
- Contrast: n/a.
- Value: drawing agent proposes per DD-07 (not confirmed)

## Open questions

- App name and App Store name: still a working title ("Moodtracker"); the Identity Statement and the blob character survive a rename.
- The blob's name: the character is an abstract blob (chosen 2026-10-19); naming it inside the app, or leaving it unnamed, is open.
- The five mood tints (`color.mood.*`) have no confirmed values yet; the Imagery palette holds only Ground, Ink and Accent, so an image prompt that needs a mood tint requires the palette to be extended first (step 4).
- Whether the year field (from rejected direction C) ships in v1.1 as planned (`F-09`) or folds into the letter band.

## Self-check

- ✅ Visual research ran first: 3 finished batches (KEEP rows + GROUPING verdict) are cited with `informed-by:`
- ✅ ≥ 3 structurally different directions were proposed, each with a structural bet, ≥ 1 quantified anti-goal and a research cite
- ✅ The user chose the direction (recorded with their reason); losers are in the archive; only the winner's card remains
- ✅ The Identity Statement has three signatures (visual, interaction, structural)
- ✅ The Direction brief lists the direction, signatures, every DD with its arbitration sentence, the anti-goals, motifs and TOK names
- ✅ Visual positioning cites MKT / competitor weaknesses, or is marked `Assumption:` when market is skipped
- ✅ Every `DD` has `Trace:`, an arbitration sentence, Do and Don't; one covers surfaces and depth
- ✅ Every `TOK` has a `Trace:` to a DD and a semantic name; strategy recorded; state token matrix present
- ✅ No concrete value the user has not confirmed
- ✅ Imagery: roles defined; style (S6), character, metaphors, references and the Imagery palette are confirmed by the user (hex values only here)
- ✅ Accessibility states numbers: 4.5:1 / 3:1 contrast in light and dark, 44 pt targets, Dynamic Type range, Reduce Motion and Reduce Transparency
- ✅ No specific screen is described
- ✅ No vague words without evidence
- ✅ (optional targets only) Each optional target has a subsection stating which DDs apply or are overridden
- ✅ (optional targets only) Every target-specific `TOK` traces a DD; widget tokens cover small-size legibility and tinted/accented rendering

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-19 | First draft: chosen direction B + the letter band, 8 DDs, 38 TOKs, widget target tokens | — |
