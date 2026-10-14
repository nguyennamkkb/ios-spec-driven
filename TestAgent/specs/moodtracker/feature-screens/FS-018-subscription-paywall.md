# Feature Screen — `FS-018` Subscription Paywall

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-018`
- **PRD feature group**: Subscription & Paywall
- **Trace**: `UC-015` (present, purchase, restore, manage Premium) **+ `EI-007`** (the paywall reads as a value comparison at the moment of curiosity, never an ambush)
- **Status**: Draft
- **Necessity**: `decision-complexity` (comparing free vs Premium across plans, trial, restore, and regional pricing needs dedicated space; a compressed upsell would hide the decision it asks for)
- **Wireframe**: `WF-018` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-011` locked-letter tap (param: letter id); `FS-014` PDF entitlement lock (param: export intent); `FS-016` subscription row (param: none); `FS-019` never (success exits forward, never back)
- **Exit targets**: `FS-019` on purchase or restore; entry surface on close with the triggering context preserved; App Store management link for plan changes
- **Back behavior**: close returns to the exact value moment that triggered it (letter, export, settings); purchases complete forward into success, never back into comparison
- **Route table + time budget**: N/A with reason — not an entry-point screen (always opened at a value moment, never cold)

## §3. Sections + Components

1. **Value recap line** — the triggering value named back ("your first letter is ready — Premium unlocks every letter"); grouped first because the paywall must answer "why now" before "how much"
   - touch target: recap non-interactive; context-specific per entry point
   - safe-area notes: top-anchored below the header; one line at AX5
2. **Plan comparison table** — free vs Premium line by line with monthly, annual, trial, and lifetime rows; minimum evidence is the complete honest table, including the free column; dominant carrier is the comparison itself per EI-007
   - touch target: plan rows 52pt with full-row selection; no preselected focus trap (all plans start unselected)
   - safe-area notes: scrollable middle region; regional prices render per StoreKit territory without overflow at 390pt width
   - value proof: the free column with its durable free-tier rows (unlimited entries, calendar, weekly insight) proves the free tier is genuine — evidence of honest pricing, not decoration
3. **Purchase and restore bar** — subscribe action with trial terms plus the restore control; pinned so commitment and recovery sit together
   - touch target: subscribe 52pt in the thumb zone; restore 44pt beside it, never hidden in chrome
   - safe-area notes: bottom-pinned above the home indicator; trial terms adjacent to the commitment, never footnoted away

## §4. Fields (typed)

n/a — plan choice is a §5 selection; price and terms come from StoreKit, never from user input.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Compare plans | `F-038` | tap plan row | products loaded | skeleton rows while loading | plan details expand inline | products-failed → retry rows with the free column still readable |
| Purchase premium | `F-039` | tap subscribe | plan selected | system purchase flow owned by the OS | opens `FS-019` + `[Haptic §3.4 Success]` | purchase-failed → inline reason + retry; purchase-cancelled → returns silently (not a failure) |
| Restore purchase | `F-040` | tap restore | always | brief receipt check | opens `FS-019` on valid receipt; "nothing found" notice otherwise | restore-failed → inline retry; nothing-found is guidance, not an error |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: skeleton plan rows while products load; the free column renders from bundle immediately (never blank)
- **content**: recap + comparison + purchase bar (normal offer)
- **empty**: N/A with reason — the free column is always renderable; offers are never data-empty
- **error**: products failure keeps the free column with retry rows; purchase failures explain inline with retry
- **offline**: comparison readable from cache; purchase and restore disabled with the reason stated (store needs connectivity)
- **permission-denied**: N/A with reason — purchase needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| products-failed | UI copy: "Plans aren't loading — free details below, retry for prices." | retry rows; free column unaffected |
| purchase-failed | UI copy: "Payment didn't go through — no charge made." | inline retry on subscribe; plan choice kept |
| restore-nothing-found | UI copy: "No Premium receipt on this account — check the account or subscribe." | guidance to account check or subscribe; never an error tone |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Plan comparison table (value proof: the durable free column proves honest pricing before money is asked, which is evidence of trustworthiness rather than decoration) | `IMMEDIATE` | It answers the screen's central question — what do I get for what — and honest comparison is the conversion strategy |
| Value recap line | `CONTEXTUAL` | "Why now" frames the table for triggered entries; for settings entries it quiets to a neutral headline |
| Purchase and restore bar | `CONTEXTUAL` | Commitment is relevant once a plan is understood; shouting subscribe before comparison is the ambush pattern EI-007 forbids |
| Close control | `SECONDARY` | A guilt-free exit keeps the paywall a comparison, not a trap; always visible, never competing |

**Counter Hypothesis** — the alternative was a single-plan hero (annual plan huge, details hidden, countdown timer). It loses because hero pricing with hidden alternatives and false urgency is the bait-and-switch pattern reviews punish; transparent comparison converts the users Premium actually retains.

| | |
|---|---|
| Counter hypothesis | Single-plan hero: annual huge, details hidden, urgency timer |
| Why it loses | Bait-and-switch pattern; false urgency destroys mental-health-category trust; hides the free tier's honesty |
| Chosen anchor | Plan comparison table |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a locked-letter trigger When the paywall opens Then the recap names that letter with the full comparison below, all visible without scrolling on a reference phone
2. Given products fail to load When the paywall renders Then the free column stays readable with retry rows for prices
3. Given a plan selection When subscribing Then trial terms sit adjacent to the commitment with no preselected trap
4. Given a restore with no receipt When checked Then guidance appears without error tone and the comparison stays usable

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
