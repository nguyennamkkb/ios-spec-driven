# Feature Screen — FS-028 Habit Create

## §1. Identity + Trace

- **ID**: `FS-028`
- **PRD feature group**: G4 Habits and Streaks
- **Trace**: `UC-013` (Product Truth source, PRD §5) + `EI-005` (perceptual rationale: streak and progress persist as ambient proof and never alarm, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-028`
- **Necessity**: `focus-task`

## §2. Entry / Exit

- **Entry points**: From Habit List through the add-habit navigation link with no params; from the Habits empty state through the create-first-habit navigation link. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Save navigates to Habit List with the new habit present; cancel returns to Habit List with nothing created.
- **Back behavior**: System back discards the unsaved draft without confirmation when no field changed, and returns to Habit List; no side effects on exit.

## §3. Sections + Components

1. **Identity section** — habit name input and icon picker referencing COMP / MoodChip selection grammar, grouped because name plus symbol define the habit at a glance.
   - touch target: each icon option at 44pt minimum; name input field at 44pt height minimum.
   - safe-area notes: section starts below the notch and Dynamic Island; icon rows wrap without clipping at 390pt width.
2. **Goal section** — target-days stepper and reminder time row, grouped as the commitment the habit will be measured against.
   - touch target: stepper increment and decrement controls at 44pt each; reminder time row at 44pt height.
   - safe-area notes: stepper keeps clear of the home indicator when the keyboard is open; landscape keeps both controls reachable.
3. **Save section** — primary save control referencing COMP / CTAPill, grouped last so commitment precedes confirmation.
   - touch target: save control at 52pt height minimum inside the thumb zone.
   - safe-area notes: save control floats clear of the home indicator; it stays visible above the keyboard.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| habit_name | string | yes — blank names cannot identify a grid row | 1 to 40 characters after trimming whitespace | err_habit_name_blank |
| habit_icon | enum of offered symbol names | yes — defaults to the first symbol so the grid cell always renders | Must be one of the offered symbols | err_habit_icon_unknown |
| target_days | int | yes — weekly target drives the met percent | Integer from 1 to 7 inclusive | err_habit_target_range |
| reminder_time | HH:mm local time | no — absent means no daily nudge for this habit | Valid time value when present | err_habit_reminder_invalid |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save habit | `F-025` | Tap save control | Enabled when habit_name is non-blank and target_days is within 1 to 7 | Save control shows progress inline [Progress Inline §2.7] | Navigates to Habit List with the new habit row plus [Toast §2.1] and [Haptic §3.4 Success] | habit-save-failed → §7 row 1 |
| Pick icon | `F-025` | Tap an icon option | Always enabled | No loading; selection applies instantly | Icon marks selected with [Haptic §3.0 Selection] | n/a — local selection cannot fail |
| Discard draft | `F-025` | Tap cancel or system back | Always enabled | No loading | Returns to Habit List with nothing created | n/a — discard performs no write |

## §6. Screen States

- **loading**: N/A with reason — the form renders from local constants with no fetch, so no loading state exists.
- **content**: Name input, icon picker, target stepper, reminder row, and save control.
- **empty**: N/A with reason — a creation form is never empty of structure; blank inputs are the normal starting content.
- **error**: Save failure keeps the form with entered values intact plus an inline error and Retry on the save control.
- **offline**: N/A with reason — creation writes to the on-device store with no network dependency.
- **permission-denied**: N/A with reason — creating a habit requests no system permission; the reminder nudge permission is owned by onboarding.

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
| habit-save-failed | Quoted copy: "Habit not saved — try again." | Retry re-attempts the save with values intact [Recovery §5.2 Retry button]; cancel returns to Habit List |
| habit-name-invalid | Quoted copy: "Give the habit a name first." | Inline error under the name input [Inline Error §2.3]; save stays disabled until valid |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Save control | `IMMEDIATE` | Answers the screen's central question — committing the new habit — and completes the focus task in one commitment |
| Identity section | `CONTEXTUAL` | Supplies the name and symbol the grid row will show once saving matters |
| Goal section | `SECONDARY` | Refines the commitment only after identity is settled |
| Discard control | `RARE` | Serves the infrequent change-of-mind path without competing with saving |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the icon picker — lead with a large celebratory symbol grid to make creation feel rewarding |
| Why it loses | A symbol-first layout invites decoration before commitment; users can finish picking art yet leave target days unset, which breaks the UC-013 check-grid contract the habit must serve |
| Chosen anchor | Save control |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a name plus icon plus 5 target days When the user taps save Then Habit List shows the new habit with a 5-day weekly goal.
2. Given a blank habit name When the form renders Then save stays disabled and the name error appears on attempt.
3. Given entered values and a failed save When the error shows Then tapping Retry preserves every entered value.
4. Given an untouched draft When the user goes back Then Habit List shows no new habit and no confirmation appears.
5. Given target days set to 7 When the user saves Then the weekly grid for the habit spans 7 columns.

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
