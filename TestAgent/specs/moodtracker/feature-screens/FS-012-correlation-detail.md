# Feature Screen — `FS-012` Correlation Detail

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-012`
- **PRD feature group**: Insights & Correlations
- **Trace**: `UC-008` (correlate mood with sleep, steps, HRV, weather), `UC-013` (HealthKit reads feed correlations) **+ `EI-003`** (depth arrives as earned reward — this is the deep room behind the letter)
- **Status**: Draft
- **Necessity**: `decision-complexity` (one signal's evidence, strength wording, and data-source state needs dedicated space; folding it into the shelf would drown letters in charts)
- **Wireframe**: `WF-012` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-011` correlation card tap (param: signal id); `FS-010` Trends signal link (param: signal id)
- **Exit targets**: returns to the entry surface; `FS-024` for Health connect when a signal needs data it lacks
- **Back behavior**: close returns to the exact shelf or chart position; signal switches replace state in place
- **Route table + time budget**: N/A with reason — not an entry-point screen (a drill-down destination)

## §3. Sections + Components

1. **Signal verdict** — the plain-language finding ("low-sleep days skew heavy") with its strength wording; minimum evidence is one verifiable sentence, never a p-value
   - touch target: verdict non-interactive; adjacent signal switcher 44pt
   - safe-area notes: top-anchored below the header; verdict wraps at AX5 without clipping
2. **Evidence overlay** — mood series against the signal series across the shared dates; grouped as the proof the verdict stands on, explorable point by point
   - touch target: points 44pt effective via nearest-point snapping; VoiceOver exposes the paired table
   - safe-area notes: spans the readable width; landscape keeps the overlay shape, never a side table
3. **Source state row** — which data feeds the signal (HealthKit granted/denied, tags count, weather coverage) with the connect path when data is missing
   - touch target: connect control 44pt; granted sources show a non-interactive confirmed mark
   - safe-area notes: above the bottom edge; missing-data copy names exactly what is absent

## §4. Fields (typed)

n/a — signal choice is a §5 action; no typed input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Switch signal | `F-025` | tap signal | ≥2 signals available | brief recompute | overlay redraws for the signal | recompute-failed → previous signal kept with inline retry |
| Open Health connect | `F-026` | tap connect | signal data missing and source is HealthKit | none | opens `FS-024` scoped to the missing read | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: skeleton overlay while correlating (local compute, brief)
- **content**: verdict + overlay + source row (normal signal with data)
- **empty**: signal with no shared dates shows the overlay scaffold with a "log more to reveal" note (distinguished from failure: data-absent vs compute-failed)
- **error**: compute failure keeps the verdict area with inline retry; the shelf behind is untouched
- **offline**: full function (on-device series and engine)
- **permission-denied**: Health-denied signals show the source row as a connect prompt (soft-block inline, never a screen-level denial)

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| recompute-failed | UI copy: "This signal hiccuped — showing the last one." | inline retry; previous signal preserved |
| data-absent | UI copy: "Not enough shared days yet — keep logging." | connect path where a source is missing; logging CTA otherwise |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Signal verdict | `IMMEDIATE` | It answers the screen's central question — what this signal means for me — in words a tired user can absorb |
| Evidence overlay | `CONTEXTUAL` | Proof becomes relevant once the verdict is read; leading with series would demand analysis before understanding |
| Source state row | `SECONDARY` | Data plumbing matters only when it blocks the verdict; granted sources stay quiet by design |
| Signal switcher | `SECONDARY` | Comparison across signals is deliberate exploration, used after the first verdict lands |

**Counter Hypothesis** — the alternative was a multi-signal matrix (all correlations as competing mini-charts). It loses because simultaneous signals invite spurious-pattern reading and bury the one finding strong enough to act on; depth must be served one verdict at a time so the user leaves with a conclusion, not a puzzle.

| | |
|---|---|
| Counter hypothesis | Multi-signal matrix: all correlations as competing mini-charts |
| Why it loses | Invites spurious-pattern reading; buries the actionable verdict under parallel charts |
| Chosen anchor | Signal verdict |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a Premium signal with shared dates When the detail opens Then the plain-language verdict leads with the overlay beneath it
2. Given the user switches signal When recompute finishes Then verdict and overlay answer to the new signal
3. Given a Health-denied signal When the detail opens Then the source row offers the connect path inline
4. Given no shared dates When the detail opens Then the scaffold explains the gap instead of showing a failed chart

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
