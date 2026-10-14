# Feature Screen — `FS-008` History Calendar

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-008`
- **PRD feature group**: History & Calendar
- **Trace**: `UC-005` (month grid + year-in-pixels), `UC-001` (blank-frame stamping keeps the reel complete) **+ `EI-002`** (the pattern reads as a color field in one glance)
- **Status**: Draft
- **Necessity**: `top-level-area` (an independently accessed product area with its own tab; the retention engine of the Day Reel concept)
- **Wireframe**: `WF-008` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: tab bar History tab (no params, lands on the current month at today); `FS-005` week-strip link (param: month); `FS-010` Trends drill-out (param: month); `FS-011` letter evidence link (param: date)
- **Exit targets**: `FS-009` on frame tap; `FS-006` on blank-frame stamp; tab bar to Today and Insights
- **Back behavior**: tab root — frame selections clear on tab re-tap (returns to current month); no cross-tab back stack
- **Route table + time budget**: N/A with reason — not an entry-point screen (a persistent top-level destination)

## §3. Sections + Components

1. **Reel month grid** — the month color field with year-in-pixels toggle; minimum evidence is one honest color cell per sealed day and one pulsing blank frame for today; dominant carrier is the grid itself per EI-002
   - touch target: each frame 44pt effective via expanded hit areas; week-boundary scrub ticks aid traversal
   - safe-area notes: grid spans edge to edge below the header; never under the Dynamic Island or tab bar; year view reflows density without shrinking targets
2. **Blank-frame stamp row** — today's unsealed frame with inline mood anchors; grouped at the reel's leading edge so completion happens where the gap is seen
   - touch target: anchors 44pt; stamp confirms inline without leaving History
   - safe-area notes: sits above the tab bar in the thumb zone; hidden once today seals
3. **Month navigator** — previous/next chevrons with the month label and the year-toggle; grouped as orientation chrome, deliberately quiet
   - touch target: chevrons 44pt; toggle 44pt tall
   - safe-area notes: top-anchored clear of the Dynamic Island; mirrored for RTL locales

## §4. Fields (typed)

n/a — frame selection and stamping are §5 actions; no typed input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Scrub reel | `F-015` | horizontal drag | ≥1 sealed day exists | none | week-boundary ticks + `[Haptic §3.0 Selection]` | never fails (local data) |
| Open day detail | `F-016` | tap frame | frame sealed | none | opens `FS-009` for that date | never fails (local navigation) |
| Stamp blank frame | `F-017` | tap anchor in the blank row | today unsealed | none | seals inline, frame fills + `[Haptic §3.4 Success]` | persist-failed → inline retry on the blank row |
| Toggle year view | `F-015` | tap year toggle | always | brief re-layout | pixels view replaces month grid | never fails (local render) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: skeleton grid matching month layout (brief local read); navigator stays live during load
- **content**: reel grid + blank row + navigator (normal month with history)
- **empty**: new account with no frames shows the reel scaffold with the blank today frame as the CTA (never a blank page)
- **error**: store-read failure shows inline retry over the grid area; navigator remains usable
- **offline**: full function (local-first history)
- **permission-denied**: N/A with reason — history needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| persist-failed | UI copy: "Couldn't seal that — try again." | inline retry on the blank row; anchor choice kept |
| store-read-failed | UI copy: "History isn't loading — retry." | inline retry over the grid; month navigation unaffected |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Reel month grid | `IMMEDIATE` | It answers the screen's central question — what my emotional pattern looks like — and the Day Reel thesis stands or falls on this glance |
| Blank-frame stamp row | `CONTEXTUAL` | Completion becomes relevant exactly where the gap is seen; once sealed it disappears so the pattern stays clean |
| Month navigator | `SECONDARY` | Orientation for deliberate time travel; frequent scrubbing happens by gesture, not by chevron |
| Year toggle | `RARE` | Power view for long histories; used rarely and must not compete with the month users actually read |

**Counter Hypothesis** — the alternative was a numeric scoreboard header (average mood + delta arrow above the grid). It loses because single-number reductionism invites false precision, contradicts the vocabulary lineage, and would outrank the color field the concept promises; numbers stay as subordinate metadata.

| | |
|---|---|
| Counter hypothesis | Numeric scoreboard header: average + delta as the hero |
| Why it loses | False precision; inverts the color-field-first attention law; score anxiety on bad months |
| Chosen anchor | Reel month grid |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given three months of entries When History opens Then the current month renders with today framed and sealed days colored
2. Given today is unsealed When the user taps an anchor in the blank row Then today seals without leaving History
3. Given a sealed frame When tapped Then Day Detail opens for exactly that date
4. Given a fresh account When History opens Then the scaffold shows with the blank today frame as the single CTA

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
