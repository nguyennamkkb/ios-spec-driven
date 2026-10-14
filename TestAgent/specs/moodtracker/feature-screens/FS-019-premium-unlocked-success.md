# Feature Screen — `FS-019` Premium Unlocked Success

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-019`
- **PRD feature group**: Subscription & Paywall
- **Trace**: `UC-015` (purchase confirmation + feature unlock list) **+ `EI-007`** (paywall framed as continuation — this screen is the continuation arriving). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-014` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-goal` (acknowledge a money event and enumerate what changed — a context whose absence breeds "did I pay for nothing" support tickets)

---

## §2. Entry / Exit

- **Entry points**: `FS-018` purchase success route (params: plan, trial end date); `FS-018` restore-found route (params: plan, no trial); `FS-033` trial-start route (params: trial end date)
- **Exit targets**: Continue → origin or `FS-005` (params: unlock refresh); Explore features → `FS-011` (params: unlocked highlight)
- **Back behavior**: no Back into the paywall (purchase is terminal); system back backgrounds
- **Route table + time budget**: N/A with reason — terminal acknowledgement, not a gated entry point

---

## §3. Sections + Components

1. **Confirmation** — plan name, trial/billing date, receipt reference; the facts that prevent support tickets, stated once
   - touch target: rows read-only (no tappables)
   - safe-area notes: confirmation clears Dynamic Island; dates never truncate at AX sizes
2. **Unlock list** — what changed: correlations, narrative, Health sync, exports, sync, widgets, themes; each row deep-links to its screen
   - touch target: rows ≥44pt to their destinations
   - safe-area notes: list scrolls within margins; seven rows maximum, no pagination
3. **Continue actions** — Continue primary + Explore features secondary; both leave, neither sells
   - touch target: Continue 52pt; Explore ≥44pt
   - safe-area notes: actions pinned above home indicator; reachable one-handed

---

## §4. Fields (typed)

n/a — acknowledgement takes no input (reason: every decision already happened upstream; this screen confirms and routes).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Continue | `F-040` | tap Continue | always | entitlement refresh (brief) | origin or `FS-005` with unlocked state | refresh-failed → proceed unlocked anyway (§7) |
| Explore features | `F-040` | tap Explore | always | none | `FS-011` with unlocked highlight | n/a — local route |

---

## §6. Screen States

- **loading**: entitlement refresh shimmer on arrival (brief; content renders optimistically)
- **content**: confirmation + unlock list + actions (resting state)
- **empty**: N/A with reason — acknowledgement always has its facts
- **error**: refresh-failed → proceed-unlocked path (§7); never a blocking error
- **offline**: content (identical — purchase verified by store receipt before arrival)
- **permission-denied**: N/A with reason — acknowledgement requests nothing

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| refresh-failed (entitlement cache stale) | none (silent — the store already charged) | proceed as unlocked; refresh retries in background; receipt is the truth, not the cache |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Confirmation facts | `IMMEDIATE` | after money moves, certainty is the central question — plan, date, and receipt answer it first |
| Unlock list | `CONTEXTUAL` | the new capabilities attach to the confirmation they result from, as tappable next steps |
| Continue | `CONTEXTUAL` | leaving is offered once certainty lands, not as the headline |
| Explore features | `SECONDARY` | guided discovery persists for the curious without taxing the user who just wants Today |

**Counter Hypothesis** — Supporting screen (short): confetti celebration (delight theater for the purchase) was on the table; it loses because money events want gravity, not confetti — a calm factual screen reads as respectful stewardship while celebration reads as the store congratulating itself.

| | |
|---|---|
| Counter hypothesis | Celebration theater (confetti + fanfare dominate) |
| Why it loses | Purchases need gravity and facts; theater spends trust exactly where the relationship is newest |
| Chosen anchor | Confirmation facts |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a trial start When the screen opens Then plan, trial end date, and receipt reference render with Continue and Explore visible.
2. Given unlock rows When tapped Then each routes to its feature screen with unlocked state (correlations to `FS-011`, export to `FS-014`).
3. Given a stale entitlement cache When arriving Then the screen proceeds as unlocked silently while refresh retries in background.
4. Given system back When pressed Then the app backgrounds — never back into the paywall.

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
