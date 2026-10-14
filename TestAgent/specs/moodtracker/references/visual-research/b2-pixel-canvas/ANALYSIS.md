# ANALYSIS: b2-pixel-canvas (structural columns only — Stages 4–5 read this, never pixels)

## canvas_01 (Pixa multi-habit pixel grids)

- Visible functions + tiers: T0 month-column grid per habit · T1 legend key per habit (spotting/light/medium/heavy…) · T2 tab bar.
- Composition axis: spatial canvas; months across, days down; one grid per tracked dimension.
- Disclosure axis: immediate pattern; day detail on tap (implied).
- Navigation axis: tab bar persistent.
- Steal: per-dimension legend keys beside each grid (sleep/weather/tags each get own key at Stage 5); month-column orientation. Avoid: one grid per habit = 5 stacked grids; MoodTracker needs ONE mood grid + overlay signals, not five.
- Differs-by: mental model (object-centric month vs action-centric today).

## canvas_09 (fromluci how-to-start rules)

- Visible functions + tiers: T0 the grid itself · T1 four numbered rules (text).
- Composition axis: editorial rule card (not app UI — a craft standard).
- Disclosure axis: n/a (guidance artifact).
- Navigation axis: n/a.
- Steal (binding constraints for Stage 3–5): five intensity levels max ("Rough, low, okay, good, great. Not ten." — matches UC-001 1–5, aloge against finer scales); single-hue direction for the mood scale ("never four unrelated hues"); start-anyday (no January-gating — supports streak/reminder logic). Avoid: treating the card as layout.
- Differs-by: craft constraint (not a direction — binds all directions).

## canvas_14 (Moodiary 3-choice + goal)

- Visible functions + tiers: T0 3-choice mood (Good/Neutral/Not great) + Next · T1 weekly goal ring · T2 charts.
- Composition axis: guided choice feeding a goal object.
- Disclosure axis: progressive (choose → Next → goal/charts).
- Navigation axis: sheet-like focus with close (X).
- Steal: 3-anchor simplification as FIRST question with 8-anchor expansion behind it (progressive vocabulary, UC-002); goal ring as the insight-teaser carrier. Avoid: promo-chart clutter around the choice.
- Differs-by: commitment pacing (choose-then-Next vs tap-to-save).

## canvas_17 (Good-evening month + stories strip)

- Visible functions + tiers: T0 month emoji grid · T1 STORIES summary strip (counts per anchor) · T2 More Analysis · T3 giant + entry.
- Composition axis: canvas with summary band above and entry below (review-first frame).
- Disclosure axis: immediate pattern; analysis one tap away.
- Navigation axis: month pager; entry via persistent + action.
- Steal: summary strip (counts per mood anchor) as the free-weekly-insight teaser carrier; selected-day ring + multi-entry dots. Avoid: greeting header consuming first viewport (time-greeting is MAYBE-tier, not canvas-tier).
- Differs-by: attention order (pattern > entry).

## canvas_18 (Mentry month + tag chips)

- Visible functions + tiers: T0 month emoji grid · T1 day list with tag chips (Fine/neutral/chill/lazy…) · T2 Week/Month toggle.
- Composition axis: canvas + day-detail list (two-pane rhythm in one scroll).
- Disclosure axis: selected day expands to tagged entries inline.
- Navigation axis: bottom tabs (Today/Records/Trends/Profile).
- Steal: tag chips as the day-detail language (UC-003 evidence beside the pattern); Week/Month toggle placement. Avoid: mascot illustration chrome (style).
- Differs-by: grouping (tags attached to day objects vs global tag list).

## canvas_22 (Moodi week strip + intensity bar)

- Visible functions + tiers: T0 week day-strip · T1 5-mood row · T2 gradient intensity bar · T3 diary cards.
- Composition axis: strip + selector + intensity (three-tier entry stack).
- Disclosure axis: immediate; diary below the fold.
- Navigation axis: none shown.
- Steal: week strip as History→Today continuity device; gradient intensity bar as UC-001 1–5 carrier alternative. Avoid: diary/question cards below (card-stack anti-pattern — the exact overload Stage 5 must not copy).
- Differs-by: entry stacking (strip-first vs instrument-first).

## canvas_23 (Not-Sure entry + quiz + calendar)

- Visible functions + tiers: T0 "Not Sure About Your Mood?" recovery entry · T1 Yes/No quiz step (1/8) · T2 emoji month grid + summary.
- Composition axis: recovery-first funnel into standard canvas.
- Disclosure axis: progressive quiz (8 steps max per observed counter).
- Navigation axis: tab bar persistent.
- Steal: Not-Sure path as the low-energy-day entry (Leo's worst evening gets a door, not a wall); quiz-step counter pattern for UC-018 personalization. Avoid: 8 quiz steps for daily use (cap: personalization-only, never daily).
- Differs-by: entry condition (uncertain-state-first vs decided-state-first).

## canvas_24 (KO localized calendar + streak)

- Visible functions + tiers: T0 month emoji grid (fully localized chrome) · T1 streak banner · T2 day memo sheet · T3 5-tab bar.
- Composition axis: localized canvas with streak reward band.
- Disclosure axis: immediate; memo bottom-sheet on day tap.
- Navigation axis: full tab bar (5 items — counterexample; PRD fixes 3).
- Steal: proof that emoji-face grids read across locales (de-risks the 5-locale vocabulary plan, UC Global Vocabulary); streak band placement under the grid. Avoid: 5-tab bar (contradicts PRD §7.2); streak copy needs Stage-6 ethics screen.
- Differs-by: locale-proofing (not structural — evidence for the vocabulary decision).
