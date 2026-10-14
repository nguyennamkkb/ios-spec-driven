# Feature Screen — `FS-002` Onboarding Welcome

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-002`
- **PRD feature group**: Onboarding
- **Trace**: `UC-011` (≤3-screen first-run ending in first check-in), `UC-017` (VoiceOver/Dynamic Type first-run access) **+ `EI-004`** (value understood before any permission or account)
- **Status**: Draft
- **Necessity**: `entry-point` (first-run arrival with its own route table and persuasion burden; distinct from the check-in task itself)
- **Wireframe**: `WF-002` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-001` handoff on first run (no params); re-entry impossible after onboarding completes (flag in local store)
- **Exit targets**: `FS-029` on Begin; `FS-005` on Skip (lands on Today with the day-zero prompt)
- **Back behavior**: no back — first screen of the app has nowhere to return to; swipe-back disabled
- **Route table + time budget (entry-point screens only)**: first-run → here; returning → never. Budget: fully readable ≤1s after handoff; all content visible without scrolling on a reference phone

## §3. Sections + Components

1. **Promise statement** — one-line value proposition ("a private 3-second habit") plus the privacy pledge as a subordinate line; grouped because the pledge is the objection-handler for the promise
   - touch target: no tappable element in this section
   - safe-area notes: top-anchored clear of Dynamic Island; scales with Dynamic Type to AX5 without clipping
2. **Hero illustration (3:4)** — a vertical value-proof illustration showing a filled week ascending toward clarity; this is the value proof, not decoration: it shows the outcome the user gets before asking anything (USER REVISION 2026-10-14: replaces the preview strip to carry the hero-image style; the live-data proof moves to `FS-029`)
   - touch target: non-interactive illustration (decorative to VoiceOver, exposed as one summary element)
   - safe-area notes: vertical 3:4 field between promise and Begin; never under the home indicator; scales without clipping at AX5
   - imagery: `role: illustration` + `alt-intent: convey a filled week ascending toward clarity so first-run value is felt before any ask`
3. **Begin control** — single primary action starting the guided run
   - touch target: full-width control, 52pt tall, inside the thumb zone
   - safe-area notes: bottom-pinned above the home indicator; keyboard never appears here

## §4. Fields (typed)

n/a — the welcome screen collects no input; persuasion only. (Non-onboarding-personalization: no configurable inputs exist on this screen.)

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Begin first check-in | `F-002` | tap Begin | always | none (instant) | opens `FS-029` + `[Haptic §3.1 Light]` | never fails (local navigation) |
| Skip onboarding | `F-003` | tap Skip | always | none | opens `FS-005` with day-zero prompt | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — content is static and bundled; nothing loads
- **content**: promise + preview + Begin (the only content)
- **empty**: N/A with reason — static narrative has no data to be empty of
- **error**: N/A with reason — no fallible operation exists on this screen
- **offline**: full content (bundled, no network dependency)
- **permission-denied**: N/A with reason — no permission is requested here by design

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| (none — Welcome performs no fallible operation; Begin and Skip are local transitions) | — | — |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Hero illustration (value proof: shows the ascending-week payoff before any ask, which is evidence of the product promise rather than decoration) | `IMMEDIATE` | It answers the screen's central question — "what do I get?" — before the user commits a single tap |
| Promise statement | `CONTEXTUAL` | The headline frames the proof, but the proof carries the persuasion weight for skeptical first-run users |
| Begin control | `CONTEXTUAL` | The decision becomes relevant only after the preview is understood; it must not shout before the value lands |
| Skip control | `SECONDARY` | An escape hatch for returning-minded users; visible but never competing with Begin |

**Counter Hypothesis** — the alternative was a text-first manifesto (three value slides to swipe). It loses because swiping manifesto slides delays the first check-in past the UC-011 gate and shows nothing the user can verify; a verifiable preview beats asserted claims for trust.

| | |
|---|---|
| Counter hypothesis | Text-first manifesto: three swipeable value slides, no preview |
| Why it loses | Adds swipes before value and offers claims instead of verifiable evidence; violates the ≤3-screens-to-first-check-in budget |
| Chosen anchor | Hero illustration |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a first run When Welcome renders Then promise, hero, Begin and Skip are all visible without scrolling on a reference phone
2. Given VoiceOver is on When Welcome renders Then the hero is exposed as one summary element and Begin is reachable in rotor order
3. Given the user taps Begin When the transition completes Then the value-proof screen opens with no permission prompt
4. Given the user taps Skip When the transition completes Then Home Today shows the day-zero prompt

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
