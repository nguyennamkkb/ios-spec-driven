# Feature Screen — `FS-032` Onboarding Theme Teaser

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-032`
- **PRD feature group**: Onboarding
- **Trace**: `UC-018` (theme hint with default + Skip), `UC-016` (theme control), `UC-011` (personalization inside the guided path) **+ `EI-005`** (a taste of ownership this late in the funnel rewards persistence before the paywall ask). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-025` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-goal` (ownership-taste context: preview-and-keep with instant effect, distinct from the full Theme Picker's registry)
- **Onboarding chain**: OB-7 of 9 (Notification → OB-8 Paywall Entry)

---

## §2. Entry / Exit

- **Entry points**: `FS-004` Allow/Not-now (no params; theme hint may reflect the goal answer)
- **Exit targets**: Apply/Keep → `FS-033`; Skip → `FS-033` with System default kept; Back → `FS-004` (grant state intact)
- **Back behavior**: Back pops to Notification with the grant/deferral state untouched
- **Route table + time budget**: N/A with reason — mid-funnel screen, not an entry point (chain entry is `FS-002`)

---

## §3. Sections + Components

1. **Theme taste** — 3 swatches maximum (System / Light / Dark) rendered as large tappable cards in the choice-card grammar, with the wash playing live across this screen's own chrome; the preview IS the decision surface, so tasting and choosing are one gesture rather than two steps
   - touch target: swatch rows ≥44pt; wash is the screen itself (non-interactive)
   - safe-area notes: wash respects all insets (it demonstrates them); rows keep 16pt margins
   - imagery: role: illustration | alt-intent: one question card shown inside three live theme washes at once, proving ownership is one reversible tap rather than a setting to study | source: produced
2. **Keep + skip** — Apply/Keep primary + Skip text action; Skip keeps the System default as a genuine preference and never asks again in-funnel
   - touch target: Apply 52pt; Skip 44pt min
   - safe-area notes: actions pinned above home indicator

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key | Default | Downstream payoff | Skip behavior |
|-------|------|-----------|------------|-----------|---------|-------------------|---------------|
| theme-hint | enum (system / light / dark) | no — defaults apply | must be a listed value | onboard-theme | system (follows device) | `FS-021` preselected row; app chrome until changed | Skip keeps system; full registry lives on `FS-021` |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Preview swatch | `F-030` | tap swatch | always | none | live wash over chrome | n/a — local |
| Apply theme hint | `F-030` | tap Apply | swatch previewed (System default when untouched) | instant apply | chrome switches, advance to `FS-033` | apply-failed → revert + advance anyway (§7) |
| Skip | `F-032` | tap Skip | always | none | advance to `FS-033` with System kept | n/a — local advance |

---

## §6. Screen States

- **loading**: N/A with reason — three swatches render synchronously
- **content**: taste + keep/skip (resting state)
- **empty**: N/A with reason — swatches always ship
- **error**: apply-failed → revert to System + advance anyway (§7); the funnel never blocks on taste
- **offline**: content (identical — bundled washes)
- **permission-denied**: N/A with reason — appearance requests nothing

### §6.1 WF State Crosswalk

Stage-5 wireframes use 7 terms against these 6 FS terms — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| apply-failed (wash bundle unreadable) | none (silent — taste must never block the funnel) | revert to System, advance to `FS-033` anyway |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Live wash | `IMMEDIATE` | the ownership decision is answered by the effect itself, as the wash plays across the reader's own chrome before any copy could argue |
| Apply | `CONTEXTUAL` | keep confirms the tasted wash in place, so commitment follows evidence instead of preceding it |
| Skip | `SECONDARY` | taste stays optional by design, so skipping reads as a valid preference decision rather than a refusal |

**Value proof:** the live wash names `F-030` (P1) — feeling the chrome change under the finger is evidence for the ownership decision, not decoration: demonstrated reversibility converts the indifferent where promised reversibility only reassures the convinced.

**Counter Hypothesis** — Supporting screen (short): static swatch list (names only, effect after leaving) was on the table; it loses because names without a live effect double the cost of exploration — every tap becomes a blind gamble settled after leaving, while the wash makes each tap risk-free play, the only grammar that converts readers who arrived indifferent to appearance.

| | |
|---|---|
| Counter hypothesis | Static name list (effect visible only after leaving) |
| Why it loses | Blind taps gambled before leaving punish curiosity; a live wash turns each tap into risk-free play the indifferent can enjoy |
| Chosen anchor | Live wash |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival When the screen renders Then the wash, 3 swatches, Apply, and Skip are visible with the goal-hint preselected where applicable.
2. Given a swatch tap When previewed Then the screen chrome washes live with Apply armed on that swatch.
3. Given Apply When tapped Then the theme persists and `FS-033` opens.
4. Given Skip When tapped Then `FS-033` opens with System kept and the full registry waiting on `FS-021`.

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
