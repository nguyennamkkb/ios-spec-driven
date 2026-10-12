# Feature Screen — FS-034 Streak View

## §1. Identity + Trace

- **ID**: `FS-034`
- **PRD feature group**: G4 Habits and Streaks
- **Trace**: `UC-015`, `UC-018` (Product Truth source, PRD §5) + `EI-001`, `EI-005` (perceptual rationale: the headline numeral dominates as ambient proof that never alarms, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-034`
- **Necessity**: `distinct-object`

## §2. Entry / Exit

- **Entry points**: From Stats Dashboard through the streak card navigation link; from Home through the hero streak navigation link; from the Live Activity through its tap navigation link with no params. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Back navigation returns to Stats Dashboard or Home depending on origin.
- **Back behavior**: System back returns to the originating screen; this screen writes nothing so exit carries no side effects.

## §3. Sections + Components

1. **Headline section** — current streak numeral with today-state line referencing COMP / VerdictCard, grouped to deliver the verdict before any breakdown.
   - touch target: exception — the numeral is read-only proof with no target; the adjacent range control at 44pt minimum is the section minimum.
   - safe-area notes: headline pins below the notch and Dynamic Island; numeral scales with large text sizes without clipping at 390pt width.
2. **Counters section** — best streak, total logged days, and perfect weeks referencing COMP / SparkTile, grouped as the evidence row under the headline.
   - touch target: exception — counters are read-only text with no targets; the section keeps 44pt row height for rhythm.
   - safe-area notes: tiles wrap to two rows under maximum text sizes clear of the home indicator.
3. **Live Activity section** — Live Activity status row with enable control for the on-screen streak, grouped apart because it governs a system surface rather than history.
   - touch target: enable control at 44pt minimum; status row at 44pt height minimum.
   - safe-area notes: section sits clear of the home indicator; landscape keeps the control tappable.

## §4. Fields (typed)

n/a — this screen collects no persisted input. Range selection and the Live Activity toggle are transient controls handled by §5 actions, and all numerals are computed from the on-device entry store.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — no persisted input on this screen; see reason above | — | — | — | — |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Refresh streak counters | `F-027` | Screen appears or user pulls to refresh | Always enabled; read path with no guard | Counters show skeleton placeholders | Headline plus counters display current values with [Haptic §3.1 Light] on manual refresh | streak-load-failed → §7 row 1 |
| Change range | `F-027` | Tap a range option | Always enabled when counters finished loading | Counters show skeleton placeholders | Counters recompute for the chosen range | streak-load-failed → §7 row 1 |
| Toggle Live Activity streak | `F-028` | Flip the Live Activity enable control | Always enabled on supported devices; unsupported devices show the row disabled with reason | Control animates while the system registration runs | Status row reflects the live state plus [Toast §2.1] and [Haptic §3.4 Success] | live-activity-failed → §7 row 2 |

## §6. Screen States

- **loading**: Skeleton over the headline numeral and counters while streak aggregates compute.
- **content**: Headline numeral with today state, counters row, and Live Activity section.
- **empty**: Zero logged days shows the headline at zero with a log-today next action, per the EI-006-adjacent never-blank rule; the screen never renders blank.
- **error**: Streak aggregates unreadable → error card with Retry that re-runs the streak load.
- **offline**: N/A with reason — streaks compute from the on-device store with no network dependency.
- **permission-denied**: N/A with reason — viewing streaks requests no system permission; Live Activity availability is a capability, not a permission, and is shown inline.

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
| streak-load-failed | Quoted copy: "Streaks unavailable — try again." | Retry re-runs the streak load [Recovery §5.2 Retry button]; cancel returns to the originating screen |
| live-activity-failed | Quoted copy: "Live Activity off — try again." | Retry re-attempts registration; cancel leaves the streak visible in-app with the system surface off |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Headline section | `IMMEDIATE` | Answers the screen's central question — the current streak — as the dominant numeral EI-001 and EI-005 demand |
| Counters section | `CONTEXTUAL` | Supplies best, total, and perfect-week evidence once the headline lands |
| Live Activity section | `SECONDARY` | Governs a companion system surface that matters only after the streak itself is understood |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the counters section — lead with a four-tile grid of best, total, perfect weeks, and met percent as a dashboard |
| Why it loses | A dashboard-first layout splits attention across four equal numbers and hides the single verdict; broken streaks would read as failure across tiles instead of calm ambient proof, violating EI-005 |
| Chosen anchor | Headline section |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 12 consecutive logged days When the screen opens Then the headline shows 12 with today marked logged.
2. Given a streak broken yesterday When the screen opens Then the headline shows the reset count in calm secondary wording with no alarming language.
3. Given Live Activity enabled When the streak extends by logging today Then the system surface updates alongside the headline.
4. Given unreadable streak aggregates When the screen loads Then the error card appears with a Retry control.
5. Given zero logged days When the screen opens Then the headline shows zero with a log-today next action.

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
