# Feature Screen — FS-031 Sleep Stress Log

## §1. Identity + Trace

- **ID**: `FS-031`
- **PRD feature group**: G2 Context Enrichment
- **Trace**: `UC-005` (Product Truth source, PRD §5) + `EI-008` (perceptual rationale: object reading is headline-first — current log state first, entry controls below, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-031`
- **Necessity**: `focus-task`

## §2. Entry / Exit

- **Entry points**: From the More tab through the sleep-and-stress row navigation link; from Entry Detail through the backfill-context navigation link with entry date param. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Save returns to the originating screen with the backfilled values reflected; cancel returns with values unchanged.
- **Back behavior**: System back with unsaved changes abandons the draft and returns; with no changes it exits silently with no side effects.

## §3. Sections + Components

1. **Sleep section** — hours stepper in half-hour increments with a duration readout, grouped as the quantitative half of the backfill task.
   - touch target: stepper increment and decrement controls at 44pt each; quick-pick duration rows at 44pt height.
   - safe-area notes: section starts below the notch and Dynamic Island; readout stays legible at maximum text sizes without clipping.
2. **Stress section** — five-level stress selector referencing COMP / MoodChip selection grammar, grouped as the qualitative half beside sleep.
   - touch target: each stress level option at 44pt minimum.
   - safe-area notes: options wrap to two rows under large text sizes clear of the home indicator; landscape keeps all five tappable.
3. **Confirm section** — save control referencing COMP / CTAPill plus a discard control, grouped last as the commit point for the backfill.
   - touch target: save control at 52pt height minimum inside the thumb zone; discard control at 44pt minimum.
   - safe-area notes: confirm section floats clear of the home indicator and stays above the keyboard.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| sleep_hours | decimal hours | yes — backfill must record a duration | From 0 to 16 inclusive in 0.5 increments | err_sleep_range |
| stress_level | int | yes — backfill must record a level | Integer from 1 to 5 inclusive | err_stress_range |
| log_date | ISO8601 calendar date | yes — defaults to today so backfill lands on the intended day | Must not be a future date | err_log_date_future |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save sleep-stress log | `F-061` | Tap save control | Enabled when sleep_hours and stress_level are set and log_date is not future | Save control shows progress inline [Progress Inline §2.7] | Returns with values stored plus [Toast §2.1] and [Haptic §3.4 Success] | sleep-stress-save-failed → §7 row 1 |
| Pick log date | `F-061` | Tap the date row | Always enabled for today and past dates | No loading; date applies instantly | Date row shows the chosen day with [Haptic §3.0 Selection] | n/a — local date selection cannot fail |
| Discard backfill | `F-061` | Tap discard control | Always enabled | No loading | Returns with values unchanged | n/a — discard performs no write |

## §6. Screen States

- **loading**: N/A with reason — the editor opens from local defaults with no fetch, so no loading state exists.
- **content**: Sleep stepper, stress selector, date row, and confirm controls, prefilled when values already exist for the date.
- **empty**: N/A with reason — unset sleep and stress are the normal starting content with the save control as the next action, not an empty state.
- **error**: Save failure keeps entered values with an inline error and Retry on the save control.
- **offline**: N/A with reason — backfill writes to the on-device store with no network dependency.
- **permission-denied**: N/A with reason — logging sleep and stress requests no system permission.

### §6.1 WF State Crosswalk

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
| sleep-stress-save-failed | Quoted copy: "Sleep and stress not saved — try again." | Retry re-attempts the save with values intact [Recovery §5.2 Retry button]; cancel returns with values unchanged |
| sleep-stress-invalid | Quoted copy: "Set sleep hours and a stress level first." | Inline error under the unfinished section [Inline Error §2.3]; save stays disabled until valid |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Save control | `IMMEDIATE` | Answers the screen's central question — committing the backfill — as the headline-first commitment this editor promises |
| Sleep section | `CONTEXTUAL` | Carries the quantitative input the save commits once intent is set |
| Stress section | `CONTEXTUAL` | Carries the qualitative input alongside sleep with equal weight |
| Discard control | `RARE` | Serves the infrequent abandon path without competing with saving |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the sleep stepper readout — lead with a large duration numeral celebrating the logged night |
| Why it loses | A readout-first layout rewards the current value instead of the pending task; users repairing a stressful week need the commit control dominant, not admiration of last night's hours |
| Chosen anchor | Save control |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 7.5 sleep hours and stress level 4 for yesterday When the user saves Then Entry Detail for yesterday shows both values.
2. Given sleep set beyond 16 hours When the stepper renders Then the value clamps at 16 with the range error shown.
3. Given a future date picked When the date row renders Then save stays disabled with the future-date error.
4. Given a failed save with values entered When the user taps Retry Then values persist and the save re-attempts.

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
