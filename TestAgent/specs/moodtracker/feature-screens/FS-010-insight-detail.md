# Feature Screen — `FS-010` Insight Detail

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-010`
- **PRD feature group**: insights-charts
- **Trace**: `UC-009`, `UC-010` **+ `EI-003`** (math leads — sleep strip detail shows multiplier + sample before chart).
- **Status**: Draft
- **Necessity**: `focus-task` (single-correlation deep read: chart + day-list + sleep multiplier need focus the feed cannot give)

---

## §2. Entry / Exit

- **Entry points**: FS-009 card expand / sleep strip (correlation param: tag-id or sleep)
- **Exit targets**: back to `FS-009` (collapse); day-row → `FS-014` entry detail
- **Back behavior**: close returns to exact feed scroll position

---

## §3. Sections + Components

1. **Math headline** — delta vs baseline + n= + baseline definition ("your 30-day avg"), touch-holdable numbers for plain-language gloss
   - touch target: headline non-interactive; gloss tap 44pt per number
   - safe-area notes: top below notch; wraps at AX5
2. **Evidence chart** — day-dots/sparkline for the correlation window + touch-hold drill to day
   - touch target: chart 120pt tall; hold-target dots 44pt hit slop
   - safe-area notes: no h-scroll; landscape keeps aspect
3. **Day list** — the n days behind the math (newest first, tap → entry)
   - touch target: rows 44pt → FS-014
   - safe-area notes: lazy list; bottom inset above home indicator

---

## §4. Fields (typed)

n/a — read-only evidence screen (reason: no input; suppression lives on feed card, not here).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Read math + gloss | `F-012` | tap number | always | none — system presents | plain-language sheet ("−1.2 means…") | none — read-only open, cannot fail |
| Drill to day | `F-013` | touch-hold dot | day exists | none — instant local nav | push FS-014 | entry_missing → toast, dot stays |
| Open day entry | `F-004` | tap row | entry exists | none — instant local nav | push FS-014 | entry_missing → row removed |

---

## §6. Screen States

- **loading**: chart skeleton (< 500ms)
- **content**: headline + chart + day list
- **empty**: n dropped below 5 → "needs more days" note + FS-004 CTA (math hidden, never shown under-guarded)
- **error**: compute_fail → cached snapshot + retry
- **offline**: identical (local compute)
- **permission-denied**: sleep variant without HealthKit → manual-tag explanation row, chart from tags only

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| compute_fail | "Couldn't refresh — showing last compute." | Retry button |
| entry_missing | "That entry is gone." | dot/row removed |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Math headline | `IMMEDIATE` | Answers "how much + how sure" — the trust contract lives in two numbers |
| Evidence chart | `CONTEXTUAL` | Appears as proof once headline lands; supports, never leads |
| Day list | `SECONDARY` | Verification path for skeptics; most users never scroll here |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Chart-hero detail (graph first, numbers in caption) |
| Why it loses | Caption-math gets skipped (Daylio pattern); headline-math forces the honesty contract before aesthetics |
| Chosen anchor | Math headline |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given tag correlation n=7 When detail opens Then headline shows −1.2 vs 30-day baseline + n=7 before any chart
2. Given touch-hold on a dot When held Then FS-014 for that day opens (chart-to-memory binding)
3. Given n drops to 3 (deletions) When detail opens Then math hidden with "needs more days" + FS-004 CTA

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
