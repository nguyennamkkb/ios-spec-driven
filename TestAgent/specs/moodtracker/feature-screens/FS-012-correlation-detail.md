# Feature Screen — `FS-012` Correlation Detail

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-012`
- **PRD feature group**: Insights & Correlations
- **Trace**: `UC-008` (mood correlations with sleep, steps, HRV, weather, tags — Premium) **+ `EI-004`** (accumulated history reads as visible evidence beside any pattern it supports). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-009` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-object` (one signal-correlation entity: its chart, plain-language explanation, strength, and sample size — distinct from the shelf that lists them)

---

## §2. Entry / Exit

- **Entry points**: `FS-011` correlation card tap (params: signal ID — sleep/steps/HRV/weather/tags)
- **Exit targets**: Back → `FS-011` with shelf position retained; Health permission branch → `FS-024` when the signal needs data not yet granted
- **Back behavior**: pushed from Insights → Back pops to `FS-011`; shelf scroll and expansion state intact
- **Route table + time budget**: N/A with reason — drill-down destination, not a gated entry point

---

## §3. Sections + Components

1. **Signal claim** — plain-language correlation statement with strength qualifier and sample-size counts in the summary-with-stats manner (canvas_23 dominant-read-plus-counts band as the model; "on 23 comparable days" keeps its shape); claim and chart co-visible, never separated
   - touch target: signal switcher (if multiple signals) ≥44pt; claim text non-interactive
   - safe-area notes: claim clears Dynamic Island; strength qualifier never truncated at AX sizes
2. **Evidence chart** — scatter/overlay of mood vs signal on the overlay model (canvas_14 dynamics-of-mood-and-factors overlay) with a per-signal legend key riding beside the chart (canvas_01 per-dimension keys); honest uncertainty stays in words — weak correlations are labeled weak, never dressed up
   - touch target: point inspect ≥44pt touch slop; chart legend non-interactive
   - safe-area notes: chart keeps 16pt margins; axes labels reflow, never clip
3. **Data provenance** — which Health signals feed this card, their grant state in text labels rather than icon-only marks (canvas_24 locale-proof labeling), and a path to `FS-024` when missing; provenance sits below the evidence, never above the claim
   - touch target: grant path ≥44pt; provenance rows read-only otherwise
   - safe-area notes: provenance sits below evidence; never above the claim

---

## §4. Fields (typed)

n/a — correlation review takes no input (reason: signals configure upstream on `FS-024`; this screen reads).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Switch signal | `F-016` | tap signal switcher | ≥2 signals available | quick recompute | claim + chart repaint | n/a — local compute |
| Inspect data point | `F-016` | tap chart point | chart rendered | none | day readout overlay | n/a — local |
| Grant missing signal | `F-016` | tap grant path | signal ungranted | OS prompt flow | returns with data → repaint | grant-refused → honest limited card (§7) |
| Return to shelf | `F-016` | tap Back | always | none | pop to `FS-011` | n/a — local |

---

## §6. Screen States

- **loading**: recompute skeleton on signal switch
- **content**: claim + chart + provenance (resting state)
- **empty**: insufficient comparable days: honest "not enough overlapping days" + logging shortcut (never a fake weak chart)
- **error**: compute-failed → inline retry (§7)
- **offline**: content (identical — local series)
- **permission-denied**: signal-level denial → limited card naming the missing signal + grant path (not a full-screen block)

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| compute-failed | UI copy: "This correlation won't compute — retry?" | inline Retry; shelf card keeps last good claim |
| grant-refused (Health signal denied) | UI copy: "Without sleep data this card stays general." | limited card (mood-only pattern) + persistent grant path; never a wall |
| thin-sample (<7 overlapping days) | UI copy: "Log a few more days with sleep on." | honest empty variant + shortcut to `FS-005`; no fabricated correlation |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Signal claim + strength | `IMMEDIATE` | the plain answer — how far this signal moves mood — is the single decision this drill-down exists to deliver |
| Evidence chart | `CONTEXTUAL` | the scatter sits beside the claim it justifies, handing the skeptical reader the evidence at equal reach but second glance |
| Provenance + grant path | `SECONDARY` | plumbing detail carries the trust task without ever renting the analytical viewport for itself |
| Signal switcher | `SECONDARY` | lateral movement persists for the comparison task without ever bidding against the current answer |

**Counter Hypothesis** — Supporting screen (short): number-first detail (big coefficient with chart below) was on the table; it loses because a lone coefficient invites over-trust while the overlay disciplines it (canvas_14 mood-and-factors overlay as the disciplining model) — the chart sits beside the claim, and a weak correlation must read weak in words, not hide in a footnote.

| | |
|---|---|
| Counter hypothesis | Coefficient-first detail (r-value dominates, chart below) |
| Why it loses | Bare coefficients invite over-trust; visible scatter keeps honest weakness legible instead of footnoted |
| Chosen anchor | Signal claim + chart pair |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a sleep card tap When the detail opens Then claim, strength, sample size, and chart render co-visibly.
2. Given fewer than 7 overlapping days When the detail opens Then the honest thin-sample variant appears with a logging shortcut and no chart.
3. Given a denied Health signal When the detail opens Then the limited mood-only card appears with a working grant path.
4. Given Back When tapped Then `FS-011` restores shelf position and expansion state.

---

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
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state` / `brand`) + `alt-intent` + `source` (`produced` / `in-app`) — no aspect, prompt, or style here (Stage 5 owns the asset spec). `source: produced` obliges a Stage-5 `AST-XXX` row; a missing `source` reads as `produced` (§10)
- [x] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [x] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [x] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [x] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [x] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [x] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [x] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [x] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted user-facing copy is the only exception and is marked as such (§10)
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
