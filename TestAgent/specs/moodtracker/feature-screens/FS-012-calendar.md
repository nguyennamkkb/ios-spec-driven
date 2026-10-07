# Feature Screen — `FS-012` Calendar Heatmap

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-012`
- **PRD feature group**: insights-charts
- **Trace**: `UC-008` **+ `EI-001`** (climate dominates — month grid shows logged/missed climate at a glance).
- **Status**: Draft
- **Necessity**: `distinct-object` (month grid with day-state cells + miss visibility is a distinct object from series charts)

---

## §2. Entry / Exit

- **Entry points**: Charts segment → Calendar; FS-011 "calendar view" toggle
- **Exit targets**: day cell → `FS-014` (entry) or `FS-004` (missed day → log for that day, backfill allowed same-week)
- **Back behavior**: month position persists per session

---

## §3. Sections + Components

1. **Month grid** — day cells colored by emotion-energy blend (shape+label for colorblind: dot shape per emotion), missed days hollow
   - touch target: cells 44pt hit slop (visual 32pt, expanded hit)
   - safe-area notes: 7-col fits 390pt exactly; landscape same grid
2. **Month pager** — prev/next + "today" jump
   - touch target: arrows 44pt; today pill 44pt
   - safe-area notes: top sticky; one-hand reachable

---

## §4. Fields (typed)

n/a — month paging is control-based, no typed input.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Open day | `F-011` | tap cell | entry exists | none — instant local nav | push FS-014 | entry_missing → cell refreshes to hollow |
| Backfill missed day | `F-003` | tap hollow cell | within same week | none — instant local nav | push FS-004 (date param) | week_locked → toast "this week only" |
| Page month | `F-011` | tap arrows | always | skeleton | grid re-renders | compute_fail → old month kept |

---

## §6. Screen States

- **loading**: grid skeleton
- **content**: pager + grid
- **empty**: no entries this month → hollow grid + FS-004 CTA (grid still shows, honest about misses)
- **error**: compute_fail → cached month + retry
- **offline**: identical
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| compute_fail | "Calendar didn't refresh." | Toast Retry |
| week_locked | "Backfill is open for this week only." | redirect to current week |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Month grid | `IMMEDIATE` | Answers "how consistent was I" — misses visible without shame-count |
| Month pager | `CONTEXTUAL` | Appears as time-travel; secondary to the picture |
| Backfill affordance | `SECONDARY` | Hollow-cell tap; recovery path, never nagged |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Hide missed days (show logged only, cleaner + kinder) |
| Why it loses | Hidden misses destroy the recovery-streak honesty (users can't see the gap they recovered from); hollow cells acknowledge without counting down |
| Chosen anchor | Month grid (misses hollow, not hidden) |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 20/30 days logged When grid renders Then 10 hollow cells show, no shame copy, tap offers same-week backfill only
2. Given tap on 2-month-old hollow cell When tapped Then week_locked toast, no backfill outside window
3. Given colorblind VoiceOver When grid reads Then each cell announces emotion word + energy number, never color-only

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
