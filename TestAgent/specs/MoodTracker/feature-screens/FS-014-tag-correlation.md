# Feature Screen — `FS-014` Tag Correlation

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-014`
- **PRD feature group**: Insights and Charts
- **Trace**: `UC-013` (Product Truth source, PRD §5) **+ `EI-005`** (causes ranked as answers — tags ordered by mood delta with counted confidence) + `WF-014` (back-filled Step 6 post Gate).
- **Necessity**: `focus-task` — one chart question: tag-impact ranking
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Drill from `FS-011`; Insights tab section once 10+ tagged entries exist.
- **Exit targets**: Tag row tap opens `FS-007` pre-filtered by that tag; Back returns to `FS-011`.
- **Back behavior**: Back restores the FS-011 range; the tag filter applies only to the pushed `FS-007`.

---

## §3. Sections + Components

1. **Top-impact sentence** — strongest positive and negative tag findings in one line each.
   - touch target: sentences static; method glyph 44pt beside them.
   - safe-area notes: sentences wrap to 3 lines max under the navigation title.
2. **Impact ranking list** — tag rows ordered by average mood delta with entry counts and low-confidence flags under 3 entries.
   - touch target: each tag row 56pt height, tappable to filtered history.
   - safe-area notes: delta values keep trailing insets; flags never clip in large text.
3. **Confidence footnote** — how deltas are computed and why thin tags are flagged.
   - touch target: footnote static.
   - safe-area notes: footnote sits above tab clearance, wraps fully.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| range | enum 30d/90d/all | yes — defaults 90d for statistical basis | must be a known preset | err_range_unknown |
| sort | enum delta_asc/delta_desc | no — defaults absolute impact | must be a known sort | err_sort_unknown |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Drill to tag `F-044` | tap tag row | row has 1+ entries | instant | FS-007 pre-filtered by that tag | none |
| Change sort `F-045` | tap sort control | sort differs | instant reorder | list reorders, sentences unchanged | sort_unknown → ignored |
| Change range `F-046` | tap range control | preset differs | brief recompute | ranking and sentences update | range_unknown → ignored |

---

## §6. Screen States

- **loading**: Shimmer rows while deltas compute.
- **content**: Ranked tag rows with deltas, counts, and low-confidence flags where due.
- **empty**: Under-10-tagged-entries guard shows the tag-more CTA into `FS-002`.
- **error**: Compute failure shows retry; last good ranking stays when present.
- **offline**: Fully usable — local computation.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| range_unknown | No message — preset ignored | n/a |
| sort_unknown | No message — sort ignored | n/a |
| compute_failed | UI copy: "Tag ranking did not load — retry." | retry recomputes deltas |
| thin_tag_data | UI copy: "Tag more check-ins to rank what shapes your mood." | redirect CTA into FS-002 |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Top-impact sentences | `IMMEDIATE` | Answers the screen's central question: what moves my mood. |
| Impact ranking list | `CONTEXTUAL` | Full ordering behind the headline findings. |
| Low-confidence flags | `CONTEXTUAL` | Honesty markers attached to thin rows. |
| Sort control | `SECONDARY` | Reordering for the analytical few. |
| Confidence footnote | `SECONDARY` | Method provenance. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Hide low-confidence tags so the ranking always looks decisive. |
| Why it loses | Hidden uncertainty teaches false confidence — the exact analytics distrust competitors earn; flagged thin data keeps the ranking believable. |
| Chosen anchor | Ranked rows with visible confidence flags. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 20 tagged entries with "late coffee" lowest When FS-014 renders Then the negative sentence names late coffee with its delta and count.
2. Given a tag with 2 entries When the list renders Then that row carries the low-confidence flag.
3. Given a tap on a tag row When it lands Then FS-007 opens pre-filtered by that tag.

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
