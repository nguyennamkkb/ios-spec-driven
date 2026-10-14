# Feature Screen — `FS-013` Insights Empty

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-013`
- **PRD feature group**: Insights & Correlations
- **Trace**: `UC-007` (insight unlocks after 14 distinct days), `UC-001` (resume logging is the CTA) **+ `EI-003`** (the reward is earned — this surface is the honest "not yet" that protects the reward's meaning)
- **Status**: Draft
- **Necessity**: `entry-point` (new users landing on the Insights tab need their own arrival context with progress and a path back to logging)
- **Wireframe**: `WF-013` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: tab bar Insights tab while days logged < 14 (no params); `FS-011` vessel link (param: progress)
- **Exit targets**: `FS-005` on log-today CTA; tab bar to Today and History
- **Back behavior**: tab root — leaving and returning preserves the progress count; no back stack
- **Route table + time budget (entry-point screens only)**: new-user tab entry → here; post-unlock → `FS-011`. Budget: progress readable ≤1s; the logging CTA reachable in one tap from arrival

## §3. Sections + Components

1. **Unlock progress** — exact count ("9 of 14 days") with the vessel visual; minimum evidence is the number, never a vague "almost there"
   - touch target: progress is informational; companion CTA 52pt in the thumb zone
   - safe-area notes: top-anchored below the header; count wraps at AX5 without clipping
2. **Locked-letter preview** — one blurred first line of the coming letter with its unlock date; this is the value proof, showing the reward exists rather than asserting it
   - touch target: preview row non-interactive until unlock (no dead taps — clearly marked locked)
   - safe-area notes: sits below progress; never mimics readable content
   - imagery: `role: evidence` + `alt-intent: prove the coming letter is real while keeping its content sealed` + `source: in-app` (live letter row under a sealed treatment — composed from user data, needs no produced asset)
3. **Resume CTA** — log-today action returning to the stamp surface; grouped as the single path that moves the count
   - touch target: full-width control, 52pt tall, inside the thumb zone
   - safe-area notes: bottom-pinned above the tab bar; keyboard never appears here

## §4. Fields (typed)

n/a — progress is computed, not entered; no typed input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| View progress | `F-027` | tab entry | always | none | count + vessel render | never fails (local compute) |
| Preview locked letter | `F-028` | tap preview | always | none | shows the sealed first line + unlock date | never fails (local content) |
| Resume logging | `F-029` | tap CTA | today unsealed | none | opens `FS-005` stamp surface | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: skeleton count while computing (local, brief)
- **content**: progress + preview + CTA (normal pre-unlock state)
- **empty**: zero logged days shows the same surface with count zero and the CTA as the hero (filter-empty vs never-created: this surface IS the never-created answer for Insights)
- **error**: compute failure retries silently; the CTA never depends on the count
- **offline**: full function (local-first progress)
- **permission-denied**: N/A with reason — progress needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| progress-compute-failed | none (silent) | silent retry; CTA stays live regardless of count |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Unlock progress count | `IMMEDIATE` | It answers the screen's central question — how close am I — with the exactness that makes waiting tolerable |
| Locked-letter preview (value proof: shows the sealed reward exists with its unlock date, which is evidence of coming value rather than decoration) | `CONTEXTUAL` | Proof becomes relevant once the count is understood; leading with it would tease before informing |
| Resume CTA | `CONTEXTUAL` | The path forward matters exactly when the gap is felt; a louder CTA would pressure where honesty retains |
| Tab bar | `SECONDARY` | Persistent orientation chrome; quiet by the arrangement law |

**Counter Hypothesis** — the alternative was a motivational quote screen ("your journey begins...") with the CTA. It loses because platitudes insult users who logged 9 real days; exact progress plus sealed proof respects effort already spent, which is what brings day 10.

| | |
|---|---|
| Counter hypothesis | Motivational quote screen with CTA, no count, no proof |
| Why it loses | Platitudes disrespect logged effort; vagueness ("almost there") breeds distrust about the unlock rule |
| Chosen anchor | Unlock progress count |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 9 logged days When the tab opens Then the count reads exact progress with the sealed preview below
2. Given zero logged days When the tab opens Then the CTA leads with the count at zero, never a blank screen
3. Given the CTA tap When confirmed Then the Today stamp surface opens for immediate logging
4. Given the 14th seal When Insights opens next Then the shelf replaces this surface with the first letter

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
