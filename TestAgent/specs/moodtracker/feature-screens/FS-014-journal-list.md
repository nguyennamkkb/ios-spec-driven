# Feature Screen — `FS-014` Journal List

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-014`
- **PRD feature group**: journal
- **Trace**: `UC-004`, `UC-005` **+ `EI-002`** (next action beats history — search + entries serve re-reading, composer stays one tab away).
- **Status**: Draft
- **Necessity**: `distinct-object` (entry timeline with search/filter/edit/delete is a distinct object from capture)

---

## §2. Entry / Exit

- **Entry points**: tab Journal; FS-003 stream row; FS-010/FS-012 day drill; FS-013 archive reference
- **Exit targets**: row → `FS-015` editor; search scoping; back to origin
- **Back behavior**: list position + search query preserved per session

---

## §3. Sections + Components

1. **Search + filter** — text search (journal body + tags) + emotion filter chips + date jump
   - touch target: search field 44pt; chips 44pt
   - safe-area notes: sticky under notch; keyboard avoidance
2. **Entry timeline** — moment rows (date, emotion+energy, tags, journal snippet) newest first
   - touch target: rows 64pt → FS-015; swipe-left edit/delete
   - safe-area notes: lazy list; bottom inset above tab bar

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| search_query | string | no | ≤100 chars, local match | — |
| emotion_filter | enum(joyful, calm, low, stressed) ∪ none | no | — | — |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Search entries | `F-032` | typing (debounced 300ms) | always | inline spinner | list filters locally | search_fail → full list + toast |
| Filter by emotion | `F-032` | tap chip | always | none — instant local nav | list filters | none — documented no-fail path |
| Open entry | `F-004` | tap row | entry exists | none — instant local nav | push FS-015 | entry_missing → row removed + toast |
| Swipe edit | `F-004` | swipe-left | entry exists | none — instant local effect | edit opens in FS-015 | none — documented no-fail path |
| Swipe delete | `F-005` | swipe-left | entry exists | none — system presents | confirm sheet, then row animates out | delete_fail → row kept + inline retry |

---

## §6. Screen States

- **loading**: timeline skeleton (initial store read)
- **content**: search + timeline
- **empty**: no entries → mascot + FS-004 CTA; filter-empty ("no Low days") distinguished with clear-filter button
- **error**: store read fail → cached list + retry banner
- **offline**: identical (local search)
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| search_fail | "Search hiccup — showing all." | full list + toast |
| entry_missing | "That entry is gone." | row removed |
| delete_fail | "Couldn't delete — try again." | row kept + inline retry |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Entry timeline | `IMMEDIATE` | Answers "what did I live" — re-reading IS the job here |
| Search + filter | `CONTEXTUAL` | Appears as the finder once list grows past one screen |
| Swipe actions | `SECONDARY` | Progressive disclosure; keeps rows clean for reading |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Calendar-only journal (entries live only on calendar days) |
| Why it loses | Search-by-feeling ("all Low days with overtime") is the therapist-prep job (PRD David persona); calendar answers when, not what |
| Chosen anchor | Entry timeline |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 50 entries + query "overtime" When typed Then list filters locally in <300ms debounce, snippet highlights match
2. Given filter-empty (no Low days) When shown Then "no Low days — clear filter" appears, distinct from never-created empty
3. Given swipe-delete When confirmed Then row animates out; on delete_fail row stays with retry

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
