# Feature Screen — FS-040 Settings Root

## §1. Identity + Trace

- **ID**: `FS-040`
- **PRD feature group**: G10 Onboarding Premium
- **Trace**: `UC-033` (settings and appearance) + `EI-008` (object reading is headline-first: section headers lead, destination rows never dead-end, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-040`
- **Necessity**: `top-level-area`

## §2. Entry / Exit

- **Entry points**: The More tab of the tab bar with 4 tabs (Today, Stats, Calendar, More) plus the center check-in control, per PRD §7.2. Selecting More lands directly on this screen with no parameters; an app-level deep link to the settings area lands here as well.
- **Exit targets**: Selecting a row navigates to the matching destination: FS-041 for appearance, FS-042 for privacy lock, FS-043 for backup status, FS-044 for health, FS-045 for notifications, FS-046 for premium, FS-047 for watch setup, FS-050 for widget help, and FS-039 for export.
- **Back behavior**: This screen is the root of the More tab, so there is no going back from here; switching tabs preserves the scroll position for the return visit.

## §3. Sections + Components

1. **Local-only status header** — one-line account-free statement with a local-data indicator; references `COMP / BadgeDisc`; placed first because it answers whether an account is needed before any row is read.
   - touch target: the indicator keeps a 44pt target; surrounding text is non-tappable.
   - safe-area notes: content starts below the navigation bar and sensor housing; footer clears the home indicator in portrait and landscape.
2. **Personalization group** — Appearance and Notifications rows with value summaries; grouped because both change look and feel without touching stored data.
   - touch target: each row is 52pt tall with the full row tappable, clearing the 44pt floor.
   - safe-area notes: rows use readable margins at compact widths; group spacing survives rotation without overlap.
3. **Privacy and data group** — Privacy Lock, Backup Status, and Health rows with state captions; references `COMP / BadgeDisc` for lock and sync state; grouped because all three describe where entries live and who can open them.
   - touch target: each row is 52pt tall; captions belong to the row target, never separate links.
   - safe-area notes: two-line captions wrap without colliding with the following row; the last row keeps clearance above the tab bar.
4. **Companion group** — Watch, Widgets, and Export rows; grouped because each extends the app onto another surface.
   - touch target: each row is 52pt tall with the disclosure area included in the row target.
   - safe-area notes: the group remains reachable by scroll in landscape; no row hides behind the tab bar.
5. **Premium and about footer** — Premium row plus version caption; references `COMP / CTAPill` for the premium entry control; placed last so commerce never outranks settings tasks.
   - touch target: the premium row is 52pt tall; the version caption is non-tappable text.
   - safe-area notes: the footer pins above the tab bar and clears the home indicator in all orientations.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this screen collects no input; every row is a single-tap navigation choice, so there is nothing to type, validate, or reject | n/a | n/a | n/a | n/a |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Open a personalization destination | `F-058` | tap on the Appearance or Notifications row | always enabled | row highlights while the destination loads | destination screen appears [Haptic §3.1 Light] | destination_unavailable → "That section is unavailable right now." + stay and retry the tap; settings_snapshot_failed → captions show dashes + error state with Retry |
| Open a privacy-and-data destination | `F-058` | tap on the Privacy Lock, Backup Status, or Health row | always enabled | row highlights while the destination loads | destination screen appears [Haptic §3.1 Light] | destination_unavailable → "That section is unavailable right now." + stay and retry the tap |
| Open a companion destination | `F-058` | tap on the Watch, Widgets, or Export row | always enabled | row highlights while the destination loads | destination screen appears [Haptic §3.1 Light] | destination_unavailable → "That section is unavailable right now." + stay and retry the tap |
| Open the premium destination | `F-058` | tap on the Premium row | always enabled | row highlights while the destination loads | FS-046 appears [Haptic §3.1 Light] | destination_unavailable → "That section is unavailable right now." + stay and retry the tap |

## §6. Screen States

- **loading**: skeleton rows while the local preferences snapshot behind the status captions is read.
- **content**: grouped rows with current status captions.
- **empty**: N/A — rows are static navigation with no user data that could be empty.
- **error**: "Settings could not be read." with a Retry control that re-reads the local snapshot.
- **offline**: N/A — every row and caption reads from on-device storage; this screen performs no network call.
- **permission-denied**: N/A — no system permission gates entry to settings; biometric and notification permissions are requested on their own screens.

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
| destination_unavailable | "That section is unavailable right now." | Stay on this screen; tapping the row again retries navigation. |
| settings_snapshot_failed | "Settings could not be read." | Retry control re-reads the local snapshot; rows stay visible with dashes until it succeeds. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Grouped destination rows | `IMMEDIATE` | The central question here is where a setting lives; the grouped rows answer it at first glance. |
| Local-only status header | `CONTEXTUAL` | Reassures account-free users once, then stays out of the way of the task. |
| Status captions under rows | `CONTEXTUAL` | Current state matters only while scanning a specific row. |
| Premium row | `SECONDARY` | Commerce must never outrank settings tasks on a utility screen. |
| Version caption | `RARE` | Needed only during support conversations. |

| | |
|---|---|
| Counter Hypothesis | Make the Premium row the hero of this screen to lift conversion. |
| Why it loses | Users arrive with a settings task; a sales-first layout buries destinations and contradicts the on-demand-only paywall principle behind GF-010. |
| Chosen anchor | Grouped destination rows. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the user is on any main tab When the user selects the More tab Then the grouped settings rows appear with current status captions.
2. Given the settings root is visible When the user taps the Appearance row Then FS-041 opens and a later return preserves the scroll position.
3. Given the local preferences snapshot cannot be read When this screen loads Then the error message with a Retry control appears and rows show dashes.
4. Given the user has never opened settings When the screen first appears Then the Premium row sits below all task groups rather than leading the screen.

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
