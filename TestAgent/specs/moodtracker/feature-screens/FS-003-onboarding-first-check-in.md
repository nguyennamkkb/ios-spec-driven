# Feature Screen — `FS-003` Onboarding First Check-In

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-003`
- **PRD feature group**: Onboarding
- **Trace**: `UC-011` (guided first-run ends in the first check-in) + `UC-001`, `UC-002`, `UC-003` (the check-in performed here is the real thing, not a demo) **+ `EI-001`, `EI-002`, `EI-003`, `EI-005`, `EI-006`** (single action dominates; intensity by gesture; haptic-final save; value before ask; no typing demanded). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-003` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `focus-task` (first value moment needs guided focus: mood → intensity → tags with coaching, distinct from the bare Today instrument)
- **Onboarding chain**: OB-5 of 9 (Reminder Time → OB-6 Notify); the entry saved here IS the user's day-0 entry

---

## §2. Entry / Exit

- **Entry points**: `FS-031` Continue (params: goal, reminder time); re-entry after completion impossible (flag set on save)
- **Exit targets**: save → `FS-004` (carry: first-entry ID for the permission ask context); Back → `FS-031` (answers preserved)
- **Back behavior**: Back pops to `FS-031` with goal/time answers intact; no data loss
- **Route table + time budget**: N/A with reason — mid-funnel screen, not an entry point (chain entry is `FS-002`)

---

## §3. Sections + Components

1. **Coached question** — time-aware greeting plus one question with a transient coaching hint aimed at the control; the hint coaches the first gesture then gets out of the way, matching the guided pattern (see `visual-research/b1-thumb-instrument/ANALYSIS.md`: instrument_10 tooltip coaching + slide-to-select)
   - touch target: coaching hint non-interactive; question text non-interactive
   - safe-area notes: question clears Dynamic Island; hint never under home indicator
   - imagery: role: evidence | alt-intent: the guided pad with the transient coaching hint aimed at the control and the chosen anchor enlarged, proving first-tap guidance lands before the newcomer commits | source: produced
2. **Guided instrument** — mood pad first, intensity lane as the second beat once a mood exists, tag row last so low-energy newcomers may stop earlier; the chosen anchor mirrors back enlarged with its label inline so no confirmation detour is needed (see `visual-research/b1-thumb-instrument/ANALYSIS.md`: instrument_10 progressive slide-then-commit; instrument_07 inline result; against instrument_15 simultaneous rows and instrument_12 grid wall for day-0)
   - touch target: anchors ≥44pt; intensity lane 56pt; tag chips 36pt height / 44pt min-width
   - safe-area notes: lane spans full width minus margins; no horizontal overflow at 390pt width
3. **Commit + escape** — explicit Save pinned in the thumb zone, separated from the control so choosing and confirming stay two deliberate beats; Back is the quiet escape and Skip is absent by design because the saved entry IS the value (see `visual-research/b1-thumb-instrument/ANALYSIS.md`: instrument_10 explicit commit + dismiss)
   - touch target: Save 52pt height; Back 44pt min
   - safe-area notes: pinned above home indicator; Back reachable left-handed

---

## §4. Fields (typed)

n/a — mood, intensity, and tags are gestural selections contracted in §5, not typed inputs (reason: EI-006 forbids a typing step on the first check-in; UC-004 note stays an opt-in branch owned by `FS-005`).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Select mood anchor | `F-001` | tap / swipe across pad | always | none (instant highlight) | anchor enlarges + haptic tick | n/a — local selection |
| Set intensity | `F-002` | slide on lane | mood selected (defaults to middle otherwise) | none | lane fills + label updates | n/a — local selection |
| Attach tags | `F-004` | tap chips (max 3 + primary emotion) | mood selected | none | chip toggles selected | over-limit → gentle refuse + hint (§7) |
| Save first entry | `F-026` | tap Save / hold-to-save | mood selected | brief saving (haptic on completion) | entry persisted + streak tick → `FS-004` | save-failed → inline retry (§7) |
| Back | `F-032` | tap Back | always | none | pop to `FS-031`, answers preserved | n/a |

---

## §6. Screen States

- **loading**: N/A with reason — fully local render, nothing fetches
- **content**: coached instrument (the resting state)
- **empty**: N/A with reason — first-run screen has no history to be empty of
- **error**: save-failed → inline retry on the Save row (§7); selections preserved
- **offline**: content (identical — local-first, no network touchpoint)
- **permission-denied**: N/A with reason — nothing requested here (microphone option absent on this guided pass)

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| save-failed (local store write fails) | UI copy: "Couldn't save that — try again." | inline Retry on Save; mood/intensity/tags preserved; after 2 failures offer Continue-without-saving → `FS-004` with pending flag |
| tag-over-limit (>3 secondary + primary) | UI copy: "Three extras is plenty — drop one?" | refuse the 4th toggle, keep prior three; no error state |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Coached question + mood pad | `IMMEDIATE` | owns the viewport so the day-0 newcomer meets exactly one guided decision and converts it into a first saved entry |
| Intensity lane | `PROGRESSIVE` | arrives as the second guided beat after a mood exists, keeping one-decision-at-a-time task focus for novelty-loaded users |
| Tag row | `PROGRESSIVE` | offers contextual entry evidence after intensity, letting low-energy newcomers stop early with a complete-enough value |
| Save | `CONTEXTUAL` | answers the flow only once a mood is chosen, never shouting before the newcomer has decided anything |
| Back | `SECONDARY` | quiet escape passage with zero competition against the forward guidance toward the first save |
**Value proof:** the saved-entry confirmation names `F-026` (P0) — the haptic tick plus streak increment is evidence the guided first check-in task works, turning the onboarding promise into a persisted day-0 entry the newcomer can revisit.

**Counter Hypothesis** — Core screen: an everything-visible instrument (pad + lane + tags + note field at once, scan-and-tap) was genuinely on the table; it loses because novelty-loaded day-0 users meet a wall of controls where the scout's densest boards abandon — simultaneous sliders fatigue the thumb and grids bury the single decision, while progressive beats protect the first save this screen alone owns; the bare Today instrument waits one step beyond for returners, so nothing is lost.

| | |
|---|---|
| Counter hypothesis | Everything-visible scan-and-tap (all controls at once) |
| Why it loses | Control walls abandon novelty-loaded newcomers and thumb-fatiguing simultaneity sinks the first save; progressive beats guard the one metric this screen owns |
| Chosen anchor | Coached question + mood pad |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given OB-5 entry When the screen renders Then exactly one question plus the pad is visible, with lane and tags revealed progressively.
2. Given a mood tap When no intensity set yet Then Save stays armed with middle-intensity default and the lane invites one slide.
3. Given Save When tapped with a mood selected Then the entry persists, the streak ticks, and `FS-004` opens carrying the first-entry ID.
4. Given save failure When Retry tapped Then selections are intact and the second failure offers Continue-without-saving.
5. Given Back When tapped mid-selection Then `FS-031` restores goal and reminder-time answers untouched.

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
