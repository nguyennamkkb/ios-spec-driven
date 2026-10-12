# Feature Screen — FS-052 AI Insight Sheet

## §1. Identity + Trace

- **ID**: `FS-052`
- **PRD feature group**: G3 Charts and Insights
- **Trace**: `UC-035` (AI analysis on a local model) + `EI-004` (insight cards read verdict-first — the plain-language summary leads, driver evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-052`
- **Necessity**: `distinct-goal`

## §2. Entry / Exit

- **Entry points**: The "AI Phân tích" control of the Stats Dashboard, arriving with the current Stats range as a parameter; tapping it while a summary is current re-opens the existing result instead of recomputing.
- **Exit targets**: The close control returns to the Stats Dashboard; driver values stay inline on this screen with no onward navigation.
- **Back behavior**: System back returns to the Stats Dashboard; a running analysis is cancelled silently with no partial summary kept.

## §3. Sections + Components

1. **Summary verdict card** — plain-language takeaway generated on-device; references `COMP / InsightCard` and `COMP / VerdictCard`; leads because the summary sentence is the screen's entire payoff.
   - touch target: informational card; the regenerate affordance inside keeps a 44pt target.
   - safe-area notes: the card clears the navigation bar and sensor housing; the summary wraps without truncation at large text sizes.
2. **Driver callouts** — top contributing factors with directional deltas; references `COMP / SparkTile` for the paired driver tiles; grouped under the summary as evidence for the sentence above.
   - touch target: driver tiles are non-tappable; deltas are static figures.
   - safe-area notes: tiles keep readable margins at compact widths; the group scrolls with content in landscape.
3. **On-device footnote row** — one-line privacy statement that journal text and photos never leave the device; placed right under the evidence so the guarantee sits next to the data it covers.
   - touch target: static text only, no tappable element in this section.
   - safe-area notes: the footnote wraps to two lines and clears the regenerate control below it.
4. **Regenerate control** — re-runs the analysis over current aggregates; references `COMP / CTAPill`; placed last because re-running follows reading.
   - touch target: the control is 52pt tall and full width, inside the thumb zone, clearing the 44pt floor.
   - safe-area notes: the control pins above the home indicator; it stays reachable in landscape.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this screen runs analysis over existing aggregates with no input; the range arrives as a navigation parameter and journal text plus photos never enter the model, so no field exists to validate here | n/a | n/a | n/a | n/a |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Run the on-device analysis | `F-021` | tap on the "AI Phân tích" control | enabled when the range holds enough entries for a summary | card shows skeleton with an inline progress state; cancellable by navigating back | summary and driver callouts appear with a [Toast §2.1] on first completion [Haptic §3.4 Success] | analysis_failed → "The analysis could not complete." + offer Retry; insufficient_range_entries → "This range needs more entries for analysis." + point back to logging |
| Retry the analysis after failure | `F-021` | tap on the Retry control in the error state | enabled only after a failed run | card shows skeleton briefly | fresh summary replaces the error state [Haptic §3.1 Light] | analysis_failed → "The analysis could not complete." + keep Retry available without leaving the screen |

## §6. Screen States

- **loading**: skeleton over the summary card while the on-device analysis runs over recent aggregates.
- **content**: summary verdict, driver callouts, on-device footnote, and regenerate control all visible.
- **empty**: range holds too few entries — guidance names the shortfall with a logging path instead of a summary.
- **error**: "The analysis could not complete." with a Retry control that re-runs the analysis.
- **offline**: N/A — the model and the rules fallback both run on-device; this screen performs no network call.
- **permission-denied**: N/A — summarizing local aggregates requires no system permission.

### §6.1 WF State Crosswalk

> WF (Stage 5) uses 7 terms against this section's 6. Same bridge as `Wireframes.md` §2 State Crosswalk — one mapping, stated twice.

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| analysis_failed | "The analysis could not complete." | Retry re-runs the analysis; the rules fallback guarantees a summary on devices without the local model. |
| insufficient_range_entries | "This range needs more entries for analysis." | Show the shortfall guidance with a logging path; no retry applies until entries exist. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Summary verdict card | `IMMEDIATE` | The central question is what the data means in plain language; the summary sentence answers it first. |
| Driver callouts | `CONTEXTUAL` | Read the moment the summary surprises, skimmed when it confirms memory. |
| On-device footnote row | `SECONDARY` | Privacy reassurance that earns trust beside the evidence without competing with the verdict. |
| Regenerate control | `SECONDARY` | Re-running matters only after new entries land; daily rereads need no recompute. |
| Retry control | `RARE` | Appears only on analysis failure, invisible otherwise. |

| | |
|---|---|
| Counter Hypothesis | Anchor on the driver callouts as the hero, since factors and deltas carry the actionable detail. |
| Why it loses | Deltas without a verdict force users to assemble the story themselves; the summary-first order turns the same factors into a takeaway a user can act on at first glance. |
| Chosen anchor | Summary verdict card. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a Stats range with enough entries When the user taps "AI Phân tích" Then the summary verdict appears above driver callouts with the on-device footnote.
2. Given a device without the local model When analysis runs Then the rules fallback still produces a summary with no network call.
3. Given a thin range When this screen opens Then the shortfall guidance appears with a logging path and no summary.
4. Given analysis fails When loading finishes Then the error message with Retry appears and no partial summary is kept.
5. Given journal text and photos exist When any summary renders Then no journal or photo content leaves the device.

## §10. Checklist

- [x] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [x] **[REQUIRED]** Stage-3 handoff honored: §1 cites ≥1 `EI-XXX`, and every decision Stage 3 fixes for this screen (signature elements, persistent zones, RTL mirroring, `COMP /` component names) is **referenced, never restated** — no Stage-3 token, number or ratio is duplicated here (§10)
- [x] **[REQUIRED]** No silent override of PRD §7: if this screen needs a navigation/architecture model different from PRD §7.2, a `PDR-` entry is recorded and the PRD is updated first — never applied in this file (§10)
- [x] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [x] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [x] **[REQUIRED]** Every §5 action cites exactly one `F-XXX` from the frozen function map — no action without a function (§10)
- [x] **[REQUIRED]** No screen inflation: this `FS-XXX` marks a change of context — Modal / Bottom Sheet / Accordion / Dialog / Tooltip and Error/Empty/Loading states are UI States of the parent screen, never a separate FS (§10)
- [x] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [x] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [x] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [x] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [x] **[REQUIRED]** The machine handoff gate ran clean: `python .agents/scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [x] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [x] **[REQUIRED]** Every §3 section carries both `touch target` and `safe-area notes` (§10)
- [x] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [x] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [x] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [x] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [x] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [x] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [x] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [x] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
