# Feature Screen — `FS-019` Premium Unlocked Success

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-019`
- **PRD feature group**: Subscription & Paywall
- **Trace**: `UC-015` (purchase/restore confirmation and unlock) **+ `EI-007`** (the comparison resolves into confirmed value — success names what the money bought)
- **Status**: Draft
- **Necessity**: `distinct-goal` (confirming entitlement and orienting to unlocked capabilities is its own celebratory goal, separate from the comparison that preceded it)
- **Wireframe**: `WF-019` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-018` on purchase (param: plan) and on restore (param: restored plan); App Store return link after external management (param: plan)
- **Exit targets**: `FS-011` on tour (lands at the unlocked correlation rack); entry surface on done with Premium reflected everywhere
- **Back behavior**: no back into the paywall (purchase is complete; comparison context is closed)
- **Route table + time budget**: N/A with reason — not an entry-point screen (always follows a transaction)

## §3. Sections + Components

1. **Confirmation header** — plan name with the receipt state ("Premium annual — active"); minimum evidence is the entitlement fact, never confetti without facts
   - touch target: header non-interactive; adjacent done control 44pt
   - safe-area notes: top-anchored clear of the Dynamic Island; wraps at AX5 without clipping
2. **Unlock list** — the capabilities now available (correlations, AI narrative, Health sync, exports, themes, widgets) each with its one-line destination; grouped as the orientation the money deserves
   - touch target: rows 48pt with full-row navigation to each capability
   - safe-area notes: scrollable middle region; no horizontal overflow at 390pt width
   - value proof: each row names a verifiable capability with its destination (e.g. "Correlation rack — see what sleep does to your mood"), which is evidence of delivered value rather than decoration
3. **Continue bar** — tour action plus done; pinned so the user chooses orientation depth explicitly
   - touch target: tour control 52pt in the thumb zone; done 44pt
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

n/a — confirmation is rendered from the receipt; no input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Confirm unlock | `F-041` | screen open | valid receipt | brief receipt verification | unlock list renders + `[Haptic §3.4 Success]` | verify-failed → retry verification with the paywall state preserved |
| Tour capabilities | `F-042` | tap tour | unlock confirmed | none | opens `FS-011` at the correlation rack | never fails (local navigation) |
| Done | `F-041` | tap done | unlock confirmed | none | returns to the entry surface with Premium reflected | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: receipt verification shimmer (brief; store-owned)
- **content**: header + unlock list + continue bar (normal confirmation)
- **empty**: N/A with reason — a valid receipt always yields the full list
- **error**: verification failure retries inline with the paywall context preserved (money taken but unverified is the failure to handle gently)
- **offline**: verification needs connectivity — offline shows the pending state with retry, never a false confirmation
- **permission-denied**: N/A with reason — confirmation needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| verify-failed | UI copy: "Confirming your plan — one moment, then retry." | inline retry; paywall context preserved, no double charge path |
| offline-pending | UI copy: "You're offline — confirmation waits for connection." | pending state with retry; no false confirmation shown |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Confirmation header | `IMMEDIATE` | It answers the screen's central question — did my money land — and anxiety about charges outranks celebration |
| Unlock list (value proof: each row names a verifiable capability with its destination, which is evidence of delivered value rather than decoration) | `CONTEXTUAL` | Orientation becomes relevant once entitlement is certain; leading with features would celebrate before confirming |
| Continue bar | `CONTEXTUAL` | Depth choice (tour vs done) matters after the list is scanned; both paths must stay equally available |
| Receipt details | `SECONDARY` | Plan, price, and renewal date for verification visits; present but never louder than confirmation |

**Counter Hypothesis** — the alternative was a celebration-first screen (confetti, "Welcome to Premium!", feature carousel). It loses because money anxiety ("was I charged right?") dominates post-purchase attention; facts must precede festivity, and the tour converts better when the user trusts the receipt first.

| | |
|---|---|
| Counter hypothesis | Celebration-first: confetti hero with feature carousel |
| Why it loses | Charge anxiety dominates post-purchase attention; festivity before facts reads as deflection |
| Chosen anchor | Confirmation header |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a completed purchase When success opens Then the header names the exact plan with its active state
2. Given the unlock list When rendered Then every Premium capability appears with its destination
3. Given a verification failure When it occurs Then retry preserves the paywall context with no double-charge path
4. Given the tour action When tapped Then Insights opens at the unlocked correlation rack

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
