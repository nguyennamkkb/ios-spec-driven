# ANALYSIS: b1-thumb-instrument (structural columns only — Stages 4–5 read this, never pixels)

## instrument_05 (emotion carousel single-decision)

- Visible functions + tiers: T0 mood select (carousel) · T1 search mood, two deferred cards (therapist/statistics) · T2 avatar/add.
- Composition axis: single-question editorial (headline + one control group + quiet secondary).
- Disclosure axis: immediate single decision; secondary intents visible but de-emphasized.
- Navigation axis: none on screen (modal-like focus).
- Steal: one decision per viewport; carousel keeps 8 anchors reachable without grid density. Avoid: bottom promo cards competing with the primary decision.
- Differs-by: information carrier (carousel-as-instrument vs grid).

## instrument_07 (Feely arc selector)

- Visible functions + tiers: T0 mood arc + state label · T1 tab bar.
- Composition axis: object-centric instrument (the arc IS the control).
- Disclosure axis: immediate; result ("I'm Feeling Calm") inline, no confirmation screen.
- Navigation axis: tab bar persistent (3-tab root compatible).
- Steal: continuous gesture maps to intensity for free; inline result removes a step. Avoid: unlabeled arc endpoints (a11y: needs VoiceOver adjustable + labels).
- Differs-by: interaction model (drag/arc vs tap-grid).

## instrument_09 (one-state full-bleed)

- Visible functions + tiers: T0 state display only ("Happy" + emoji dial).
- Composition axis: state-as-screen (attention architecture for success/confirmation states).
- Disclosure axis: zero disclosure — pure acknowledgment.
- Navigation axis: tab bar persistent.
- Steal: save-confirmation state design language (haptic + fill + label). Avoid: using full-bleed for entry (entry needs the control, not the poster).
- Differs-by: attention order (state dominates, action absent — valid only post-action).

## instrument_10 (slide-to-select + commit)

- Visible functions + tiers: T0 greeting question + face dial + slider strip · T1 OKAY commit · T2 close.
- Composition axis: guided single question with explicit commit.
- Disclosure axis: progressive (slide first, commit second — two synchrotron steps, still ≤5s).
- Navigation axis: dismissible (X) — escape hatch present.
- Steal: tooltip coaching ("Slide to select a mood") on first run only; explicit commit button sized to thumb zone. Avoid: hand-drawn face style as product direction (style, not structure).
- Differs-by: commitment pacing (explicit commit vs implicit save).

## instrument_15 (per-emotion intensity rows)

- Visible functions + tiers: T0 five emotion rows each with own intensity slider.
- Composition axis: comparison surface (aligned rows, one attribute each).
- Disclosure axis: immediate all-visible; decision = set levels, then single save (not shown — gap noted).
- Navigation axis: none shown.
- Steal: intensity-per-anchor in one scan — candidate for the intensity step of any direction. Avoid: shipping without the commit row (unfinished task path); 5 sliders risk thumb-zone fatigue — needs large targets.
- Differs-by: value pacing (simultaneous vs progressive intensity).
