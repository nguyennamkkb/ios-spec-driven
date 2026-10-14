# Feature Screen — `FS-026` Notification Landing

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-026`
- **PRD feature group**: Engagement & Reminders
- **Trace**: `UC-010` (notification arrival routes into the entry sheet) **+ `EI-010`** (transitional moments resolve fast and always name what comes next — the landing names the pending check-in instantly). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-021` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `entry-point` (notification-tap route root with its own arrival contract: terminated, background, and foreground arrivals behave differently)

---

## §2. Entry / Exit

- **Entry points**: local notification tap — terminated (params: entry target), background (params: entry target), foreground (params: none — banner only, no route)
- **Exit targets**: terminated → `FS-001` passthrough → `FS-005` with entry sheet open; background → `FS-005` with entry sheet open; foreground → stay (banner, no nav)
- **Back behavior**: entry sheet dismisses to `FS-005` Today; no dedicated back stack owned here
- **Route table + time budget (entry-point screen)**: terminated → sheet open ≤2s; background → sheet open ≤1s; foreground → zero navigation (banner only)

---

## §3. Sections + Components

1. **Arrival resolution** — determines app state (terminated/background/foreground) and opens the matching path; invisible when correct, which is the specification
   - touch target: no tappables owned here (routing only)
   - safe-area notes: no surface of its own; target screens own their safe areas
2. **Entry sheet trigger** — opens Today's entry affordance focused, with the reminder's time context ("your 9pm check-in") over a live preview of today's strip (preview evidence that the tap landed correctly); the sheet belongs to `FS-005`, triggered from here
   - touch target: sheet entry control ≥44pt (owned by `FS-005` contract)
   - safe-area notes: sheet respects home indicator per `FS-005` safe-area notes

---

## §4. Fields (typed)

n/a — arrival routing takes no input (reason: the notification payload carries the target; the user decides inside the entry sheet, not here).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Resolve terminated arrival | `F-023` | notification tap while terminated | payload has entry target | `FS-001` passthrough ≤2s | `FS-005` with entry sheet open | stale-payload → plain Today (§7) |
| Resolve background arrival | `F-023` | notification tap while backgrounded | app suspended with state | ≤1s foreground | `FS-005` with entry sheet open | state-lost → plain Today (§7) |
| Suppress foreground route | `F-023` | notification fires while foreground | always | none | banner only, zero navigation | n/a — intentional non-route |

---

## §6. Screen States

- **loading**: passthrough shimmer only on terminated arrival (≤2s budget)
- **content**: N/A with reason — landing owns no surface; `FS-005` content follows
- **empty**: N/A with reason — routing, not data
- **error**: stale-payload / state-lost → plain Today (§7); the reminder is never lost, only its shortcut
- **offline**: routing identical (local notifications need no network)
- **permission-denied**: N/A with reason — arrival implies past grant; revocation surfaces on `FS-020`

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| stale-payload (target entry deleted since scheduling) | none (silent) | plain `FS-005` Today; the day's check-in proceeds normally |
| state-lost (backgrounded state evicted) | none (silent) | plain `FS-005` Today; no data at risk (drafts persist) |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Entry sheet trigger | `IMMEDIATE` | the pending check-in is the entire reason for the tap — arrival must answer it within the time budget |
| Arrival resolution | `SECONDARY` | routing correctness is felt as speed, never seen as UI; its only visible trace is meeting the budget |
| Foreground banner | `SECONDARY` | in-context notice that respects the current task by refusing to navigate away from it |

**Counter Hypothesis** — Supporting screen (short): dedicated landing screen (branded interstitial between tap and Today) was on the table; it loses because every millisecond between tap and instrument taxes the habit the reminder exists to serve — the best landing screen is the one the user never sees.

| | |
|---|---|
| Counter hypothesis | Branded interstitial landing (own surface between tap and Today) |
| Why it loses | Interstitials tax the exact habit the reminder serves; invisible routing converts better than branded waiting |
| Chosen anchor | Entry sheet trigger |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a terminated-state tap When fired Then `FS-005` opens with the entry sheet focused within 2s.
2. Given a backgrounded tap When fired Then the sheet opens within 1s with prior state intact.
3. Given a foreground fire When active Then only a banner appears with zero navigation away from the current screen.
4. Given a stale payload When tapped Then plain Today opens silently and the day's check-in proceeds.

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
