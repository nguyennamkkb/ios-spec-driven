# Feature Screen — `FS-020` Reminder Config

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-020`
- **PRD feature group**: Engagement & Reminders
- **Trace**: `UC-010` (user-chosen times, quiet hours, local-only notifications) **+ `EI-008`** (every control exposes its options with the consequence visible — each time shows its next-fire consequence). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-015` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `focus-task` (time/day/quiet-hours decisions with next-fire consequences need undivided focus — misconfiguration silently kills the habit)

---

## §2. Entry / Exit

- **Entry points**: `FS-016` notification row (no params); `FS-004` deferral recovery affordance (params: highlight time row); `FS-031` review-time link (params: preset carry)
- **Exit targets**: Save → `FS-016` (or origin); disable-all → confirm inline → stay with unset state; Back → origin with drafts applied on Save only
- **Back behavior**: Back without Save abandons drafts (times stay as they were); explicit Save commits
- **Route table + time budget**: N/A with reason — control destination, not a gated entry point

---

## §3. Sections + Components

1. **Reminder times** — up to 3 daily times with per-day toggles; each row shows next-fire text (the consequence, per EI-008)
   - touch target: time rows ≥44pt; day toggles ≥44pt; add/remove ≥44pt
   - safe-area notes: rows keep 16pt margins; next-fire text wraps at AX sizes
2. **Quiet hours** — do-not-disturb window that suppresses all reminders; shows effective coverage ("reminders can fire 7:00–22:00")
   - touch target: window pickers ≥44pt; enable toggle ≥44pt with state label
   - safe-area notes: pickers clear home indicator; coverage line never truncates
3. **Permission state** — current OS authorization with grant path when denied; the honest state of the whole feature
   - touch target: grant path ≥44pt; test-send ≥44pt
   - safe-area notes: sits at the bottom; test notification fires once, never loops

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| reminder-time | ISO8601 time (HH:MM, up to 3) | no, default 21:00 (single) | valid time; duplicates collapse | reminder-time |
| active-days | set of enum (Mon..Sun) | no, default daily | non-empty while enabled | reminder-days |
| quiet-start / quiet-end | ISO8601 times | no, default unset (off) | end ≠ start when enabled | reminder-quiet |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Add / remove time | `F-021` | tap add / swipe-delete row | <3 times for add | none | schedule list updates + next-fire recalcs | over-limit → hint (§7) |
| Toggle day | `F-021` | tap day toggle | ≥1 day stays active while enabled | none | next-fire recalcs | last-day-off → refuse + hint (§7) |
| Set quiet hours | `F-022` | pick window / flip enable | end ≠ start | none | coverage line updates | invalid-window → clamp (§7) |
| Save schedule | `F-021` | tap Save | ≥1 time with ≥1 day, or all-disabled | brief commit | origin with confirmation toast | commit-failed → retry (§7) |
| Send test | `F-021` | tap test-send | permission granted | single fire | one test notification | permission-lost → grant path (§7) |

---

## §6. Screen States

- **loading**: N/A with reason — schedule renders from cached prefs synchronously
- **content**: times + quiet hours + permission state (resting state)
- **empty**: all-disabled: honest unset state with one-tap re-enable preset (never a bare toggle)
- **error**: commit-failed → inline retry on Save (§7)
- **offline**: content (identical — local notifications need no network)
- **permission-denied**: OS-denied → grant path + what-breaks explanation (reminders silently never fire); test-send hidden until granted

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| commit-failed | UI copy: "Schedule didn't save — retry?" | inline Retry on Save; drafts intact |
| over-limit time (>3) | UI copy: "Three reminders is plenty — drop one?" | refuse 4th; existing three kept |
| last-day-off refused | UI copy: "Keep at least one day on." | refuse toggle; schedule unchanged |
| invalid-window (start = end) | UI copy: "That window is empty — pick different ends." | clamp + hint; no error state |
| permission-lost (revoked in OS) | UI copy: "Notifications got switched off — re-enable?" | grant path to OS settings; schedule preserved for return |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Reminder times + next-fire | `IMMEDIATE` | the schedule with its consequences is the central question — when will the app speak |
| Quiet hours | `CONTEXTUAL` | suppression appears attached to the schedule it bounds, after times are understood |
| Save | `CONTEXTUAL` | commit offered once the schedule reads valid; drafts never auto-commit silently |
| Permission state + test | `SECONDARY` | plumbing visibility that matters on failure days, not on configuration days |

**Counter Hypothesis** — Supporting screen (short): smart-defaults-only (one time, no configuration surface) was on the table; it loses because chronotypes differ genuinely (Leo's nights vs Maya's mornings) and a wrong default at 8am for a night owl trains the user to ignore every ping — configurability here protects attention rather than spending it.

| | |
|---|---|
| Counter hypothesis | Single smart default (no configuration surface) |
| Why it loses | Chronotypes genuinely differ; a wrong default trains users to ignore pings, killing the retention lever |
| Chosen anchor | Reminder times + next-fire |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given two times set When the screen opens Then each row shows its next-fire text and quiet-hours coverage reads correctly.
2. Given a fourth time When added Then the over-limit hint appears and the three existing times stay untouched.
3. Given OS-denied permission When the screen opens Then the grant path plus what-breaks explanation render and test-send hides.
4. Given Save with drafts When tapped Then the schedule commits with a confirmation toast and origin restores.
5. Given all-disabled When the screen opens Then the honest unset state offers one-tap re-enable, never a bare toggle.

---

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
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state` / `brand`) + `alt-intent` + `source` (`produced` / `in-app`) — no aspect, prompt, or style here (Stage 5 owns the asset spec). `source: produced` obliges a Stage-5 `AST-XXX` row; a missing `source` reads as `produced` (§10)
- [x] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [x] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [x] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [x] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [x] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [x] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [x] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [x] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted user-facing copy is the only exception and is marked as such (§10)
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
