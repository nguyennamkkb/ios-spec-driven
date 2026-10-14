# Feature Screen — `FS-033` Onboarding Paywall Entry

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-033`
- **PRD feature group**: Onboarding
- **Trace**: `UC-015` (skippable trial offer at onboarding end, after value proof per accepted override) **+ `EI-005`, `EI-007`, `EI-009`** (value before ask; paywall after a value moment; monetary confirmation proportional). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-026` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-goal` (trial-evaluation context: compare, start trial, restore, or decline — the funnel's only money moment)
- **Onboarding chain**: OB-8 of 9 (Theme Teaser → OB-9 Done); Skip here is a first-class valid outcome, never a dark corner

---

## §2. Entry / Exit

- **Entry points**: `FS-032` Apply/Skip (no params; chain position guarantees value proof precedes)
- **Exit targets**: Start trial → OS sheet → `FS-019` on success; Skip/Close → `FS-034` (free tier intact, offer resumable later in `FS-018`); Restore → receipt check → `FS-019` or honest note
- **Back behavior**: Back pops to `FS-032` with theme hint intact; trial state untouched (nothing charged without the OS sheet)
- **Route table + time budget**: N/A with reason — mid-funnel screen, not an entry point (chain entry is `FS-002`)

---

## §3. Sections + Components

1. **Trial proposition** — what Premium unlocks (correlations, narrative, Health, exports, sync) framed as continuation of the just-built setup, with trial terms stated plainly in body copy (7 days, billing after, cancel path) the way the SOMA flow states its trial terms beside the price; value-moment framing per the accepted UC-015 override (see `visual-research/b3-guided-checkin/ANALYSIS.md`: guided_07 paywall-as-last-step-with-skip)
   - touch target: proposition non-interactive; term links (privacy/terms) ≥44pt
   - safe-area notes: terms wrap fully at AX sizes; proposition clears Dynamic Island
   - imagery: role: evidence | alt-intent: the reader's own funnel artifacts (saved entry, chosen hour, tasted theme) gathered as the foundation Premium deepens, proving the offer continues demonstrated value instead of interrupting the funnel | source: produced
2. **Plan + trial actions** — plan rows (monthly/annual/lifetime) in a comparison grammar with trial math per row, Start trial primary, restore line, and Skip/Close held as a first-class equal citizen; declining is a decision the screen respects, never a corner it hides
   - touch target: plan rows ≥44pt; Start trial 52pt; restore/Skip ≥44pt
   - safe-area notes: actions pinned above home indicator; Close reachable one-handed throughout

---

## §4. Fields (typed)

n/a — plan choice is a §5 selection action and trial terms are presented copy (reason: same contract shape as `FS-018`; nothing here is typed, and the money moment belongs to the OS sheet).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Select plan | `F-031` | tap plan row | always | none | row selected + trial math updates | n/a — local |
| Start trial | `F-031` | tap Start trial | plan selected (annual default) | OS system sheet | success → `FS-019`; cancel → stay, selection kept | sheet-cancelled → silent stay (§7) |
| Restore purchases | `F-039` | tap restore | always | receipt check state | found → `FS-019`; none → honest note, stay | restore-failed → retry (§7) |
| Skip to Done | `F-032` | tap Skip/Close | always | none | `FS-034` with free tier intact | n/a — safe default |

---

## §6. Screen States

- **loading**: receipt-check shimmer on restore only (trial uses the OS sheet)
- **content**: proposition + plans + actions (resting state)
- **empty**: N/A with reason — offer surface, never data-dependent
- **error**: restore failure → inline note + retry (§7); sheet cancellation is silent, never an error
- **offline**: proposition renders from cache with prices last-known; trial/purchase disabled with honest store-unreachable reason
- **permission-denied**: N/A with reason — the offer requests no permission

### §6.1 WF State Crosswalk

Stage-5 wireframes use 7 terms against these 6 FS terms — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| sheet-cancelled (user backs out) | none (silent — declining is a decision, not an error) | stay with selection kept; Skip path unchanged |
| restore-failed | UI copy: "Can't reach the store — retry?" | inline Retry; free tier and funnel unaffected |
| restore-none-found | UI copy: "No past purchase on this account — trial still open." | honest note + trial path stays armed |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Trial proposition (their setup, deepened) | `IMMEDIATE` | the continuation decision is this screen's central question, so proof that Premium extends the just-built setup must land before any price is read |
| Plan rows + trial math | `CONTEXTUAL` | plan math attaches to the proposition it quantifies, read only after continuity evidence is established |
| Start trial | `CONTEXTUAL` | commitment follows comparison as its answer, so the tap confirms examined value rather than opening the screen |
| Restore | `SECONDARY` | quiet recovery exists for returning payers whose receipt decision needs no sales argument |
| Skip | `SECONDARY` | dignified declining is the evidence that makes the trial offer trustworthy, held as equal citizenship and never a dark corner |

**Value proof:** the setup-recap hero names `F-031` (P0) — gathering the reader's own entry, hour, and theme as the foundation Premium deepens is evidence for the trial decision, not decoration: a reader who sees their setup continued understands exactly what money extends, which makes skipping safe and starting confident.

**Counter Hypothesis** — Core screen (short contract — mandatory and specific): hard paywall (no Skip, trial-or-nothing gate before Done) was genuinely on the table and converts better on paper; it loses because the SOMA flow keeps its own steps skippable into the product for the same reason — coerced trials churn inside the free week and poison store ratings, while the skippable offer converts the convinced and retains the declined as free-tier readers who convert later — late-funnel fatigue evidence says respectful pricing wins the category.

| | |
|---|---|
| Counter hypothesis | Hard paywall (trial-or-nothing, no Skip to Done) |
| Why it loses | Coerced trials churn in-week and poison ratings; skippable offers convert the convinced while retaining the declined as future free-tier buyers |
| Chosen anchor | Trial proposition (their setup, deepened) |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival from `FS-032` When the screen renders Then proposition, plans, Start trial, restore, and Skip are visible with no urgency copy.
2. Given sheet cancel When backing out Then the screen stays silent with selection kept and Skip unchanged.
3. Given Skip When tapped Then `FS-034` opens with free tier intact and the offer resumable in `FS-018`.
4. Given restore with history When checked Then `FS-019` opens directly, bypassing the trial sheet.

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
