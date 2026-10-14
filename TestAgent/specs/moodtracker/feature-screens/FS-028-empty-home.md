# Feature Screen — `FS-028` Empty Home

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-028`
- **PRD feature group**: Logging Core
- **Trace**: `UC-001` (the day-zero first seal), `UC-005` (the sample reel shows what history becomes) **+ `EI-004`** (first value before any ask — the empty home sells nothing, it invites) **+ `EI-002`** (the sample color field previews the pattern promise)
- **Status**: Draft
- **Necessity**: `entry-point` (the day-zero arrival with its own route table, invitation copy, and sample proof; distinct from the habituated Today surface)
- **Wireframe**: `WF-028` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-005` when zero entries exist (param: none); `FS-002` Skip path on a fresh account (param: none)
- **Exit targets**: `FS-006` on log-today (full enrichment available from day zero); dissolves into `FS-005` normal state on first seal
- **Back behavior**: no back stack — the empty home is a tab-root variant, and sealing replaces it in place
- **Route table + time budget (entry-point screens only)**: day-zero arrival → here; post-seal → `FS-005`. Budget: invitation readable ≤1s; first seal reachable in one tap from arrival

## §3. Sections + Components

1. **Invitation line** — one welcoming sentence naming the 3-second habit ("Three seconds today, a clear picture in two weeks"); grouped first because day-zero users need the contract before the control
   - touch target: invitation non-interactive
   - safe-area notes: top-anchored below the header; wraps at AX5 without clipping
2. **Sample reel preview** — a static illustrated week showing what a filled reel looks like; this is the value proof that turns "another tracker" skepticism into a first tap
   - touch target: preview non-interactive (marked illustrative to VoiceOver as one summary element)
   - safe-area notes: centered between invitation and CTA; never under chrome
   - imagery: `role: empty-state` + `alt-intent: show what a filled week becomes so day-zero value is concrete before any logging` + `source: in-app` (live components on a sample dataset mirroring the real reel — needs no produced asset)
3. **First-seal CTA** — the log-today action opening full capture; pinned as the single path that ends emptiness
   - touch target: full-width control, 52pt tall, inside the thumb zone
   - safe-area notes: bottom-pinned above the tab bar; keyboard never appears here

## §4. Fields (typed)

n/a — the first seal happens via §5 actions on the capture surfaces; no input, no validation, no error keys here.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Log day-zero mood | `F-059` | tap CTA | always | none | opens `FS-006` for today's first entry | never fails (local navigation) |
| Preview sample reel | `F-060` | tap preview | always | none | sample week summary exposed (informational) | never fails (local content) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — invitation and sample are bundled; nothing loads
- **content**: invitation + sample + CTA (the day-zero surface)
- **empty**: this surface IS the empty answer for Home — it never has its own empty sub-state
- **error**: N/A with reason — no fallible operation exists here (capture failures belong to the capture surfaces)
- **offline**: full content (bundled invitation and sample)
- **permission-denied**: N/A with reason — nothing here is gated

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| (none — Empty Home performs no fallible operation; capture failures belong to the picker surfaces) | — | — |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Sample reel preview (value proof: shows a filled week so day-zero value is concrete before any logging, which is evidence of the coming payoff rather than decoration) | `IMMEDIATE` | It answers the screen's central question — what do I get for starting — for users who have abandoned trackers before |
| Invitation line | `CONTEXTUAL` | The habit contract frames the proof, but skeptical users believe shown evidence over stated promises |
| First-seal CTA | `CONTEXTUAL` | The path matters once the payoff is believed; shouting "log now" before proof repeats the pressure this product rejects |
| Tab bar | `SECONDARY` | Persistent orientation chrome; quiet by the arrangement law |

**Counter Hypothesis** — the alternative was a blank home with a single "Log your first mood" button (pure CTA, no proof). It loses because day-zero users arrive skeptical from past abandonments; an unadorned demand to log repeats the exact cold start that failed them elsewhere, while sample proof converts doubt into the first tap.

| | |
|---|---|
| Counter hypothesis | Blank home: single CTA, no invitation, no sample |
| Why it loses | Repeats the cold start that failed users elsewhere; demands effort before showing payoff |
| Chosen anchor | Sample reel preview |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given zero entries When Home opens Then invitation, sample preview, and CTA render without scrolling on a reference phone
2. Given VoiceOver When the preview renders Then it is exposed as one summary element with the CTA reachable next
3. Given the CTA tap When confirmed Then full capture opens for today's first entry
4. Given the first seal When complete Then this surface dissolves into the normal Today state permanently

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
