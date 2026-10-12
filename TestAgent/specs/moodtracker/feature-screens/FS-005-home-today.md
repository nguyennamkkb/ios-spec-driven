# Feature Screen — FS-005 Home Today

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-005`
- **PRD feature group**: G1 Quick Check-in
- **Trace**: `UC-001`, `UC-030` (Product Truth source, PRD §5) + `EI-001`, `EI-002` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: today's headline numeral dominates Home; the one-tap check-in entry wins over all navigation chrome)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-005`
- **Necessity**: `persistent-state`
- **PRD §8 position**: Row 5, Home Today, today state plus streak plus quote plus quick log CTA, follows Onboarding.

---

## §2. Entry / Exit

- **Entry points**: Today tab of the PRD §7.2 tab structure (default landing tab); return from `FS-006` after cancel; return from the `FS-009` confirmation cycle after save; onboarding completion from `FS-004`.
- **Exit targets**: Center check-in control opens `FS-006`; timeline card opens `FS-010`; streak card opens the streak view; quote card opens the quote detail; Stats, Calendar, and More tabs switch top-level areas.
- **Back behavior**: Root tab — no in-app back destination; system exit backgrounds the app with state preserved.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: 4 tabs (Today, Stats, Calendar, More) with the center check-in control; this screen is the Today tab root.

---

## §3. Sections + Components

1. **Hero verdict zone** — Headline numeral card with streak count plus today state, referencing `COMP / VerdictCard`, answering "how is my day going" at a glance.
   - touch target: card tappable across a 96pt minimum area to open today detail; smallest element exceeds the minimum.
   - safe-area notes: top-anchored below the notch and Dynamic Island; full-width within leading and trailing insets; landscape keeps the numeral on the leading half.
2. **Reflection and quote zone** — Daily reflection prompt with one-line answer row plus the daily quote card referencing `COMP / InsightCard`.
   - touch target: answer row at 48pt height; quote card tappable across 64pt minimum; both meet the minimum.
   - safe-area notes: mid-scroll band with no notch interaction; home indicator only matters at scroll end; landscape keeps text lines inside insets.
3. **Quick-log and board zone** — Quick-log CTA referencing `COMP / CTAPill` plus mini week strip referencing `COMP / WeekStrip` and supporting status cards.
   - touch target: quick-log CTA at 52pt height inside the thumb zone; strip cells each 44pt minimum; CTA is the smallest critical control and meets the minimum.
   - safe-area notes: CTA reachable above the tab bar and home indicator; strip scrolls horizontally inside insets; tab bar clearance preserved in landscape.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| reflection_answer | string, single line, max 140 chars | no — empty means prompt unanswered for today | Length within 140 chars; leading and trailing whitespace trimmed before save | reflection_too_long |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Answer reflection prompt | `F-053` | Submit from the reflection answer row | Row visible and store writable | Answer persisting; row shows waiting state | Answer saved and row shows confirmation with [Haptic §3.1 Light] | `reflection_save_failed` → inline message + retry (see §7) |
| Open check-in | `F-001` | Tap on the center check-in control or the quick-log CTA | Always | No waiting state; `FS-006` opens at once | Arrival at `FS-006` with a fresh draft started | `draft_init_failed` → inline message + retry (see §7) |

---

## §6. Screen States

- **loading**: Cards resolving — hero and board show waiting placeholders while today state loads.
- **content**: Hero verdict plus reflection plus quote plus quick-log CTA plus board, all populated.
- **empty**: First-run never-logged — hero shows the next-action card ("Log your first mood") with the quick-log CTA per `EI-006`.
- **error**: Today state unreadable — message plus retry control (see §7).
- **offline**: Full content from the local store; no network dependency per PRD §7.3, so offline renders identically with no banner.
- **permission-denied**: N/A — no permission gates this screen; Health and notification states surface as badges, never blockers.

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
| `today_state_unreadable` | "Today could not load. Try again." | Retry control reloads today state; persistent failure directs to reinstall. |
| `reflection_save_failed` | "Your answer could not save. Try again." | Retry on the answer row re-attempts the save; typed text is preserved. |
| `draft_init_failed` | "Check-in could not start. Try again." | Retry re-taps the check-in control path; no data is lost. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Hero verdict numeral | `IMMEDIATE` | Answers the screen's central question — how today is going — which is what earns the 3-second verdict and drives the logging habit. |
| Quick-log CTA | `CONTEXTUAL` | Converts the verdict into action; powerful only beside the verdict that motivates it. |
| Reflection prompt row | `CONTEXTUAL` | Daily spice that deepens the visit; supports but never precedes the verdict. |
| Quote card | `SECONDARY` | Ambient motivation for the scroll; must not compete with verdict or CTA. |
| Mini week strip | `SECONDARY` | Rhythm proof for returning users; glanceable, not decisive. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | CTA-first anchor: quick-log control as the largest element, verdict numeral reduced to a caption. |
| Why it loses | A bare CTA gives no reason to tap — PRD success criteria hinge on check-in completion and retention, and the verdict ("streak 12, today unlogged") is the motive; the CTA alone converts worse without it. |
| Chosen anchor | Hero verdict numeral |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a returning user with entries When Home renders Then the hero verdict numeral with streak and today state dominates above the quick-log CTA.
2. Given the center check-in control tapped When it activates Then arrival lands on `FS-006` with a fresh draft in a single step.
3. Given a first-run user with zero entries When Home renders Then the hero shows the next-action card with a working quick-log CTA.
4. Given a reflection answer typed within limit When submitted Then the row confirms with a light haptic and the answer persists for today.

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
