# Feature Screen — `FS-016` Settings

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-016`
- **PRD feature group**: Settings & Data
- **Trace**: `UC-016` (settings control: theme, language, haptics), `UC-017` (assistive-tech settings surface) **+ `EI-008`** (every control exposes its options with the consequence visible). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-011` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `top-level-area` (independently accessed control destination reached from two tabs' toolbars, with its own sub-destinations)

---

## §2. Entry / Exit

- **Entry points**: toolbar gear on `FS-005` and `FS-008` (no params); denied-permission recovery routes from `FS-004`/`FS-005`/`FS-024` (params: highlight row)
- **Exit targets**: rows → `FS-017` / `FS-018` / `FS-020` / `FS-021` / `FS-022` / `FS-023` / `FS-024` / `FS-025`; about row → version/build sheet (inline expansion)
- **Back behavior**: pushed destinations pop back here with scroll position retained; tab-root arrival backgrounds on system back
- **Route table + time budget**: N/A with reason — control destination, not a gated entry point

---

## §3. Sections + Components

1. **Account + subscription row group** — Premium state, restore entry, receipt status; consequence-visible per EI-008 (what plan, what renews, what restores)
   - touch target: rows ≥44pt; restore ≥44pt
   - safe-area notes: group clears Dynamic Island; rows keep 16pt margins
2. **Preferences group** — theme, language, haptics, notification rows with current-value subtitles (the consequence, visible without opening)
   - touch target: rows ≥44pt; subtitles non-interactive
   - safe-area notes: subtitles never truncate at AX sizes (wrap, don't clip)
3. **Data + privacy group** — data management, export, health, lock rows; destructive-adjacent rows carry consequence subtitles (storage used, lock state)
   - touch target: rows ≥44pt; data row ≥44pt to `FS-017`
   - safe-area notes: group sits above tab-bar clearance; no overlap at 390pt width
4. **Support group** — help, contact, about/version expansion; diagnostics toggle with plain-language effect line
   - touch target: rows ≥44pt; toggle ≥44pt with state label
   - safe-area notes: expansion grows scroll; version sheet dismisses to retained position

---

## §4. Fields (typed)

n/a — Settings rows route to dedicated screens; the only inline control (diagnostics toggle) is contracted as a §5 action (reason: one toggle does not make a form, and duplicating it here plus its owner screen would split the contract).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Open destination row | `F-041` | tap row | always | none | route to destination with highlight passthrough | n/a — local route |
| Toggle diagnostics | `F-041` | flip toggle | always | none | state persists + effect line updates | persist-failed → revert + note (§7) |
| Highlight recovery row | `F-046` | arrival with highlight param | param names a valid row | none | row flashes once then rests | unknown-row → ignore param (§7) |

---

## §6. Screen States

- **loading**: N/A with reason — rows render from cached prefs synchronously
- **content**: grouped rows with live subtitles (resting state)
- **empty**: N/A with reason — control surface, never data-dependent
- **error**: persist-failed → inline note on toggle (§7)
- **offline**: content (identical — all prefs local)
- **permission-denied**: N/A with reason — this screen requests nothing (grant screens own their denials)

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| persist-failed (diagnostics toggle won't stick) | UI copy: "That setting didn't stick." | revert toggle + inline note; retry on next flip |
| unknown-highlight-row (bad deeplink param) | none (silent) | ignore param, render normally |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Current-value subtitles | `IMMEDIATE` | the consequence-visible rule means a settings screen answers "what is on" before offering "change it" |
| Destination rows | `CONTEXTUAL` | change paths attach to the values they modify, grouped by account/preferences/data/support |
| Diagnostics toggle | `RARE` | support tooling rarely matters and must never tax the everyday scan |
| About expansion | `RARE` | version trivia surfaces on demand, never by default |

**Counter Hypothesis** — Supporting screen (short): search-first settings (search bar dominating a flat list) was on the table; it loses because 20-odd rows in four stable groups are learned once and scanned forever — search optimizes for hundreds of rows the app will never have, and hides the consequence subtitles that are this screen's whole value.

| | |
|---|---|
| Counter hypothesis | Search bar dominates (flat searchable list) |
| Why it loses | Four stable groups are learned once; search would hide the current-value subtitles that carry this screen's decisions |
| Chosen anchor | Current-value subtitles |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given any arrival When Settings renders Then every row shows its current value as a subtitle without opening anything.
2. Given a recovery arrival with highlight param When opening Then the named row flashes once and scroll settles on it.
3. Given the diagnostics flip When persistence fails Then the toggle reverts with an inline note and no error screen.
4. Given AX5 text When Settings renders Then subtitles wrap fully with zero truncation or overlap at 390pt width.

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
