# Feature Screen — FS-011 Search Entries

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-011`
- **PRD feature group**: G7 History and Export
- **Trace**: `UC-022` (Product Truth source, PRD §5) + `EI-006` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: empty states show the next action, never blank pastel)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-011`
- **Necessity**: `focus-task`
- **PRD §8 position**: Row 11, Search Entries, query plus mood and tag filters, follows Timeline.

---

## §2. Entry / Exit

- **Entry points**: Single path — arrival from `FS-010` through the search control, optionally carrying the active mood filter as the initial scope. No tab entry and no deep-link entry; search always starts from the timeline.
- **Exit targets**: Result row opens `FS-012` with the entry identifier; close control returns to `FS-010` with the timeline's prior scroll and filter state restored.
- **Back behavior**: Returns to `FS-010`; the query text and scope selections persist so re-entry resumes the hunt.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: search is a companion step of history browsing under the Today tab side of the 4-tab structure (Today, Stats, Calendar, More) and never alters it.

---

## §3. Sections + Components

1. **Query and scope zone** — Search input with live results plus mood scope chips and a tag scope row.
   - touch target: input field at 48pt height; each scope chip padded to 44pt; smallest element meets the minimum.
   - safe-area notes: top-anchored below the notch and Dynamic Island with keyboard-avoidance offset; spans leading and trailing insets; landscape keeps input visible above the keyboard.
2. **Results zone** — Matching entries newest-first with matched-text snippets and scope badges.
   - touch target: each result row is a 64pt tappable area opening detail; badges are static.
   - safe-area notes: list scrolls with end-padding so the last row clears the home indicator; landscape preserves snippet legibility inside insets.
3. **Assist zone** — Recent queries plus clear-query control plus zero-result guidance with a scope-widening control.
   - touch target: recent rows at 48pt; clear and widen controls at 44pt; smallest element meets the minimum.
   - safe-area notes: sits below results, scrolls as one surface; home-indicator clearance shared with the results list.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| search_query | string, max 120 chars | no — empty query shows recent entries instead of searching | Length within 120 chars; whitespace-only treated as empty | query_too_long |
| scope_mood | enum (Great / Good / Low / Down) | no — unset means all moods | One of the four moods when set | scope_mood_invalid |
| scope_tag | string (tag identifier) | no — unset means all tags | Identifier exists in the tag registry | scope_tag_unknown |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Run search | `F-040` | Text change, scope change, or keyboard submit | Local search index ready | Searching indicator with [Progress Inline §2.7] on large histories | Results list newest-first with snippets; zero matches show guidance with a scope-widening control | `search_failed` → inline message + retry; `index_unavailable` → fallback message + timeline redirect (see §7) |

---

## §6. Screen States

- **loading**: Searching — inline waiting indicator while the local index resolves the query.
- **content**: Results list with snippets, or recent queries when the query is empty.
- **empty**: Zero matches — filter-empty copy naming the query plus a scope-widening control and a clear control per `EI-006`.
- **error**: Search failure or unavailable index — message plus retry or timeline redirect (see §7).
- **offline**: Fully operational — the index is on-device per PRD §7.3, so offline searches identically with no banner.
- **permission-denied**: N/A — no permission gates local text search.

### §6.1 WF State Crosswalk

> WF (Stage 5) uses 7 terms against this section's 6. Same bridge as `Wireframes.md` §2 State Crosswalk — one mapping, stated twice.

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| `search_failed` | "Search could not run. Try again." | Retry control re-runs the saved query; query text is preserved. |
| `index_unavailable` | "Search index is rebuilding. Browse the timeline meanwhile." | Redirect control opens `FS-010`; search retries automatically once rebuilt. |
| `query_too_long` | "Keep your search under 120 characters." | Inline field message; excess text stays editable. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Query input | `IMMEDIATE` | Answers the screen's central question — which entries match — and without it results are just a timeline duplicate. |
| Results list | `CONTEXTUAL` | The payoff of the query; powerful only as the answer to what was asked. |
| Scope chips | `CONTEXTUAL` | Narrowing tools that refine the query; secondary to the query itself. |
| Recent queries | `SECONDARY` | Head start for repeat hunts; must not crowd first-time searching. |
| Scope-widening control | `RARE` | Appears only in the zero-result state; otherwise absent by design. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Results-first anchor: latest entries dominating with the query input as a slim bar. |
| Why it loses | Unqueried results duplicate `FS-010` exactly, giving search no reason to exist; the PRD value is sub-300ms matching over journal text, tags, mood, and energy, which starts at the input. |
| Chosen anchor | Query input |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival from `FS-010` When the screen opens Then the focused query input, scope chips, and recent queries are visible with the keyboard raised.
2. Given a journal word typed When results resolve Then matching entries render newest-first with snippets inside the PRD search budget for 5,000 entries.
3. Given a query with zero matches When it runs Then zero-result guidance with scope-widening and clear controls appears.
4. Given a result tapped When it opens Then arrival lands on `FS-012` for that entry while the query persists for return.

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
- [x] **[REQUIRED]** No screen inflation: this `FS-XXX` marks a change of context — Modal / Bottom Sheet / Accordion / Dialog / Tooltip and Error/Empty/Loading states are UI States of the parent screen, never a separate FS (§10)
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
