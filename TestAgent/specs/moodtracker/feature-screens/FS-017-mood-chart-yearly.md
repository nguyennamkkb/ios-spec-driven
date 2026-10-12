# Feature Screen — FS-017 Mood Chart Yearly

> **Per-screen build contract (Step 4).** Twelve-month average trend with year pager: the slow arc of the year at a glance.

---

## §1. Identity + Trace

- **ID**: `FS-017`
- **PRD feature group**: G3 Charts and Insights
- **Trace**: `UC-009` (yearly trend review) **+ `EI-004`** (insight cards read verdict-first: headline verdict, evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-017`
- **Necessity**: `distinct-object` — the year is its own review object with twelve monthly averages and a year pager; its slow-arc reading pattern has nothing in common with week or month inspection.

---

## §2. Entry / Exit

- **Entry points**: Yearly teaser on the Stats dashboard (`FS-014`); sideways arrival from `FS-016` when the month pager advances past December; deep-link from the monthly insight report's year-context link that cites the annual arc.
- **Exit targets**: Back to `FS-014`; tap on a logged month opens that month's daily chart (`FS-016`); tap on the pixels entry opens Year in Pixels (`FS-018`).
- **Back behavior**: Back returns to the Stats dashboard with the selected year retained, so reopening lands on the same annual arc.

---

## §3. Sections + Components

1. **Year pager header** — previous and next controls with the year label plus a months-logged caption, grouped because the caption explains how complete the arc is; references `COMP / SegmentBar`.
   - touch target: smallest tappable element is a pager arrow at 44pt.
   - safe-area notes: header clears the Dynamic Island in portrait; landscape keeps the year label centered with arrows at the edges.
2. **Yearly trend chart** — twelve monthly-average points with a connecting line, grouped alone so the slow arc gets the full width; references `COMP / MoodChart`.
   - touch target: smallest tappable element is a month point at 44pt hit area.
   - safe-area notes: chart stays inside margins at narrow widths; landscape stretches the arc without clipping the end months.
3. **Year summary strip** — best and worst month callouts plus months-logged count, grouped because all three describe the same twelve points; references `COMP / SparkTile`.
   - touch target: smallest tappable element is a month callout row at 46pt height.
   - safe-area notes: strip clears the tab bar and home indicator; rows reflow under larger text sizes without truncation.

---

## §4. Fields (typed)

n/a — year position and month-point selection are pager and highlight state in the view model; no typed input exists on this screen and nothing requires validation.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a (year arc is read-only review) | n/a | n/a | n/a | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Page to adjacent year | `F-012` | Tap pager arrow or swipe across the chart | A further year exists within stored history | Inline chart loading shimmer | Chart and summary strip render the new year [Transition §4.3 Fade] + [Haptic §3.0 Selection] | year-aggregate-failed → inline retry control over the chart |
| Inspect a month point | `F-012` | Tap a month point | The tapped month has at least one logged entry | No loading state; detail opens from cache | Month chart opens at that month [Haptic §3.1 Light] | year-aggregate-failed → highlight clears with a retry control |

---

## §6. Screen States

- **loading**: Chart-area shimmer plus a placeholder summary strip while year aggregates compute.
- **content**: Twelve monthly averages with trend plus summary strip, including partially logged years.
- **empty**: Year with zero entries — chart area shows the empty copy with a Log now control.
- **error**: Aggregation failed with a retry control scoped to the chart area.
- **offline**: Cached year renders with a [Banner §2.5] noting saved data is shown; all year data is local-only.
- **permission-denied**: N/A with reason — yearly aggregates need no system permission.

## §6.1 WF State Crosswalk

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

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| year-aggregate-failed | "This year could not be drawn." | Retry recomputes the year; the pager stays on the failed year so position is kept. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Yearly trend chart | `IMMEDIATE` | Answers the screen's central question — how did my year arc move month to month — in one shape. |
| Year summary strip | `CONTEXTUAL` | Names the best and worst months once the arc has landed, turning shape into memory. |
| Year pager header | `SECONDARY` | Enables travel for multi-year users; the current year's arc already answers on first view. |
| Pixels entry control | `PROGRESSIVE` | Invites the denser 365-day view only after the twelve-point arc is understood. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the best-and-worst-month callouts as the hero, leading with extremes. |
| Why it loses | Extremes without the arc invite misreading — a bad March looks like a bad year; the twelve-point shape keeps peaks and recoveries in proportion, which is the job of a yearly view. |
| Chosen anchor | Yearly trend chart. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a year with 9 logged months When the screen appears Then 9 month points draw with a trend plus a summary naming the best and worst month.
2. Given the previous arrow is enabled When the user taps it Then the chart renders the prior year with its own year label.
3. Given a logged month point When the user taps it Then the month chart opens at that month.
4. Given a year with zero entries When the screen appears Then the empty copy with a Log now control replaces the chart.

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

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
