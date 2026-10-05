# Feature Screen — `FS-010` Search and Filter

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-010`
- **PRD feature group**: History and Journal
- **Trace**: `UC-008` (Product Truth source, PRD §5) **+ `EI-004`** (the story stays findable — combined filters over the same browsable record) + `WF-010` (back-filled Step 6 post Gate).
- **Necessity**: `focus-task` — single-decision step: find entries via combined filters
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Search affordance in `FS-007`; spotlight-style pull-down on the History tab; tag-tap from `FS-014` arrives with that tag preselected.
- **Exit targets**: Result row pushes `FS-009`; Apply returns to `FS-007` with the filter active; Close discards the query.
- **Back behavior**: Back discards unapplied query edits but keeps the last applied filter on `FS-007`.

---

## §3. Sections + Components

1. **Query field** — keyword input with clear button and scope toggles (tags, emotions, notes).
   - touch target: scope toggles 44pt height; clear button 44pt square.
   - safe-area notes: field pins under the navigation bar; scope row wraps without horizontal overflow.
2. **Emotion + date pickers** — 5-glyph multi-select plus preset ranges (7/30/90 days, all time).
   - touch target: glyph cells 48pt; range chips 44pt height.
   - safe-area notes: pickers scroll vertically with the form; nothing pins over the home indicator.
3. **Results list** — matching entries in compact rows with match-highlight on the query term.
   - touch target: result rows 56pt minimum.
   - safe-area notes: list respects bottom tab clearance; highlight never relies on hue alone for VoiceOver users.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| keyword | string, max 100 chars | no | trimmed; empty means no keyword constraint | err_none |
| scope | set of tags/emotions/notes | no — defaults all three on | at least 1 scope when keyword present | err_scope_empty |
| emotions_filter | subset of the 5 | no | members of the 5-emotion set | err_none |
| date_range | enum 7d/30d/90d/all | no — defaults all | must be a known preset | err_range_unknown |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Run search `F-031` | typing debounce / tap Search | query or filter non-empty | brief list shimmer | results list updates with counts | search_failed → cached-empty notice + retry |
| Toggle scope `F-032` | tap toggle | always | instant | scope set updates, results refresh | scope_empty → toggle refused with notice |
| Open result `F-033` | tap row | row has entry id | instant push | FS-009 for that entry | none |
| Apply to timeline `F-034` | tap Apply | always | instant pop | FS-007 filtered by same criteria | none |

---

## §6. Screen States

- **loading**: Shimmer rows while the first query runs against 2 years of entries.
- **content**: Results with counts ("23 entries") grouped by recency.
- **empty**: No-match variant names the active constraints plus a one-tap Loosen action.
- **error**: Index failure shows retry; last good results stay visible when present.
- **offline**: Fully usable — the search index is local.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| search_failed | UI copy: "Search stumbled — retry." | retry reruns the query |
| scope_empty | UI copy: "Keep at least one scope on to search text." | toggle refused; scope kept |
| range_unknown | UI copy: "That range is unavailable — showing all time." | fallback to all-time range |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Results list | `IMMEDIATE` | Answers the screen's central question: what matches. |
| Query field | `CONTEXTUAL` | The question itself, focused on entry. |
| Emotion + date pickers | `CONTEXTUAL` | Constraint tools beside the question. |
| Scope toggles | `SECONDARY` | Precision controls most users never touch. |
| Apply to timeline | `PROGRESSIVE` | Appears once results exist to carry them back. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Auto-apply every keystroke to the timeline behind this screen. |
| Why it loses | Live rewriting destroys the user's sense of place in history and makes Back behavior unpredictable; explicit Apply keeps cause and effect legible. |
| Chosen anchor | The results list with explicit Apply. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given keyword "deadline" with all scopes on When the query runs Then only entries containing it in tags, emotion names, or notes list, with counts.
2. Given keyword present and all scopes toggled off When the last toggle is tapped Then the refusal notice shows and one scope stays on.
3. Given a gibberish keyword When results empty Then the Loosen action clears keyword but keeps emotion and date filters.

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
