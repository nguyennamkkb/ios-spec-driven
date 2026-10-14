# Feature Screen — `FS-017` Data Management

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-017`
- **PRD feature group**: Settings & Data
- **Trace**: `UC-016` (delete-all ≤3 taps, settings control) **+ `EI-008`, `EI-009`** (consequence-visible controls; destructive decisions demand proportional confirmation). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-012` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-object` (the user's data entity — storage used, exportable copy, deletable whole — with operations no other screen owns)

---

## §2. Entry / Exit

- **Entry points**: `FS-016` data row (no params)
- **Exit targets**: export → system share sheet (terminal); delete confirmed → `FS-005` empty-day (data gone); Back → `FS-016`
- **Back behavior**: Back pops to Settings; in-progress typed confirmation abandons without effect
- **Route table + time budget**: N/A with reason — control destination, not a gated entry point

---

## §3. Sections + Components

1. **Storage summary** — bytes used, entry count, sync state (Premium iCloud or local-only); the consequence context every destructive decision below reads against
   - touch target: rows read-only (no tappables)
   - safe-area notes: summary clears Dynamic Island; numbers never truncate at AX sizes
2. **Export copy** — JSON/CSV one-tap export with size estimate before acting; consequence visible per EI-008
   - touch target: export row ≥44pt
   - safe-area notes: estimate line wraps; share sheet is OS chrome
3. **Delete-all zone** — visually separated danger zone: typed-token confirm (per EI-009), explicit scope list (entries, tags, notes, Health writes revoked), irreversible warning in plain words
   - touch target: delete arm ≥44pt; token field full-width; confirm ≥44pt and disabled until token matches
   - safe-area notes: zone sits above home-indicator clearance; keyboard never covers the token field

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| delete-token | string (shown token, e.g. entry-count word) | yes — must match exactly to arm confirm | exact match, case-insensitive | data-token-mismatch |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Export personal copy | `F-045` | tap export row | ≥1 entry exists | brief writing state | system share sheet | write-failed → retry (§7) |
| Arm delete | `F-044` | tap delete arm | always | none | token field reveals + scope list | n/a — local |
| Confirm delete-all | `F-044` | tap confirm | token matches exactly | wiping progress (deterministic) | local wipe + HealthKit revoke → `FS-005` empty-day | wipe-interrupted → resume-or-clean (§7) |
| Abandon delete | `F-044` | tap Back / dismiss | always | none | token discarded, nothing touched | n/a — safe default |

---

## §6. Screen States

- **loading**: wipe progress with deterministic feedback (never indeterminate)
- **content**: summary + export + danger zone (resting state)
- **empty**: zero entries: summary reads zero, export disabled with reason, delete zone hidden (nothing to destroy)
- **error**: write/wipe failure → inline retry (§7); data never half-presented as gone
- **offline**: content (identical — all local)
- **permission-denied**: N/A with reason — data ops request nothing (Health revoke is API-local, not a prompt)

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| write-failed (export copy) | UI copy: "Couldn't write that copy — retry?" | inline Retry; scope intact |
| data-token-mismatch | UI copy: "That word doesn't match — check and retry." | field keeps focus; attempts never lock the user out |
| wipe-interrupted (kill mid-wipe) | UI copy: "Delete didn't finish — resume or start over." | resume-from-journal or clean restart; entries never shown as gone until confirmed gone |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Storage summary | `IMMEDIATE` | the consequence context (how much exists) must precede any destructive decision, or the decision is uninformed |
| Export copy | `CONTEXTUAL` | the safe alternative appears beside the danger it mitigates — back up before you burn |
| Delete-all zone | `PROGRESSIVE` | revealed deliberately below the fold of attention; destruction is never the first thing seen |
| Typed token + confirm | `PROGRESSIVE` | friction proportional to irreversibility per EI-009 — the token is the price of certainty |

**Counter Hypothesis** — Core screen: settings-buried delete (one row opening a system alert) was on the table; it loses because alerts are skippable reflexes while a typed token forces comprehension — for irreversible loss, comprehension is the only consent that counts, and the export-beside-delete pairing saves users the alert path would abandon.

| | |
|---|---|
| Counter hypothesis | Single alert confirm (system dialog, two taps) |
| Why it loses | Reflex taps are not consent for irreversible loss; typed comprehension plus a visible escape (export) protects better |
| Chosen anchor | Storage summary + progressive danger zone |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 500 entries When the screen opens Then storage summary, export with size estimate, and the separated danger zone all render.
2. Given a mismatched token When Confirm tapped Then Confirm stays disarmed with a mismatch message and nothing is touched.
3. Given a matched token When Confirm tapped Then deterministic wipe progress runs to local wipe plus HealthKit revoke and lands on `FS-005` empty-day.
4. Given zero entries When the screen opens Then export disables with reason and the danger zone hides entirely.
5. Given a kill mid-wipe When relaunching Then resume-or-restart recovery appears and no entry reads as gone until confirmed.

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
