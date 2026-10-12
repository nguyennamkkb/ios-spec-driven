# Feature Screen — FS-023 Calendar Monthly

> **Per-screen build contract (Step 4).** Month grid with entry dots: the persistent history surface behind the Calendar tab.

---

## §1. Identity + Trace

- **ID**: `FS-023`
- **PRD feature group**: G7 History and Export
- **Trace**: `UC-002` (multi-entry day browsing through the month grid) **+ `EI-003`** (the week strip reads as one glanceable row; the selected day pops — applied here as the month grid reading as one surface with the selected day popping)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-023`
- **Necessity**: `persistent-state` — the Calendar tab is the durable history surface users return to across launches; its month grid with entry dots persists as the stable doorway into any past day.

---

## §2. Entry / Exit

- **Entry points**: Calendar tab in the 4-tab bar (Today, Stats, Calendar, More with center check-in control, per PRD §7.2); return from a day detail (`FS-024`) via back navigation that restores the selected day; deep-link from search results that cite a day in history.
- **Exit targets**: Tap on a logged day opens that day's detail (`FS-024`); center check-in control stays reachable through the tab bar; search entry inside history is reached through the timeline path, not from here.
- **Back behavior**: Tab root — this screen is the root of the Calendar stack, so back from here never leaves the tab; the selected month and day are retained.

---

## §3. Sections + Components

1. **Month pager header** — previous and next controls with the month and year label, grouped because travel and position are one gesture; references `COMP / SegmentBar` for the logged-days indicator.
   - touch target: smallest tappable element is a pager arrow at 44pt.
   - safe-area notes: header sits below the navigation bar clear of the Dynamic Island; landscape keeps arrows at the edges with the label centered.
2. **Month grid** — day cells with entry dots marking logged days and the selected day emphasized, grouped alone because the grid is the history surface itself; references `COMP / MoodGrid`.
   - touch target: smallest tappable element is a day cell at 44pt.
   - safe-area notes: grid stays inside margins at narrow widths; in landscape all columns remain reachable without clipping; the grid clears the tab bar at its end.
3. **Selected-day strip** — one-line summary of the selected day (entry count plus dominant mood) with an open control, grouped because the summary explains what the open control will show; references `COMP / CTAPill`.
   - touch target: smallest tappable element is the open control at 48pt height.
   - safe-area notes: strip docks above the tab bar clear of the home indicator; text reflows under larger sizes without truncation.

---

## §4. Fields (typed)

n/a — month position and day selection are pager and highlight state in the view model; the calendar takes no typed input and validates nothing.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a (grid position is selection state) | n/a | n/a | n/a | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Browse calendar month | `F-009` | Screen appears, pager arrow tapped, or retry control tapped | On-device store reachable | Grid-area loading shimmer | Month grid renders with entry dots plus the selected-day strip [Transition §4.3 Fade] + [Haptic §3.0 Selection] | calendar-load-failed → inline retry control over the grid |
| Select day in grid | `F-009` | Tap a day cell | Grid for the current month is rendered | No loading state; selection applies in place | Cell emphasizes and the strip names that day's count and dominant mood [Haptic §3.1 Light] | calendar-load-failed → selection clears with a retry control |

---

## §6. Screen States

- **loading**: Grid-area shimmer while the month's entry dots compute.
- **content**: Month grid with dots on logged days plus the selected-day strip.
- **empty**: Month with zero entries — grid renders without dots and the strip shows the never-logged copy with a Log now control.
- **error**: Load failed with a retry control scoped to the grid area.
- **offline**: Cached month renders with a [Banner §2.5] noting saved data is shown; calendar data is local-only so selection keeps working.
- **permission-denied**: N/A with reason — calendar browsing needs no system permission.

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
| calendar-load-failed | "This month could not be loaded." | Retry reloads from the on-device store; the pager stays on the failed month so position is kept. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Month grid with entry dots | `IMMEDIATE` | Answers the screen's central question — which days hold history — as one surface. |
| Selected-day strip | `CONTEXTUAL` | Names the selected day's count and mood once a day is chosen, bridging grid and detail. |
| Month pager header | `SECONDARY` | Enables travel across months for returning historians; the current month already answers on first view. |
| Never-logged copy | `PROGRESSIVE` | Appears only for empty months to invite the first log without burdening months that hold history. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on an agenda-style day list beneath a compact calendar, leading with entries. |
| Why it loses | A list previews only a handful of days and moves the month pattern below the fold; the dot grid shows coverage for all thirty days at once, which is the doorway job of a history surface. |
| Chosen anchor | Month grid with entry dots. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a month with entries on 10 days When the screen appears Then 10 cells carry dots and the selected-day strip names the selected day.
2. Given a logged day cell When the user taps it Then the cell emphasizes and the strip names that day's count and dominant mood.
3. Given the open control on the strip When the user taps it Then that day's detail opens with its entries in time order.
4. Given a month with zero entries When the screen appears Then the grid shows no dots and the strip shows the never-logged copy with a Log now control.
5. Given the device is offline When a cached month opens Then the cached grid renders with a banner noting saved data is shown.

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
