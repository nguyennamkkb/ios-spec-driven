# Feature Screen — FS-026 Habit Detail Weekly

> **Per-screen build contract (Step 4).** Seven-column week grid with completion percent and 7-day backfill: one habit's week at a glance, repairable.

---

## §1. Identity + Trace

- **ID**: `FS-026`
- **PRD feature group**: G4 Habits and Streaks
- **Trace**: `UC-013` (missed-day backfill within 7 days) + `UC-014` (per-habit completion percent and day count) **+ `EI-005`** (streak and progress persist as ambient proof and never alarm)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-026`
- **Necessity**: `distinct-object` — the single habit's week is its own repairable object with a 7-column grid plus backfill window; that repair pattern fits no list context.

---

## §2. Entry / Exit

- **Entry points**: Tap on a habit row in the habit list (`FS-025`); tap on a habit name inside the monthly habit view (`FS-027` context) that resolves to this week's grid; deep-link from the streak-at-risk evening reminder naming the specific habit still open today.
- **Exit targets**: Back to the habit list with grid states reflected in the row checkboxes; sideways to the monthly habit view for the same habit; edit control opens the habit edit flow for rename, retarget, and archive.
- **Back behavior**: Back returns to the habit list keeping backfilled cells; recalculated percent travels back with the return so the list never shows a stale fraction.

---

## §3. Sections + Components

1. **Habit header** — habit name with completion percent and day count, grouped because all three identify and quantify the same habit; references `COMP / VerdictCard`.
   - touch target: smallest tappable element is the edit control at 44pt.
   - safe-area notes: header sits below the navigation bar clear of the Dynamic Island; landscape keeps the percent beside the name without clipping.
2. **Week grid** — seven day columns with done, missed, and future marks plus backfill affordance on missed days, grouped because the seven cells share one weekly rhythm; references `COMP / WeekStrip`.
   - touch target: smallest tappable element is a missed-day cell at 44pt.
   - safe-area notes: grid stays inside margins at narrow widths; cells never clip at the trailing edge in landscape; the grid clears the tab bar at its end.
3. **Backfill footnote** — one-line note on the 7-day repair window with a link to the monthly view, grouped because the window rule and the wider view travel together; references `COMP / CTAPill` for the monthly-view control.
   - touch target: smallest tappable element is the monthly-view control at 48pt height.
   - safe-area notes: footnote docks above the tab bar clear of the home indicator; text reflows under larger sizes without truncation.

---

## §4. Fields (typed)

n/a — grid cells are toggle targets and the backfill window is a date-range rule, not a typed field; this screen accepts no text, numeric, or date input.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a (cells are toggle targets) | n/a | n/a | n/a | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Backfill missed habit day | `F-023` | Tap a missed-day cell within the 7-day window | Cell is a missed day no older than 7 days and the habit is active | Inline spinner inside the tapped cell | Cell marks done and the header percent recalculates [Toast §2.1] + [Haptic §3.4 Success] | backfill-window-expired → cell keeps its missed mark with an explanatory note |
| Review habit statistics | `F-024` | Screen appears or retry control tapped | On-device store reachable | Grid-area loading shimmer | Grid plus percent and day count render current values [Haptic §3.1 Light] | habit-stats-failed → inline retry control over the grid |

---

## §6. Screen States

- **loading**: Grid-area shimmer plus a placeholder header while the week's cells and percent compute.
- **content**: Seven cells with done, missed, and future marks plus percent and day count.
- **empty**: Habit with no checks yet this week — cells show the fresh-week copy with today's cell emphasized; distinct from a failed load.
- **error**: Load failed with a retry control scoped to the grid area.
- **offline**: Cached week renders with a [Banner §2.5] noting saved data is shown; backfills queue locally so nothing is blocked.
- **permission-denied**: N/A with reason — habit statistics need no system permission.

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
| backfill-window-expired | "Only the last 7 days can be repaired." | Cell keeps its missed mark with the note; redirect into the monthly view for the longer history. |
| habit-stats-failed | "This week's grid could not be loaded." | Retry reloads from the on-device store; backfilled cells kept locally are preserved. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Week grid | `IMMEDIATE` | Answers the screen's central question — how did this habit's week go and what can I still repair — as one rhythm. |
| Habit header (percent + day count) | `CONTEXTUAL` | Quantifies the grid once the week's shape has landed; proof beside the repairable surface. |
| Missed-day backfill affordance | `PROGRESSIVE` | Appears on missed cells within the window to invite repair after the week is read. |
| Backfill footnote | `SECONDARY` | Explains the 7-day rule for users who attempt older repairs; the grid already answers without it. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the completion percent header as the hero, leading with the number. |
| Why it loses | A percent summarizes but cannot be repaired — users who see 71 percent still need the missed Tuesday cell in front of them; the number without the grid stalls the repair job this screen exists for. |
| Chosen anchor | Week grid. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 4 done days, 1 missed day, and 2 future days When the screen appears Then 7 cells render with those marks plus the percent and day count.
2. Given a missed-day cell 3 days old When the user taps it Then the cell marks done and the header percent recalculates with a confirmation.
3. Given a missed-day cell 9 days old When the user taps it Then the cell keeps its missed mark with the 7-day explanatory note.
4. Given a habit with no checks this week When the screen appears Then the fresh-week copy with today's cell emphasized replaces the marked grid.
5. Given the device is offline When a backfill is tapped Then the cell updates and the save queues locally with a banner noting saved data is shown.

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
