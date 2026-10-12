# Feature Screen — FS-025 Habit List

> **Per-screen build contract (Step 4).** All habits with today checkboxes: the ambient routine surface behind its own tab position.

---

## §1. Identity + Trace

- **ID**: `FS-025`
- **PRD feature group**: G4 Habits and Streaks
- **Trace**: `UC-013` (habit check grid with today completion) **+ `EI-005`** (streak and progress persist as ambient proof and never alarm)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-025`
- **Necessity**: `persistent-state` — the habit list is the durable routine surface users return to daily; its checkboxes plus completion proof persist as one stable context that no transient view can carry.

---

## §2. Entry / Exit

- **Entry points**: Habits entry from the More tab stack; return from a habit detail (`FS-026`) via back navigation that restores the list scroll position; deep-link from the streak-at-risk evening reminder when today's checks are still open.
- **Exit targets**: Tap on a habit row opens that habit's weekly detail (`FS-026`); create control opens the habit creation flow; center check-in control stays reachable through the tab bar.
- **Back behavior**: Back returns to the More stack root keeping checkbox states; checked states persist immediately so no confirm step interrupts the return.

---

## §3. Sections + Components

1. **Today progress header** — today's completion fraction with a day caption, grouped alone because it frames the whole list as one daily job; references `COMP / VerdictCard`.
   - touch target: no tappable element here (read-only header; exception: header carries no control by design so the floor does not apply).
   - safe-area notes: header sits below the navigation bar clear of the Dynamic Island; landscape keeps the fraction beside the caption without clipping.
2. **Habit rows** — one row per habit with its name plus today checkbox, grouped because every row shares the same check-today gesture; references `COMP / MoodChip` for the checkbox marks.
   - touch target: smallest tappable element is a today checkbox at 44pt.
   - safe-area notes: rows scroll inside margins; the list clears the tab bar and home indicator at its end; rows reflow under larger text sizes without truncation.
3. **List footer** — create control plus archived-habits link, grouped because both manage the list's membership rather than today's checks; references `COMP / CTAPill`.
   - touch target: smallest tappable element is the create control at 48pt height.
   - safe-area notes: footer docks above the tab bar clear of the home indicator and stays reachable in the thumb zone.

---

## §4. Fields (typed)

n/a — checking a habit is an immediate toggle action, not a typed field; the list owns no text, numeric, or date input and validates nothing.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a (checks are toggle actions) | n/a | n/a | n/a | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Check habit for today | `F-022` | Tap an unchecked today checkbox | Habit is active and today is still open in local time | Inline spinner inside the tapped checkbox | Checkbox marks done and the header fraction updates [Toast §2.1] + [Haptic §3.4 Success] | habit-save-failed → checkbox returns to unchecked with a retry control |
| Uncheck habit for today | `F-022` | Tap a checked today checkbox | The check was recorded today | Inline spinner inside the tapped checkbox | Checkbox clears and the header fraction updates [Haptic §3.1 Light] | habit-save-failed → checkbox returns to checked with a retry control |

---

## §6. Screen States

- **loading**: List-area shimmer plus a placeholder header while habits and today's checks load.
- **content**: Habit rows with today checkboxes plus the progress header.
- **empty**: No active habits — list area shows the never-created copy with the create control emphasized; distinct from a day where all habits are simply unchecked.
- **error**: Load failed with a retry control scoped to the list area.
- **offline**: Cached habits render with a [Banner §2.5] noting saved data is shown; checks queue locally so nothing is blocked.
- **permission-denied**: N/A with reason — habit checks need no system permission.

## §6.1 WF State Crosswalk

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

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| habit-save-failed | "That check could not be saved." | Retry re-applies the toggle; the checkbox shows its prior state until the save succeeds. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Today checkboxes | `IMMEDIATE` | Answer the screen's central question — what do I check off today — as direct controls. |
| Today progress header | `CONTEXTUAL` | Shows how much of today's job is done once the rows are seen; proof, not the task itself. |
| Habit rows (names + history marks) | `SECONDARY` | Identify which habit each checkbox belongs to; the check gesture already answers on first view. |
| List footer (create + archive) | `PROGRESSIVE` | Serves list membership changes after today's checks are handled. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the today progress fraction as the hero, leading with completion proof. |
| Why it loses | A fraction celebrates or shames without offering the next tap — users who see 2 of 5 still need the unchecked rows in front of them; proof without controls stalls the daily job. |
| Chosen anchor | Today checkboxes. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 3 active habits with 1 checked today When the screen appears Then 3 rows render with 1 checked and the header shows one third done.
2. Given an unchecked today checkbox When the user taps it Then the checkbox marks done and the header fraction updates with a confirmation.
3. Given a checked today checkbox When the user taps it Then the checkbox clears and the header fraction updates.
4. Given no active habits When the screen appears Then the never-created copy with the emphasized create control replaces the list.
5. Given the device is offline When a check is tapped Then the checkbox updates and the save queues locally with a banner noting saved data is shown.

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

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
