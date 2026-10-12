# Feature Screen — FS-016 Mood Chart Monthly

> **Per-screen build contract (Step 4).** Single-month daily-dot chart with month pager: compare exam weeks against holiday weeks inside one month.

---

## §1. Identity + Trace

- **ID**: `FS-016`
- **PRD feature group**: G3 Charts and Insights
- **Trace**: `UC-008` (monthly line-bar review with month pager) **+ `EI-004`** (insight cards read verdict-first: headline verdict, evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-016`
- **Necessity**: `distinct-object` — the month is its own review object with up to 31 daily values and a month pager; its density and travel pattern differ from the 7-day week enough to need a separate context.

---

## §2. Entry / Exit

- **Entry points**: Monthly teaser on the Stats dashboard (`FS-014`); sideways arrival from `FS-015` when the week pager advances beyond the newest week into month scope; deep-link from the monthly insight report (`FS-051` context) that cites this month's chart as evidence.
- **Exit targets**: Back to `FS-014`; sideways to `FS-017` when the month pager advances past December into year scope; tap on a logged day opens that day's entries through the calendar day detail (`FS-024`).
- **Back behavior**: Back returns to the Stats dashboard with the selected month retained, so reopening lands on the same month.

---

## §3. Sections + Components

1. **Month pager header** — previous and next controls with the month and year label plus a logged-days caption, grouped because position and coverage describe the same range; references `COMP / SegmentBar`.
   - touch target: smallest tappable element is a pager arrow at 44pt.
   - safe-area notes: header clears the Dynamic Island in portrait; in landscape the label stays centered while arrows dock at the edges.
2. **Month summary strip** — month average plus logged-day count plus best and worst day callouts, grouped second because the strip is the verdict this screen promises first; references `COMP / SparkTile`.
   - touch target: smallest tappable element is the best-day row at 46pt height.
   - safe-area notes: strip sits below the header clear of the tab bar and home indicator; text reflows under larger sizes without truncation.
3. **Monthly dot chart** — one dot per calendar day with connecting trend, grouped last as the evidence behind the verdict above; references `COMP / MoodChart`.
   - touch target: exception — day dots render near 12pt and thirty-one 44pt targets cannot fit a 390pt width, so taps resolve to the nearest logged day within the tapped column while the 44pt month-column headers carry coarse travel; rationale recorded here.
   - safe-area notes: chart keeps inside margins at narrow widths and stretches in landscape; dots never clip at the trailing edge.

---

## §4. Fields (typed)

n/a — month position and dot selection are pager and highlight state owned by the view model; this screen takes no typed input and validates nothing.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a (month pager owns position state) | n/a | n/a | n/a | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Page to adjacent month | `F-011` | Tap pager arrow or swipe across the chart | A further month exists within stored history | Inline chart loading shimmer | Chart and summary strip render the new month [Transition §4.3 Fade] + [Haptic §3.0 Selection] | month-aggregate-failed → inline retry control over the chart |
| Highlight a day dot | `F-011` | Tap a day dot | The tapped day has at least one logged entry | No loading state; highlight applies in place | Dot highlights and the summary strip names that day's value [Haptic §3.1 Light] | month-aggregate-failed → highlight clears with a retry control |
| Open day entries | `F-008` | Tap a logged day | The tapped day holds at least one entry | No loading state; direct navigation | That day's entries open through the calendar day detail (`FS-024`) [Haptic §3.1 Light] | `day_open_failed` → inline message + stay on the chart (see §7) |

---

## §6. Screen States

- **loading**: Chart-area shimmer plus a placeholder summary strip while month aggregates compute.
- **content**: Daily dots with connecting trend plus summary strip, including partially logged months.
- **empty**: Month with zero entries — chart area shows the empty copy with a Log now control.
- **error**: Aggregation failed with a retry control scoped to the chart area.
- **offline**: Cached month renders with a [Banner §2.5] noting saved data is shown; paging across cached months keeps working.
- **permission-denied**: N/A with reason — monthly aggregates need no system permission.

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
| month-aggregate-failed | "This month could not be drawn." | Retry recomputes the month; the pager stays on the failed month so position is kept. |
| `day_open_failed` | "That day could not be opened." | Stay on the chart; retry the tap after the store settles. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Month summary strip | `IMMEDIATE` | Answers the screen's central question — was this a good or bad month — before the eye decodes thirty-one dots. |
| Monthly dot chart | `CONTEXTUAL` | Proves the verdict with the within-month swing once the headline has landed. |
| Month pager header | `SECONDARY` | Enables travel across months for returning comparers; the current month already answers on first view. |
| Day dot highlight | `PROGRESSIVE` | Rewards curious taps with a precise day value without burdening the first glance. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the monthly dot chart as the hero, leading with the full 31-day shape. |
| Why it loses | Chart-first buries the verdict under thirty-one dots; the compare-weeks job needs the average-plus-extremes verdict before decoding daily detail, and the dots prove rather than promise. |
| Chosen anchor | Month summary strip. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a month with 20 logged days When the screen appears Then 20 dots draw with a trend plus a summary naming the average and logged-day count.
2. Given the previous arrow is enabled When the user taps it Then the chart renders the prior month with its own month and year label.
3. Given a logged day dot When the user taps it Then the dot highlights and the strip names that day's value.
4. Given a month with zero entries When the screen appears Then the empty copy with a Log now control replaces the chart.
5. Given the device is offline When a cached month opens Then the cached dots render with a banner noting saved data is shown.
6. Given a logged day When the user taps through to entries Then `FS-024` opens that day's entries.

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
