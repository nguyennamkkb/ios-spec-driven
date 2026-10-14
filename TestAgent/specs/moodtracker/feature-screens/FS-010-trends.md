# Feature Screen — `FS-010` Trends

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-010`
- **PRD feature group**: History & Calendar
- **Trace**: `UC-006` (week/month trend charts: average, volatility, streak) **+ `EI-002`** (the pattern reads in one glance — here as aggregated shape, with numerals subordinate)
- **Status**: Draft
- **Necessity**: `decision-complexity` (comparing averages, volatility, and streaks across ranges needs dedicated space; folding it into History would drown the reel)
- **Wireframe**: `WF-010` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: tab bar via History area switcher (no params); `FS-008` navigator trends link (param: month); `FS-011` letter "see the shape" link (param: range)
- **Exit targets**: `FS-008` for the underlying month; tab bar to Today and Insights
- **Back behavior**: range changes replace state in place (no back-stack spam); leaving and returning restores the last range
- **Route table + time budget**: N/A with reason — not an entry-point screen (an analysis destination inside History)

## §3. Sections + Components

1. **Range control** — week/month selector using the reference-derived segmented idiom; grouped first because every chart below answers to the selected range
   - touch target: segments 44pt tall with full-segment hit areas
   - safe-area notes: top-anchored clear of the header; fixed across ranges so charts never jump position
2. **Average and volatility charts** — mood-average line with volatility band and streak readout; minimum evidence is the shape of the period, numerals subordinate per the scoreboard rejection
   - touch target: data points 44pt effective via nearest-point snapping; charts are explorable by VoiceOver as data tables
   - safe-area notes: charts span the readable width with edge padding; landscape keeps single-column shape, never a side table
3. **Streak readout** — current and longest streak with the dates that built them; grouped as the reward tail of the shape, linking back to the reel
   - touch target: readout row opens the contributing month on 44pt tap
   - safe-area notes: above the tab bar; never competes with the charts for first glance

## §4. Fields (typed)

n/a — range selection is a §5 action; no typed input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Switch trend range | `F-022` | tap segment | ≥1 sealed day in the account | brief recompute | charts redraw for the range | recompute-failed → previous range kept with inline retry |
| Open contributing month | `F-021` | tap streak row | streak exists | none | opens `FS-008` at that month | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: skeleton charts matching layout while aggregating (local compute, brief)
- **content**: range control + charts + streak readout (normal period with data)
- **empty**: fewer than 3 sealed days shows the shape scaffold with a "log to reveal" CTA (filter-empty vs never-created distinguished: never-created names logging, filter-empty names widening the range)
- **error**: recompute failure keeps the previous range with inline retry; charts never blank
- **offline**: full function (local aggregation)
- **permission-denied**: N/A with reason — trends need no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| recompute-failed | UI copy: "Trends hiccuped — showing the last range." | inline retry; previous range preserved, never a blank chart |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Average and volatility charts | `IMMEDIATE` | They answer the screen's central question — what shape my period has — and every other element serves them |
| Range control | `CONTEXTUAL` | The period question precedes the shape, but the control must quiet down once a range is chosen so charts win |
| Streak readout | `SECONDARY` | Reward tail for the shape; promoting it would repeat the streak-first inversion this concept rejects |
| Empty CTA | `CONTEXTUAL` | Visible only in the empty state, where logging is the single path to value |

**Counter Hypothesis** — the alternative was a statistics table first (averages, deviations, counts as rows). It loses because tables demand reading where the Day Reel promises glancing; the shape must win and numerals stay subordinate, with tables available to VoiceOver as the accessible equivalent rather than the visual lead.

| | |
|---|---|
| Counter hypothesis | Statistics table first: averages and deviations as rows |
| Why it loses | Demands reading where glancing was promised; buries the shape under numerals |
| Chosen anchor | Average and volatility charts |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a month of entries When Trends opens Then the average shape and volatility band render for the default range
2. Given the user switches range When recompute finishes Then all charts answer to the new range with the control position unchanged
3. Given fewer than 3 sealed days When Trends opens Then the scaffold shows a logging CTA instead of empty charts
4. Given a recompute failure When it occurs Then the previous range stays visible with an inline retry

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
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state`) + `alt-intent` — no aspect, prompt, or style here (Stage 5 owns the asset spec) (§10)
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
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
