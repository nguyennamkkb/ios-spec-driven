# Feature Screen — FS-033 Reminder Create Edit

## §1. Identity + Trace

- **ID**: `FS-033`
- **PRD feature group**: G5 Widgets and Reminders
- **Trace**: `UC-017` (Product Truth source, PRD §5) + `EI-008` (perceptual rationale: object reading is headline-first — current schedule first, edit controls below, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-033`
- **Necessity**: `focus-task`

## §2. Entry / Exit

- **Entry points**: From Reminders List through the add navigation link with no params for creation; from Reminders List through the reminder row navigation link with reminder identifier param for editing. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Save returns to Reminders List with the reminder present and scheduled; delete returns with the reminder removed; cancel returns with nothing changed.
- **Back behavior**: System back with unsaved changes abandons the draft; with no changes it exits silently with no side effects.

## §3. Sections + Components

1. **Time section** — time picker row plus weekday selector referencing COMP / MoodChip selection grammar, grouped because when plus which days define the nudge schedule.
   - touch target: time row at 44pt height minimum; each weekday option at 44pt minimum.
   - safe-area notes: section starts below the notch and Dynamic Island; weekday options wrap without clipping at 390pt width.
2. **Message section** — custom text input plus quiet-hours explainer row, grouped as what the nudge says and when it stays silent.
   - touch target: text input at 44pt height minimum; quiet-hours row at 44pt height minimum.
   - safe-area notes: text input stays above the keyboard; explainer wraps under large text sizes clear of the home indicator.
3. **Confirm section** — save control referencing COMP / CTAPill plus delete control for existing reminders, grouped last as the commit point.
   - touch target: save control at 52pt height minimum inside the thumb zone; delete control at 44pt minimum with separation from save.
   - safe-area notes: confirm section floats clear of the home indicator and stays visible above the keyboard.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| reminder_time | HH:mm local time | yes — a nudge needs a fire time | Valid time value | err_reminder_time_invalid |
| weekdays | set of weekday symbols | yes — at least one firing day is required | Non-empty set; at most 7 entries | err_reminder_weekdays_empty |
| reminder_text | string | no — absent falls back to the default nudge line | At most 80 characters after trimming when present | err_reminder_text_long |
| respect_quiet_hours | boolean | no — defaults to yes so night pings stay suppressed | Boolean only; quiet-hours window itself is configured on Notifications Settings, referenced here rather than restated | err_reminder_quiet_invalid |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save reminder | `F-029` | Tap save control | Enabled when reminder_time is set and weekdays is non-empty | Save control shows progress inline [Progress Inline §2.7] | Returns to Reminders List with the schedule armed plus [Toast §2.1] and [Haptic §3.4 Success] | reminder-save-failed → §7 row 1 |
| Delete reminder | `F-029` | Tap delete control | Enabled only when editing an existing reminder | Delete control shows progress inline | Returns to Reminders List with the reminder removed plus [Toast §2.1] | reminder-delete-failed → §7 row 2 |
| Discard changes | `F-029` | Tap cancel or system back | Always enabled | No loading | Returns to Reminders List with nothing changed | n/a — discard performs no write |

## §6. Screen States

- **loading**: Skeleton over the time and message sections while an existing reminder loads for editing; creation renders immediately with defaults.
- **content**: Time picker, weekday selector, text input, quiet-hours row, and confirm controls.
- **empty**: N/A with reason — blank creation defaults are the normal starting content with save as the next action, not an empty state.
- **error**: Load failure for an existing reminder → error card with Retry; save failure keeps values intact with an inline error on save.
- **offline**: N/A with reason — reminder schedules are local notifications with no network dependency.
- **permission-denied**: Local notification permission revoked while editing → guidance line with a control opening system Settings; entered values are preserved.

### §6.1 WF State Crosswalk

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
| reminder-save-failed | Quoted copy: "Reminder not saved — try again." | Retry re-attempts the save with values intact [Recovery §5.2 Retry button]; cancel returns with nothing changed |
| reminder-delete-failed | Quoted copy: "Reminder not deleted — try again." | Retry re-attempts the delete; cancel keeps the reminder armed |
| reminder-schedule-invalid | Quoted copy: "Pick a time and at least one day." | Inline error under the unfinished control [Inline Error §2.3]; save stays disabled until valid |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Save control | `IMMEDIATE` | Answers the screen's central question — arming the nudge — as the single commit point of the focus task |
| Time section | `CONTEXTUAL` | Carries the schedule the save commits once committing matters |
| Message section | `SECONDARY` | Refines wording and silence behavior only after the schedule is settled |
| Delete control | `RARE` | Serves the infrequent removal path and must never compete with saving |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the weekday selector — lead with a large seven-day grid celebrating routine design |
| Why it loses | A calendar-first layout invites schedule play before commitment; users can arrange days yet never arm the reminder, which breaks the UC-017 quiet-hours-plus-nudge contract the save guarantees |
| Chosen anchor | Save control |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 08:00 plus weekdays plus custom text When the user taps save Then Reminders List shows the armed reminder with its schedule.
2. Given zero weekdays selected When the form renders Then save stays disabled with the weekdays error.
3. Given quiet-hours overlap with the chosen time When the form renders Then the explainer states the nudge will wait until the window ends.
4. Given a failed save with values entered When the user taps Retry Then values persist and the save re-attempts.
5. Given an existing reminder When the user taps delete Then the list loses that reminder and its schedule stops.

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
