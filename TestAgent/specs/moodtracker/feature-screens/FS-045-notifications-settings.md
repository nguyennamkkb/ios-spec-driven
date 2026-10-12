# Feature Screen — FS-045 Notifications Settings

## §1. Identity + Trace

- **ID**: `FS-045`
- **PRD feature group**: G5 Widgets and Reminders
- **Trace**: `UC-017` (reminders and quiet hours) + `EI-008` (object reading is headline-first: quiet-hours status first, setting rows below, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-045`
- **Necessity**: `distinct-goal`

## §2. Entry / Exit

- **Entry points**: A navigation link from the Personalization group of FS-040; a reminder firing while the app is open offers a shortcut that lands here for tuning.
- **Exit targets**: The reminder-edit control navigates to FS-033 for time and text editing; the system-permission row opens system Settings when permission is missing.
- **Back behavior**: System back returns to FS-040; toggle and quiet-hour changes apply immediately with no discard path.

## §3. Sections + Components

1. **Quiet hours card** — active window summary with start and end times; references `COMP / VerdictCard`; leads because the nightly silence window constrains every reminder below it.
   - touch target: the adjust control inside the card is 48pt tall, clearing the 44pt floor.
   - safe-area notes: the card clears the navigation bar and sensor housing; times wrap without clipping at large text sizes.
2. **Reminder slots list** — up to three reminder rows with per-row toggles and firing times; grouped as one list because the three slots share one budget.
   - touch target: each row is 52pt tall; the toggle inherits the full row target.
   - safe-area notes: rows keep readable margins in portrait and landscape; the list scrolls when all three slots carry long custom text.
3. **Streak-at-risk nudge toggle** — single evening nudge switch with a one-line behavior note; separated from the slots because it fires conditionally rather than on a fixed schedule.
   - touch target: the switch plus its row form a single 52pt tappable area.
   - safe-area notes: the behavior note wraps to two lines without touching the switch.
4. **System permission status row** — whether local notifications may fire, with a re-request path; placed last as plumbing the user touches only when reminders stay silent.
   - touch target: the row is 48pt tall with the system-Settings link included in the target.
   - safe-area notes: the row clears the home indicator; it stays reachable by scroll in landscape.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| quiet_start | time (HH:MM, 24h) | yes — required while quiet hours are enabled | must differ from quiet_end by at least one hour | quiet_hours_invalid |
| quiet_end | time (HH:MM, 24h) | yes — required while quiet hours are enabled | must differ from quiet_start by at least one hour | quiet_hours_invalid |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Adjust the quiet hours window | `F-031` | tap on the adjust control, then pick start and end times | enabled always; applies only when the window passes validation | card updates immediately with no blocking state | new window suppresses all local notifications inside it [Toast §2.1] [Haptic §3.1 Light] | quiet_hours_invalid → "Quiet hours must span at least one hour." + keep the prior window; schedule_failed → "Reminders could not be rescheduled." + offer Retry |
| Toggle a reminder slot | `F-032` | tap on a slot row toggle | enabled when system notification permission is granted | toggle animates with no blocking state | slot state persists with a [Toast §2.1] [Haptic §3.1 Light] | notification_denied → "Notifications are turned off for this app." + open the permission path; schedule_failed → "Reminders could not be rescheduled." + revert the toggle and offer Retry |
| Toggle the streak-at-risk nudge | `F-032` | tap on the nudge switch row | enabled when at least one reminder slot is on | switch animates with no blocking state | evening nudge arms for days with no entry [Haptic §3.1 Light] | notification_denied → "Notifications are turned off for this app." + open the permission path |

## §6. Screen States

- **loading**: skeleton over the quiet hours card while stored schedules are read.
- **content**: quiet hours card, slot list, nudge toggle, and permission row all visible.
- **empty**: N/A — the three slots always render, switched on or off; the off state is content, not emptiness.
- **error**: "Notification settings could not be read." with a Retry control that re-reads the stored schedules.
- **offline**: N/A — local notifications schedule on-device; this screen performs no network call.
- **permission-denied**: shown when system notification permission is missing — plain-language consequence plus the system-Settings path; toggles stay visible but inert until permission returns.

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
| quiet_hours_invalid | "Quiet hours must span at least one hour." | Keep the prior window; the adjust control stays open for correction. |
| notification_denied | "Notifications are turned off for this app." | Show the permission path; toggles stay inert until system permission returns. |
| schedule_failed | "Reminders could not be rescheduled." | Revert the changed control; Retry re-applies the schedule without leaving the screen. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Quiet hours card | `IMMEDIATE` | The central question is when the app must stay silent; the window summary answers it first. |
| Reminder slots list | `CONTEXTUAL` | Read the moment the silence window is understood and the user plans nudges around it. |
| Streak-at-risk nudge toggle | `SECONDARY` | Conditional behavior relevant only to streak keepers. |
| System permission status row | `PROGRESSIVE` | Surfaces in full only when permission is missing; a quiet line otherwise. |
| Reminder-edit control | `RARE` | Time and text editing is occasional setup, not daily review. |

| | |
|---|---|
| Counter Hypothesis | Anchor on the three reminder slots as the hero, since reminders are the most-tapped controls. |
| Why it loses | The silence window constrains all three slots; leading with slots lets users arm reminders that the quiet window then mutes, producing exactly the confusion this screen must prevent. |
| Chosen anchor | Quiet hours card. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given stored schedules exist When FS-045 opens Then the quiet hours card shows the active window with all three slots listed.
2. Given the user picks a window shorter than one hour When confirming Then the invalid message appears and the prior window is kept.
3. Given system permission is missing When this screen opens Then the permission-denied state names the consequence with the system-Settings path.
4. Given the user toggles a slot When rescheduling fails Then the toggle reverts and a Retry control appears.
5. Given at least one slot is off When the user eyes the nudge toggle Then the nudge toggle stays disabled until a slot is on.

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
