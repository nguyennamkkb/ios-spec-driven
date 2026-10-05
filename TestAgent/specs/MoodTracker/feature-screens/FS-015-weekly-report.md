# Feature Screen — `FS-015` Weekly Report

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-015`
- **PRD feature group**: Insights and Charts
- **Trace**: `UC-014` (Product Truth source, PRD §5) **+ `EI-005`** (the week closed as a readable verdict — averages, extremes, and streak in one page) + `WF-015` (back-filled Step 6 post Gate).
- **Necessity**: `distinct-object` — the generated weekly report document with archive
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Monday 08:00 report notification deep link; Insights tab report shelf; share-sheet return lands back here.
- **Exit targets**: Best/worst day rows push `FS-009`; Share opens the system share sheet for the report PDF; Past-reports row opens the archive list inline.
- **Back behavior**: Standard push-pop; archive selection replaces content without stacking.

---

## §3. Sections + Components

1. **Week verdict header** — week span, average emotion, logged-days count, streak mention.
   - touch target: header static; share button 44pt in the navigation bar.
   - safe-area notes: header clears the island; share control stays in the bar, never floating.
2. **Best/worst day cards** — two rows with glyph, tags, and a jump-to-entry action.
   - touch target: each card 64pt height, single tap target.
   - safe-area notes: cards keep side insets; content wraps without horizontal scroll.
3. **Report archive** — past weeks in a compact list with generation timestamps.
   - touch target: archive rows 52pt height.
   - safe-area notes: archive scrolls with the page; bottom rows clear the tab bar zone.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| week_id | YYYY-Www string | yes — internal selector | must be a generated week | err_week_missing |
| share_format | enum pdf/image | no — defaults pdf | must be a known format | err_format_unknown |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Open best/worst day `F-047` | tap card | card has entry | instant push | FS-009 for that day | entry_gone → notice, card stays |
| Share report `F-048` | tap share | report generated | share-sheet spinner | system sheet with PDF | share_failed → inline retry notice |
| Open past report `F-049` | tap archive row | row has cached report | instant swap | content shows that week | week_missing → row removed, notice shown |

---

## §6. Screen States

- **loading**: Skeleton header and cards while the week aggregate computes on Monday morning.
- **content**: Verdict header + best/worst cards + archive.
- **empty**: Under-4-days week shows the shortfall note ("3 of 4 days needed") plus log CTA instead of a verdict.
- **error**: Generation failure shows retry; previous week's report stays readable above it.
- **offline**: Fully usable — reports generate locally; share sheet needs no network for PDF.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| week_missing | UI copy: "That week's report is gone — pick another." | row removed; archive stays |
| share_failed | UI copy: "Share did not open — retry." | retry re-presents the sheet |
| format_unknown | UI copy: "PDF is the supported format." | fallback to PDF |
| entry_gone | UI copy: "That day's entry was deleted." | card stays; link removed |
| generation_failed | UI copy: "This week's report failed — retry." | retry regenerates |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Week verdict header | `IMMEDIATE` | Answers the screen's central question: how was my week. |
| Best/worst day cards | `CONTEXTUAL` | Evidence days behind the verdict. |
| Share control | `CONTEXTUAL` | Therapy/export job attached to a finished verdict. |
| Report archive | `SECONDARY` | Look-back shelf, not weekly reading. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Auto-share the report to the therapist contact every Monday. |
| Why it loses | Unprompted health-data sharing is a consent violation and a trust catastrophe; sharing stays an explicit per-week user act. |
| Chosen anchor | The verdict header with explicit share. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 6 logged days in the week When Monday 08:00 passes Then FS-015 shows a verdict with average, best/worst cards, and streak.
2. Given 2 logged days When FS-015 opens Then the shortfall note shows with a log CTA and no verdict.
3. Given Share tapped with PDF When the sheet opens Then the file contains the verdict, both day cards, and the week span.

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
