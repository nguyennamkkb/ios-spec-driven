# Feature Screen — `FS-029` Value Reel

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-029`
- **PRD feature group**: Onboarding
- **Trace**: `UC-011` (guided value proof before personalization) **+ `EI-004`** (value understood before any ask — this screen is the proof, with live data behind the hero)
- **Status**: Draft
- **Necessity**: `distinct-goal` (proving value with live-data evidence is its own goal, separate from the promise of Welcome and the questions that follow)
- **Wireframe**: `WF-029` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-002` on Begin (no params); no other entry — the proof follows the promise, never stands alone
- **Exit targets**: `FS-030` on Continue; `FS-005` on Skip (fast path to Today with day-zero prompt)
- **Back behavior**: back returns to `FS-002` (promise re-read, never re-asked)
- **Route table + time budget**: N/A with reason — not an entry-point screen (entered only from Welcome)

## §3. Sections + Components

1. **Hero illustration (3:4)** — a vertical illustration of a month ascending from scattered days into a clear pattern; grouped first because feeling precedes reading on the proof screen
   - touch target: non-interactive illustration (one VoiceOver summary element)
   - safe-area notes: vertical 3:4 field below the headline; never under the home indicator; scales at AX5 without clipping
   - imagery: `role: illustration` + `alt-intent: convey scattered days resolving into a clear monthly pattern`
2. **Live evidence strip** — the user's own (empty-yet) reel frame plus sample-week counts ("members keep 21-day streaks"); grouped as the verifiable counterpart to the felt hero
   - touch target: non-interactive evidence (clearly marked illustrative, no dead taps)
   - safe-area notes: below the hero; wraps at 390pt width without overflow
3. **Continue bar** — Continue plus Skip; pinned so commitment and escape sit together with equal honesty
   - touch target: Continue 52pt in the thumb zone; Skip 44pt beside it
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

n/a — proof is viewed, not filled; no typed input, no validation, no error keys, no personalization block (this screen asks nothing).

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Continue to personalization | `F-063` | tap Continue | always | none | opens `FS-030` | never fails (local navigation) |
| Absorb value proof | `F-062` | screen open | always | none | hero + evidence render | never fails (bundled content) |
| Skip to Today | `F-003` | tap Skip | always | none | opens `FS-005` with day-zero prompt | never fails (local navigation) |

> Note: `F-003` is primarily claimed by `FS-002`; its cite here covers the fast-path exit shared by all onboarding screens (same skip object, contextual second surface).

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — hero and evidence are bundled; nothing loads
- **content**: hero + evidence + continue bar (the proof screen)
- **empty**: N/A with reason — proof content is fixed inventory, never data-dependent
- **error**: N/A with reason — no fallible operation exists here
- **offline**: full content (bundled, no network)
- **permission-denied**: N/A with reason — nothing here is gated

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| (none — Value Reel performs no fallible operation; Continue and Skip are local transitions) | — | — |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Hero illustration (value proof: shows scattered days resolving into clarity with the live counts beside it, which is evidence of the coming payoff rather than decoration) | `IMMEDIATE` | It answers the screen's central question — "does this work?" — before personalization asks anything |
| Live evidence strip | `CONTEXTUAL` | Verifiable counts land after the felt proof; leading with numbers would argue where the hero convinces |
| Continue bar | `CONTEXTUAL` | Forward motion matters once proof lands; shouting Continue first would rush the proof |
| Skip control | `SECONDARY` | The fast path must exist without competing with the proof this screen exists to show |

**Counter Hypothesis** — the alternative was a statistics wall (retention percentages, streak averages as heroes). It loses because numbers argue while the hero convinces, and onboarding proof must be felt by abandoners who distrust claims; evidence strip stays as the verifiable anchor, never the lead.

| | |
|---|---|
| Counter hypothesis | Statistics wall: percentages and averages as the hero |
| Why it loses | Argues where feeling is needed; distrusted claims deepen skepticism |
| Chosen anchor | Hero illustration |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given Welcome's Begin When the reel screen renders Then hero, evidence, Continue and Skip are visible without scrolling on a reference phone
2. Given VoiceOver When the hero renders Then it is exposed as one summary element with Continue next in rotor order
3. Given the Skip tap When confirmed Then Today opens with the day-zero prompt and no personalization asked
4. Given the Continue tap When confirmed Then Goal Select opens with no permission prompt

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
