# Feature Screen — FS-032 Reminders List

## §1. Identity + Trace

- **ID**: `FS-032`
- **PRD feature group**: G5 Widgets and Reminders
- **Trace**: `UC-017` (Product Truth source, PRD §5) + `EI-006` (perceptual rationale: empty states show the next action, never blank pastel, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-032`
- **Necessity**: `distinct-object`

## §2. Entry / Exit

- **Entry points**: From the More tab through the reminders row navigation link; from Home through the bell navigation link with no params. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Row tap navigates to Reminder Create Edit with the reminder identifier param; add navigates there with no params.
- **Back behavior**: System back returns to More or Home; toggles apply immediately so exit never loses state.

## §3. Sections + Components

1. **Reminders section** — up to 3 reminder rows each with time, label, weekdays summary, and enable switch, grouped as the complete nudge inventory in one glance.
   - touch target: each row at 44pt height minimum; each enable switch at 44pt minimum.
   - safe-area notes: section starts below the notch and Dynamic Island; rows keep clear of the home indicator at 390pt width.
2. **Streak-nudge section** — the 20:00 at-risk nudge row with its own switch, grouped apart because it fires conditionally rather than on a fixed schedule.
   - touch target: nudge row at 44pt height minimum; its switch at 44pt minimum.
   - safe-area notes: section wraps its explainer line under large text sizes without touching the home indicator.
3. **Add section** — add control referencing COMP / CTAPill, visible only while fewer than 3 reminders exist, grouped last as the next action.
   - touch target: add control at 52pt height minimum inside the thumb zone.
   - safe-area notes: add control floats clear of the home indicator and never overlaps the last reminder row.

## §4. Fields (typed)

n/a — this screen collects no persisted input. Enable switches and row taps are transient controls handled by §5 actions, and reminder content itself is edited on Reminder Create Edit rather than here.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — no persisted input on this screen; see reason above | — | — | — | — |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Toggle reminder | `F-030` | Flip the enable switch on a reminder row | Always enabled when the row finished loading | Switch animates to the new position while the write runs | Switch rests in the new position plus [Toast §2.1] and [Haptic §3.1 Light] | reminder-toggle-failed → §7 row 1 |
| Open reminder editor | `F-029` | Tap a reminder row outside the switch | Always enabled | No loading; navigation is immediate | Reminder Create Edit opens with the reminder values | reminder-open-failed → §7 row 2 |
| Add reminder | `F-029` | Tap the add control | Enabled only while fewer than 3 reminders exist | No loading; navigation is immediate | Reminder Create Edit opens blank for a new reminder | n/a — navigation cannot fail once enabled |

## §6. Screen States

- **loading**: Skeleton rows over the reminders section while the reminder store loads.
- **content**: Reminder rows plus streak-nudge row plus add control when under the 3-reminder cap.
- **empty**: Zero reminders shows a next-action line plus the add control as the CTA, per the EI-006 thesis.
- **error**: Reminder store unreadable → error card with Retry that re-runs the reminder load.
- **offline**: N/A with reason — reminders are local notifications with an on-device schedule, so no network path exists.
- **permission-denied**: Local notification permission revoked → guidance row with a control that opens system Settings; the list itself stays readable.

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
| reminder-toggle-failed | Quoted copy: "Reminder unchanged — try again." | Retry flips the switch again [Recovery §5.2 Retry button]; cancel leaves the prior state |
| reminder-open-failed | Quoted copy: "Reminder unavailable — try again." | Retry re-opens the editor; cancel stays on the list with data unchanged |
| reminder-limit-reached | Quoted copy: "Up to 3 reminders — edit one instead." | Guidance only; recovery is opening an existing row for editing, no retry applies |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Reminders section | `IMMEDIATE` | Answers the screen's central question — which nudges are armed — as the glanceable inventory |
| Add section | `CONTEXTUAL` | Offers the next action once the current inventory is understood |
| Streak-nudge section | `SECONDARY` | Covers the conditional 20:00 safety net that matters only on at-risk evenings |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the add control — lead with a dominant creation button to drive the 3-reminder setup |
| Why it loses | A creation-first layout buries the armed-or-not state users check daily; UC-017 succeeds when users trust quiet mornings, which demands the inventory — not the add button — wins first glance |
| Chosen anchor | Reminders section |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 2 armed reminders When the screen opens Then both rows show enabled switches and the add control stays visible.
2. Given 3 reminders already When the screen renders Then the add control hides and the limit guidance appears.
3. Given a reminder switch flipped off When the toggle completes Then the switch rests off and the schedule stops firing.
4. Given zero reminders When the screen loads Then the next-action line appears with the add control as CTA.
5. Given revoked notification permission When the screen opens Then the guidance row appears while the list stays readable.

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
