# Feature Screen — `FS-021` Theme Picker

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-021`
- **PRD feature group**: Settings & Data
- **Trace**: `UC-016` (theme control) **+ `EI-008`** (every control exposes its options with the consequence visible — each theme previews live). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-016` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-goal` (self-expression context: preview-and-apply with instant reversible effect, distinct from preference plumbing)

---

## §2. Entry / Exit

- **Entry points**: `FS-016` theme row (no params)
- **Exit targets**: apply → stay with live preview applied app-wide; Back → `FS-016` (choice persists immediately, no save step)
- **Back behavior**: Back pops to Settings; applied theme stays (choices apply on tap, never stage)
- **Route table + time budget**: N/A with reason — control destination, not a gated entry point

---

## §3. Sections + Components

1. **Theme options** — System / Light / Dark / seasonal mood themes, each with a live mini-preview of the actual app chrome (the consequence, visible before committing)
   - touch target: option rows ≥44pt; previews non-interactive
   - safe-area notes: previews keep 16pt margins; option text wraps at AX sizes
2. **Applied state** — current theme marked with a persistent selected marker plus revert path (System default); free vs Premium theme gating with honest lock rows
   - touch target: revert ≥44pt; locked rows ≥44pt to paywall info
   - safe-area notes: marker never icon-only (text label accompanies); locked rows carry text labels

---

## §4. Fields (typed)

n/a — theme choice is a §5 selection action with instant effect, not a form input (reason: single-tap apply with immediate revert needs no typed field and no save boundary).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Preview theme | `F-042` | tap option row | always (locked rows show info instead) | none | live wash over this screen's chrome | n/a — local |
| Apply theme | `F-042` | tap Apply on previewed option | option unlocked | instant apply | app-wide theme switches, marker moves | apply-failed → revert to prior (§7) |
| Revert to System | `F-042` | tap revert | current ≠ System | none | System default restored | n/a — local |
| View locked theme info | `F-042` | tap locked row | Premium-locked theme | none | paywall info route | n/a — local route |

---

## §6. Screen States

- **loading**: N/A with reason — options render from cached theme registry synchronously
- **content**: options + previews + applied marker (resting state)
- **empty**: N/A with reason — registry always ships ≥2 themes
- **error**: apply-failed → automatic revert + inline note (§7)
- **offline**: content (identical — themes are bundled, never fetched)
- **permission-denied**: N/A with reason — appearance requests nothing

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| apply-failed (theme bundle unreadable) | UI copy: "That theme won't apply — back to System." | automatic revert to prior working theme + inline note |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Live previews | `IMMEDIATE` | seeing the consequence is the decision — a theme name without its effect asks for blind commitment |
| Apply | `CONTEXTUAL` | commit appears on the previewed option, attached to the effect it confirms |
| Applied marker + revert | `SECONDARY` | current-state evidence persists quietly so the user never wonders what is on |
| Locked rows | `SECONDARY` | Premium themes exist as discoverable facts, never as the main event |

**Counter Hypothesis** — Supporting screen (short): name-list picker (text rows, apply blind, see effect after) was on the table; it loses because appearance is purely visual — choosing blind then judging after doubles the interaction cost and punishes exploration, while live preview makes every tap reversible play.

| | |
|---|---|
| Counter hypothesis | Blind name list (choose first, see after) |
| Why it loses | Appearance decisions need their effect co-visible; blind choice doubles cost and punishes the exploration themes exist for |
| Chosen anchor | Live previews |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given entry When the screen opens Then every theme shows its live mini-preview with the applied marker on the current one.
2. Given a preview tap When applied Then the whole app chrome switches instantly with the marker moved and no save step.
3. Given a corrupt bundle When applying Then the prior theme restores automatically with an inline note.
4. Given Back When pressed after applying Then Settings opens with the applied theme intact (no staging, no loss).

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
