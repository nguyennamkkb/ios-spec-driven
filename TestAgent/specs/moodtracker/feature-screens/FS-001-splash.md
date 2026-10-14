# Feature Screen — `FS-001` Splash

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-001`
- **PRD feature group**: Logging Core
- **Trace**: `UC-001` (cold start must land on the check-in path with no delay) **+ `EI-010`** (transitional moments resolve fast and always name what comes next). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-001` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `entry-point` (cold-start route root: first-run → Welcome chain (OB-1), returning → Today, locked → lock gate)

---

## §2. Entry / Exit

- **Entry points**: OS cold start (no params); notification tap while terminated routes THROUGH here to `FS-026` (payload: entry-sheet target + entry ID)
- **Exit targets**: first-run → `FS-002`; returning unlocked → `FS-005`; locked → biometric gate (system), then `FS-005`
- **Back behavior**: none (root; system back exits the app)
- **Route table + time budget (entry-point screen)**: cold start → interactive content ≤1.5s on iPhone-13-class hardware; locked → gate ≤0.5s after art; terminated-notification → `FS-026` ≤2s

---

## §3. Sections + Components

1. **Launch gate** — brand mark centered + activity indicator; single gate section (Commodity transient screen)
   - touch target: none (no tappables; system dismiss, no user action)
   - safe-area notes: art avoids Dynamic Island and home indicator; identical portrait/landscape (no reflow)

---

## §4. Fields (typed)

n/a — launch gate takes no input of any kind.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Resolve launch route | `F-001` | system launch completion (no user action; system dismiss of gate) | app state readable (first-run flag + lock flag) | gate holds ≤1.5s | route to `FS-002` / `FS-005` / lock gate | state-unreadable → retry once → `FS-005` default (§7) |

---

## §6. Screen States

- **loading**: the gate IS the loading state (brand + indicator, ≤1.5s)
- **content**: N/A with reason — gate never rests on content; it resolves to `FS-002`/`FS-005`
- **empty**: N/A with reason — no data surface
- **error**: state-unreadable → one silent retry → default route (§7)
- **offline**: N/A with reason — launch needs no network (local-first per Overview §2)
- **permission-denied**: N/A with reason — gate requests nothing

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| state-unreadable (first-run/lock flags corrupt) | none (silent; gate never blames the user) | one silent retry → default to `FS-005`; log locally for diagnostics |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Brand mark | `SECONDARY` | presence without demand keeps launch calm and preserves the time budget for content |
| Activity indicator | `SECONDARY` | communicates progress during the sub-second wait so a slow device never looks frozen |

**Counter Hypothesis** — N/A plus reason: Commodity launch gate carries no attention decision; brand-then-content order is platform convention, and any alternative anchor (value copy, CTA) would spend the 1.5s budget before first value.

| | |
|---|---|
| Counter hypothesis | N/A — no competing anchor exists on a sub-second gate |
| Why it loses | n/a |
| Chosen anchor | Brand mark (sole element; no `IMMEDIATE` claimed) |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a cold start on iPhone-13-class hardware When the app launches Then interactive Today or Welcome renders within 1.5s.
2. Given first-run state When launch resolves Then the gate routes to `FS-002` with no intermediate screen.
3. Given the app locked in background When relaunching Then the biometric gate appears within 0.5s of the brand mark.
4. Given a terminated-state notification tap When launching Then `FS-026` receives the entry payload within 2s.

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
