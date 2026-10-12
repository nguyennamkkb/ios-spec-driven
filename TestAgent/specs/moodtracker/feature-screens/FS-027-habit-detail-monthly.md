# Feature Screen — FS-027 Habit Detail Monthly

## §1. Identity + Trace

- **ID**: `FS-027`
- **PRD feature group**: G4 Habits and Streaks
- **Trace**: `UC-014` (Product Truth source, PRD §5) + `EI-005` (perceptual rationale: streak and progress persist as ambient proof and never alarm, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-027`
- **Necessity**: `distinct-object`

## §2. Entry / Exit

- **Entry points**: From Habit List through the habit row navigation link with habit identifier param; from Habit Detail Weekly through the month segment navigation link with habit identifier and month param. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Back navigation returns to Habit Detail Weekly; entry from a deep link returns to Habit List.
- **Back behavior**: System back returns to the originating screen with the selected month retained for the session; exiting causes no data change.

## §3. Sections + Components

1. **Month verdict header** — habit name, month pager controls, and completion percent verdict referencing COMP / VerdictCard, grouped to answer how this month went before the grid.
   - touch target: month pager chevrons at 44pt each; habit name is non-interactive text and carries no target.
   - safe-area notes: header pins below the notch and Dynamic Island; no horizontal clipping at 390pt width.
2. **Monthly calendar grid** — one cell per day of the month reusing the COMP / WeekStrip day-cell grammar at month scale, grouped as the single tappable history surface.
   - touch target: every day cell at 44pt minimum, including missed days inside the 7-day backfill window.
   - safe-area notes: grid scrolls vertically clear of the home indicator; landscape keeps cells tappable without overlap.
3. **Month counters row** — completions count, longest run inside the month, and met percent referencing COMP / SparkTile, grouped as evidence beneath the grid.
   - touch target: exception — counters are read-only text with no target because they repeat computed values; the adjacent backfill hint row keeps 44pt height as the section minimum.
   - safe-area notes: row wraps to two lines under maximum text sizes without touching the home indicator.

## §4. Fields (typed)

n/a — this screen collects no persisted input. Month paging and day selection are transient selection state handled by §5 actions, and the habit identity arrives as a navigation param rather than a field.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — no persisted input on this screen; see reason above | — | — | — | — |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Switch month | `F-064` | Tap pager chevron | Always enabled when the calendar grid finished loading | Inline skeleton over the grid cells | Grid re-renders for the chosen month [Haptic §3.0 Selection] | month-load-failed → §7 row 1 |
| Open day backfill | `F-023` | Tap a missed day cell inside the 7-day window | Enabled only for missed days within 7 days of today; completed days and older misses stay disabled | Cell shows pressed state while the backfill write runs | Day marks completed and counters recompute with [Toast §2.1] + [Haptic §3.4 Success] | backfill-failed → §7 row 2 |
| Review month totals | `F-064` | Screen appears or month changes | Always enabled; read path with no guard | Counters row shows skeleton placeholders | Counters display completions, longest run, and met percent | month-load-failed → §7 row 1 |

## §6. Screen States

- **loading**: Skeleton placeholders over the grid cells and counters row while the month aggregates compute.
- **content**: Grid plus counters for the selected month, with backfill affordance on eligible missed days.
- **empty**: N/A with reason — a habit reaching this screen already owns check history or the current month grid; a month with zero completions still renders the grid with a backfill hint instead of an empty state.
- **error**: Month aggregates unreadable → error card with Retry that re-runs the month load.
- **offline**: N/A with reason — all habit data is on-device in MVP, so no network path exists to be offline from.
- **permission-denied**: N/A with reason — this screen requests no system permission.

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
| month-load-failed | Quoted copy: "Month data unavailable — try again." | Retry button re-runs the month load [Recovery §5.2 Retry button]; cancel returns to Habit Detail Weekly |
| backfill-failed | Quoted copy: "Backfill not saved — tap the day again." | Retry by tapping the same day cell; cancel leaves the day missed with no side effect |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Monthly calendar grid | `IMMEDIATE` | Answers the screen's central question — which days of this month the habit was met — at one glance |
| Month verdict header | `CONTEXTUAL` | Frames the grid with habit identity and completion percent once the grid has the eye |
| Month counters row | `SECONDARY` | Supplies exact totals only after the visual pattern lands |
| Backfill hint | `PROGRESSIVE` | Appears meaningfully only when missed days inside the repair window exist |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the month counters row — lead with completion percent and totals as the hero numbers |
| Why it loses | Totals without the day pattern hide the repair opportunity that UC-014 exists for; users would read a percent yet still hunt for which days to backfill |
| Chosen anchor | Monthly calendar grid |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a habit with checks in March When the screen opens for March Then every checked day renders marked and the counters match the March totals.
2. Given a missed day 3 days ago When the user taps that cell Then the day marks completed and the met percent recomputes.
3. Given a missed day 10 days ago When the user taps that cell Then nothing changes because the 7-day backfill window excludes it.
4. Given unreadable month aggregates When the screen loads Then the error card appears with a Retry control.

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
