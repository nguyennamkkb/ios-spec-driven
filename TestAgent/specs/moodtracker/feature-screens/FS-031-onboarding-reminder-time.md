# Feature Screen — `FS-031` Onboarding Reminder Time

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-031`
- **PRD feature group**: Onboarding
- **Trace**: `UC-018` (reminder-time preference with default + Skip) + `UC-010` (schedule feeds the reminder system) **+ `EI-005`** (this ask follows proof and precedes the first check-in — the order that makes asking legitimate). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-024` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `focus-task` (time-of-day plus days choice with next-fire consequence needs undivided focus — a mis-tapped default silently kills the habit)
- **Onboarding chain**: OB-4 of 9 (Goal Select → OB-5 First Check-In)

---

## §2. Entry / Exit

- **Entry points**: `FS-030` Continue/Skip (params: goal, used to suggest the default time)
- **Exit targets**: Continue → `FS-003` (carry: goal + reminder time); Skip → `FS-003` with 21:00 default, unset until confirmed later; Back → `FS-030`
- **Back behavior**: Back pops to Goal Select with the time draft preserved for the session
- **Route table + time budget**: N/A with reason — mid-funnel screen, not an entry point (chain entry is `FS-002`)

---

## §3. Sections + Components

1. **Time question** — "When should we nudge you?" with 3 preset chips (morning / evening / night) plus custom time entry; presets read as day-rhythm anchors in the Headspace routine grammar rather than clock abstractions, with the goal-aware default suggested, never imposed
   - touch target: preset chips ≥44pt; custom time row ≥44pt
   - safe-area notes: chips wrap within margins; question clears Dynamic Island
   - imagery: role: illustration | alt-intent: a bell resting on a day arc at the suggested hour, showing the nudge landing inside the reader's existing rhythm the way routine-anchored choices do | source: produced
2. **Days + consequence** — daily default with weekday toggles; the next-fire line states the consequence ("first nudge tonight 21:00") the way Headspace's recap states the reminder hour, turning an abstract preference into a verifiable near-future event
   - touch target: day toggles ≥44pt; consequence line non-interactive
   - safe-area notes: toggles keep 16pt margins; next-fire text wraps at AX sizes
3. **Advance row** — Continue + Skip; Skip carries the evening default forward without enabling anything until the reader confirms later
   - touch target: Continue 52pt; Skip 44pt min
   - safe-area notes: actions pinned above home indicator

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key | Default | Downstream payoff | Skip behavior |
|-------|------|-----------|------------|-----------|---------|-------------------|---------------|
| reminder-time | ISO8601 time (HH:MM) | no — defaults apply | valid time | onboard-time | 21:00 (evening-biased; goal-adjusted suggestion) | `FS-020` schedule seed; `FS-004` permission context | Skip keeps 21:00 default without enabling; enabling happens only via `FS-004` Allow or later `FS-020` save |
| reminder-days | set of enum (Mon..Sun) | no — defaults apply | non-empty | onboard-days | daily | `FS-020` schedule seed | Skip keeps daily |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Pick preset | `F-029` | tap preset chip | always | none | time fills + next-fire updates | n/a — local |
| Set custom time | `F-029` | adjust custom row | valid time | none | time fills + next-fire updates | invalid-time → clamp (§7) |
| Toggle day | `F-029` | tap day toggle | ≥1 day stays on | none | next-fire recalcs | last-day-off → refuse (§7) |
| Continue | `F-029` | tap Continue | valid time + ≥1 day | none | advance to `FS-003` with time | n/a — local advance |
| Skip | `F-032` | tap Skip | always | none | advance to `FS-003` with defaults | n/a — local advance |

---

## §6. Screen States

- **loading**: N/A with reason — presets and toggles render synchronously
- **content**: question + days + advance (resting state)
- **empty**: N/A with reason — defaults always present; unpicked is valid, not empty
- **error**: invalid-time / last-day-off handled inline without error state (§7)
- **offline**: content (identical — nothing fetched)
- **permission-denied**: N/A with reason — time preference is not a permission (the OS ask lives on `FS-004`)

### §6.1 WF State Crosswalk

Stage-5 wireframes use 7 terms against these 6 FS terms — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| invalid-time (custom row out of range) | UI copy: "That hour doesn't exist — pick another." | clamp to nearest valid + hint; selection preserved |
| last-day-off refused | UI copy: "Keep at least one day on." | refuse toggle; days unchanged |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Time presets + custom row | `IMMEDIATE` | the hour decision is this screen's central question, and rhythm-anchored presets answer it in a tap so the funnel respects the reader's time budget |
| Days + next-fire consequence | `CONTEXTUAL` | the next-fire evidence attaches to the hour it modifies, proving the value lands inside the reader's actual day |
| Continue | `CONTEXTUAL` | advance follows a valid time as its confirmation, armed with the pick or the evening default alike so the scaffold stands without a decision tax |
| Skip | `SECONDARY` | distrust of scheduled nudges stays a valid decision, present quietly without competing against the rhythm question |

**Value proof:** the next-fire line names `F-029` (P1) — stating the first nudge as a concrete near-future event is evidence for the scheduling decision, not decoration: the abstract hour becomes a verifiable promise before anything is enabled.

**Counter Hypothesis** — Supporting screen (short): time-wheel-only (native picker, no presets) was on the table; it loses because Headspace's reminder step pairs a stated hour with routine anchors instead of demanding precision — wheels tax the satisficing many to serve the precise few, while presets plus a custom row serve both without taxing either.

| | |
|---|---|
| Counter hypothesis | Native time wheel only (no presets) |
| Why it loses | Precision wheels serve the exact few by taxing the satisficing many; rhythm presets plus a custom row serve both without either paying |
| Chosen anchor | Time presets + custom row |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival with a goal When the screen renders Then presets, custom row, days, next-fire line, Continue, and Skip are all visible.
2. Given no pick When Continue tapped Then `FS-003` opens carrying the goal plus the 21:00 daily default.
3. Given a preset tap When picked Then the next-fire line recomputes to the nearest matching slot.
4. Given last-day-on When its toggle tapped Then refusal holds the day with a keep-one-day hint.
5. Given Skip When tapped Then `FS-003` opens with defaults and nothing is enabled until `FS-004` or `FS-020`.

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
