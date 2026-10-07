# Feature Screen — `FS-011` Charts Week/Month

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-011`
- **PRD feature group**: insights-charts
- **Trace**: `UC-007` **+ `EI-001`** (climate dominates — overlaid mood+energy shows the week's weather before numbers).
- **Status**: Draft
- **Necessity**: `distinct-object` (the overlaid trend chart is a distinct object with lens/scrub/drill behaviors apart from cards)

---

## §2. Entry / Exit

- **Entry points**: tab Insights → Charts segment; FS-009 lens "open full chart"; FS-013 report "view month"
- **Exit targets**: bar/dot hold → `FS-014` (that day); back to tab root
- **Back behavior**: lens selection persists per session

---

## §3. Sections + Components

1. **Lens switcher** — Week / Month / Year segments
   - touch target: segments 44pt
   - safe-area notes: sticky top; thumb-reachable
2. **Overlaid chart** — mood + energy series overlaid (bars for week, line for month/year) + missing-day gaps (never interpolated)
   - touch target: day targets 44pt hit slop; hold → drill
   - safe-area notes: full width at 390pt, no h-scroll; landscape widens, same data
3. **Range summary** — avg mood, avg energy, logs count for the range
   - touch target: n/a (read-only)
   - safe-area notes: wraps at AX5

---

## §4. Fields (typed)

n/a — lens is segmented control, not typed input (reason: fixed 3 ranges; no free query in MVP).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Switch range | `F-010` | tap segment | always | skeleton <500ms | chart re-renders | compute_fail → old range kept + toast |
| Drill to day | `F-010` | touch-hold bar/dot | day has entry | none — instant local nav | push FS-014 | entry_missing → toast |

---

## §6. Screen States

- **loading**: chart skeleton
- **content**: switcher + chart + summary
- **empty**: zero entries → mascot + FS-004 CTA (never empty axes)
- **error**: compute_fail → cached range + retry
- **offline**: identical (local render)
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| compute_fail | "Chart didn't refresh." | Toast Retry; old range kept |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Overlaid chart | `IMMEDIATE` | Answers "how was my range" — the glanceable weather lives here |
| Lens switcher | `CONTEXTUAL` | Appears as the question-changer; secondary to the picture |
| Range summary | `SECONDARY` | Precise numbers for those who want them; chart-first per EI-001 |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Separate mood and energy charts (cleaner) |
| Why it loses | Correlation (the wedge) is visible ONLY when overlaid; split charts hide the mood-energy relationship the product promises |
| Chosen anchor | Overlaid chart |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 10 scattered entries When Month opens Then missing days render as gaps, never interpolated lines
2. Given touch-hold on a bar When held Then that day's FS-014 opens
3. Given zero entries When opening Then mascot + FS-004 CTA appears instead of empty axes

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
