# Feature Screen — `FS-018` Subscription Paywall

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-018`
- **PRD feature group**: Subscription & Paywall
- **Trace**: `UC-015` (present, purchase, restore, manage Premium; trial after value) **+ `EI-007`, `EI-009`** (paywall after a value moment; monetary decisions demand proportional confirmation). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-013` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-goal` (the monetization decision — compare, commit money, restore — is a context no other screen may host)

---

## §2. Entry / Exit

- **Entry points**: `FS-011` locked card (params: source card); `FS-016` subscription row (params: none); `FS-014` gated PDF row (params: export context); Settings restore path (params: restore-intent)
- **Exit targets**: purchase/restore success → `FS-019`; Close → origin screen (locked content stays locked, no punishment); manage-subscription → OS subscription management (terminal)
- **Back behavior**: Close pops to origin with prior state intact; purchase flow abandonment loses nothing (no charge without system-sheet confirm)
- **Route table + time budget**: N/A with reason — decision destination reachable from four origins, not a gated entry point

---

## §3. Sections + Components

1. **Plan comparison** — monthly / annual / lifetime rows with per-day cost math and the free-vs-Premium line list; consequence-visible per EI-008's sibling EI-007 framing (value first, price once)
   - touch target: plan rows ≥44pt; term links (privacy/terms) ≥44pt
   - safe-area notes: comparison keeps 16pt margins; per-day math never truncates at AX sizes
2. **Trial + purchase** — trial terms in body copy (7 days, then billing, cancel path), purchase CTA, restore purchases line; system sheet performs the charge per EI-009
   - touch target: purchase 52pt; restore ≥44pt; Close ≥44pt persistent
   - safe-area notes: CTA pinned above home indicator; Close reachable one-handed throughout
3. **Trust reassurance** — cancel-anytime path, local-data promise recap, no-dark-pattern pledge row (exit path for every anxious reader)
   - touch target: manage-subscription ≥44pt; reassurance rows read-only otherwise
   - safe-area notes: reassurance sits below the decision, never above the price

---

## §4. Fields (typed)

n/a — plan choice is a §5 selection action and purchase terms are presented copy, not user input (reason: nothing here is typed; the money moment belongs to the OS sheet).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Select plan | `F-038` | tap plan row | always | none | row selected + price math updates | n/a — local |
| Start trial + purchase | `F-038` | tap purchase | plan selected (annual default) | OS system sheet (charge happens there) | success → `FS-019`; cancel → stay, selection kept | purchase-failed / cancelled → stay + note (§7) |
| Restore purchases | `F-039` | tap restore | always | receipt check state | found → `FS-019`; none → honest note (§7) | restore-failed → retry (§7) |
| Close paywall | `F-031` | tap Close | always | none | pop to origin, lock states unchanged | n/a — safe default |
| Open subscription management | `F-038` | tap manage (post-purchase state) | Premium active | OS management (terminal) | OS-owned | n/a — OS-owned |

---

## §6. Screen States

- **loading**: receipt-check skeleton on restore only (purchase uses the OS sheet)
- **content**: comparison + trial + reassurance per current entitlement (resting state)
- **empty**: N/A with reason — offer surface, never data-dependent
- **error**: purchase/restore failure → inline note + retry (§7); origin content untouched
- **offline**: comparison renders from cache with prices marked last-known; purchase disabled with honest reason (store unreachable)
- **permission-denied**: N/A with reason — paywall requests no permission

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| purchase-failed (store error) | UI copy: "Payment didn't go through — no charge made." | stay on paywall, selection kept; Retry purchase |
| purchase-cancelled (user backs out of sheet) | none (silent; backing out is a decision, not an error) | stay, selection kept |
| restore-failed (receipt unverifiable) | UI copy: "Can't reach the store — retry?" | inline Retry; entries and free tier unaffected |
| restore-none-found | UI copy: "No past purchase on this account." | honest note + trial offer path; never an error state |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Plan comparison + per-day math | `IMMEDIATE` | the money decision needs its full facts first glance — hidden pricing is the dark pattern this screen exists to refuse |
| Trial CTA | `CONTEXTUAL` | offered once a plan is understood, as the answer to comparison, not as an ambush opener |
| Restore | `SECONDARY` | returning-payer recovery persists quietly; it must exist without taxing first-time readers |
| Trust reassurance | `SECONDARY` | cancel path and data promise calm the anxious reader after the facts, never before them |
| Close | `SECONDARY` | exit dignity: a paywall you cannot leave is a trap, and traps never convert trust |

**Counter Hypothesis** — Core screen: urgency-first paywall (countdown, discount theater, bonus expiring) was on the table — it converts short-term; it loses because mental-health monetization lives on trust across months, and urgency burns the exact users (anxious, low-energy) the product promises to protect — L6 subscription-fatigue evidence says the respectful seller wins retention.

| | |
|---|---|
| Counter hypothesis | Urgency theater (countdown + expiring discount dominates) |
| Why it loses | Pressure converts once and churns forever; anxious users read urgency as threat, and trust is the retention engine here |
| Chosen anchor | Plan comparison + per-day math |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival from a locked card When the paywall opens Then comparison, trial terms, restore, and Close render with no countdown or urgency copy anywhere.
2. Given purchase tap When the OS sheet cancels Then the paywall stays with selection kept and silence (no error, no blame).
3. Given restore with no history When checked Then the honest none-found note plus trial path appear.
4. Given airplane mode When the paywall opens Then cached prices show as last-known and purchase disables with an honest store-unreachable reason.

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
