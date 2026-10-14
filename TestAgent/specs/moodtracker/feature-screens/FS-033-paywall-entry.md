# Feature Screen — `FS-033` Paywall Entry

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-033`
- **PRD feature group**: Subscription & Paywall
- **Trace**: `UC-015` (skippable trial offer at onboarding end — USER OVERRIDE 2026-10-14) **+ `EI-007`** (comparison at the moment of curiosity — here the curiosity was staged across 7 prior screens)
- **Status**: Draft
- **Necessity**: `decision-complexity` (trial vs decline vs restore with theme context needs the same dedicated comparison space as the main paywall, compressed for onboarding)
- **Wireframe**: `WF-033` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-032` on Apply/Skip/locked-theme (param: theme context or none); no other entry — the trial is asked once, at the end, never mid-path
- **Exit targets**: `FS-034` on trial start, decline, or restore (trial state carried); never back into the trial after Done
- **Back behavior**: back returns to `FS-032` (teaser state kept); declining is one tap, never a guilt flow
- **Route table + time budget**: N/A with reason — not an entry-point screen (entered only at onboarding end)

## §3. Sections + Components

1. **Trial recap line** — what the 7-day trial unlocks, named against what the user already glimpsed (letters, correlations, themes); grouped first because the ask must reference earned glimpses, not abstract features
   - touch target: recap non-interactive; context-specific per entry (theme context when present)
   - safe-area notes: top-anchored below the header; one line at AX5
2. **Compact comparison** — free vs trial-unlocked rows compressed from the main paywall (3 rows: insight depth, exports + Health, themes + widgets); grouped as the honest minimum for a money decision
   - touch target: rows informational; trial terms adjacent, never footnoted
   - safe-area notes: middle region; no horizontal overflow at 390pt width
   - value proof: the trial-terms row with cancel-anytime terms proves the trial is escapable — evidence of honest pricing, not decoration
3. **Trial bar** — start-trial plus decline-with-restore; pinned so accepting and declining sit together with equal dignity
   - touch target: start 52pt in the thumb zone; decline + restore 44pt beside it
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

n/a — trial choice is a §5 selection; price and terms come from StoreKit, never from user input.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Start trial | `F-070` | tap start | always | system purchase flow owned by the OS | trial live, opens `FS-034` with trial state + `[Haptic §3.4 Success]` | purchase-failed → inline reason + retry; cancelled → silent decline path |
| Decline trial | `F-071` | tap decline | always | none | opens `FS-034` as free with zero penalty copy | never fails (local navigation) |
| Restore from entry | `F-040` | tap restore | always | brief receipt check | opens `FS-034` with Premium reflected | restore-failed → inline retry; nothing-found is guidance |

> Note: `F-040` is primarily claimed by `FS-018`; its cite here covers the same restore object from the onboarding entry path.

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: receipt/purchase shimmer (OS-owned timing; brief)
- **content**: recap + comparison + trial bar (normal offer)
- **empty**: N/A with reason — the comparison rows are fixed inventory
- **error**: purchase/restore failures explain inline with retry; decline is always available beside them
- **offline**: comparison readable; trial/restore disabled with the reason stated (store needs connectivity)
- **permission-denied**: N/A with reason — trial needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| purchase-failed | UI copy: "Trial didn't start — no charge made." | inline retry on start; decline beside it |
| restore-nothing-found | UI copy: "No Premium receipt here — start the trial or continue free." | guidance to trial or free path; never error tone |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Compact comparison (value proof: trial terms with cancel-anytime prove escapability before money is discussed, which is evidence of honest pricing rather than decoration) | `IMMEDIATE` | It answers the screen's central question — what does the trial risk — and escapability must precede the start button |
| Trial recap line | `CONTEXTUAL` | "Why now" frames the table for theme-context entries; otherwise it quiets to a neutral headline |
| Trial bar | `CONTEXTUAL` | Commitment is relevant once escapability is understood; shouting start first would repeat the ambush pattern |
| Decline control | `SECONDARY` | A dignified exit keeps the trial an offer, not a tollgate; always visible, never competing |

**Counter Hypothesis** — the alternative was a fullscreen takeover with no decline except a hidden close (industry-standard trial trap). It loses because trap trials convert day-zero revenue at the cost of day-7 trust and reviews; the override accepted a trial entry, not a trap — dignified decline is the condition that makes the override defensible.

| | |
|---|---|
| Counter hypothesis | Trap takeover: start-only with hidden close |
| Why it loses | Converts revenue, destroys trust and ratings; violates the override's own condition (skippable) |
| Chosen anchor | Compact comparison |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given theme-teaser exit When the trial screen renders Then recap, comparison, start and decline are visible without scrolling on a reference phone
2. Given the decline tap When confirmed Then Done opens as free with no penalty copy and no re-ask
3. Given a purchase failure When it occurs Then decline stays available beside retry with no charge made
4. Given offline When the screen renders Then the comparison stays readable with trial disabled and the reason stated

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
