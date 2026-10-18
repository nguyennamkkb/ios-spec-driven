---
spec: 03-screens/SCR-12-widget-today
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-12 · Today widget

Trace: F-06
Surface: widget
Status: active

## Goal

See today's state and log a mood without opening the app.
Success metric: one labelled answer logs today's entry from the widget, and a glance answers "does today have an entry" in under two seconds; at least 70% of the widget sessions that produce an entry never open the app (KPI-02).
First Glance: today's mark and its word — the widget exists to answer "what is today", and the log control is read only after that answer is "nothing yet".
Value contract: one idea per family, stated in words beside its value; when today is empty the same idea becomes the one control that fills it.

## Usage context

- Persona: PER-02 first (between two meetings, phone face-up, 20 seconds), PER-01 second (a Lock Screen glance in the metro).
- Moment and mood: a day already in progress; the user wants the record to exist without a session on the phone, and a low day must cost nothing to record.
- Comes from: ENTRY:widget — the widget gallery, the Home Screen, the Lock Screen or StandBy.
- Surface context: one kind serving `systemSmall`, `systemMedium`, `accessoryCircular`, `accessoryRectangular` and `accessoryInline`. `systemSmall` keeps the mark and the log control and drops the week row and the short form; `accessoryInline` keeps the labelled state only.
- Refresh: after a check-in, at the reminder hour and at the day change — a day-resolution reading, so no continuous updates and no polling of the system budget.
- Tier: premium (F-06). Without the cached entitlement the widget still shows today's state, and its log control states in words that checking in from the widget is part of premium and hands off to SCR-10 (F-07 boundary). Data is never hidden by a lapsed subscription (NFR-10).

## Functional blocks

### SCR-12.B01 · Today's mark and the day's state
Trace: F-06
Status: active

- Function: answers "does today have an entry, and what was it" as one labelled reading, in every family the app supports; this is the block that survives the smallest family.
- Data: the mood shape from `imagery.mood-mark` with its word ("rough", "low", "steady", "good"); the energy value as a labelled level when the entry carries one; "no entry yet" as words when the day is empty. Never a bare numeral.
- Actions: tapping today's mark opens today's page (SCR-03), which the flow step records as the open-app edge for the whole widget.

### SCR-12.B02 · The log control
Trace: F-06
Status: active

- Function: the one in-place action — the question arrives as labelled answers and one tap writes the entry without a form and without opening the app.
- Data: the four mood words in the same vocabulary as SCR-04, each with its one-line description where the family holds it; in `accessoryCircular` and `accessoryRectangular` one labelled control ("Log a mood") because those families hold a single control.
- Actions: tapping a word writes the mood into the App Group store through an App Intent (NFR-07), confirms with `haptic.success` and reloads the widget in place on B01; the single control of the two accessory families hands off to the check-in question (SCR-04).

### SCR-12.B03 · The week as a dot row
Trace: F-06
Status: active

- Function: keeps the today strip's week row visible without opening the app — the widget's version of the app's structural signature (b7 keep 24).
- Data: seven day dots for the current week, each carrying the mood shape of its day, with today's dot marked by the today tint; the label reads "this week" and VoiceOver announces the range ("5 of 7 days logged") instead of seven marks. `systemMedium` only; drops first.
- Actions: tapping the dot row opens SCR-07.

### SCR-12.B04 · The declared short form of the week's sentence
Trace: F-06
Status: active

- Function: carries the direction's declared short form — the driver and its direction in at most five words ("sleep lifts your mood") — never a truncation of the long sentence and never a chart.
- Data: the driver word plus its direction; the honest pre-sentence line ("not enough entries yet") while the week has too few entries to name one.
- Actions: tapping the short form opens SCR-08.

## Implementation options

### Pattern research

informed-by: references/visual-research/b7-pattern-targets/ANALYSIS.md#Group-A, references/visual-research/b6-pattern-onboarding-paywall/ANALYSIS.md#Group-A

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| 17 (b7) | a control acts inside the widget without opening the app | one in-place action with immediate feedback | an action that silently fails | yes — DD-03, DD-02: the accent sits on that single control |
| 21 (b7) | each widget of the family holds one metric and a small trend | one idea per family across all sizes | adding a second metric to the small size | yes — DD-06 |
| 24 (b7) | a dot matrix of recent days with a short title | the dot row as the widget's content, never a chart | a chart in a widget | yes — DD-06; the seven-day dot row is the app's own motif |
| 02 (b7) | state one fact in words next to a value | a fact phrased in words rather than a bare number | a numeral without a label | yes — DD-05, DD-06 |
| 04 (b7) | a gallery presenting the families together | how the families are compared before adding one | previews without labels | partly — DD-05: it is a condition for the gallery, not a pattern for this file |
| 12 (b6) | numbered steps plus a preview of the result | previewing the outcome before the user does the work | more than two steps | yes — DD-05; serves the first-run case of F-06 without a feature tour |

### Block SCR-12.B02

| Criterion | Option A: one fixed answer in place | Option B: the four words in place |
|---|---|---|
| Steps for the main task | 1 tap, but it records the same fixed answer every time | 1 tap, and it records the answer the user chose |
| Fit with DD-03 | weak — the real question is moved to another surface | strong — the question arrives as its own answers |
| Fit with DD-05 | a labelled control, but the label is the mechanism ("Log a mood") | four labelled words, each one plain-language |
| Informed by | keep 17; F-05's rough-day answer | keeps 02 and 21, Group A |
| Risk / build cost | low — one parameter-less intent | medium — four intent buttons, reload and an entitlement read inside the extension |
| Accessibility | one large target, one label | four targets that must stay apart at the smallest family; each answer reads its word, then its state |

**Choice:** B — because the question is the interface (DD-03) and the recorded value must be the user's own word (DD-05); a fixed answer would write a mood the user did not choose and corrupt the counts the weekly sentence is computed from (F-03). A is kept as the fallback in the two accessory families that hold a single control.

## Delight moments

- After the answer the mark fills in place with `motion.feedback` and the word replaces the question, so the entry exists without a session on the phone (DD-03). No celebration: one haptic and no message (DD-07).
- At the day change the mark clears by itself and "no entry yet" returns with the control, stated as today's fact rather than a missed day (DD-07).

## Edge cases

- First launch: the widget is offered in the gallery only after the app's own first launch, so no widget state exists before onboarding; the system placeholder shows a redacted sample (S-placeholder) and never a guess.
- No data: the pre-sentence state — "no entry yet" with the log control, no illustration, no promotion (TOK-23 is reserved for the iPhone empty state).
- A lot of data: the widget reads one day; volume only changes the week dot row and the short form, both recomputed from the store.
- Error / lost permission: a failed write keeps the previous state and shows the labelled retry ("not saved · try again") instead of failing silently (keep 17).
- Stale data, app never opened: the widget renders the last stored state; after midnight the day changes and the mark clears even if the app never ran, because the day boundary is computed, not pushed.
- Privacy redaction: in `accessoryCircular`, `accessoryRectangular` and `accessoryInline` the mood word and the shape are redacted while the device is locked, replaced by a neutral labelled state ("today: logged" or "log a mood"); the Home Screen families appear only on an unlocked Home Screen. No mood value is readable on a locked device.
- Premium gate: without the cached entitlement the control returns the labelled upgrade line and hands off to SCR-10; the state stays visible and no answer is written.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | Overridden per `02-design-direction` §7: the wallpaper owns the ground, so the system surface is the only field and grouping comes from `space.step` and weight, never from a container. |
| DD-02 | The accent appears on the in-place commit only; once today has an entry no element carries it. In the monochrome rendering the control keeps full weight and a filled shape instead of a hue, and no second element takes the accent. |
| DD-03 | B02 delivers the question as its own answers in place; the single-control families hand the question to SCR-04 rather than to a form. |
| DD-05 | Every value carries its word (B01), every answer is a word (B02), and the week is announced as a range of days with an entry, never as marks to decode. |
| DD-06 | One idea per family: the mark, then the week, then the short form, in that order of value, and the last two drop before the first. |
| DD-07 | An empty day reads "no entry yet", never "missed"; there is no streak count and no red state; the week is a count of days with an entry ("5 of 7"). |
| DD-08 | Overridden per §7: tonal grouping is unavailable in tinted and accented renderings, so content is separated by spacing and weight only, and no surface is drawn by the app. |

- Anti-goals respected: no chart without a sentence — the widget holds no chart, only the dot row and the short form · at most one question per screen — B02 is the only question and it is absent once today has an entry · at most two type families — system type at two sizes (`widget.type.glance`) · at most one accent per view — only the commit control, and none after the entry exists · no numeral without a label — "5 of 7 days" carries its label and no bare number appears · no gradient — none, the system surface is flat · mood never carried by colour alone — shape plus word in every rendering, including tinted and accented.
- Target overrides restated: DD-01, DD-04 and DD-08 are overridden exactly as `02-design-direction` §7 declares — the widget cannot carry the white page ground, cannot show the long sentence and shows the declared short form instead, and cannot group by tone.
- Signature motifs used: the dot row for the week (B03) and the today tint on today's dot; the serif sentence is not used — only its declared short form appears, in the widget's own type scale.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` two finished batches); every pattern row says whether it fits the direction
- ✅ Direction check cites the governing DDs, every anti-goal, the target overrides and the signature motifs; verdict "on direction"
- ✅ `Surface: widget` is declared in `01-prd` `targets:` and matches `_inventory.md`
- ✅ No `Kind:` line, as required for a non-iPhone surface
- ✅ The served F carries `Target: iphone, widget`; four blocks, glanceable, with SCR-03, SCR-04, SCR-07, SCR-08 and SCR-10 named as hand-off targets
- ✅ Every block has `Trace:` to F-06 and matches `_inventory.md`
- ✅ Blocks ordered by value, each with data and actions
- ✅ Comparison of two viable options with a choice and a DD-based reason
- ✅ Delight moments traced to DD
- ✅ Edge cases cover first time, empty, error, stale data, the app never opened and privacy redaction
- ✅ No words for position, size, colour or layout components; the supported families and the log control are the only surface vocabulary
- ✅ No feature beyond the PRD; the premium boundary is stated, not extended

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
