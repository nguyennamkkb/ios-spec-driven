# Feature Screen — FS-015 Mood Chart Weekly

> **Per-screen build contract (Step 4).** Single-week line and bar chart with day pager: spot a dip within days.

---

## §1. Identity + Trace

- **ID**: `FS-015`
- **PRD feature group**: G3 Charts and Insights
- **Trace**: `UC-008` (weekly line-bar review with week pager and empty state) **+ `EI-004`** (insight cards read verdict-first: headline verdict, evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-015`
- **Necessity**: `distinct-object` — the week is its own review object with a pager, a line-bar toggle, and per-day values; folding it into the dashboard would collapse two different granularities into one context.

---

## §2. Entry / Exit

- **Entry points**: Weekly teaser on the Stats dashboard (`FS-014`); return from the weekly insight card that cites this week's chart; deep-link from the streak-at-risk evening reminder when the current week is the relevant range.
- **Exit targets**: Back to `FS-014` with the dashboard scroll position restored; sideways to `FS-016` when the user advances the pager past the newest week into month scope; center check-in control remains reachable through the tab bar.
- **Back behavior**: Back returns to the Stats dashboard without losing the selected week, so reopening this screen lands on the same week.

---

## §3. Sections + Components

1. **Week pager header** — previous and next controls with the current week label, grouped with the range caption because paging and position belong to one navigation gesture; references `COMP / SegmentBar` for the logged-days indicator.
   - touch target: smallest tappable element is a pager arrow at 44pt.
   - safe-area notes: header sits below the navigation bar clear of the Dynamic Island; landscape keeps arrows reachable at both edges.
2. **Weekly chart** — line and bar rendering of the seven day values with a line-bar toggle, grouped because the toggle only changes this chart's encoding; references `COMP / MoodChart`.
   - touch target: smallest tappable element is the line-bar toggle segment at 44pt.
   - safe-area notes: chart keeps full width inside margins and never clips at narrow widths; landscape stretches the chart while the verdict line stays above it.
3. **Day value list** — one row per day with its mood value, tuned so VoiceOver reads each day value in order, grouped because the list is the accessible equivalent of the chart.
   - touch target: smallest tappable element is a day row at 46pt height.
   - safe-area notes: last row clears the tab bar and home indicator; rows reflow under larger text sizes without truncation.

---

## §4. Fields (typed)

n/a — week position and line-bar toggle are transient view state held by the view model, not typed user inputs; nothing here needs validation or an error key.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a (pager and toggle are view state) | n/a | n/a | n/a | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Page to adjacent week | `F-010` | Tap pager arrow or swipe across the chart | A further week exists in that direction within stored history | Inline chart loading shimmer | Chart and day list render the new week [Transition §4.3 Fade] + [Haptic §3.0 Selection] | week-aggregate-failed → inline retry control over the chart |
| Toggle line-bar encoding | `F-010` | Tap the line-bar toggle | Current week aggregates are loaded | No loading state; encoding swaps in place | Chart re-renders in the chosen encoding with values unchanged [Haptic §3.1 Light] | week-aggregate-failed → toggle stays on the last good encoding with a retry control |

---

## §6. Screen States

- **loading**: Chart-area shimmer plus placeholder day rows while the week aggregates compute.
- **content**: Seven day values rendered as chart plus list, including partially logged weeks.
- **empty**: Week with zero entries — chart area shows the empty copy with a Log now control per PRD acceptance for `UC-008`.
- **error**: Aggregation failed with a retry control scoped to the chart area.
- **offline**: Cached week renders with a [Banner §2.5] noting saved data is shown; paging across cached weeks keeps working, uncached weeks show the empty copy.
- **permission-denied**: N/A with reason — weekly aggregates need no system permission.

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
| week-aggregate-failed | "This week could not be drawn." | Retry recomputes the week; the pager stays on the failed week so no position is lost. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Weekly line-bar chart | `IMMEDIATE` | Answers the screen's central question — how did this week move day by day — at a glance. |
| Week pager header | `CONTEXTUAL` | Positions the chart in time; needed for travel across weeks but secondary to the current week's shape. |
| Line-bar toggle | `SECONDARY` | Serves encoding preference for returning users; the default encoding already answers on first view. |
| Day value list | `PROGRESSIVE` | Gives precise per-day values and VoiceOver access once the chart shape has landed. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the day value list as the hero, leading with precise numbers. |
| Why it loses | Seven precise rows demand reading where a shape gives the dip in one glance; the list also duplicates what VoiceOver already provides as the accessible path, so leading with it taxes sighted users without helping anyone. |
| Chosen anchor | Weekly line-bar chart. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a week with 5 logged days When the screen appears Then the chart draws 5 day values and the list reads each day value in order.
2. Given the next arrow is enabled When the user taps it Then the chart renders the adjacent week with its own week label.
3. Given a week with zero entries When the screen appears Then the empty copy with a Log now control replaces the chart.
4. Given the line-bar toggle When the user taps it Then the encoding swaps while all seven day values stay identical.
5. Given the device is offline When a cached week opens Then the cached chart renders with a banner noting saved data is shown.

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
