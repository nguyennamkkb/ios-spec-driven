# Feature Screen — `FS-007` History Timeline

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-007`
- **PRD feature group**: History and Journal
- **Trace**: `UC-006` (Product Truth source, PRD §5) **+ `EI-004`** (time reads as a browsable story with visible density) + `WF-007` (back-filled Step 6 post Gate).
- **Necessity**: `top-level-area` — History tab root; the browsable journal record
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: History tab root; month-cell tap from `FS-008` scrolls here to that date; tag-tap from `FS-014` opens here pre-filtered by that tag.
- **Exit targets**: Entry row pushes `FS-009`; filter pill pushes `FS-010`; calendar icon swaps to `FS-008`.
- **Back behavior**: Tab root — no back; pre-filtered entries show a clear-filter chip instead of a back stack.

---

## §3. Sections + Components

1. **Filter bar** — active-filter pills plus a search affordance that opens `FS-010`.
   - touch target: pills 44pt height; search icon 44pt square.
   - safe-area notes: bar sticks under the navigation title, clear of the status area.
2. **Day groups** — date header plus entry rows (emotion glyph, energy dots, tags, note preview).
   - touch target: whole entry row 64pt minimum, single tap target.
   - safe-area notes: rows span full width with edge insets; swipe actions stay clear of screen edges.
3. **Jump-to-date scrubber** — year/month quick-jump control at the trailing edge.
   - touch target: scrubber handle 44pt wide.
   - safe-area notes: scrubber floats clear of the home indicator and never covers row actions.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| active_preset | enum none/tag/emotion/date | no — internal filter state | must be a known preset | err_filter_unknown |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Open entry `F-020` | tap row | row has entry id | instant push | FS-009 for that entry | entry_gone → row removed with notice |
| Apply preset filter `F-021` | tap pill | preset differs from current | instant list update | list narrows, chip shows | filter_unknown → preset ignored, notice shown |
| Clear filter `F-022` | tap chip | a filter is active | instant list update | full timeline restored | none |
| Jump to date `F-023` | drag scrubber | 2+ months of data | instant scroll | list lands on target month | none |

---

## §6. Screen States

- **loading**: Skeleton day groups on first open while the 12-month fetch runs.
- **content**: Day-grouped rows newest-first with glyph, energy, tags, note preview.
- **empty**: Never-logged variant with the starter CTA into `FS-003`; filter-empty variant names the blocking filter plus Clear.
- **error**: Fetch failure shows retry header; cached rows stay visible below it.
- **offline**: Fully usable from the local store; sync indicator hidden.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| entry_gone | UI copy: "That entry was deleted on another device." | row removed; list stays |
| filter_unknown | UI copy: "That filter is no longer available." | preset ignored; full list shown |
| fetch_failed | UI copy: "History did not load — retry." | retry header refetches |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Day-grouped rows | `IMMEDIATE` | Answers the screen's central question: what happened, day by day. |
| Filter bar | `CONTEXTUAL` | Narrows the story only when the user asks. |
| Calendar toggle | `SECONDARY` | Alternate density view, one tap away. |
| Date scrubber | `PROGRESSIVE` | Appears once history exceeds two months. |
| Clear-filter chip | `CONTEXTUAL` | Exists only while a filter is active. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Lead with a search field so power users find anything instantly. |
| Why it loses | Search-first framing turns a re-readable journal into a database query box; browsing is the primary job, search the secondary one on `FS-010`. |
| Chosen anchor | The day-grouped rows as the browsable story. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 30 entries across 3 weeks When FS-007 opens Then rows group under day headers newest-first.
2. Given a tag pill active When the list updates Then every visible row carries that tag and a clear chip shows.
3. Given zero entries ever When FS-007 opens Then the starter CTA pushes FS-003.
4. Given a scrubber drag to March When released Then the list rests on the March group header.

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
