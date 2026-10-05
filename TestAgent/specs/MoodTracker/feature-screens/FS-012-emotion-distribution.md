# Feature Screen — `FS-012` Emotion Distribution

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-012`
- **PRD feature group**: Insights and Charts
- **Trace**: `UC-011` (Product Truth source, PRD §5) **+ `EI-005`** (the mix of the user's weeks, answered before it is plotted) + `WF-012` (back-filled Step 6 post Gate).
- **Necessity**: `focus-task` — one chart question: emotion mix with entry counts
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Drill from `FS-011` chart card; direct tab under Insights when 5+ entries exist.
- **Exit targets**: Emotion row tap opens `FS-007` filtered to that emotion; Back returns to `FS-011`.
- **Back behavior**: Back restores the previous `FS-011` range selection.

---

## §3. Sections + Components

1. **Mix sentence** — dominant-emotion summary ("Calm led your month — 12 of 30 entries").
   - touch target: sentence static; no tap target.
   - safe-area notes: sentence clears the navigation title zone on all devices.
2. **Share bars** — 5 horizontal bars with glyph, percent, and entry count.
   - touch target: each bar row 52pt height, tappable to filtered history.
   - safe-area notes: bars keep side insets; counts never clip at the trailing edge.
3. **Range footnote** — the analyzed span plus the under-5-entries guard note.
   - touch target: footnote static.
   - safe-area notes: footnote rests above tab clearance; readable with large text sizes.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| range | enum 7d/30d/90d/all | yes — inherits FS-011 default 30d | must be a known preset | err_range_unknown |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Drill to emotion `F-039` | tap bar row | row count above 0 | instant | FS-007 filtered to that emotion | none |
| Change range `F-040` | tap range control | preset differs | brief recompute | bars and sentence update | range_unknown → ignored |

---

## §6. Screen States

- **loading**: Shimmer bars while shares compute.
- **content**: Sentence plus 5 bars with counts; zero-count emotions show hollow rows, not hidden ones.
- **empty**: Under-5-entries guard shows the log-more CTA into `FS-003`.
- **error**: Compute failure shows retry; last good mix stays when present.
- **offline**: Fully usable — local computation.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| range_unknown | No message — preset ignored | n/a |
| compute_failed | UI copy: "Distribution did not load — retry." | retry recomputes shares |
| thin_data | UI copy: "Log a few more days to see your mix." | redirect CTA into FS-003 |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Mix sentence | `IMMEDIATE` | Answers the screen's central question: what dominates my weeks. |
| Share bars | `CONTEXTUAL` | The breakdown behind the sentence. |
| Range control | `SECONDARY` | Frame change, used occasionally. |
| Range footnote | `SECONDARY` | Provenance for the careful reader. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Use a donut chart so shares feel glanceable. |
| Why it loses | Donuts hide small-but-meaningful slices (Anxious at 8% is the point) and resist VoiceOver linearization; ranked bars keep every emotion legible and tappable. |
| Chosen anchor | The mix sentence over ranked share bars. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 30 entries with Calm leading When FS-012 renders Then the sentence names Calm with its count and 5 bars show.
2. Given 3 entries When FS-012 opens Then the guard CTA pushes FS-003 instead of bars.
3. Given a tap on the Sad bar When it lands Then FS-007 opens filtered to Sad.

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
