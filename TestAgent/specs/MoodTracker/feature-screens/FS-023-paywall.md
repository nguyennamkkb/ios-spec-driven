# Feature Screen — `FS-023` Paywall

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-023`
- **PRD feature group**: Account and Growth
- **Trace**: `UC-023` (Product Truth source, PRD §5) **+ `EI-008`** (price stated plainly, decline respected with a 14-day silence) + `WF-023` (back-filled Step 6 post Gate).
- **Necessity**: `decision-complexity` — the monetization decision: compare plans, purchase, restore
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Locked-feature taps (AI feed, chat, correlations, report, widgets); Settings upgrade row; post-trial expiry notice.
- **Exit targets**: Purchase success closes to the origin screen with premium active; Restore recovers and closes; Close returns with the 14-day no-reprompt armed.
- **Back behavior**: Close is always available including mid-purchase; an in-flight transaction finishes in the background with a receipt toast.

---

## §3. Sections + Components

1. **Value story** — 3 Plus benefits tied to locked features the user actually touched.
   - touch target: story static; no tap target.
   - safe-area notes: story clears the navigation title and island.
2. **Plan cards** — monthly vs annual `COMP / PaywallPlan` options with per-month math and trial note.
   - touch target: each plan card 72pt minimum, single-select.
   - safe-area notes: cards keep side insets; price lines never clip in large text.
3. **Purchase footer** — `COMP / PrimaryCTA` Subscribe plus Restore and Close text controls with terms links.
   - touch target: Subscribe 52pt; Restore/Close 44pt each.
   - safe-area notes: footer docks above the home indicator; terms links stay clear of the bottom edge.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| plan | enum monthly_4_99/annual_34_99 | yes — defaults annual | must be an offered product id | err_plan_unknown |
| trial_opt | bool | no — defaults true on annual | none | none |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Select plan `F-075` | tap card | always | instant select | card selected, CTA price updates | plan_unknown → card ignored |
| Subscribe `F-076` | tap CTA | plan selected | store spinner | premium activates under 5 seconds, closes to origin | purchase_failed → inline retry; purchase_cancelled → silent close |
| Restore `F-077` | tap Restore | always | store spinner | entitlement recovered, closes | restore_empty → no-purchase notice |
| Close `F-078` | tap Close | always | instant | origin returns, 14-day silence armed | none |

---

## §6. Screen States

- **loading**: Skeleton plan cards while products fetch from the store.
- **content**: Story + plan cards + footer with live prices.
- **empty**: N/A — plans always render after fetch; fetch failure is error, not empty.
- **error**: Product-fetch failure shows retry; cached prices show with a stale flag when available.
- **offline**: Purchase disabled with the offline notice; Close and Restore-attempt stay available.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| plan_unknown | No message — unknown card ignored | n/a |
| purchase_failed | UI copy: "Payment did not go through — retry." | retry; origin preserved |
| purchase_cancelled | No message — silent close | 14-day silence armed |
| restore_empty | UI copy: "No purchase found on this account." | stay; Close available |
| products_failed | UI copy: "Prices did not load — retry." | retry refetches products |
| paywall_offline | UI copy: "Purchases need connection — come back online." | Close; retry later |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Subscribe CTA | `IMMEDIATE` | Answers the screen's central question: become Plus. |
| Plan cards | `CONTEXTUAL` | The choice the CTA executes. |
| Value story | `CONTEXTUAL` | Reasons grounded in touched locked features. |
| Restore control | `SECONDARY` | Returning-payer path, quiet but present. |
| Close control | `SECONDARY` | Decline path that arms the silence window. |
| Terms links | `RARE` | Legal provenance, rarely read. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Re-prompt on every locked tap and countdown the trial to push conversion. |
| Why it loses | Nagging re-prompts are the false-hierarchy dark pattern Step 5 must flag; the 14-day silence is a contractual promise from `UC-023`. |
| Chosen anchor | Subscribe with an honored decline. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given annual selected When Subscribe succeeds Then premium activates and the origin locked screen unlocks.
2. Given Close tapped When it lands Then no paywall appears for 14 days across all locked taps.
3. Given offline When FS-023 opens Then Subscribe disables with the offline notice while Close works.

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

- [ ] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [ ] **[REQUIRED]** Stage-3 handoff honored: §1 cites ≥1 `EI-XXX`, and every decision Stage 3 fixes for this screen (signature elements, persistent zones, RTL mirroring, `COMP /` component names) is **referenced, never restated** — no Stage-3 token, number or ratio is duplicated here (§10)
- [ ] **[REQUIRED]** No silent override of PRD §7: if this screen needs a navigation/architecture model different from PRD §7.2, a `PDR-` entry is recorded and the PRD is updated first — never applied in this file (§10)
- [ ] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [ ] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [ ] **[REQUIRED]** Every §5 action cites exactly one `F-XXX` from the frozen function map — no action without a function (§10)
- [ ] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [ ] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [ ] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [ ] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [ ] **[REQUIRED]** The machine handoff gate ran clean: `python .agents/scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [ ] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [ ] **[REQUIRED]** Every §3 section carries both `touch target` and `safe-area notes` (§10)
- [ ] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [ ] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [ ] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [ ] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [ ] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [ ] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [ ] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [ ] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [ ] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§10)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [ ] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
