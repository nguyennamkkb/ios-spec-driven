# Feature Screen — `FS-017` Paywall

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-017`
- **PRD feature group**: monetization
- **Trace**: `UC-016`, `UC-018` **+ `EI-006`** (paid gates read as value doors — concrete feature list before any CTA, never mid-save ambush).
- **Status**: Draft
- **Necessity**: `distinct-goal` (purchase decision with trial/compare/restore is a different goal from any feature screen)

---

## §2. Entry / Exit

- **Entry points**: any paid gate (AI report, burnout action, export, dynamic prompts, unlimited journal) with source param; Settings → Upgrade; FS-013 teaser
- **Exit targets**: purchase → `FS-018` (manager) or origin screen; dismiss → origin (gate stays visibly locked, never forced)
- **Back behavior**: dismiss always available (× close); trial/purchase state returns to origin with feature unlocked

---

## §3. Sections + Components

1. **Value list** — concrete Plus features with checkmarks (AI report, correlations, burnout warning, breathing pack, export, widgets/Watch) + free-vs-Plus compare rows
   - touch target: rows non-interactive (read); feature info 44pt → detail sheet
   - safe-area notes: scrolls; CTA pinned (never scrolls away)
2. **Plan picker** — Monthly $3.99 / Yearly $24.99 (promo $19.99 first year badge) + 7-day trial note per plan
   - touch target: plan cards 64pt; trial toggle 44pt
   - safe-area notes: above home indicator; price legible at AX5
3. **Purchase CTA + restore** — Continue pill + "Restore purchase" + terms/privacy links
   - touch target: CTA ≥44pt thumb zone; restore 44pt
   - safe-area notes: pinned bottom; never mid-save (gate never interrupts FS-008 commit)

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| selected_plan | enum(monthly, yearly) | yes, default yearly | StoreKit product exists | err_plan_unavailable |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Select plan | `F-019` | tap card | product loaded | none — instant local nav | CTA price updates | plan_unavailable → card disabled + note |
| Start trial/purchase | `F-019` | tap Continue | plan selected | StoreKit sheet + spinner | unlock → origin with feature on | purchase_fail / cancelled → stay, no charge note |
| Restore purchase | `F-020` | tap restore | always | spinner | unlock + toast | restore_empty → "no purchase found" + support link |
| Unlock gated feature | `F-021` | purchase/restore success | entitlement active | verifying spinner | origin screen unlocks + toast | verify_fail → stay on paywall + retry |

---

## §6. Screen States

- **loading**: skeleton plans (StoreKit fetch; cached prices shown first when available)
- **content**: value list + plans + CTA
- **empty**: n/a (plans always render; cached fallback when store unreachable)
- **error**: purchase_fail → inline message, stay; store_unreachable → cached prices + "connect to buy" note
- **offline**: value list readable; purchase disabled with reason (never hidden CTA that dead-ends)
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| purchase_fail | "Payment didn't go through — try again." | stay, retry |
| purchase_cancelled | (silent dismiss — user choice, not error) | stay |
| restore_empty | "No purchase found on this Apple ID." | support link |
| store_unreachable | "Connect to purchase — prices shown may be stale." | cached list, CTA disabled with reason |
| plan_unavailable | "This plan isn't offered right now." | other plan selectable |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Value list | `IMMEDIATE` | Answers "what do I get" — value must beat price (EI-006) or conversion dies |
| Plan picker | `CONTEXTUAL` | Appears as the choice once value lands |
| Purchase CTA | `CONTEXTUAL` | Appears after plan choice; never before value list |
| Restore | `RARE` | Edge path; present but quiet |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Price-first paywall (big $24.99 hero, features below) |
| Why it loses | Price-first triggers sticker shock before value (conversion evidence: trials convert on understood value, not discounts); EI-006 mandates value door |
| Chosen anchor | Value list |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given paid gate from AI report When paywall opens Then source feature is named in headline ("Unlock your AI weekly letter")
2. Given offline When paywall opens Then value list readable, CTA disabled with reason, never a dead tap
3. Given purchase_cancelled (user backs out of StoreKit) When returns Then no error copy, gate stays, origin reachable
4. Given restore with no purchase When tapped Then "no purchase found" + support link, never a silent spinner

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

- [x] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [x] **[REQUIRED]** Stage-3 handoff honored: §1 cites ≥1 `EI-XXX`, and every decision Stage 3 fixes for this screen (signature elements, persistent zones, RTL mirroring, `COMP /` component names) is **referenced, never restated** — no Stage-3 token, number or ratio is duplicated here (§10)
- [x] **[REQUIRED]** No silent override of PRD §7: if this screen needs a navigation/architecture model different from PRD §7.2, a `PDR-` entry is recorded and the PRD is updated first — never applied in this file (§10)
- [x] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [x] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [x] **[REQUIRED]** Every §5 action cites exactly one `F-XXX` from the frozen function map — no action without a function (§10)
- [x] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [x] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [x] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [x] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [x] **[REQUIRED]** The machine handoff gate ran clean: `python .agents/scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [x] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [x] **[REQUIRED]** Every §3 section carries both `touch target` and `safe-area notes` (§10)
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

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
