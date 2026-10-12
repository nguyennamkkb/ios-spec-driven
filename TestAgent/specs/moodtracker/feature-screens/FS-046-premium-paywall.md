# Feature Screen — FS-046 Premium Paywall

## §1. Identity + Trace

- **ID**: `FS-046`
- **PRD feature group**: G10 Onboarding Premium
- **Trace**: `UC-032` (paywall and restore) + `EI-008` (object reading is headline-first: decision headline first, plan evidence below, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-046`
- **Necessity**: `decision-complexity`

## §2. Entry / Exit

- **Entry points**: The Premium row of FS-040; gated premium features elsewhere in the app navigate here on demand with the invoking feature named as context.
- **Exit targets**: A completed purchase returns to the invoking screen with premium unlocked; the restore control stays on this screen and reports its result inline.
- **Back behavior**: System back or close returns to the origin without purchase; no partial purchase state survives dismissal.

## §3. Sections + Components

1. **Plan comparison card** — monthly versus annual options with savings framing; references `COMP / VerdictCard`; leads because the price decision is the screen's entire job.
   - touch target: each plan option is 56pt tall with the full option tappable, clearing the 44pt floor.
   - safe-area notes: the card clears the navigation bar and sensor housing; price lines never clip at large text sizes.
2. **Purchase control** — single confirm control reflecting the selected plan; references `COMP / CTAPill`; kept directly under the comparison so selection flows into commitment.
   - touch target: the control is 52pt tall and full width, inside the thumb zone.
   - safe-area notes: the control pins above the home indicator; it stays reachable in landscape without scrolling past legal copy.
3. **Restore purchases control** — re-activates prior entitlement without choosing a plan; grouped apart from purchase because it serves returning payers, not new ones.
   - touch target: the control is 48pt tall, clearing the 44pt floor.
   - safe-area notes: the control keeps readable margins at compact widths; it never hides behind the home indicator.
4. **Free-tier reminder and legal row** — what stays free plus terms and privacy links; placed last so reassurance and obligations close the screen without competing with the decision.
   - touch target: each legal link keeps a 44pt target; the reminder line is non-tappable text.
   - safe-area notes: legal links wrap cleanly and clear the home indicator in all orientations.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this screen takes no typed input; plan choice is a single-tap selection and purchase runs through the system store, so no field exists to validate here | n/a | n/a | n/a | n/a |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Select the monthly plan | `F-057` | tap on the monthly option | enabled while store products are loaded | option shows selected state immediately | purchase control reprices to monthly [Haptic §3.0 Selection] | store_unavailable → "Store products could not be loaded." + offer Retry |
| Select the annual plan | `F-057` | tap on the annual option | enabled while store products are loaded | option shows selected state immediately | purchase control reprices to annual with savings noted [Haptic §3.0 Selection] | store_unavailable → "Store products could not be loaded." + offer Retry |
| Restore prior purchases | `F-057` | tap on the restore control | always enabled | control shows an inline progress state until the store answers | entitlement activates with a [Toast §2.1] [Haptic §3.4 Success] | restore_no_purchases → "No prior purchases were found." + stay on this screen; purchase_failed → "The purchase could not complete." + offer Retry [Recovery §5.2 Retry button] |

## §6. Screen States

- **loading**: skeleton over the plan card while store products load.
- **content**: plan comparison, purchase control, restore control, and legal row all visible.
- **empty**: N/A — the two plans are a fixed catalog; absence of products is a store error, not an empty state.
- **error**: "Store products could not be loaded." with a Retry control that re-requests products.
- **offline**: cached plan copy with a banner stating purchase needs connectivity; restore is disabled until connectivity returns.
- **permission-denied**: N/A — purchasing requires no system permission; store authentication happens in the system flow.

### §6.1 WF State Crosswalk

> WF (Stage 5) uses 7 terms against this section's 6. Same bridge as `Wireframes.md` §2 State Crosswalk — one mapping, stated twice.

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| store_unavailable | "Store products could not be loaded." | Retry re-requests products; the free-tier reminder stays visible so the user can leave without buying. |
| purchase_failed | "The purchase could not complete." | No charge state is assumed; Retry re-opens the system purchase flow. |
| restore_no_purchases | "No prior purchases were found." | Stay on this screen; the user may pick a plan or leave with the free tier intact. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Plan comparison card | `IMMEDIATE` | The central question is which plan, if any, is worth it; the comparison answers it first. |
| Purchase control | `CONTEXTUAL` | Becomes relevant the moment a plan is selected, not before. |
| Free-tier reminder | `SECONDARY` | Keeps the decision honest for users who will not pay, without competing with the comparison. |
| Restore purchases control | `SECONDARY` | Serves returning payers only; new buyers never need it. |
| Legal row | `RARE` | Required and reachable, never part of the decision scan. |

| | |
|---|---|
| Counter Hypothesis | Anchor on urgency copy and a countdown-style purchase hero to maximize conversion. |
| Why it loses | Pressure framing contradicts the calm product thesis and the on-demand-only paywall principle; users deciding under pressure churn faster, which the free-charts-first strategy explicitly rejects. |
| Chosen anchor | Plan comparison card. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given store products load When FS-046 opens Then both plans appear with the annual savings framing and the purchase control reprices on selection.
2. Given a completed purchase When the system flow confirms Then the user returns to the invoking screen with premium unlocked.
3. Given restore finds no prior purchase When the store answers Then the not-found message appears and the user stays on this screen.
4. Given the device is offline When this screen opens Then the cached plan copy appears with a banner and restore stays disabled.
5. Given the user dismisses without buying When the screen closes Then the free tier continues unchanged with no partial purchase state.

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
