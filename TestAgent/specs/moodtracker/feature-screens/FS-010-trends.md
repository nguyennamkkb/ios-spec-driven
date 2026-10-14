# Feature Screen — `FS-010` Trends

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-010`
- **PRD feature group**: History & Calendar
- **Trace**: `UC-006` (week/month trend charts: average, volatility, streak) **+ `EI-004`** (accumulated history reads as visible evidence beside any pattern it supports). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-007` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-object` (the trajectory entity — average, volatility, streak — with its own range controls and comparisons, distinct from the calendar object)

---

## §2. Entry / Exit

- **Entry points**: `FS-008` Trends affordance (params: range preset from grid scope); `FS-011` insight drill-down (params: metric focus)
- **Exit targets**: metric tap → `FS-011` scoped to that metric (Premium) or locked teaser; tab bar to `FS-005` / `FS-008` / `FS-011`
- **Back behavior**: pushed from History/Insights → Back pops to origin with range intact; tab-root arrival → system back backgrounds
- **Route table + time budget**: N/A with reason — analysis destination reached from review tabs, not a gated entry point

---

## §3. Sections + Components

1. **Trajectory charts** — mood average line + volatility band over week/month ranges with the range switch riding beside the charts it re-cuts (canvas_15 and canvas_18 toggle placement) and per-weekday average bars beneath the curve as the weekday read (canvas_14 average-by-day-of-week bars); evidence and claim co-visible per EI-004 on a single-direction five-level scale (canvas_09 craft rule)
   - touch target: range segments ≥44pt; chart scrub handle ≥44pt
   - safe-area notes: charts keep 16pt margins; scrub readout never under Dynamic Island
2. **Streak + distribution summary** — current streak, best streak, and per-anchor counts composed as the motivational caption beneath the curves (canvas_17 STORIES counts as the teaser carrier; canvas_14 goal ring as the commitment object); the caption supports the trajectory decision without ever bidding against it for the opening glance
   - touch target: summary rows read-only except streak-share affordance ≥44pt
   - safe-area notes: summary stacks below charts; identical portrait/landscape order

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| range | enum (week / month) | no, default week | — | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Switch range | `F-012` | tap range segment | always | quick recompute skeleton | charts repaint | n/a — local compute |
| Scrub trajectory | `F-012` | drag scrub handle | chart rendered | none | readout follows finger | n/a — local |
| Share streak | `F-013` | tap share affordance | streak ≥2 | none | system share sheet | share-unavailable → inline note (§7) |

---

## §6. Screen States

- **loading**: range recompute skeleton (initial render from cache)
- **content**: charts + summary (resting state)
- **empty**: fewer than 3 entries: coaching + shortcut to `FS-005` (never bare axes)
- **error**: compute-failed → inline retry (§7)
- **offline**: content (identical — all local math)
- **permission-denied**: N/A with reason — analysis requests nothing

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| compute-failed (corrupt series) | UI copy: "Trends need a moment — retry?" | inline Retry; charts keep last good render meanwhile |
| share-unavailable (no share targets) | UI copy: "Nothing to share to right now." | inline note; streak itself unaffected |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Trajectory charts | `IMMEDIATE` | the heading question — where recent weeks are moving — is the analytical decision this destination exists to settle, curve first and numbers as caption |
| Range switch | `CONTEXTUAL` | week/month framing lives beside the curves it re-cuts, so re-framing the evidence never becomes its own errand |
| Streak summary | `SECONDARY` | the streak caption returns motivational value for the logging habit without ever splitting the opening glance with the curves |
| Share streak | `RARE` | social export serves a rare celebration task that must never tax the analytical read of the trajectory |

**Counter Hypothesis** — Supporting screen (short): stat-tiles-first (big numbers with charts below) was on the table; it loses because a naked average hides the shape of the weeks behind it (canvas_14 weekday bars exist precisely to show that shape, and the volatility band disciplines the line) — the curve first, the numbers as its caption.

| | |
|---|---|
| Counter hypothesis | Stat tiles dominate (numbers first, charts below) |
| Why it loses | Bare averages hide crash weeks inside calm means; the curve plus its band carries the shape that numbers alone erase |
| Chosen anchor | Trajectory charts |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 30 entries When Trends opens Then average line plus volatility band render for the default week range.
2. Given month range When selected Then charts recompute without losing the scrub position.
3. Given fewer than 3 entries When Trends opens Then coaching plus a shortcut to `FS-005` appear instead of bare axes.
4. Given streak share When tapped with streak ≥2 Then the system share sheet opens with the streak card.

---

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
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state` / `brand`) + `alt-intent` + `source` (`produced` / `in-app`) — no aspect, prompt, or style here (Stage 5 owns the asset spec). `source: produced` obliges a Stage-5 `AST-XXX` row; a missing `source` reads as `produced` (§10)
- [x] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [x] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [x] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [x] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [x] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [x] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [x] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [x] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted user-facing copy is the only exception and is marked as such (§10)
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
