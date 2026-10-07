# Feature Screen — `FS-023` Widget (Home/Lock)

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.



## §1. Identity + Trace

- **ID**: `FS-023`
- **PRD feature group**: platform-data
- **Trace**: `UC-022` (widget quick-log) **+ `EI-001`** (climate dominates — widget shows today's climate or the one-tap open to set it).
- **Status**: Draft
- **Necessity**: `entry-point` (own system entry: Home/Lock/StandBy surface with deep-link params)

---

## §2. Entry / Exit

- **Entry points**: system widget gallery (user adds); sizes small/medium; Lock Screen rectangular
- **Exit targets**: tap → `FS-003` (logged: status) / `FS-004` (unlogged: start check-in) via deep link
- **Back behavior**: n/a (system surface; app opens fresh or resumed)

---

## §3. Sections + Components

1. **Climate glance** — today state (emotion word + energy dots) or "log today" invitation when unlogged
   - touch target: whole widget = one tap target (system minimums apply)
   - safe-area notes: system-composited; legible at small size; no interaction beyond tap
2. **Streak dot** — recovery-aware dot (no counts on small size; count on medium)
   - touch target: n/a (part of the single tap)
   - safe-area notes: never shows countdown/shame numerals

---

## §4. Fields (typed)

n/a — zero-input glance surface (reason: widgets open the app; capture happens in FS-004..006).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Open app from widget | `F-025` | tap widget | always | none — instant local effect | deep link to FS-003/FS-004 | stale_timeline → target opens with refresh (never dead link) |

---

## §6. Screen States

- **loading**: system placeholder (widgetKit default)
- **content**: climate or invitation
- **empty**: unlogged IS the invitation state (never blank)
- **error**: timeline fail → last-known climate + tap still opens app
- **offline**: last-known state; tap opens app normally
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| stale_timeline | (none — tap still works) | target refreshes on open |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Climate glance | `IMMEDIATE` | The widget's only job — today's state or the invitation |
| Streak dot | `SECONDARY` | Quiet continuity; no numerals on small (anti-shame) |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | In-widget emotion picker (log without opening app) |
| Why it loses | Widget intents for 4×5 matrix + tags exceed reliable WidgetKit interaction budget; one-tap-open keeps capture in the instrumented <30s flow |
| Chosen anchor | Climate glance (open-to-log) |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given unlogged today When widget renders Then invitation ("Log today's climate") shows, tap deep-links to FS-004
2. Given logged today When widget renders Then emotion word + energy state shows, tap deep-links to FS-003
3. Given timeline failure When tapped Then app still opens to correct target with refresh (never dead)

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
