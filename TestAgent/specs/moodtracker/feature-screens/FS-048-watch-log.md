# Feature Screen — FS-048 Watch Log

## §1. Identity + Trace

- **ID**: `FS-048`
- **PRD feature group**: G6 Watch Companion
- **Trace**: `UC-019` (watch quick log) + `UC-020` (watch complications) + `UC-021` (offline queue sync) + `EI-002` (the one-tap check-in entry wins over all navigation chrome — the mood picker dominates this wrist screen)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-048`
- **Necessity**: `focus-task`

## §2. Entry / Exit

- **Entry points**: Raising the wrist into the watch app, or tapping the complication, both landing directly on the mood picker with no parameters.
- **Exit targets**: Saving returns to the complication face with the today state refreshed; the history control navigates to FS-049.
- **Back behavior**: The crown or swipe returns to the watch face; a half-picked mood is kept as a draft for the current day only.

## §3. Sections + Components

1. **Mood picker** — four moods (Great, Good, Low, Down) in a glanceable arrangement; references `COMP / MoodChip`; occupies the opening view because wrist logging must complete in seconds.
   - touch target: each mood option is 48pt tall, clearing the 44pt floor on the small display.
   - safe-area notes: options respect the circular display edges; nothing clips under the rounded corners in either wrist orientation.
2. **Energy control** — five-step energy selector; grouped directly under the picker so mood and energy read as one gesture.
   - touch target: each step keeps a 44pt target with spacing that survives fingertip input.
   - safe-area notes: the control stays clear of the display curvature; the selected step never hides behind the edge.
3. **Recent tags row** — up to three recent tags as single-tap options; placed after energy because tags are optional context, never required for a save.
   - touch target: each tag keeps a 44pt target; unselected tags are non-committal until save.
   - safe-area notes: tags wrap within the narrow viewport; the row scrolls vertically when three long tags overflow.
4. **Queue and complication status** — pending offline count plus the complication today-state; references `COMP / BadgeDisc`; grouped last as background truth the user checks only when something looks stale.
   - touch target: the manual sync affordance keeps a 44pt target; counts are non-tappable text.
   - safe-area notes: the footer clears the bottom display edge; it remains legible in always-on dimmed mode.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| mood | enum (Great / Good / Low / Down) | yes — a save without a mood is rejected | must be exactly one of the four values | mood_required |
| energy_level | int 1–5 | no — defaults to unset and saves without it | when set, must fall within 1–5 | energy_out_of_range |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save the mood on the watch | `F-034` | tap on the save control | enabled once a mood is picked | control shows an inline progress state until the entry is queued | complication refreshes to the today state with confirmation [Haptic §3.4 Success] | watch_save_failed → "The entry could not be saved." + keep the draft and offer Retry; queue_full → "The offline queue is full (50)." + direct the user to bring the phone nearby |
| Refresh the complication state | `F-035` | tap on the complication status area | always enabled | status area shows skeleton briefly | today state re-renders from the store [Haptic §3.1 Light] | watch_save_failed → "The today state could not refresh." + keep the prior state |
| Send the offline queue now | `F-036` | tap on the manual sync affordance | enabled when the pending count is above zero | pending count ticks down as entries transfer | queue empties with a [Toast §2.1] naming the transferred count [Haptic §3.4 Success] | sync_failed → "Some entries could not transfer." + keep the remainder queued and offer Retry |

## §6. Screen States

- **loading**: skeleton over the picker while today's draft and complication state are read.
- **content**: mood picker, energy control, tags row, and queue status all visible.
- **empty**: N/A — the four moods always render; a day with no entry yet is the normal start state, not an empty screen.
- **error**: "The entry could not be saved." with a Retry control that re-attempts the local save.
- **offline**: phone out of reach — entries queue locally up to 50 with the pending count visible; the queue transfers on reconnect with latest-timestamp conflict resolution.
- **permission-denied**: N/A — wrist logging requires no system permission; phone-side Health authorization lives on FS-044.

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
| watch_save_failed | "The entry could not be saved." | Keep the picked mood as a draft; Retry re-attempts the local save. |
| queue_full | "The offline queue is full (50)." | Direct the user to bring the phone nearby so the queue can transfer; no entry is discarded. |
| sync_failed | "Some entries could not transfer." | Keep the remainder queued; Retry re-attempts transfer on the next connection. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Mood picker | `IMMEDIATE` | The central question on the wrist is which mood to log; the picker must win over every other pixel. |
| Save control | `CONTEXTUAL` | Appears as the answer the moment a mood is picked, inert before. |
| Energy control | `SECONDARY` | Optional context that must never delay the two-second mood save. |
| Recent tags row | `SECONDARY` | Optional context for users with time to spare on the wrist. |
| Queue and complication status | `RARE` | Background truth checked only when the complication looks stale. |

| | |
|---|---|
| Counter Hypothesis | Anchor on the queue and complication status as the hero, since sync truth is the watch's hardest problem. |
| Why it loses | Leading with plumbing forces every commuter past transfer counts to reach the mood picker, breaking the seconds-long logging budget that justifies the watch app at all. |
| Chosen anchor | Mood picker. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the watch app opens When the picker appears Then all four moods are visible with save disabled until one is picked.
2. Given a mood is picked while the phone is unreachable When the user saves Then the entry queues locally and the pending count increments.
3. Given 50 entries are already queued When the user saves another Then the queue-full message appears and the draft is kept.
4. Given the phone reconnects When transfer completes Then the pending count empties and the complication shows the today state.
5. Given the user opens history When the control is tapped Then FS-049 appears with the last 7 days.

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
