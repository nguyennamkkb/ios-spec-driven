# Feature Screen — FS-024 Day Detail From Calendar

> **Per-screen build contract (Step 4).** One selected day's entries in time order: exam morning stays separate from exam evening.

---

## §1. Identity + Trace

- **ID**: `FS-024`
- **PRD feature group**: G7 History and Export
- **Trace**: `UC-002` (multi-entry day with count and time order) **+ `EI-003`** (the week strip reads as one glanceable row; the selected day pops — applied here as the day's entries reading as one ordered list under the popped day header)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-024`
- **Necessity**: `distinct-object` — the single day is its own browsable object with entry count and time order; it answers a different question than the month grid that leads into it.

---

## §2. Entry / Exit

- **Entry points**: Tap on a logged day in the calendar month grid (`FS-023`) via the selected-day strip open control; tap on a logged pixel column in Year in Pixels (`FS-018`); tap on the best-day link in the yearly trend flow that resolves to a single day.
- **Exit targets**: Back to the origin grid with the same day still selected; tap on an entry opens that entry's full detail through the timeline detail path; center check-in control stays reachable through the tab bar.
- **Back behavior**: Back returns to the origin grid keeping the day selected, so the grid and this list never disagree about which day is open.

---

## §3. Sections + Components

1. **Day header** — date line with entry count and dominant mood, grouped because count and tone jointly frame the list below; references `COMP / VerdictCard`.
   - touch target: smallest tappable element is the adjacent-day stepper at 44pt.
   - safe-area notes: header sits below the navigation bar clear of the Dynamic Island; landscape keeps the count beside the date without clipping.
2. **Day entry list** — one row per entry in time order with mood plus tags plus energy, grouped because the rows share one chronological order; references `COMP / MoodChip` for the per-row mood marks.
   - touch target: smallest tappable element is an entry row at 48pt height.
   - safe-area notes: rows scroll inside margins; the list clears the tab bar and home indicator at its end; rows reflow under larger text sizes without truncation.
3. **Day add control** — full-width control that starts a same-day check-in for this date, grouped apart because it writes rather than reads; references `COMP / CTAPill`.
   - touch target: smallest tappable element is the add control at 48pt height.
   - safe-area notes: control docks above the tab bar clear of the home indicator and stays reachable in the thumb zone.

---

## §4. Fields (typed)

n/a — the day is chosen on the origin grid, not typed here; entry rows are read-only summaries and the add control navigates rather than accepting input.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a (day arrives selected from grid) | n/a | n/a | n/a | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Browse multi-entry day | `F-008` | Screen appears or retry control tapped | On-device store reachable | List-area loading shimmer | Header plus entries render in time order [Haptic §3.1 Light] | day-load-failed → inline retry control over the list |
| Open entry from day | `F-008` | Tap an entry row | That entry still exists in the store | No loading state; detail opens from cache | Entry detail opens for the tapped entry [Transition §4.2 Ease] | day-entry-missing → row shows the removed note and the list refreshes |

---

## §6. Screen States

- **loading**: List-area shimmer plus a placeholder header while the day's entries load.
- **content**: Header with count plus entries in time order, including single-entry days.
- **empty**: Selected day with zero entries — list area shows the never-logged copy with the add control emphasized; reachable when a blank day is selected on the grid.
- **error**: Load failed with a retry control scoped to the list area.
- **offline**: Cached day renders with a [Banner §2.5] noting saved data is shown; day data is local-only so nothing is blocked.
- **permission-denied**: N/A with reason — day browsing needs no system permission.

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
| day-load-failed | "This day could not be loaded." | Retry reloads from the on-device store; the selected day stays selected. |
| day-entry-missing | "That entry was removed." | Row shows the removed note and the list refreshes with the corrected count. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Day entry list | `IMMEDIATE` | Answers the screen's central question — what happened on this day — as one ordered list. |
| Day header | `CONTEXTUAL` | Frames the list with count and tone once the day is open. |
| Day add control | `SECONDARY` | Serves same-day logging for users who notice a gap; the list already answers on first view. |
| Adjacent-day stepper | `PROGRESSIVE` | Rewards travel to neighboring days after the current day is absorbed. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the day header summary (count plus dominant mood) as the hero. |
| Why it loses | A summary answers for single-entry days but hides the split that multi-entry days exist to preserve — morning versus evening collapses into one tone, defeating the reason this screen separates from the grid. |
| Chosen anchor | Day entry list. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a day with 2 entries at morning and evening When the screen appears Then both rows render in time order under a header counting 2.
2. Given an entry row When the user taps it Then that entry's detail opens.
3. Given the add control When the user taps it Then a same-day check-in starts for this date.
4. Given a selected day with zero entries When the screen appears Then the never-logged copy with the emphasized add control replaces the list.
5. Given a removed entry When the list refreshes Then the row shows the removed note and the header count drops by one.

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
