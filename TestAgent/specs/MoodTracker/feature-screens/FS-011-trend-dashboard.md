# Feature Screen — `FS-011` Trend Dashboard

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-011`
- **PRD feature group**: Insights and Charts
- **Trace**: `UC-010` (Product Truth source, PRD §5) **+ `EI-005`** (patterns as readable answers first — the takeaway sentence leads the trend) + `WF-011` (back-filled Step 6 post Gate).
- **Necessity**: `top-level-area` — Insights tab root; the trend question all charts hang off
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Insights tab root; View-insight link from `FS-006` when eligible; weekly-report drill from `FS-015`.
- **Exit targets**: Range chips stay in place; chart card taps drill to `FS-012`, `FS-013`, or `FS-014` by topic.
- **Back behavior**: Tab root — no back; range changes replace content without pushing.

---

## §3. Sections + Components

1. **Takeaway banner** — one plain sentence summarizing the range ("Steadier than last week — 5 of 7 days logged").
   - touch target: banner static; info glyph 44pt opens the method note.
   - safe-area notes: banner clears the navigation title and island area.
2. **Range selector** — 7/30/90-day chips plus logged-days-only toggle.
   - touch target: range chips 44pt height.
   - safe-area notes: selector sticks under the banner; no horizontal clipping at the trailing edge.
3. **Trend chart card** — daily-average line with missing-day gaps using `COMP / ChartCard`.
   - touch target: day-point scrub 44pt vertical hit area per point.
   - safe-area notes: chart keeps side insets; landscape stretches full width with the banner frozen on top.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| range | enum 7d/30d/90d | yes — defaults 30d | must be a known preset | err_range_unknown |
| logged_only | bool | no — defaults true | none | none |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Change range `F-035` | tap chip | preset differs | brief chart shimmer | trend recomputes, banner rewrites | range_unknown → chip ignored |
| Scrub day point `F-036` | drag across chart | 2+ logged days in range | instant readout | readout shows day average + entry link | none |
| Open day from scrub `F-037` | tap readout link | readout has entry | instant push | FS-009 for that day | entry_gone → notice, readout stays |
| Toggle logged-only `F-038` | tap toggle | always | instant recompute | gaps shown or interpolated-marked | none |

---

## §6. Screen States

- **loading**: Shimmer card while the range aggregate computes.
- **content**: Takeaway sentence + trend line with honest gaps on missing days.
- **empty**: Under-5-entries variant shows the starter CTA into `FS-003` instead of a flat line.
- **error**: Compute failure shows retry on the card; banner hides rather than guessing.
- **offline**: Fully usable — aggregates are local.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| range_unknown | No message — unknown preset ignored | n/a |
| entry_gone | UI copy: "That day's entry was deleted." | readout stays; link removed |
| compute_failed | UI copy: "Trend did not load — retry." | retry recomputes the range |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Takeaway banner | `IMMEDIATE` | Answers the screen's central question: how am I trending. |
| Trend chart card | `CONTEXTUAL` | Evidence behind the sentence, explored on demand. |
| Range selector | `CONTEXTUAL` | Changes the question's time frame. |
| Day scrub readout | `PROGRESSIVE` | Appears only during interaction. |
| Method note glyph | `SECONDARY` | Methodology for the curious. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Lead with the biggest possible chart and put the sentence underneath as caption. |
| Why it loses | Chart-first forces every user to decode axes before learning anything; the sentence-first order is the product's core promise. |
| Chosen anchor | The takeaway banner above the chart. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 20 entries in 30 days When the 30d range renders Then the banner names logged-day count and the line gaps on missing days.
2. Given 3 entries total When FS-011 opens Then the starter CTA shows instead of a trend line.
3. Given a scrub on a logged point When the readout opens Then its link pushes FS-009 for that day.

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
