# Feature Screen — `FS-034` Onboarding Done

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-034`
- **PRD feature group**: Onboarding
- **Trace**: `UC-011` (shelf handoff that ends the guided path in Today) **+ `EI-005`, `EI-001`** (value before ask — the chain kept its promise; the instrument receives the user it was built for). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-027` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `entry-point` (funnel-exit route root: trial, skip, and restore paths converge here before the single handoff to Today)
- **Onboarding chain**: OB-9 of 9 (Paywall Entry → `FS-005` Today); completion flag set on arrival

---

## §2. Entry / Exit

- **Entry points**: `FS-033` trial-start / Skip / restore routes (params: entitlement state for the shelf preview)
- **Exit targets**: Start Tracking → `FS-005` (params: first-run handoff flag for the day-0 coaching variant)
- **Back behavior**: no Back into the funnel (completion flag set; system back backgrounds)
- **Route table + time budget (entry-point screen)**: funnel-exit → Start Tracking → Today ≤1s; completion flag write precedes the handoff

---

## §3. Sections + Components

1. **Shelf preview** — what the reader set up (entry saved, reminder state, theme, trial/free state) echoed back line by line in the Headspace recap grammar, each funnel choice returned as acknowledgment; the mirror proving the funnel delivered, without streak pressure or counts that rank the reader
   - touch target: recap rows read-only (no tappables)
   - safe-area notes: recap clears Dynamic Island; rows keep 16pt margins
   - imagery: role: evidence | alt-intent: the recap shelf opening onto a miniature Today preview already holding the reader's choices, proving the destination is personal and ready rather than generic | source: produced
2. **Handoff action** — Start Tracking primary, the funnel's single door into the habit; one action because the decision is already made, with no secondary offers, no upsell, and no survey competing against it
   - touch target: Start Tracking 52pt full-width
   - safe-area notes: pinned above home indicator; sole action in the thumb zone

---

## §4. Fields (typed)

n/a — handoff takes no input (reason: every preference resolved upstream; this screen closes the funnel, not extends it).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Start Tracking | `F-032` | tap Start Tracking | always | completion flag write (instant) | `FS-005` with day-0 coaching variant | flag-unwritten → retry write, still advance (§7) |

---

## §6. Screen States

- **loading**: N/A with reason — recap renders from session state synchronously
- **content**: recap + handoff (resting state)
- **empty**: N/A with reason — recap always has the chain's artifacts (minimum: the default path)
- **error**: flag-unwritten → retry-then-advance (§7); the handoff never blocks on bookkeeping
- **offline**: content (identical — nothing fetched)
- **permission-denied**: N/A with reason — handoff requests nothing

### §6.1 WF State Crosswalk

Stage-5 wireframes use 7 terms against these 6 FS terms — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| flag-unwritten (completion flag write fails) | none (silent — bookkeeping must never block the handoff) | one retry; then advance anyway (funnel re-entry guarded by entry-existence check on `FS-005`) |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Shelf recap | `IMMEDIATE` | the delivered setup is the evidence the funnel kept its promise, and seeing each choice echoed back converts completion effort into starting confidence |
| Start Tracking | `CONTEXTUAL` | the single door stands beside the recap it continues, one action because the starting decision was made across the nine steps behind it |

**Value proof:** the recap-plus-instrument preview names `F-032` (P1) — a personal Today waiting behind the door is evidence for the handoff decision, not decoration: the preview turns nine steps of effort into owned value at the exact moment of entry.

**Counter Hypothesis** — Supporting screen (short): auto-advance handoff (no Done screen, straight into Today after paywall) was on the table; it loses because Headspace closes with a recap rather than a silent drop for the same reason — nine answered questions deserve one beat of acknowledgment, and unacknowledged effort feels like interrogation survived while one recap beat converts setup cost into ownership.

| | |
|---|---|
| Counter hypothesis | No Done screen (auto-advance straight into Today) |
| Why it loses | Skipped acknowledgment turns setup effort into survived interrogation; one echoed recap beat converts cost into ownership |
| Chosen anchor | Shelf recap |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival from `FS-033` by any route When the screen renders Then recap, instrument preview, and Start Tracking are visible without scrolling.
2. Given Start Tracking When tapped Then `FS-005` opens in its day-0 coaching variant with the completion flag set.
3. Given a flag-write failure When advancing Then the handoff still proceeds with re-entry guarded downstream.
4. Given system back When pressed Then the app backgrounds — never back into the funnel.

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
