# Feature Screen — FS-029 Habit Edit

## §1. Identity + Trace

- **ID**: `FS-029`
- **PRD feature group**: G4 Habits and Streaks
- **Trace**: `UC-013`, `UC-014` (Product Truth source, PRD §5) + `EI-005` (perceptual rationale: streak and progress persist as ambient proof and never alarm, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-029`
- **Necessity**: `focus-task`

## §2. Entry / Exit

- **Entry points**: From Habit Detail Weekly through the edit navigation link with habit identifier param; from Habit Detail Monthly through the edit navigation link with habit identifier and month param. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Save returns to the originating detail screen with updated values; archive returns to Habit List with the habit removed from active rows.
- **Back behavior**: System back with unchanged values exits silently; with unsaved edits the draft is abandoned and the detail screen keeps prior values.

## §3. Sections + Components

1. **Current values section** — prefilled name, icon, target days, and reminder reflecting the stored habit, grouped so the user edits against visible truth rather than memory.
   - touch target: every editable row at 44pt height minimum; icon choices at 44pt each.
   - safe-area notes: section starts below the notch and Dynamic Island; rows reflow without clipping at 390pt width.
2. **Archive section** — archive and restore controls separated from editing, grouped apart so destructive intent stays deliberate.
   - touch target: archive and restore controls at 44pt height minimum with separation from the save control.
   - safe-area notes: section sits clear of the home indicator; landscape keeps the archive control from colliding with save.
3. **Confirm section** — save control referencing COMP / CTAPill, grouped last as the commit point for retargeting and renames.
   - touch target: save control at 52pt height minimum inside the thumb zone.
   - safe-area notes: save control stays above the keyboard and clear of the home indicator.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| habit_name | string | yes — rename must still identify the grid row | 1 to 40 characters after trimming whitespace | err_habit_rename_blank |
| habit_icon | enum of offered symbol names | yes — changing the symbol must resolve to an offered option | Must be one of the offered symbols | err_habit_icon_unknown |
| target_days | int | yes — retargeting recomputes the met percent for UC-014 | Integer from 1 to 7 inclusive | err_habit_target_range |
| reminder_time | HH:mm local time or cleared | no — clearing removes the daily nudge for this habit | Valid time value when present; empty clears the nudge | err_habit_reminder_invalid |
| archived | boolean | no — defaults to the stored archive flag | Must reflect an explicit archive or restore tap, never a default flip | err_habit_archive_conflict |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save edits | `F-026` | Tap save control | Enabled when habit_name is non-blank and at least one value differs from stored | Save control shows progress inline [Progress Inline §2.7] | Returns to the detail screen with updated values plus [Toast §2.1] and [Haptic §3.4 Success] | habit-update-failed → §7 row 1 |
| Archive habit | `F-026` | Tap archive control | Enabled only while the habit is active | Archive control shows progress inline | Returns to Habit List with the habit archived plus [Toast §2.1] and [Haptic §3.3 Heavy] | habit-archive-failed → §7 row 2 |
| Restore habit | `F-026` | Tap restore control | Enabled only while the habit is archived | Restore control shows progress inline | Habit returns to active rows with history intact plus [Toast §2.1] and [Haptic §3.1 Light] | habit-archive-failed → §7 row 2 |

## §6. Screen States

- **loading**: Skeleton over the prefilled rows while the stored habit loads; the form never shows another habit's values.
- **content**: Prefilled editable rows plus archive or restore control plus save control.
- **empty**: N/A with reason — editing always targets an existing habit, so a no-data layout cannot occur here.
- **error**: Stored habit unreadable → error card with Retry; update failure keeps edits intact with an inline error on save.
- **offline**: N/A with reason — edits write to the on-device store with no network dependency.
- **permission-denied**: N/A with reason — renaming, retargeting, and archiving request no system permission.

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
| habit-update-failed | Quoted copy: "Changes not saved — try again." | Retry re-attempts the update with edits intact [Recovery §5.2 Retry button]; cancel returns keeping prior values |
| habit-archive-failed | Quoted copy: "Archive unchanged — try again." | Retry re-attempts archive or restore; cancel keeps the current active state with no data change |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Save control | `IMMEDIATE` | Answers the screen's central question — committing the rename and retarget — as the single commit point |
| Current values section | `CONTEXTUAL` | Shows the stored truth the edits are judged against once committing matters |
| Archive section | `RARE` | Serves the infrequent end-of-life path and must never compete with everyday editing |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the archive section — surface archive beside save so stale habits get retired faster |
| Why it loses | Equal weight between save and archive invites accidental retirement during a routine rename; UC-014 history depends on habits surviving casual edits, so archiving must stay deliberately secondary |
| Chosen anchor | Save control |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a habit named Walk with 3 target days When the user renames it to Evening Walk and saves Then the detail screen shows the new name with history preserved.
2. Given target days changed from 3 to 5 When the user saves Then the met percent recomputes against the 5-day goal.
3. Given an active habit When the user taps archive Then Habit List hides it while its history remains stored.
4. Given an archived habit When the user taps restore Then the habit returns to active rows with checks intact.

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
