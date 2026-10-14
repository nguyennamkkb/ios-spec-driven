# Feature Screen — `FS-029` Onboarding Value Reel

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-029`
- **PRD feature group**: Onboarding
- **Trace**: `UC-011` (value proof before personalization) **+ `EI-005`** (first-run value lands before any permission or paywall is asked). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-022` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-goal` (prove the habit pays with evidence before asking anything — the argument the whole chain stands on)
- **Onboarding chain**: OB-2 of 9 (Welcome → OB-3 Goal Select); zero inputs, zero asks, pure proof

---

## §2. Entry / Exit

- **Entry points**: `FS-002` Get Started (no params)
- **Exit targets**: Continue → `FS-030`; Back → `FS-002`
- **Back behavior**: Back pops to Welcome; nothing to preserve (no inputs exist yet)
- **Route table + time budget**: N/A with reason — mid-funnel screen, not an entry point (chain entry is `FS-002`)

---

## §3. Sections + Components

1. **Evidence band** — filled-week preview (7 painted days + streak + one sample insight line) composed as a week strip in rhythm, the continuity grammar the reference set repeats across its calm dashboards: seven cells read as a life taking shape, not a chart to decode; the hero carries the value argument per the hero-as-evidence carve-out (see `visual-research/b3-guided-checkin/ANALYSIS.md`: guided_04 value-before-ask ordering)
   - touch target: band non-interactive (evidence, not control)
   - safe-area notes: band clears Dynamic Island; 7-day rhythm intact at 390pt width
   - imagery: role: evidence | alt-intent: a full painted week with a streak tick and one sample insight line, letting a day-zero reader pre-live the day-fourteen payoff before logging anything | source: produced
2. **Claim + continue** — one-line payoff claim ("your months, painted by seconds a day") + Continue; Skip stays present for the already-convinced without pitching itself
   - touch target: Continue 52pt; Skip 44pt min
   - safe-area notes: actions pinned above home indicator; claim never under the band

---

## §4. Fields (typed)

n/a — proof screen takes no input (reason: asking before proving reverses the value-before-ask order this screen exists to establish).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Continue | `F-025` | tap Continue | always | none | advance to `FS-030` | n/a — local advance |
| Skip onboarding | `F-032` | tap Skip | always | none | exit to `FS-005` empty-day, defaults applied | n/a — local advance |

---

## §6. Screen States

- **loading**: N/A with reason — static evidence renders with arrival; nothing computes
- **content**: evidence band + claim + actions (the resting state)
- **empty**: N/A with reason — the band is a preview by design (user has no data yet; that IS the point)
- **error**: N/A with reason — no fallible operation
- **offline**: content (identical — bundled preview assets only)
- **permission-denied**: N/A with reason — nothing requested

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| (none — no fallible function on this screen) | — | — |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Evidence band (filled week) | `IMMEDIATE` | the proof is the screen — a reader who sees a full painted week believes the value of accumulation before personalizing anything |
| Claim line | `SECONDARY` | one sentence names the task payoff the band just demonstrated, captioning the evidence without competing |
| Continue | `CONTEXTUAL` | offered once belief lands, as the single next decision after the evidence |
| Skip | `SECONDARY` | keeps the fast path a dignified decision for convinced readers, present as an equal citizen and never pitched |

**Value proof:** the filled-week preview names `F-025` (P0) — a painted week plus streak plus sample insight is evidence for the accumulation decision, not decoration: it pre-lives the day-fourteen payoff on day zero so personalizing feels like tending a garden already planted.

**Counter Hypothesis** — Supporting screen (short): stats-proof (retention numbers, "10,000 users") was on the table; it loses because the week-strip and milestone patterns in the reference set carry conviction through continuity evidence, not stranger counts — aggregate numbers ask belief in others while a preview of the reader's own future needs only eyes.

| | |
|---|---|
| Counter hypothesis | Aggregate stats proof (user counts + ratings dominate) |
| Why it loses | Continuity strips show the reader's own future while stranger counts need belief; self-verifiable evidence reaches skeptics testimonials cannot |
| Chosen anchor | Evidence band (filled week) |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival When the screen renders Then the filled-week band, claim, Continue, and Skip are visible without scrolling.
2. Given the band When read Then 7 painted days plus streak plus one insight line are distinguishable as the user's future, not someone else's data.
3. Given Continue When tapped Then `FS-030` opens with chain position OB-3.
4. Given Skip When tapped Then `FS-005` empty-day opens with defaults and nothing asked.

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
