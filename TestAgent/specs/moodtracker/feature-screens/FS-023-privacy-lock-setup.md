# Feature Screen — `FS-023` Privacy Lock Setup

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-023`
- **PRD feature group**: Privacy & Security
- **Trace**: `UC-012` (Face ID/Touch ID lock + auto-lock on background) **+ `EI-008`** (every control exposes its options with the consequence visible — lock states preview their effect). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-018` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `focus-task` (biometric enrollment plus verification plus auto-lock timing is a trust ceremony needing focus — interruption here breeds doubt)

---

## §2. Entry / Exit

- **Entry points**: `FS-016` privacy row (no params); first-lock nudge from `FS-005` overflow (params: none, once only)
- **Exit targets**: enable/verify → `FS-016` with lock-state subtitle updated; Back → `FS-016` (incomplete setup abandons cleanly)
- **Back behavior**: Back pops to Settings; half-enrolled biometrics discard without effect
- **Route table + time budget**: N/A with reason — trust destination, not a gated entry point

---

## §3. Sections + Components

1. **Lock switch + method** — app-lock toggle, biometric method row (Face ID/Touch ID per device), fallback behavior note when biometrics unavailable
   - touch target: toggle and rows ≥44pt with state labels
   - safe-area notes: rows keep 16pt margins; method note wraps at AX sizes
2. **Verification test** — lock-now trial that backgrounds the app and demands unlock on return; the consequence previewed, not described
   - touch target: test-lock ≥44pt; return unlock is OS chrome
   - safe-area notes: test state survives home-indicator area; no content trapped behind the lock gate
3. **Auto-lock timing** — immediate / 1 min / 5 min options with effect lines (battery vs exposure trade stated per option)
   - touch target: option rows ≥44pt
   - safe-area notes: options stack vertically; effect lines never truncate

---

## §4. Fields (typed)

n/a — lock setup is toggles, enrollment ceremony, and timing choices contracted in §5 (reason: no typed secret exists; biometrics enroll via OS ceremony).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Toggle app lock | `F-033` | flip toggle | device has passcode/biometrics path | none | lock armed + subtitle updates | no-biometrics → fallback path (§7) |
| Enroll biometric | `F-033` | OS ceremony from toggle | biometric available | OS ceremony (OS-owned) | method bound | enroll-failed → retry ceremony (§7) |
| Test lock now | `F-033` | tap test-lock | lock armed | app backgrounds (OS transition) | unlock demanded on return | n/a — OS-owned |
| Set auto-lock delay | `F-034` | tap timing option | lock armed | none | delay persists | n/a — local |
| Disable lock | `F-033` | flip toggle off | lock armed | authenticate once (confirm identity) | lock disarmed | auth-failed → stays armed (§7) |

---

## §6. Screen States

- **loading**: N/A with reason — ceremony states are OS-owned; app rows render synchronously
- **content**: switch + verification + timing (resting state)
- **empty**: N/A with reason — control surface, never data-dependent
- **error**: enroll/auth failure → inline retry (§7); lock state never ambiguous (armed or not, shown)
- **offline**: content (identical — device-local)
- **permission-denied**: biometric-unavailable → fallback to device-passcode path with plain explanation (not a block)

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| no-biometrics (device lacks hardware) | UI copy: "This device has no Face ID — use device passcode instead?" | fallback path offered inline; never a dead end |
| enroll-failed (OS ceremony fails) | UI copy: "That didn't enroll — try again?" | inline Retry ceremony; toggle stays off until success |
| auth-failed (disable attempt fails auth) | UI copy: "Couldn't confirm it's you — lock stays on." | fail-secure: stays armed; retry available |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Lock switch + method | `IMMEDIATE` | the arming decision is the central question — everything else explains or verifies it |
| Verification test | `CONTEXTUAL` | proof appears attached to the armed state it validates, after arming |
| Auto-lock timing | `SECONDARY` | delay tuning supports the lock without competing with the arming decision |
| Fallback path | `PROGRESSIVE` | reveals only when hardware is absent, so capable devices never see remedial UI |

**Counter Hypothesis** — Supporting screen (short): one-tap lock (single toggle, no verification, default timing) was on the table; it loses because security users verify — an untested lock breeds the exact anxiety it should cure, and the 10-second test converts doubt into the trust the privacy promise (PRD §1) is built on.

| | |
|---|---|
| Counter hypothesis | One-tap lock (toggle only, no test, silent defaults) |
| Why it loses | Unverified security breeds doubt; the test converts the promise into felt certainty |
| Chosen anchor | Lock switch + method |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given entry When the screen opens Then switch, method, test, and timing render with current states labeled.
2. Given test-lock When tapped armed Then the app backgrounds and demands unlock on return.
3. Given a biometric-less device When the screen opens Then the passcode fallback path appears inline with plain explanation.
4. Given a failed disable-auth When attempted Then the lock stays armed with a fail-secure message.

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
