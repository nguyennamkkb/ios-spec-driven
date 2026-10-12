# Feature Screen — FS-010 Timeline Entries

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-010`
- **PRD feature group**: G7 History and Export
- **Trace**: `UC-022` (Product Truth source, PRD §5) + `EI-006` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: empty states show the next action, never blank pastel)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-010`
- **Necessity**: `persistent-state`
- **PRD §8 position**: Row 10, Timeline Entries, reverse-chron list with day groups, follows Home Today.

---

## §2. Entry / Exit

- **Entry points**: Navigation link from the `FS-005` timeline card; return from `FS-012` after detail viewing or delete-with-undo; return from `FS-011` after a search session; mood-badge filter entry from Stats charts carrying a preselected mood filter.
- **Exit targets**: Entry row opens `FS-012` with the entry identifier; search control opens `FS-011`; filter chips apply in place without leaving.
- **Back behavior**: Returns to the origin — `FS-005` for direct visits, `FS-011` resuming the prior query for search returns; scroll position and applied filters are preserved.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: the timeline lives one step down from the Today tab outside the 4-tab structure (Today, Stats, Calendar, More) and always returns to it.

---

## §3. Sections + Components

1. **Timeline header zone** — Entry count plus search control plus active-filter indicator.
   - touch target: search control at 48pt; filter indicator tappable across 44pt to clear; smallest element meets the minimum.
   - safe-area notes: top-anchored below the notch and Dynamic Island; spans leading and trailing insets; landscape keeps header pinned while the list scrolls.
2. **Mood filter chips zone** — Per-mood chips (Great, Good, Low, Down) plus a clear control, multi-behavior single-select.
   - touch target: each chip padded to 44pt; clear control at 44pt; smallest element meets the minimum.
   - safe-area notes: horizontally scrolling strip inside insets, clear of the notch; landscape keeps chips reachable without vertical growth.
3. **Day-grouped list zone** — Reverse-chron entries grouped under day headers, newest first, same-day entries ordered by time.
   - touch target: each entry row is a 64pt tappable area opening detail; day headers are static text.
   - safe-area notes: list scrolls behind the home indicator with end-padding so the last row clears it; landscape preserves row legibility inside insets.

---

## §4. Fields (typed)

n/a — this screen captures no typed input. Mood chips are selection actions (see §5), day grouping is derived from stored timestamps, and text search belongs to `FS-011`.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Browse timeline | `F-039` | Arrival, scroll, or day-group expand | Local store readable | List resolving; waiting placeholders on first load | Reverse-chron day groups rendered with entry counts | `timeline_read_failed` → error message + retry (see §7) |
| Filter timeline by mood | `F-015` | Tap on a mood chip (tap again, or tap clear, to release) | List loaded | Chip applies at once; brief waiting state on large histories | List filters to the chosen mood with the chip in active state | `filter_yields_empty` → filter-empty copy with a clear control (see §7) |

---

## §6. Screen States

- **loading**: List resolving — waiting placeholders for rows while entries load from the local store.
- **content**: Day-grouped entry rows with header count, newest first.
- **empty**: Two variants — never-created ("No entries yet — log your first mood" with a CTA per `EI-006`) versus filter-empty ("No Great entries" with a clear control).
- **error**: Timeline read failure — message plus retry control (see §7).
- **offline**: Full content from the local store; no network dependency per PRD §7.3, so offline renders identically with no banner.
- **permission-denied**: N/A — no permission gates history browsing.

### §6.1 WF State Crosswalk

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
| `timeline_read_failed` | "Timeline could not load. Try again." | Retry control reloads from the local store; persistent failure directs to reinstall. |
| `filter_yields_empty` | "No entries match this filter." | Not an error: filter-empty copy with a clear control restoring the full list. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Day-grouped entry rows | `IMMEDIATE` | Answers the screen's central question — what did I log — for every visitor, browser or hunter alike. |
| Mood filter chips | `CONTEXTUAL` | Power tool for returning hunters narrowing history; meaningless before the list it narrows. |
| Timeline header (count + search) | `SECONDARY` | Orientation chrome (how many, where to search); supports without competing. |
| Clear-filter control | `RARE` | Visible only while a filter is active; otherwise absent by design. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Filter-first anchor: mood chips as the hero element, list compressed beneath. |
| Why it loses | Most visits are open-ended browsing (therapy prep, reminiscing), not filtered hunts; leading with filters taxes every browser for the sake of occasional hunters and duplicates the Stats badge-filter entry. |
| Chosen anchor | Day-grouped entry rows |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given saved entries across days When the timeline opens Then day-grouped rows render newest-first with same-day entries ordered by time.
2. Given a mood chip tapped When the filter applies Then only that mood's entries show with the chip in active state.
3. Given a filter with zero matches When applied Then filter-empty copy with a working clear control appears.
4. Given zero entries ever When the timeline opens Then the never-created card with a log CTA appears instead of a blank list.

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
