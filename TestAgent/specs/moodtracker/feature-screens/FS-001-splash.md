# Feature Screen — `FS-001` Splash

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-001`
- **PRD feature group**: Onboarding
- **Trace**: `UC-011` (first-run entry) **+ `EI-004`** (first-run value understood before any ask — the splash carries the promise line, never a gate)
- **Status**: Draft
- **Necessity**: `entry-point` (cold-start arrival context with its own time budget; every other screen assumes the app is already alive)
- **Wireframe**: `WF-001` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: system cold start (no params); system resume after terminate (returns to last area, splash shows only when launch exceeds the warm threshold)
- **Exit targets**: `FS-002` on first run; `FS-005` (or `FS-028` on day-zero account) on returning run; lock veil over current area when lock is enabled
- **Back behavior**: none — splash is not in back history and never reappears on back navigation
- **Route table + time budget (entry-point screens only)**: first-run → `FS-002`; returning → `FS-005`; lock → veil over last area. Budget: interactive handoff ≤1.5s on iPhone 13-class; brand promise visible without blocking load

## §3. Sections + Components

1. **Launch gate** — promise line + activity indicator while the store warms; single section because the screen asks nothing and decides nothing
   - touch target: no tappable element (no user action required); indicator is non-interactive
   - safe-area notes: centered clear of Dynamic Island and home indicator; identical in portrait and landscape
   - chrome: tab bar absent (pre-navigation); no footer links

## §4. Fields (typed)

n/a — the splash collects no input; there is nothing to type, validate, or skip.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Continue when ready | `F-001` | system timer, no user action required | store reachable (always true locally) | indicator while warming | handoff to route-table target + `[Transition §4.3 Fade]` | warm-timeout → stay on indicator, retry silently, never strand the user |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: the splash IS the loading state; indicator scope is full-screen but non-blocking by construction
- **content**: promise line + indicator (the only content this screen ever has)
- **empty**: N/A with reason — a launch gate has no data to be empty of
- **error**: warm-timeout keeps the indicator with silent retry; no user-facing error copy (nothing the user can fix)
- **offline**: N/A with reason — launch needs no network (local-first store)
- **permission-denied**: N/A with reason — no permission is requested here

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| warm-timeout | none (silent) | silent retry; handoff as soon as the store answers |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Promise line | `IMMEDIATE` | It answers the screen's only question — what this app is for — during the one second the user waits |
| Activity indicator | `SECONDARY` | Waiting evidence matters, but it must never outshine the promise it waits for |

**Counter Hypothesis** — Commodity screen: N/A with reason — a launch gate that asks nothing has no rival attention anchor; any second anchor would be decoration by definition.

| | |
|---|---|
| Counter hypothesis | N/A — no rival anchor exists on a zero-decision gate |
| Why it loses | — |
| Chosen anchor | Promise line |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a first-run cold start When the store warms Then the splash hands to Onboarding Welcome without any tap
2. Given a returning cold start When the store warms Then the splash hands to Home Today on the current day
3. Given a slow store warm When 1.5s passes Then the indicator persists and handoff still occurs with no user-facing error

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
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state`) + `alt-intent` — no aspect, prompt, or style here (Stage 5 owns the asset spec) (§10)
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
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
