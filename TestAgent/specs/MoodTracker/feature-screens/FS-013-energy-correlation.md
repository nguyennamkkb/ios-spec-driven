# Feature Screen — `FS-013` Energy Correlation

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-013`
- **PRD feature group**: Insights and Charts
- **Trace**: `UC-012` (Product Truth source, PRD §5) **+ `EI-005`** (the energy linkage stated plainly before it is scattered) + `WF-013` (back-filled Step 6 post Gate).
- **Necessity**: `focus-task` — one chart question: mood-by-energy linkage sentence
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Drill from `FS-011`; Insights tab section when energy-bearing entries exist.
- **Exit targets**: Outlier point tap opens that day's `FS-009`; Back returns to `FS-011`.
- **Back behavior**: Back keeps the FS-011 range; no state is carried except the range value.

---

## §3. Sections + Components

1. **Linkage sentence** — plain-language energy finding ("High-energy days lean Happy — 8 of your last 10").
   - touch target: sentence static; method glyph 44pt beside it.
   - safe-area notes: sentence wraps to 3 lines max under the navigation title.
2. **Scatter plot card** — mood-by-energy points using `COMP / ChartCard`, energy-null entries excluded and counted in the footnote.
   - touch target: outlier points 44pt hit areas; cluster points non-tappable.
   - safe-area notes: plot keeps axis labels inside side insets; landscape widens the plot area.
3. **Coverage footnote** — share of entries carrying energy ("72% of entries include energy").
   - touch target: footnote static.
   - safe-area notes: footnote sits above tab clearance, survives large-text wrapping.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| range | enum 7d/30d/90d/all | yes — defaults 30d | must be a known preset | err_range_unknown |
| min_energy_entries | int, internal | yes — fixed 5 | entries with energy must reach 5 | err_thin_energy |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Open outlier `F-041` | tap outlier point | point maps to an entry | instant push | FS-009 for that day | entry_gone → notice, plot stays |
| Change range `F-042` | tap range control | preset differs | brief recompute | sentence and plot update | range_unknown → ignored |
| Log energy nudge `F-043` | tap footnote CTA | energy coverage under 50% | instant | FS-002 opens for today | none |

---

## §6. Screen States

- **loading**: Shimmer plot while the correlation computes.
- **content**: Sentence plus scatter with labeled outliers.
- **empty**: Under-5 energy entries shows the nudge CTA into `FS-002` rather than a meaningless single dot.
- **error**: Compute failure shows retry; sentence hides until data returns.
- **offline**: Fully usable — local computation.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| thin_energy | UI copy: "Add energy to a few more check-ins to see the linkage." | redirect CTA into FS-002 |
| entry_gone | UI copy: "That day's entry was deleted." | plot stays; point removed |
| compute_failed | UI copy: "Energy view did not load — retry." | retry recomputes |
| range_unknown | No message — preset ignored | n/a |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Linkage sentence | `IMMEDIATE` | Answers the screen's central question: does energy track mood. |
| Scatter plot | `CONTEXTUAL` | Proof the user can inspect after reading the answer. |
| Outlier points | `PROGRESSIVE` | Revealed through inspection, not pushed. |
| Coverage footnote | `SECONDARY` | Data-honesty detail for trust. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Show a single correlation coefficient number as the hero. |
| Why it loses | A coefficient demands statistical literacy and invites over-reading of thin data; a sentence with a counted basis ("8 of your last 10") is honest and checkable. |
| Chosen anchor | The linkage sentence with counted evidence. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 12 entries with energy When FS-013 renders Then the sentence cites a counted basis and the scatter shows 12 points.
2. Given 3 energy entries When FS-013 opens Then the nudge CTA shows instead of a plot.
3. Given 40% energy coverage When the footnote renders Then the log-energy nudge CTA is present.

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
