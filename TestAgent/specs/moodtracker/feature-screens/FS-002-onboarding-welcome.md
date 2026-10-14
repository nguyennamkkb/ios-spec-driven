# Feature Screen — `FS-002` Onboarding Welcome

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-002`
- **PRD feature group**: Onboarding
- **Trace**: `UC-011` (guided first-run that ends in the first check-in) **+ `EI-005`** (first-run value lands before any permission or paywall is asked). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-002` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `entry-point` (onboarding chain OB-1: first-run gate; nothing precedes it but Splash)
- **Onboarding chain**: OB-1 of 9 (Welcome → OB-2 Value Reel); Skip here exits to `FS-005` empty-day state per the fast path

---

## §2. Entry / Exit

- **Entry points**: `FS-001` first-run route (no params); re-entry impossible after completion (flag; deep links land on `FS-005`)
- **Exit targets**: Get Started → `FS-029`; Skip → `FS-005` (fast path, reminder unset, personalization defaults)
- **Back behavior**: none (chain head; system back backgrounds the app)
- **Route table + time budget (entry-point screen)**: first-run → interactive ≤1.5s post-gate; Skip → `FS-005` ≤1s

---

## §3. Sections + Components

1. **Promise headline** — one-sentence value promise + privacy line ("private, on-device") + an honest cost line naming the short guided path ahead, opening the way Headspace's first panel opens: proof first, then the shape of what follows; grouped as a single editorial block so attention lands once
   - touch target: none in this section (non-interactive copy)
   - safe-area notes: headline starts below Dynamic Island; no landscape reflow (same stack, wider margins)
   - imagery: role: evidence | alt-intent: the 3-second check-in frozen as three frames (pick mood, set intensity, saved tick) so a newcomer verifies the mechanism with eyes alone before granting anything | source: produced
2. **Entry actions** — Get Started primary + Skip as a quiet text action with equal dignity; the pair sits in the thumb zone below open space, one question answered by one primary action per the Mombo thesis
   - touch target: Get Started 52pt height full-width; Skip 44pt min
   - safe-area notes: actions clear the home indicator; pinned above it on small phones

---

## §4. Fields (typed)

n/a — Welcome persuades and routes; it configures nothing (reason: every personalization input lives on its own OB screen with defaults).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Get Started | `F-024` | tap | always | none (instant advance) | advance to `FS-029` | n/a — local advance cannot fail (§7) |
| Skip onboarding | `F-032` | tap Skip | always | none | exit to `FS-005` empty-day, defaults applied | n/a — local advance cannot fail |

---

## §6. Screen States

- **loading**: N/A with reason — static copy renders with the gate; nothing fetches
- **content**: promise + actions (the only resting state)
- **empty**: N/A with reason — narrative screen has no data surface
- **error**: N/A with reason — no fallible operation (advance is local)
- **offline**: content (identical — no network dependency)
- **permission-denied**: N/A with reason — nothing requested here

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| (none — no fallible function on this screen) | — | — |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Promise headline + speed-proof hero | `IMMEDIATE` | a first-run reader must grasp the 3-second promise and its evidence before facing any decision |
| Get Started | `CONTEXTUAL` | follows comprehension as the single next step, so starting feels like accepting verified value after one reading |
| Skip | `SECONDARY` | fast-path escape protects the convinced reader's time as a valid decision, without competing with first comprehension |
**Value proof:** the 3-frame check-in preview names `F-024` (P0) — frozen frames of mood, intensity, and saved tick are evidence for the speed-claim decision, not decoration: a newcomer who sees the mechanism needs no permission, no account, and no testimonial to believe the habit costs seconds.

**Counter Hypothesis** — Supporting screen (short): a social-proof anchor (ratings, testimonials) was on the table; it loses because Headspace's opening panel proves with a friendly figure and a stated cost rather than ratings — borrowed trust asks belief in strangers while three frozen frames let the reader verify the task mechanism directly.

| | |
|---|---|
| Counter hypothesis | Social-proof dominance (stars + quotes win first glance) |
| Why it loses | Headspace's opening proves with a figure plus a stated cost, not ratings; borrowed trust needs belief while frozen frames need only eyes — verification converts better than endorsement at entry |
| Chosen anchor | Promise headline + speed-proof hero |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given first-run When Welcome renders on a reference phone Then promise, hero, Get Started and Skip are all visible without scrolling.
2. Given the hero frames When a user reads them Then the 3-second check-in mechanism (mood → intensity → saved) is comprehensible without tapping anything.
3. Given Skip When tapped Then `FS-005` opens in empty-day state with personalization defaults and no permission asked.
4. Given Get Started When tapped Then `FS-029` opens with the chain position OB-2.

---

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
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state` / `brand`) + `alt-intent` + `source` (`produced` / `in-app`) — no aspect, prompt, or style here (Stage 5 owns the asset spec). `source: produced` obliges a Stage-5 `AST-XXX` row; a missing `source` reads as `produced` (§10)
- [x] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [x] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [x] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [x] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [x] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [x] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [x] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [x] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted user-facing copy is the only exception and is marked as such (§10)
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
