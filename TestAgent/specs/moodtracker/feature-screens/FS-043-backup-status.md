# Feature Screen — FS-043 Backup Status

## §1. Identity + Trace

- **ID**: `FS-043`
- **PRD feature group**: G8 Privacy Lock Health
- **Trace**: `UC-026` (local backup status; MVP is local-only, iCloud deferred to Phase 2) + `EI-006` (empty states show the next action — a fresh install with no backup yet gets an export path, never a blank status card)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-043`
- **Necessity**: `distinct-goal`

## §2. Entry / Exit

- **Entry points**: A navigation link from the Privacy and data group of FS-040; the backup row caption previews the last export date.
- **Exit targets**: The export row navigates to FS-039 for file generation; the watch-sync row has no onward screen and reports its timestamp inline.
- **Back behavior**: System back returns to FS-040; refreshing status never traps the user or discards anything.

## §3. Sections + Components

1. **Local-only status card** — entry count, last manual export timestamp, and storage note; references `COMP / VerdictCard`; leads because "are my entries safe on this device" is the screen's question.
   - touch target: informational card; the refresh affordance inside keeps a 44pt target.
   - safe-area notes: the card clears the navigation bar and sensor housing; timestamps wrap without truncation at large text sizes.
2. **Manual export row** — entry point to file generation with format hints; grouped right under the status card so the answer to an unsafe state is one tap away.
   - touch target: the row is 52pt tall with the full row tappable, clearing the 44pt floor.
   - safe-area notes: the row keeps readable margins in portrait and landscape; hints wrap to a second line without overlap.
3. **Watch-sync timestamp row** — last successful phone-watch transfer time plus pending queue count; grouped here because the watch queue is the only sync-like mechanism in the local-only MVP.
   - touch target: the row is 48pt tall; the retry affordance inherits the full row target.
   - safe-area notes: the timestamp line never collides with the queue count at compact widths.
4. **Deferred-sync notice** — one-line statement that automatic cloud backup arrives in Phase 2 and nothing uploads today; placed last as expectation-setting, not a control.
   - touch target: static text only, no tappable element in this section.
   - safe-area notes: the notice clears the home indicator; it scrolls with content in landscape.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this screen is read-only status; export parameters belong to FS-039 and timestamps are system-recorded, so no field exists to type or validate here | n/a | n/a | n/a | n/a |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Refresh the backup status | `F-046` | tap on the refresh affordance in the status card | always enabled | card shows skeleton values briefly | timestamps and counts update with a [Toast §2.1] only when values changed [Haptic §3.1 Light] | status_read_failed → "Backup status could not be read." + keep prior values and offer Retry |
| Open manual export options | `F-043` | tap on the manual export row | always enabled | row highlights while the destination loads | FS-039 appears as the export context for file generation [Haptic §3.1 Light] | destination_unavailable → remain on this screen with Retry (see §7) |

## §6. Screen States

- **loading**: skeleton over the status card while entry counts and timestamps are read from local storage.
- **content**: status card, export row, watch-sync row, and deferred-sync notice all visible.
- **empty**: fresh install with no export yet — status card shows the never-exported line with the export row emphasized as the next action.
- **error**: "Backup status could not be read." with a Retry control that re-reads local storage.
- **offline**: N/A — local-only status needs no connectivity; the deferred-sync notice explicitly states nothing uploads.
- **permission-denied**: N/A — reading local backup metadata requires no system permission.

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
| status_read_failed | "Backup status could not be read." | Keep prior values on screen; Retry re-reads local storage without navigating away. |
| watch_timestamp_missing | "No watch transfer has been recorded yet." | Informational only; the row directs the user to complete watch setup on FS-047. |
| destination_unavailable | "Export options could not open." | Remain on this screen; retry the export row after the store settles. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Local-only status card | `IMMEDIATE` | The central question is whether entries are safe on this device; the card answers it first. |
| Manual export row | `CONTEXTUAL` | Becomes the answer the moment the status looks unsafe or stale. |
| Watch-sync timestamp row | `SECONDARY` | Relevant only to watch owners checking the last transfer. |
| Deferred-sync notice | `RARE` | Expectation-setting read once; repeating it would suggest cloud behavior that does not exist. |
| Refresh affordance | `SECONDARY` | Values change only through export or watch transfer, so manual refresh is occasional. |

| | |
|---|---|
| Counter Hypothesis | Anchor on a cloud-sync-style progress indicator to match category conventions. |
| Why it loses | The MVP is local-only by PRD §12; a sync-progress anchor would promise behavior that does not exist and mislead users about where entries live. |
| Chosen anchor | Local-only status card. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given prior manual exports exist When FS-043 opens Then the status card shows the entry count and the last export timestamp.
2. Given a fresh install with no export When this screen opens Then the never-exported line appears with the export row emphasized as the next action.
3. Given the local read fails When loading finishes Then the error message with Retry appears and prior values stay visible.
4. Given the user taps the export row When the destination loads Then FS-039 opens for file generation.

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
