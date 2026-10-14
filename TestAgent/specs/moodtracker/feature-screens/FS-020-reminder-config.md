# Feature Screen — `FS-020` Reminder Config

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-020`
- **PRD feature group**: Engagement & Reminders
- **Trace**: `UC-010` (local reminders at user-chosen times, quiet hours, Do Not Disturb) **+ `EI-004`** (the nudge is configured after value, and its copy must never threaten — value before ask, extended to configuration)
- **Status**: Draft
- **Necessity**: `focus-task` (time, days, and quiet-hours configuration with the permission state needs a focused surface; folding it into Settings rows would compress scheduling into toggles)
- **Wireframe**: `WF-020` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-016` reminder row (no params); `FS-004` re-grant path (param: pending); `FS-026` landing manage link (param: none)
- **Exit targets**: returns to the entry surface on save; OS settings on permission-denied guidance
- **Back behavior**: back with unsaved changes keeps the last saved schedule (edits apply on save, never live); back with no changes returns directly
- **Route table + time budget**: N/A with reason — not an entry-point screen (a configuration destination)

## §3. Sections + Components

1. **Time and days picker** — reminder time with the reference-derived bottom stepper idiom plus active weekdays; minimum evidence is the exact sentence ("Daily at 21:30, Mon–Fri") the schedule speaks
   - touch target: stepper and day chips 44pt minimum; time control 44pt tall
   - safe-area notes: top-anchored below the header; stepper sits in the thumb zone per the reference grammar
2. **Quiet-hours row** — Do Not Disturb window with its on/off control; grouped as the respect-half of the nudge contract
   - touch target: toggle 44pt with its window label always visible
   - safe-area notes: middle region; window control reflows at AX5 without clipping
3. **Permission state line** — granted/denied state with the re-grant path; grouped as the honesty footer so denial is never silent
   - touch target: re-grant control 44pt when shown
   - safe-area notes: above the bottom edge; denied copy names the OS path exactly

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| reminder-time | ISO8601 time (HH:MM) | yes — defaults to 21:30 | valid time; must fall outside quiet hours | time-in-quiet-hours |
| active-days | set of enum (Mon..Sun) | yes — defaults to daily | at least one day selected | no-days-selected |
| quiet-start / quiet-end | ISO8601 time pair | no — defaults to 22:00/07:00 when enabled | end must differ from start | quiet-invalid |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save schedule | `F-043` | tap save | time valid + ≥1 day | brief schedule commit | schedule live, returns + `[Toast §2.1]` + `[Haptic §3.1 Light]` | validation-failed → `[Inline Error §2.3]` under the offending control |
| Set quiet hours | `F-044` | toggle + window change | window valid | none | quiet window applies with the schedule | quiet-invalid → inline correction; schedule kept |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — schedule reads synchronously from the local store; nothing loads
- **content**: picker + quiet-hours + permission line (normal configuration)
- **empty**: N/A with reason — defaults always render a complete sentence; no-schedule is expressed as the toggle-off state, not emptiness
- **error**: validation failures correct inline under the offending control; the last saved schedule is never disturbed
- **offline**: full function (local notifications need no network)
- **permission-denied**: denied state shows the honesty footer with the OS settings path (soft-block inline, never a dead end)

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| time-in-quiet-hours | UI copy: "That time falls in quiet hours — pick another or shrink the window." | inline correction; save disabled until resolved |
| no-days-selected | UI copy: "Pick at least one day for the nudge." | inline correction on the day row |
| quiet-invalid | UI copy: "Quiet hours need a start and a different end." | inline correction; schedule preserved |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Time and days picker | `IMMEDIATE` | It answers the screen's central question — when does the nudge come — and the spoken schedule sentence is the contract |
| Quiet-hours row | `CONTEXTUAL` | Respect becomes relevant once a time exists; leading with quiet hours would configure restraint before intent |
| Permission state line | `SECONDARY` | Denial handling matters only when denied; granted state stays a quiet confirmation |
| Save control | `CONTEXTUAL` | Commitment is relevant once the sentence reads right; live-apply would fire notifications mid-edit |

**Counter Hypothesis** — the alternative was live-apply controls (every change fires immediately, no save). It loses because mid-edit states would schedule and reschedule notifications while the user is still deciding, producing stray nudges; explicit save keeps the spoken sentence and the live schedule identical.

| | |
|---|---|
| Counter hypothesis | Live-apply: every change schedules immediately, no save |
| Why it loses | Mid-edit states fire stray nudges; the live schedule diverges from the sentence being composed |
| Chosen anchor | Time and days picker |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the config opens When rendered Then the spoken schedule sentence matches the stored schedule exactly
2. Given a time inside quiet hours When saving Then save disables with an inline correction under the time control
3. Given denied permission When the surface opens Then the honesty footer names the OS settings path
4. Given a valid edit When saved Then the notification fires at the new time with quiet hours respected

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
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state`) + `alt-intent` — no aspect, prompt, or style here (Stage 5 owns the asset spec) (§10)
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
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
