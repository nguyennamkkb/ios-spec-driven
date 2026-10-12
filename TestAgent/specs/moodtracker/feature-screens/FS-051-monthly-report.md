# Feature Screen — FS-051 Monthly Report

## §1. Identity + Trace

- **ID**: `FS-051`
- **PRD feature group**: G3 Charts and Insights
- **Trace**: `UC-034` (monthly insight) + `EI-004` (insight cards read verdict-first — the best/worst week headline leads, evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-051`
- **Necessity**: `distinct-goal`

## §2. Entry / Exit

- **Entry points**: The monthly insight card of the Stats Dashboard, arriving with the target month as a parameter; a month-turn notification offers a shortcut that lands here for the new report.
- **Exit targets**: The share control navigates to FS-039 for file generation; drill-in values stay inline on this screen with no onward navigation.
- **Back behavior**: System back returns to the Stats Dashboard; regenerating never discards the previously shown report until the new one succeeds.

## §3. Sections + Components

1. **Verdict headline card** — best week, worst week, and top driver for the month; references `COMP / InsightCard` and `COMP / VerdictCard`; leads because the month's verdict is the reason the report exists.
   - touch target: informational card; the regenerate affordance inside keeps a 44pt target.
   - safe-area notes: the card clears the navigation bar and sensor housing; the headline wraps to two lines at large text sizes.
2. **Evidence figures** — weekly averages and driver deltas supporting the headline; references `COMP / SparkTile` for the paired week tiles; grouped under the verdict as proof, never the lead.
   - touch target: figure tiles are non-tappable; the selected week tile keeps a 44pt target.
   - safe-area notes: tiles keep readable margins at compact widths; the row scrolls horizontally in landscape without clipping.
3. **Threshold note** — generation rule stating the report needs sufficient entries in the prior month; shown in full only when the threshold is unmet, as a single line otherwise.
   - touch target: the log-now link inside keeps a 44pt target when shown.
   - safe-area notes: the note wraps cleanly and never collides with the evidence row.
4. **Share row** — export entry for the month's figures; grouped last because sharing follows understanding.
   - touch target: the row is 52pt tall with the full row tappable, clearing the 44pt floor.
   - safe-area notes: the row clears the home indicator; it stays reachable by scroll in landscape.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this screen presents a generated report with no input; the month arrives as a navigation parameter and figures are computed on-device, so no field exists to validate here | n/a | n/a | n/a | n/a |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Regenerate the monthly report | `F-020` | tap on the regenerate affordance | enabled always; recomputes from the current store | card shows skeleton briefly | headline and figures refresh with a [Toast §2.1] only when values changed [Haptic §3.1 Light] | report_compute_failed → "The report could not be generated." + keep the prior report and offer Retry |
| Share the monthly report | `F-020` | tap on the share row | enabled when the report holds a computed verdict | row highlights while the destination loads | FS-039 appears for file generation [Haptic §3.1 Light] | report_compute_failed → "The report could not be generated." + remain on this screen with Retry |

## §6. Screen States

- **loading**: skeleton over the verdict card while the month's aggregates are computed.
- **content**: verdict headline, evidence figures, threshold line, and share row all visible.
- **empty**: prior month holds too few entries — guidance names the shortfall with a log-now path instead of a verdict.
- **error**: "The report could not be generated." with a Retry control that recomputes from the store.
- **offline**: N/A — on-device aggregates need no connectivity; this screen performs no network call.
- **permission-denied**: N/A — reading local entries requires no system permission.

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
| report_compute_failed | "The report could not be generated." | Keep the prior report on screen; Retry recomputes without navigating away. |
| insufficient_month_entries | "This month needs more entries for a report." | Show the shortfall guidance with a log-now path; no retry applies until entries exist. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Verdict headline card | `IMMEDIATE` | The central question is how the month went; best week, worst week, and top driver answer it first. |
| Evidence figures | `CONTEXTUAL` | Read the moment the verdict surprises, skipped when it confirms memory. |
| Share row | `SECONDARY` | Follows understanding; leading with it would sell the report before it is read. |
| Regenerate affordance | `RARE` | Monthly figures change only through new entries, so recompute is occasional. |
| Threshold note | `RARE` | A single line once the threshold is met; full guidance only for thin months. |

| | |
|---|---|
| Counter Hypothesis | Anchor on the evidence figures as the hero, since weekly averages carry the most information. |
| Why it loses | Figures without a verdict force users to average weeks mentally; the verdict-first order converts the same data into a decision (protect what worked, fix what did not) at first glance. |
| Chosen anchor | Verdict headline card. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the prior month holds enough entries When FS-051 opens Then the verdict headline shows best week, worst week, and top driver above the figures.
2. Given the prior month is thin When this screen opens Then the shortfall guidance appears with a log-now path and no verdict.
3. Given computation fails When loading finishes Then the prior report stays visible with a Retry control.
4. Given the user taps the share row When the destination loads Then FS-039 opens for file generation.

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
