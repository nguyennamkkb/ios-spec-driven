# Feature Screen — `FS-014` Export Report Config

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-014`
- **PRD feature group**: Export & Sharing
- **Trace**: `UC-009` (CSV/JSON export + one-page therapist PDF, Premium; generated on-device) **+ `EI-008`** (every control exposes its options with the consequence visible). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-010` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `focus-task` (configure → preview → share is a multi-decision export session needing focus; merged PRD §8 #15 PDF preview here as its review step — same session, no independent re-entry)

---

## §2. Entry / Exit

- **Entry points**: `FS-008` scoped Share (params: range preset); `FS-011` export affordance (params: insight scope); Settings data row (params: none → full history default)
- **Exit targets**: Generate → inline preview expansion (same screen) → system share sheet (terminal); Cancel → origin with config preserved for the session
- **Back behavior**: Back pops to origin; configured format/range persist for the session, reset on tab switch
- **Route table + time budget**: N/A with reason — task destination, not a gated entry point

---

## §3. Sections + Components

1. **Format choice** — PDF clinician summary vs CSV vs JSON, each with its consequence line (what leaves the device, file size estimate); consequence visible per EI-008
   - touch target: format rows ≥44pt; consequence text non-interactive
   - safe-area notes: rows keep 16pt margins; estimates never truncate at AX sizes
2. **Range + content scope** — date range, included signals, therapist-summary toggle (Premium); free tier sees PDF row locked with honest preview
   - touch target: range presets ≥44pt; toggles ≥44pt with state labels
   - safe-area notes: scope grows vertically; locked rows carry text labels, never icon-only locks
3. **Preview + share** — generated document preview with page count, then system share; preview is the review step of this same session
   - touch target: Generate 52pt; share affordance ≥44pt; preview paging ≥44pt
   - safe-area notes: preview clears tab bar; share sheet is OS chrome

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| format | enum (pdf / csv / json) | no, default pdf | Premium-gated for pdf only | export-gated |
| range-start / range-end | ISO8601 dates | no, default last-30-days (or scoped preset) | start ≤ end, within first-entry bound | export-range |
| include-signals | set of enum | no, default mood+tags | subset of granted signals | export-scope |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Choose format | `F-018` | tap format row | always (pdf locked row routes to paywall info) | none | row selected + consequence updates | n/a — local |
| Set range | `F-018` | tap preset / pick dates | valid range | none | scope summary updates | invalid-range → clamp + hint (§7) |
| Generate document | `F-019` | tap Generate (pdf) | Premium + valid scope | generation progress (on-device) | preview expansion with page count | generation-failed → retry (§7) |
| Export data file | `F-020` | tap Export (csv/json) | valid scope | brief writing state | system share sheet | write-failed → retry (§7) |
| Share preview | `F-019` | tap share on preview | preview rendered | OS share sheet | handed to OS | n/a — OS-owned |

---

## §6. Screen States

- **loading**: generation progress with deterministic page/file feedback (never indeterminate past 5s)
- **content**: config + preview per entitlement (resting state)
- **empty**: no entries in range: honest empty with range-widening shortcut (never a blank preview)
- **error**: generation/write failure → inline retry (§7); config intact
- **offline**: content (identical — on-device generation needs no network)
- **permission-denied**: N/A with reason — export writes via share sheet (no Files entitlement needed at this contract level)

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| generation-failed | UI copy: "The report didn't build — retry?" | inline Retry; config preserved; 2nd failure offers CSV fallback |
| write-failed | UI copy: "Couldn't write that file — retry?" | inline Retry; scope intact |
| invalid-range (start > end) | UI copy: "That range runs backwards." | clamp to last valid + hint; no error state |
| export-gated (free tier picks PDF) | UI copy: "Therapist PDFs are Premium — see what's inside?" | honest preview of page 1 + route to `FS-018`; CSV/JSON stay available |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Format choice + consequences | `IMMEDIATE` | the export decision (what leaves the device) is the central question this screen answers |
| Range + scope | `CONTEXTUAL` | scoping appears attached to the format it modifies, after the format decision |
| Generate | `CONTEXTUAL` | offered once scope is valid — action follows decision, never precedes it |
| Preview + share | `PROGRESSIVE` | review reveals after generation; sharing is the terminal beat, not a persistent fixture |

**Counter Hypothesis** — Supporting screen (short): direct-share-first (one tap exports last-30-days PDF with settings buried) was on the table; it loses because exports carry privacy consequences (what leaves the device, to whom) that a one-tap path hides — EI-008 demands the consequence visible before the action.

| | |
|---|---|
| Counter hypothesis | One-tap export (last-30-days default, config buried) |
| Why it loses | Hidden defaults ship data the user never chose to share; visible consequence is a trust requirement, not friction |
| Chosen anchor | Format choice + consequences |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given entry with a scoped preset When the screen opens Then format rows show consequence lines and the range arrives prefilled.
2. Given PDF picked on free tier When tapped Then an honest page-1 preview plus paywall route appear while CSV/JSON stay tappable.
3. Given Generate When tapped on Premium Then the preview expansion shows page count before any share sheet.
4. Given an empty range When Generate tapped Then the honest empty variant offers range-widening, never a blank preview.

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
