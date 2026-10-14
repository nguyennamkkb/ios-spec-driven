# Feature Screen — `FS-008` History Calendar

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-008`
- **PRD feature group**: History & Calendar
- **Trace**: `UC-005` (month grid, year-in-pixels, day detail with edit/delete) **+ `EI-004`** (accumulated history reads as visible evidence beside any pattern it supports). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-006` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `top-level-area` (independently accessed review destination with its own entry points, persistent state, and return visits — a tab root, not a sub-view)

---

## §2. Entry / Exit

- **Entry points**: tab bar History tab (root, params: month offset, default current); `FS-005` week-strip overflow affordance (params: week start); therapist-share intent from `FS-014` preview (params: range → opens grid scoped to range)
- **Exit targets**: day cell → inline day detail expansion (same screen, §3); Share → `FS-014`; tab bar to `FS-005` / `FS-011`
- **Back behavior**: tab root — system back backgrounds; month pager Back chevron moves one month back, never pops the tab
- **Route table + time budget**: N/A with reason — persistent tab destination (render budget: cached months instant, year grid ≤1s build)

---

## §3. Sections + Components

1. **Month grid** — day cells painted by mood with today ring, selected-day ring, and multi-entry dots, selected-day expansion inline; a compact legend key rides beside the grid naming each level (see `visual-research/b2-pixel-canvas/ANALYSIS.md`: canvas_01 per-grid keys beside each grid; canvas_02 labeled key panel) under a short-label weekday header that stays legible across locales (canvas_24 localized chrome; canvas_15 weekday row); single-hue 5-level scale per the direction's craft rule (canvas_09 five-level rule)
   - touch target: day cells ≥44pt; month chevrons ≥44pt; selected expansion close ≥44pt
   - safe-area notes: grid keeps 16pt margins at 390pt width; pager clears Dynamic Island
2. **Year-in-pixels toggle** — month/year switch with per-anchor count strip riding directly above the grid as the accumulation summary (canvas_17 STORIES counts above the month; canvas_23 summary band naming the dominant read with supporting counts); the year grid keeps months-across/days-down grammar (canvas_12)
   - touch target: toggle segments ≥44pt; strip is read-only (no tappables)
   - safe-area notes: strip scrolls horizontally within margins; year grid virtualizes for long scroll
3. **Day detail expansion** — entries of the selected day with tag chips speaking the day-detail language (canvas_18 chip list), memo excerpt docked beneath the entries (canvas_24 day memo), edit/delete; inline expansion, never a route (PRD §8 #9 merged here: same calendar object context)
   - touch target: entry rows ≥44pt; edit/delete ≥44pt with separation from each other
   - safe-area notes: expansion grows the scroll, never overlays; delete confirm stays clear of home indicator

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| month-offset | int (0 = current, negative past) | no, default 0 | bounded by first-entry month | cal-range |
| grid-mode | enum (month / year) | no, default month | — | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Page month | `F-007` | tap chevron / swipe grid | within first-entry bound | none (cached) | grid repaints | out-of-range → clamp + hint (§7) |
| Toggle year view | `F-008` | tap toggle | always | year build ≤1s skeleton | pixels grid + count strip | n/a — local build |
| Expand day | `F-009` | tap day cell | day has ≥1 entry | none | inline expansion with entries | n/a — local |
| Edit entry | `F-010` | tap edit on entry row | entry exists | none | inline edit → save → repaint | save-failed → retry (§7) |
| Delete entry | `F-011` | tap delete → confirm | entry exists | none | entry removed → repaint + streak recount | delete-failed → retry (§7) |
| Open share scoped | `F-018` | tap Share | ≥1 entry in scope | none | `FS-014` opens with range preset | n/a — local route |

---

## §6. Screen States

- **loading**: year-grid build skeleton (month grid renders from cache instantly)
- **content**: grid + strip + optional expansion (resting state)
- **empty**: pre-first-entry: preview month + first-tap coaching (never a blank grid)
- **error**: repaint-failed → inline retry on grid (§7); cached months stay visible
- **offline**: content (identical — all local)
- **permission-denied**: N/A with reason — review requests nothing

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| repaint-failed (grid build crash on corrupt entry) | UI copy: "This month won't draw — retry?" | inline Retry; corrupt entry quarantined with a repair affordance in day expansion |
| edit-save-failed | UI copy: "Edit didn't stick — try again." | inline Retry with draft preserved |
| delete-failed | UI copy: "Couldn't delete that entry." | inline Retry; entry remains until confirmed gone |
| out-of-range page | UI copy: "Nothing logged before this month." | clamp to first-entry month; hint, no error state |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Month grid (pattern) | `IMMEDIATE` | the month-at-a-glance pattern is the review task itself — dense accumulation evidence no sequential list can compress for the returning reader |
| Count strip + year toggle | `SECONDARY` | the counts band captions the accumulation decision in one line without ever splitting the opening glance |
| Day expansion | `CONTEXTUAL` | the tapped day's entries surface only on request, so the painted pattern keeps the viewport until dated evidence is asked for |
| Edit / delete | `PROGRESSIVE` | repair tools wait one level past reading inside the expansion, so the casual browsing task never trips over editing affordances |
| Share | `SECONDARY` | scoped export persists for the sharing task without ever charging the review viewport for shelf space |

**Counter Hypothesis** — Core screen: a list-first history (reverse-chron entries with the grid demoted to a secondary tab) was on the table; it loses because the pixel references compress a whole month into one glance (canvas_01 month columns; canvas_17 pattern-first frame) while sequential entries answer a narrower question — and that sequential need already survives inside the tapped-day expansion with its chips (canvas_18), so nothing is lost by leading with the pattern.

| | |
|---|---|
| Counter hypothesis | List-first history (entries primary, grid secondary) |
| Why it loses | Month columns compress accumulation into a glance that scrolling cannot match, and the dated list already survives one tap deeper inside the expansion |
| Chosen anchor | Month grid |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 30 logged days When History opens Then the month grid paints every day with mood, today ringed, without scrolling.
2. Given year toggle When tapped Then the pixels grid plus per-anchor counts render within 1s.
3. Given a multi-entry day When its cell tapped Then the inline expansion lists entries with tag chips and working edit/delete.
4. Given a delete When confirmed Then the entry vanishes, the cell repaints, and the streak recounts.
5. Given zero entries When History opens Then a preview month plus first-tap coaching appears, never a blank grid.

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
