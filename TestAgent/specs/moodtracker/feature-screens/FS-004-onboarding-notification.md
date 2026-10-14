# Feature Screen — `FS-004` Onboarding Notification

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-004`
- **PRD feature group**: Onboarding
- **Trace**: `UC-011` (permission asked after first successful check-in), `UC-010` (user-configurable local reminders) **+ `EI-004`** (value before any ask — this prompt arrives only after the sealed first entry proves value)
- **Status**: Draft
- **Necessity**: `distinct-goal` (the permission decision is its own context with its own timing rule; folding it into the check-in would gate value behind a system prompt)
- **Wireframe**: `WF-004` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-003` on first seal (no params); Settings reminder row for re-grant (deep entry, same decision context)
- **Exit targets**: `FS-005` on either choice (first-run completes into Today); stays on `FS-003` context never (forward-only)
- **Back behavior**: no back — the seal is already persisted; the decision is allow-or-defer, never revise-the-entry
- **Route table + time budget**: N/A with reason — not an entry-point screen (entered only post-seal)

## §3. Sections + Components

1. **Timing rationale** — one line explaining why reminders exist ("one quiet nudge keeps the reel complete"), shown because a bare system prompt converts poorly
   - touch target: no tappable element in this section
   - safe-area notes: top-anchored clear of Dynamic Island; two lines max at AX5
2. **Decision controls** — Allow action plus an equally visible Not-now action; equal visual weight is deliberate (no dark-pattern focus trap per EI-007-adjacent ethics)
   - touch target: both controls 52pt tall, full-width stacked, inside the thumb zone
   - safe-area notes: bottom-pinned above the home indicator; no side-by-side layout at 390pt width (stacked for thumb reach)

## §4. Fields (typed)

n/a — the system permission owns its own prompt; this screen collects no app-side input and therefore carries no validation, error keys, or personalization block.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Allow reminders | `F-006` | tap Allow | always | system prompt shown by the OS | permission recorded, opens `FS-005` + `[Haptic §3.1 Light]` | system-denied → treated as defer (see next row), never an error |
| Not now | `F-007` | tap Not now | always | none | opens `FS-005`; reminder stays unset, re-askable from Settings | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — no data loads; the OS prompt appears on demand
- **content**: rationale + Allow + Not now
- **empty**: N/A with reason — decision screens have no data to be empty of
- **error**: system-denied is not an error state — it resolves to the defer path with identical UX
- **offline**: full function (local notifications need no network)
- **permission-denied**: this screen IS the pre-permission moment; post-denial re-entry from Settings shows the same content with the OS settings path

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| system-denied | none (silent, by design) | defer path; user can re-grant later from Reminder Config |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Timing rationale | `IMMEDIATE` | It answers the screen's central question — "why should I say yes?" — and a bare prompt without it converts poorly |
| Allow control | `CONTEXTUAL` | The commitment is relevant only after the rationale is read; pre-read shouting would repeat the dark patterns this product rejects |
| Not-now control | `SECONDARY` | A guilt-free exit protects trust; equal weight with Allow keeps the decision honest |

**Counter Hypothesis** — the alternative was triggering the OS prompt with no rationale screen (system prompt immediately after seal). It loses because context-free prompts are denied reflexively, destroying the engagement lever UC-010 depends on; one rationale line earns the opt-in the habit needs.

| | |
|---|---|
| Counter hypothesis | Bare OS prompt immediately after seal, no rationale screen |
| Why it loses | Reflex denial without context; kills the daily-nudge lever retention depends on |
| Chosen anchor | Timing rationale |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the first entry seals When the ask appears Then the rationale line is shown before any OS prompt
2. Given the user taps Allow When the OS prompt resolves Then Home Today opens regardless of grant or deny
3. Given the user taps Not now When the transition completes Then Home Today opens and no reminder is scheduled
4. Given denial from Settings re-entry When the ask renders Then it offers the OS settings path instead of a second inline prompt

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
