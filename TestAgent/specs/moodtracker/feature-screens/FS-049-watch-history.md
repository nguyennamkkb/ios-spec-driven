# Feature Screen — FS-049 Watch History

## §1. Identity + Trace

- **ID**: `FS-049`
- **PRD feature group**: G6 Watch Companion
- **Trace**: `UC-019` (watch quick log) + `EI-006` (empty states show the next action — a week with no wrist entries points back to logging, never a blank list)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-049`
- **Necessity**: `distinct-goal`

## §2. Entry / Exit

- **Entry points**: The history control of FS-048, arriving with no parameters; the list always covers the trailing 7 days from today.
- **Exit targets**: Selecting a day shows its summary inline on this screen; the log-again control returns to FS-048 for a new wrist entry.
- **Back behavior**: System back returns to FS-048; scroll position within the 7-day list is preserved.

## §3. Sections + Components

1. **Seven-day list** — one row per day with mood glyph and entry count; references `COMP / WeekStrip` for the day-row grammar; leads because the week at a glance is the screen's question.
   - touch target: each day row is 48pt tall with the full row tappable, clearing the 44pt floor.
   - safe-area notes: rows respect the circular display edges; the list scrolls vertically without clipping under the rounded corners.
2. **Day summary area** — selected day's moods, energy, and tags in compact form; expands inline under the tapped row so context never leaves the list.
   - touch target: the collapse affordance keeps a 44pt target; summary text is non-tappable.
   - safe-area notes: the expanded area grows the list downward; content stays clear of the bottom display edge.
3. **Sync-state footer** — last transfer time with the phone plus pending count; grouped last as background truth for stale-looking weeks.
   - touch target: the retry affordance keeps a 44pt target; timestamps are non-tappable text.
   - safe-area notes: the footer clears the bottom edge and stays legible in always-on dimmed mode.
4. **Log-again control** — shortcut back to wrist logging; references `COMP / CTAPill`; pinned reachable because an empty or thin week should convert into logging.
   - touch target: the control is 48pt tall and full width.
   - safe-area notes: the control sits above the display bottom edge in both wrist orientations.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this screen browses transferred entries with no input; day selection is a single-tap expansion and new values are logged on FS-048, so no field exists to validate here | n/a | n/a | n/a | n/a |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Open a day summary | `F-037` | tap on a day row | enabled when that day holds at least one entry | summary expands inline immediately | selected day's moods, energy, and tags appear [Haptic §3.1 Light] | history_read_failed → "That day could not be read." + keep the row collapsed and offer Retry |
| Retry history transfer | `F-036` | tap on the retry affordance in the footer | enabled when the pending count is above zero or the last transfer failed | footer shows an inline progress state | list refreshes from the phone store [Haptic §3.1 Light] | sync_failed → "History could not refresh." + keep the cached week and offer Retry |

## §6. Screen States

- **loading**: skeleton rows while the trailing 7 days are read from the watch store.
- **content**: seven-day list with summaries, footer, and log-again control.
- **empty**: no wrist entries in 7 days — the list shows the week outline with the log-again control emphasized as the next action.
- **error**: "History could not be read." with a Retry control that re-reads the watch store.
- **offline**: phone out of reach — the cached week stays readable with a stale line naming the last transfer; new transfers resume on reconnect.
- **permission-denied**: N/A — browsing transferred entries requires no system permission.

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

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| history_read_failed | "That day could not be read." | Keep the row collapsed; Retry re-reads the day without leaving the list. |
| sync_failed | "History could not refresh." | Keep the cached week with its stale line; Retry re-attempts transfer on the next connection. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Seven-day list | `IMMEDIATE` | The central question is what the wrist logged this week; the list answers it first. |
| Day summary area | `CONTEXTUAL` | Expands only for the day the user taps, keeping the week scan short. |
| Log-again control | `SECONDARY` | Converts thin weeks into logging without competing with the review task. |
| Sync-state footer | `RARE` | Checked only when the week looks stale against memory. |
| Retry affordance | `RARE` | Appears only on transfer failure, invisible otherwise. |

| | |
|---|---|
| Counter Hypothesis | Anchor on the sync-state footer as the hero, since transfer truth is the watch's hardest problem. |
| Why it loses | Users open history to review their week, not to audit transfers; a plumbing-first layout taxes every review visit for a concern that matters only on failure. |
| Chosen anchor | Seven-day list. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given wrist entries exist this week When FS-049 opens Then seven rows appear with mood glyphs and counts.
2. Given the user taps a day with entries When the row expands Then its moods, energy, and tags appear inline.
3. Given no wrist entries in 7 days When this screen opens Then the week outline appears with the log-again control emphasized.
4. Given the phone is out of reach When the list loads Then the cached week stays readable with a stale line naming the last transfer.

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
