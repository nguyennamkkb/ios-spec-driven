# Feature Screen — FS-021 Correlation Insight

> **Per-screen build contract (Step 4).** Top-3 activity drivers with delta callouts: the one verdict about what lifts or drags the mood.

---

## §1. Identity + Trace

- **ID**: `FS-021`
- **PRD feature group**: G3 Charts and Insights
- **Trace**: `UC-011` (top-3 correlation callout computed on-device) **+ `EI-004`** (insight cards read verdict-first: headline verdict, evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-021`
- **Necessity**: `decision-complexity` — ranking drivers means weighing competing explanations with deltas and coverage; that judgment call needs its own context apart from raw bars.

---

## §2. Entry / Exit

- **Entry points**: Driver row on the activity count screen (`FS-020`); driver section inside the weekly insight report (`FS-022`) that cites the top driver; driver section inside the monthly insight report that cites the same ranking.
- **Exit targets**: Back to the origin screen; tap on a driver row opens the activity count screen (`FS-020`) preselected to that activity as evidence; center check-in control stays reachable through the tab bar.
- **Back behavior**: Back returns to the origin screen with the ranking intact; no selection state is lost because the ranking is recomputed deterministically.

---

## §3. Sections + Components

1. **Driver verdict** — single top-driver headline with its delta note, grouped alone because it is the one judgment this screen delivers; references `COMP / InsightCard`.
   - touch target: smallest tappable element is the evidence link inside the verdict at 44pt.
   - safe-area notes: verdict sits below the navigation bar clear of the Dynamic Island; landscape keeps it leading.
2. **Ranked driver list** — second and third drivers with delta notes and coverage captions, grouped because the three rows share one ranking model; references `COMP / VerdictCard`.
   - touch target: smallest tappable element is a driver row at 46pt height.
   - safe-area notes: rows scroll inside margins; the list clears the tab bar and home indicator at its end.
3. **Method footnote** — one-line note on the on-device computation window plus an evidence link to the bars, grouped because trust and verification travel together; references `COMP / CTAPill` for the evidence control.
   - touch target: smallest tappable element is the evidence control at 48pt height.
   - safe-area notes: footnote docks above the tab bar; text reflows under larger sizes without truncation.

---

## §4. Fields (typed)

n/a — the ranking is computed, not entered; driver selection navigates to evidence rather than storing a field, so validation has nothing to check on this screen.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a (ranking is computed output) | n/a | n/a | n/a | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Review correlation insight | `F-018` | Screen appears or retry control tapped | On-device store reachable | Insight-area loading shimmer | Verdict plus ranked list render with delta notes [Haptic §3.1 Light] | insight-compute-failed → inline retry control over the insight area |
| Open driver evidence | `F-018` | Tap a driver row | That driver has logged occurrences in the window | No loading state; evidence opens from cache | Activity count screen opens preselected to that driver [Transition §4.2 Ease] | insight-below-threshold → row shows the coverage note instead of navigating |

---

## §6. Screen States

- **loading**: Insight-area shimmer while the ranking computes.
- **content**: Top-driver verdict plus second and third rows with delta notes.
- **empty**: Too few logged activities to rank — insight area shows the empty copy with a control that starts check-in context tagging; distinct from a failed computation.
- **error**: Computation failed with a retry control scoped to the insight area.
- **offline**: Cached ranking renders with a [Banner §2.5] noting saved data is shown; ranking is local-only so nothing is blocked.
- **permission-denied**: N/A with reason — correlation review needs no system permission.

## §6.1 WF State Crosswalk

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
| insight-compute-failed | "Drivers could not be ranked." | Retry recomputes from the on-device store; cached ranking stays visible until it succeeds. |
| insight-below-threshold | "Not enough logs to rank this driver." | Row keeps its coverage note; redirect into check-in tagging to add evidence. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Driver verdict | `IMMEDIATE` | Answers the screen's central question — what most moves my mood — as one judgment. |
| Ranked driver list | `CONTEXTUAL` | Shows the runners-up that qualify the verdict once the top driver has landed. |
| Method footnote | `SECONDARY` | Builds trust in the ranking for skeptical users; the verdict already answers without it. |
| Evidence control | `PROGRESSIVE` | Rewards verification taps with the underlying bars after the judgment is understood. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the full ranked list with equal weight, leading with comparison. |
| Why it loses | Three equal rows read as trivia rather than guidance; ranking exists to recommend one behavior change, and equal weight dodges the decision this screen owes the user. |
| Chosen anchor | Driver verdict. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given Walk, Sleep, and Overtime ranked with deltas When the screen appears Then the verdict names Walk first with its delta plus two ranked rows below.
2. Given a driver row with logged occurrences When the user taps it Then the activity count screen opens preselected to that driver.
3. Given too few logged activities to rank When the screen appears Then the empty copy with a tagging control replaces the ranking.
4. Given the device is offline When a cached ranking opens Then the cached verdict renders with a banner noting saved data is shown.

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
