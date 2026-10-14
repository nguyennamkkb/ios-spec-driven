# Feature Screen — `FS-030` Goal Select

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-030`
- **PRD feature group**: Onboarding
- **Trace**: `UC-018` (goal personalization with defaults + skip) **+ `EI-004`** (the question serves value — answers tune reminders and insight framing, never gate it)
- **Status**: Draft
- **Necessity**: `distinct-goal` (choosing why the user tracks is its own decision context with downstream payoffs; folding it into Welcome would mix persuasion with profiling)
- **Wireframe**: `WF-030` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-029` on Continue (no params); no other entry — goal is asked once, in order
- **Exit targets**: `FS-031` on choose or skip (param: goal or default); `FS-005` on fast-path skip-all (param: defaults)
- **Back behavior**: back returns to `FS-029` (proof re-viewed, never re-asked); goal choice kept as draft until Continue
- **Route table + time budget**: N/A with reason — not an entry-point screen (entered only mid-onboarding)

## §3. Sections + Components

1. **Goal question** — one line ("What brings you here?") with 4 goal options (understand patterns, therapy companion, early-dip warning, gentle habit); compact by rule (config screens carry no hero — decision-first keeps profiling light)
   - touch target: goal options 48pt with full-row selection
   - safe-area notes: top-anchored below the header; options reflow at AX5 without clipping
2. **Payoff line** — the one-line consequence of answering ("we'll frame your first letter around it"); grouped as the honesty that earns the answer
   - touch target: payoff non-interactive
   - safe-area notes: below the options; one line at AX5
3. **Continue bar** — Continue plus Skip; pinned so answering and declining sit together
   - touch target: Continue 52pt in the thumb zone; Skip 44pt beside it
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| goal | enum (patterns / therapy / warning / habit) | no — defaults to `patterns` | must be one of the 4 options | goal-invalid (unreachable by construction — selection only) |

> **Onboarding personalization block:** Required? no + its default (`patterns`) | Downstream payoff (`FS-011` first-letter framing + `FS-020` default schedule naming) | Skip behavior (default applies silently; `FS-031` opens with defaults marked).

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Choose goal | `F-064` | tap option + Continue | option selected (default preselected) | none | goal stored, opens `FS-031` | never fails (local state) |
| Skip goal | `F-065` | tap Skip | always | none | default applies, opens `FS-031` (or `FS-005` on skip-all) | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — options are bundled; nothing loads
- **content**: question + payoff + continue bar (normal profiling)
- **empty**: N/A with reason — the option set is fixed inventory
- **error**: N/A with reason — selection-only input cannot invalidate; storage failure retries silently with the choice kept
- **offline**: full function (local-first profiling)
- **permission-denied**: N/A with reason — profiling needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| store-failed | none (silent) | silent retry; choice kept, flow continues (profiling never blocks onboarding) |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Goal options | `IMMEDIATE` | They answer the screen's central question — why the user tracks — and profiling precision decides downstream framing value |
| Payoff line | `SECONDARY` | The consequence earns the answer but must not lecture; one quiet line outperforms a paragraph of promises |
| Continue bar | `CONTEXTUAL` | Commitment is relevant once an option reads right; the preselected default keeps it honest, never pressuring |
| Skip control | `SECONDARY` | Declining must be effortless or the question becomes interrogation; quiet parity with Continue |

**Counter Hypothesis** — the alternative was multi-select goals with free-text "other" (richer profile). It loses because multi-profiles blur downstream framing (letters serve one goal well) and typing breaks the tap-only onboarding budget; one goal, four options, skippable beats rich-but-muddy.

| | |
|---|---|
| Counter hypothesis | Multi-select goals + free-text other |
| Why it loses | Blurs letter framing; typing breaks the tap-only budget; analysis burden with no payoff |
| Chosen anchor | Goal options |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the screen opens When rendered Then 4 goal options show with the default preselected and Skip visible
2. Given a goal choice When continuing Then the goal stores and Reminder Time opens
3. Given Skip When tapped Then defaults apply silently with no penalty copy
4. Given a storage failure When choosing Then the flow continues with the choice kept and a silent retry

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
