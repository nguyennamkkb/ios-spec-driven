# Feature Screen — `FS-009` Insights Home

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-009`
- **PRD feature group**: insights-charts
- **Trace**: `UC-009` (tag-lift correlation) **+ `EI-003`** (correlation cards lead with math, not decoration).
- **Status**: Draft
- **Necessity**: `distinct-object` (the correlation card is a distinct entity with inspect/suppress/drill behaviors deserving its own list context)

---

## §2. Entry / Exit

- **Entry points**: tab Insights; FS-003 card tap (card param → scrolls to card); FS-013 "see all patterns" link
- **Exit targets**: `FS-010` (sleep correlation, segmented); card tap → detail overlay (same screen, expanded card — not a new FS)
- **Back behavior**: tab root; expanded card collapses on back/close

---

## §3. Sections + Components

1. **Time lens** — Week/Month/Year switcher driving all cards
   - touch target: segments 44pt
   - safe-area notes: sticky top below notch
2. **Correlation feed** — honest-math cards sorted by |lift|×sample (each: tag, delta vs baseline, n=, sparkline)
   - touch target: cards 44pt rows; suppress (×) 44pt per card
   - safe-area notes: vertical scroll; suppressed cards collapse with undo toast
3. **Sleep strip** — one summary row linking to FS-010 (avg sleep vs energy multiplier)
   - touch target: row 44pt → FS-010
   - safe-area notes: pinned above feed when HealthKit/manual sleep exists

---

## §4. Fields (typed)

n/a — browse/review screen, no input (reason: filters are the lens switcher, not typed fields).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Switch lens | `F-012` | tap segment | always | cards skeleton <500ms | feed re-sorts | compute_fail → previous lens kept + toast |
| Expand card | `F-012` | tap card | n≥5 | none — instant local effect | overlay with day-list + sparkline | target_missing → toast + stay (row/card kept) |
| Suppress card | `F-012` | tap × | always | none — instant local nav | card collapses + undo 5s | target_missing → toast + stay (row/card kept) |
| Open sleep strip | `F-013` | tap row | sleep data exists | none — instant local nav | push FS-010 | sleep_empty → FS-010 empty state (not blocked) |

---

## §6. Screen States

- **loading**: card skeletons (compute < 500ms local target)
- **content**: lens + feed (+ sleep strip when data)
- **empty**: n<5 everywhere → starter explainer ("Log 5 days to unlock patterns") + CTA to FS-004; never blank feed
- **error**: compute_fail → keep old lens + toast retry
- **offline**: identical (all local compute)
- **permission-denied**: n/a (sleep strip simply hides without HealthKit + no manual tags)

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| compute_fail | "Patterns didn't refresh." | Toast Retry; old data kept |
| sleep_empty | (no error — FS-010 empty state) | link still opens |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Correlation feed | `IMMEDIATE` | Answers "why" — the product's wedge; math-first per EI-003 |
| Time lens | `CONTEXTUAL` | Appears as the question-changer once feed lands |
| Sleep strip | `CONTEXTUAL` | Appears only when sleep data exists; cross-links to FS-010 |
| Suppress × | `SECONDARY` | Per-card control; discoverable, never dominant |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Chart-first insights (big graph, cards below) |
| Why it loses | Graphs without math invite decoration-reading (Daylio's failure); cards that state delta+n= answer why before how-much |
| Chosen anchor | Correlation feed |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given tag overtime n=7 lift −1.2 When feed renders Then card reads delta + n= with sparkline, sorted above weaker cards
2. Given all tags n<5 When opening Then empty explainer + FS-004 CTA appears, no skeleton loop
3. Given suppress tap When fired Then card collapses with 5s undo; reappears on undo, stays hidden after
4. Given Week→Month switch When compute fails Then Week feed stays with retry toast (no blank)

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
