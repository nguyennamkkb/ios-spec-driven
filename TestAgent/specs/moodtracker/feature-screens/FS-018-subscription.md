# Feature Screen — `FS-018` Subscription Manager

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-018`
- **PRD feature group**: monetization
- **Trace**: `UC-017` **+ `EI-006`** (value door stays open — plan, cancel, restore, receipts plainly manageable, never trapped).
- **Status**: Draft
- **Necessity**: `distinct-goal` (post-purchase management: cancel/switch/receipts is a different goal from buying)

---

## §2. Entry / Exit

- **Entry points**: Settings → Subscription; FS-017 post-purchase; trial-expiry notification
- **Exit targets**: cancel/switch → system subscription sheet (iOS-owned); back to Settings
- **Back behavior**: pops silently; entitlement refreshes on return

---

## §3. Sections + Components

1. **Current plan** — plan name, renew date, trial days left (when trialing), manage-in-Settings deep link
   - touch target: manage row 44pt → system sheet
   - safe-area notes: top; status legible at AX5
2. **Receipt list** — validated purchase history (date, plan, price) from server validation
   - touch target: rows 44pt → receipt detail (transaction id, support link)
   - safe-area notes: lazy list
3. **Cancel / support** — cancel path explainer (Apple-owned) + support contact + restore button
   - touch target: rows 44pt
   - safe-area notes: bottom separated zone

---

## §4. Fields (typed)

n/a — management is control-driven (reason: Apple owns cancel/switch UI; app shows state + links).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Open system manager | `F-020` | tap manage | subscribed | none — system presents | system sheet opens | target_missing → toast + stay (row/card kept) |
| Refresh entitlement | `F-020` | pull / on appear | always | spinner | plan state updates | refresh_fail → cached state + retry |
| Restore purchase | `F-020` | tap restore | always | spinner | unlock + toast | restore_empty → support link |

---

## §6. Screen States

- **loading**: plan skeleton (entitlement fetch)
- **content**: plan + receipts + cancel/support
- **empty**: expired/cancelled → "You're on Free" + FS-017 upgrade link (no guilt copy)
- **error**: refresh_fail → cached plan + retry banner
- **offline**: cached plan + receipts; manage actions note "needs connection"
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| refresh_fail | "Couldn't refresh — showing last known plan." | Retry banner |
| restore_empty | "No purchase found on this Apple ID." | support link |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Current plan | `IMMEDIATE` | Answers "what am I paying" — trust demands the answer first |
| Receipt list | `SECONDARY` | Verification for the careful; most never scroll here |
| Cancel/support | `CONTEXTUAL` | Appears as the control once state is understood; never hidden (EI-006) |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Cancel buried 3 taps deep (retention play) |
| Why it loses | Dark pattern (false-hierarchy/nagging family flagged PRD Step 5); App Store review risk + rating damage outweigh short-term retention |
| Chosen anchor | Current plan (cancel one tap from here) |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given trialing user When opening Then trial days-left counts down plainly with manage link, no surprise-charge copy
2. Given expired subscription When opening Then "You're on Free" + upgrade link, paid features visibly locked (no silent loss)
3. Given offline When opening Then cached plan shows with "needs connection" on manage actions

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
