# Feature Screen — FS-003 Onboarding Permissions

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-003`
- **PRD feature group**: G10 Onboarding Premium
- **Trace**: `UC-031` (Product Truth source, PRD §5) + `EI-008` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: object reading is headline-first — permission headline first, per-permission rows below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-003`
- **Necessity**: `focus-task`
- **PRD §8 position**: Row 3, Onboarding Permissions, notifications plus HealthKit plus widgets explainer, follows Onboarding Welcome.

---

## §2. Entry / Exit

- **Entry points**: Single path — arrival from `FS-002` through the Continue control. No tab entry and no deep-link entry; permissions are requested only inside first-run onboarding.
- **Exit targets**: Continue control advances to `FS-004` onboarding personalize, whether permissions were granted or declined — every permission here is optional and declining never blocks progress.
- **Back behavior**: Returns to `FS-002`; previously recorded grant states are preserved so re-entry shows current per-row status.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: the 4-tab structure (Today, Stats, Calendar, More) with the center check-in control stays inactive until onboarding finishes at `FS-005`.

---

## §3. Sections + Components

1. **Permission explainer list** — Three rows (notifications, HealthKit, widgets), each pairing a one-line benefit ("remind me before crunch weeks") with its current status, referencing `COMP / BadgeDisc` for status.
   - touch target: each row is a 56pt tappable area opening its system grant flow; smallest element exceeds the minimum.
   - safe-area notes: top-anchored below the notch and Dynamic Island; rows span the leading and trailing insets without overflow; landscape keeps rows full-width and legible.
2. **Per-row grant controls** — Allow/Not-now control pair inside each explainer row reflecting granted, declined, or undecided state.
   - touch target: each control padded to 44pt; granted state remains tappable to open system settings guidance.
   - safe-area notes: controls sit inline at the row trailing edge, clear of the home indicator; landscape preserves trailing alignment.
3. **Advance controls zone** — Continue control referencing `COMP / CTAPill`, active regardless of grant outcomes.
   - touch target: Continue control at 52pt height inside the thumb zone; no smaller control in this zone.
   - safe-area notes: pinned above the bottom safe-area inset so the home indicator never covers it; landscape keeps it reachable with one thumb.

---

## §4. Fields (typed)

n/a — this screen captures no typed input. Permission grants are system-level decisions expressed through per-row actions, and their outcomes are boolean flags, not fields; time preferences belong to `FS-004`.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Grant a permission | `F-055` | Tap on a permission row control | System grant flow available for that permission | System decision pending; row shows waiting state | Row shows granted state with [Haptic §3.1 Light]; declined rows show an inline explainer with a settings path [Recovery §5.5 Soft block]; Continue stays available either way | `permission_denied` → inline explainer plus settings path, progress unblocked (see §7) |

---

## §6. Screen States

- **loading**: System decision pending — the tapped row shows a waiting state while the operating system resolves the grant.
- **content**: Three explainer rows with per-row status plus the always-available Continue control.
- **empty**: N/A — the three rows are fixed onboarding content, never a collection that can empty.
- **error**: N/A — grant outcomes are decisions, not failures; denials resolve to the permission-denied state, not an error.
- **offline**: N/A — grants resolve on-device with no network dependency; identical behavior offline.
- **permission-denied**: One or more permissions declined — affected rows show an inline explainer with a settings path while Continue remains available.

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

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| `permission_denied` (notifications) | "Reminders stay off. You can enable them later in Settings." | Inline settings path per row [Recovery §5.5 Soft block]; Continue to `FS-004` stays available. |
| `permission_denied` (HealthKit) | "Health sync stays off. Your entries remain on this device." | Inline settings path per row; Continue to `FS-004` stays available. |
| `permission_denied` (widgets) | "Widgets stay off. You can add them later from the Home Screen." | Inline guidance per row; Continue to `FS-004` stays available. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Permission explainer list | `IMMEDIATE` | Answers the screen's central question — what each access buys — before any system prompt appears, which is what keeps grant rates up. |
| Per-row grant controls | `CONTEXTUAL` | Each control belongs to its explainer row and is meaningless without the benefit line above it. |
| Continue control | `SECONDARY` | Necessary exit that must stay quiet so users read explainers instead of skipping past them. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Controls-first anchor: large Allow buttons dominating each row with benefit text as caption. |
| Why it loses | Users decide before understanding, so HealthKit — the scariest grant — gets reflexive denials; the denial then needs a settings rescue later, which converts worse than one read line now. |
| Chosen anchor | Permission explainer list |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival from `FS-002` When the screen renders Then three explainer rows (notifications, HealthKit, widgets) each show an undecided status plus a tappable 44pt-or-larger control.
2. Given a permission row When the user grants access Then the row shows granted state and Continue remains available.
3. Given a permission row When the user declines Then the row shows an inline explainer with a settings path and Continue remains available.
4. Given any grant combination When Continue is tapped Then arrival lands on `FS-004` with recorded grant flags.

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
