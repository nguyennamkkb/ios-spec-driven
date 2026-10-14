# Feature Screen — `FS-030` Onboarding Goal Select

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-030`
- **PRD feature group**: Onboarding
- **Trace**: `UC-018` (goal and preference answers with defaults + Skip; answers shape reminder, theme, insight framing) **+ `EI-005`** (first-run value lands before any ask — this ask purchases the relevance of everything after). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-023` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-goal` (preference-capture context: one question whose answer reframes insight copy, reminder defaults, and theme hints downstream)
- **Onboarding chain**: OB-3 of 9 (Value Reel → OB-4 Reminder Time)

---

## §2. Entry / Exit

- **Entry points**: `FS-029` Continue (no params)
- **Exit targets**: Continue → `FS-031` (carry: goal); Skip → `FS-031` with goal defaulted; Back → `FS-029`
- **Back behavior**: Back pops to Value Reel; nothing to preserve (no inputs exist before this screen)
- **Route table + time budget**: N/A with reason — mid-funnel screen, not an entry point (chain entry is `FS-002`)

---

## §3. Sections + Components

1. **Goal question** — "What brings you here?" with 4 answer cards maximum (sleep better / stress less / therapy prep / curiosity); one question rendered as large tappable cards in the Headspace choice-card grammar, where the low-pressure curiosity card is a legitimate answer rather than a dodge (see `visual-research/b3-guided-checkin/ANALYSIS.md`: guided_03 choice-cards)
   - touch target: answer cards ≥44pt height; full-card tappable
   - safe-area notes: cards stack within margins; question clears Dynamic Island
   - imagery: role: evidence | alt-intent: four goal cards beside a miniature preview showing how the weekly insight sentence reshapes itself per goal, proving this single answer purchases relevance everywhere downstream | source: produced
2. **Advance row** — Continue + Skip; Continue arms with either the pick or the curiosity default, and Skip carries the default forward without ever asking twice
   - touch target: Continue 52pt; Skip 44pt min
   - safe-area notes: actions pinned above home indicator

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key | Default | Downstream payoff | Skip behavior |
|-------|------|-----------|------------|-----------|---------|-------------------|---------------|
| goal | enum (sleep / stress / therapy-prep / curiosity) | no — defaults apply | must be a listed value | onboard-goal | curiosity (neutral framing) | `FS-011` insight copy framing; `FS-031` reminder-time default; `FS-032` theme hint | Skip applies curiosity default; nothing asked again |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Pick goal | `F-028` | tap answer card | always | none | card marks selected, Continue arms with choice | n/a — local |
| Continue | `F-028` | tap Continue | always (default fills when unpicked) | none | advance to `FS-031` with goal | n/a — local advance |
| Skip | `F-032` | tap Skip | always | none | advance to `FS-031` with curiosity default | n/a — local advance |

---

## §6. Screen States

- **loading**: N/A with reason — four static cards render synchronously
- **content**: question + cards + advance row (resting state, none-or-one selected)
- **empty**: N/A with reason — options always ship; unpicked is a valid state, not emptiness
- **error**: N/A with reason — selection cannot fail (local state only)
- **offline**: content (identical — nothing fetched)
- **permission-denied**: N/A with reason — preference capture requests nothing

### §6.1 WF State Crosswalk

Stage-5 wireframes use 7 terms against these 6 FS terms — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| (none — selection state cannot fail; defaults cover every path) | — | — |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Goal cards | `IMMEDIATE` | the preference decision is this screen's only question, and four full-card tappables answer it in one tap with evidence beside each |
| Continue | `CONTEXTUAL` | advance follows the choice as its confirmation, armed with the pick or the curiosity default alike so momentum never pays a decision tax |
| Skip | `SECONDARY` | skipping stays a valid decision that never interrogates, present quietly without competing against the one-tap question |

**Value proof:** the per-goal insight preview names `F-028` (P1) — watching the weekly sentence reshape per goal is evidence for the answering decision, not decoration: the reader sees relevance purchased before personalization is spent.

**Counter Hypothesis** — Supporting screen (short): free-text goal ("tell us in words") was on the table; it loses because Headspace's reason screen answers with cards and never a keyboard this deep in the path — typing spends the exact energy day zero needs, and four cards cover the real distribution, and the tap-only rule keeps the funnel keyboard-free while free text survives where it belongs (the optional note branch).

| | |
|---|---|
| Counter hypothesis | Free-text goal entry (type your reason) |
| Why it loses | Keyboards this deep in the path tax day-zero energy and need parsing; four cards cover the distribution in one tap |
| Chosen anchor | Goal cards |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival When the screen renders Then question, 4 cards, Continue, and Skip are visible with the per-goal insight preview beside the hero.
2. Given no pick When Continue tapped Then `FS-031` opens carrying the curiosity default.
3. Given a card tap When picked Then the card marks selected and Continue advances with that goal.
4. Given Skip When tapped Then `FS-031` opens with defaults and the goal is never asked again.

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
