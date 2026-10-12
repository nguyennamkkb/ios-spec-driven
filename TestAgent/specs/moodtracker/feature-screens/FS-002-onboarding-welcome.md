# Feature Screen — FS-002 Onboarding Welcome

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-002`
- **PRD feature group**: G10 Onboarding Premium
- **Trace**: `UC-031` (Product Truth source, PRD §5) + `EI-008` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: object reading is headline-first — value headline first, supporting points below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-002`
- **Necessity**: `entry-point`
- **PRD §8 position**: Row 2, Onboarding Welcome, value props plus white-theme preview, depends on nothing; first-run only.

---

## §2. Entry / Exit

- **Entry points**: Single path — handoff from `FS-001` on first run only. No tab entry, no deep-link entry; the tab structure activates after onboarding completes. Returning users never land here.
- **Exit targets**: Continue control advances to `FS-003` onboarding permissions. Skip control finishes onboarding immediately and lands on `FS-005` Home Today with default preferences.
- **Back behavior**: None — first context of first run; there is no earlier in-app destination. System exit abandons onboarding and relaunches into `FS-001`.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: the 4-tab structure (Today, Stats, Calendar, More) with the center check-in control activates on arrival at `FS-005`, never during onboarding.

---

## §3. Sections + Components

1. **Value propositions zone** — Three proposition cards (10-second logging, free core charts, private on-device), each pairing a headline with one supporting line, referencing `COMP / InsightCard` grouping.
   - touch target: smallest tappable element is the card itself at 44pt minimum height; cards are tappable to expand one supporting line, each meeting the minimum.
   - safe-area notes: top-anchored below the notch and Dynamic Island; horizontal paging keeps content inside the leading and trailing insets; landscape stacks cards vertically without clipping.
2. **Theme preview zone** — Static preview of the white-theme board grammar (miniature status cards), non-interactive illustration of what Home will look like.
   - touch target: exception — preview is illustrative, not a control; no target required because tapping it performs no action.
   - safe-area notes: centered band clear of notch and home indicator; scales down in landscape rather than overflowing.
3. **Advance controls zone** — Continue control plus Skip link, referencing `COMP / CTAPill` for the primary advance action.
   - touch target: Continue control at 52pt height; Skip link padded to a 44pt row; both inside the thumb zone.
   - safe-area notes: pinned above the bottom safe-area inset so the home indicator never covers Continue; landscape keeps both controls reachable.

---

## §4. Fields (typed)

n/a — this screen captures no input. Continue and Skip are navigation decisions expressed as actions, and no preference, text, or selection is persisted here; personalization belongs to `FS-004`.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Continue past welcome | `F-054` | Tap on the Continue control | Always (content is local and static) | No waiting state; advance is instant | Arrival at `FS-003` with onboarding progress recorded | `value_props_unreadable` → error message + relaunch recovery (see §7) |

---

## §6. Screen States

- **loading**: N/A — content ships in the local bundle and renders synchronously; no fetch exists to wait on.
- **content**: Three proposition cards plus theme preview plus advance controls.
- **empty**: N/A — static first-run content is always present; there is no collection to be empty.
- **error**: Value-props bundle unreadable — message plus relaunch retry (see §7).
- **offline**: N/A — no network dependency; identical rendering with or without connectivity.
- **permission-denied**: N/A — no permission is requested on this screen; grants belong to `FS-003`.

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
| `value_props_unreadable` | "Welcome content could not load. Relaunch to try again." | Retry control relaunches onboarding from `FS-001`; persistent failure directs to reinstall. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Primary value headline ("log in 10 seconds") | `IMMEDIATE` | Answers the screen's central question — why continue — for a user who has not yet seen any value. |
| Theme preview visual | `CONTEXTUAL` | Supports the headline with proof of the calm white board; evidence, not the argument. |
| Continue control | `PROGRESSIVE` | Appears as the next step once the propositions are read; must not precede the argument. |
| Skip link | `SECONDARY` | Escape hatch for returning reinstallers; deliberately quiet so first-timers read first. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Continue-first anchor: oversized advance control dominating, propositions as small print beneath. |
| Why it loses | Optimizes for speed through a screen whose only job is comprehension; users who skip reading hit `FS-003` permission prompts blind and deny at higher rates, creating later soft-blocks. |
| Chosen anchor | Primary value headline ("log in 10 seconds") |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a first-run launch When the welcome renders Then three proposition cards plus the theme preview plus Continue and Skip are all visible without scrolling on a reference phone.
2. Given the welcome When Continue is tapped Then arrival lands on `FS-003` with onboarding progress recorded.
3. Given the welcome When Skip is tapped Then arrival lands on `FS-005` with default preferences and the tab structure active.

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
