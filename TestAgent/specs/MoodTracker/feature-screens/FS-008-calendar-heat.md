# Feature Screen — `FS-008` Calendar Heat

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-008`
- **PRD feature group**: History and Journal
- **Trace**: `UC-007` (Product Truth source, PRD §5) **+ `EI-004`** (density made visible — logged days carry color, missing days stay honestly blank) + `WF-008` (back-filled Step 6 post Gate).
- **Necessity**: `distinct-object` — month-grid density object; a different object than the day-grouped feed
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Calendar icon toggle from `FS-007`; month-swipe keeps this screen mounted with data sliding.
- **Exit targets**: Day-cell tap scrolls `FS-007` to that date; close toggle returns to `FS-007`.
- **Back behavior**: Toggle-back preserves the viewed month; no navigation stack is pushed.

---

## §3. Sections + Components

1. **Month pager** — month title with prev/next chevrons plus a today-return button.
   - touch target: chevrons 44pt square; today button 44pt height.
   - safe-area notes: pager sits under the navigation title, clear of the status area.
2. **Day grid** — 7-column month cells; logged days show day-average emotion glyph, unlogged days stay blank.
   - touch target: each day cell 44pt square minimum.
   - safe-area notes: grid keeps side insets so edge cells never clip; landscape preserves square cells with side breathing room.
3. **Month legend** — glyph key plus logged-days count ("18 of 30 days").
   - touch target: legend is static text, no tap target.
   - safe-area notes: legend rests above the tab clearance zone, never under the tab bar.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| viewed_month | YYYY-MM | yes — internal pager state | must be within app-install month to current month | err_month_out_of_range |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Change month `F-024` | tap chevron / swipe | target month within range | instant grid swap | grid shows target month | month_out_of_range → chevron disabled at bounds |
| Open day `F-025` | tap logged cell | cell has entries | instant | FS-007 scrolled to that date | none — blank cells are not tappable |
| Return today `F-026` | tap today button | viewed month is not current | instant | grid jumps to current month | none |

---

## §6. Screen States

- **loading**: Skeleton grid on first mount while month aggregates compute.
- **content**: Grid with glyph cells on logged days, blank on missing days — never zero-filled.
- **empty**: Pre-first-entry month shows fully blank grid plus the starter line UI copy: "Log a day to paint your month."
- **error**: Aggregate failure shows retry row above a blank grid.
- **offline**: Fully usable — aggregates compute locally.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| month_out_of_range | No message — chevrons disable at install/current bounds | n/a; bounds are visible |
| aggregate_failed | UI copy: "Month view did not load — retry." | retry recomputes aggregates |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Day grid | `IMMEDIATE` | Answers the screen's central question: how dense and how bright was my month. |
| Month pager | `CONTEXTUAL` | Time travel only when the user wants another month. |
| Month legend | `SECONDARY` | Key and count, read once then ignored. |
| Today button | `SECONDARY` | Shortcut back, idle most visits. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Fill missing days with pale neutral dots so the grid looks complete. |
| Why it loses | Neutral filler reads as data and teaches users that blank equals okay; honest blanks are the mechanism that invites logging. |
| Chosen anchor | The day grid with truthful blanks. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 18 logged days in October When the grid renders Then 18 cells show glyphs and 13 stay blank with the count line reading 18.
2. Given a tap on a blank cell When it lands Then nothing happens — no navigation, no error.
3. Given a tap on a logged cell When it lands Then FS-007 opens scrolled to that date.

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
