# Feature Screen — `FS-023` Privacy Lock Setup

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-023`
- **PRD feature group**: Privacy & Security
- **Trace**: `UC-012` (Face ID/Touch ID lock with background auto-lock) **+ `EI-005`** (the locked state is felt before it is explained — this surface is where the feeling is switched on)
- **Status**: Draft
- **Necessity**: `distinct-goal` (enrolling biometrics and choosing lock behavior is its own trust goal with fallback paths; folding it into Settings rows would compress enrollment into a toggle)
- **Wireframe**: `WF-023` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-016` lock row (no params); first-background OS prompt suggesting lock after a week of use (param: suggestion)
- **Exit targets**: returns to `FS-016` on done with the lock state reflected; stays for fallback enrollment when biometrics fail
- **Back behavior**: back abandons enrollment without changing the stored lock state; an enabled lock is never disabled by backing out
- **Route table + time budget**: N/A with reason — not an entry-point screen (a trust destination)

## §3. Sections + Components

1. **Lock promise** — one line naming what the lock protects ("your journal opens only for you") with the background auto-lock note; grouped as the reason before the mechanism
   - touch target: promise non-interactive; adjacent enable control 44pt
   - safe-area notes: top-anchored below the header; wraps at AX5 without clipping
2. **Method enrollment** — biometric method with the passcode fallback path; grouped as the mechanism with its escape hatch visible from the start
   - touch target: enroll control 52pt in the thumb zone; fallback control 44pt, never hidden behind failure
   - safe-area notes: middle region; fallback reachable without scrolling at 390pt width
3. **Behavior row** — auto-lock timing and unlockGrace choices; grouped as the tuning users set once and forget
   - touch target: rows 48pt with full-row selection
   - safe-area notes: above the bottom edge; choices reflow at AX5 without clipping

## §4. Fields (typed)

n/a — enrollment is a §5 biometric action, not typed input; the passcode fallback is owned by the OS with no app-side field.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Enable biometric lock | `F-049` | tap enable | biometrics enrolled on device, or fallback chosen | brief enrollment check | lock live with auto-lock + `[Haptic §3.4 Success]` | enroll-failed → fallback path offered inline, lock stays off |
| Disable lock | `F-050` | tap disable + confirm | lock currently on | none | lock off immediately, stated plainly | never fails (local state) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: enrollment check shimmer (brief; OS-owned timing)
- **content**: promise + enrollment + behavior rows (normal setup)
- **empty**: N/A with reason — the method set is device-determined inventory, never data-empty
- **error**: enrollment failure offers the fallback inline; the stored lock state never ends up ambiguous
- **offline**: full function (lock is device-local)
- **permission-denied**: biometric-denied IS the enrollment error path — fallback offered on this surface, never a dead end

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| enroll-failed | UI copy: "Face ID didn't enroll — use passcode instead?" | fallback path inline; retry enrollment offered beside it |
| method-unavailable | UI copy: "This phone has no biometrics — passcode lock is ready." | passcode path as the full alternative |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Lock promise | `IMMEDIATE` | It answers the screen's central question — what does this protect — and trust enrollment fails without the reason first |
| Method enrollment | `CONTEXTUAL` | The mechanism becomes relevant once the promise convinces; leading with biometrics would demand before justifying |
| Behavior row | `SECONDARY` | Timing tuning is set-once detail for users who want it; most users accept the default and must not trip over it |
| Disable control | `RARE` | Destruction-adjacent by nature (removes protection); present for control, quiet by design |

**Counter Hypothesis** — the alternative was a bare toggle with no promise and no fallback (on/off in one row). It loses because unexplained locks get disabled at the first inconvenience and failed enrollments strand users with no path; trust features need their reason and their escape hatch on the same surface.

| | |
|---|---|
| Counter hypothesis | Bare toggle: on/off row, no promise, no fallback |
| Why it loses | Unexplained protection gets disabled; failed enrollment strands users with no path |
| Chosen anchor | Lock promise |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the setup opens When rendered Then the promise line precedes any enrollment control
2. Given successful enrollment When confirmed Then background auto-lock is live with the state reflected in Settings
3. Given failed enrollment When it occurs Then the passcode fallback appears inline with retry beside it
4. Given an enabled lock When disabling Then confirmation precedes the change and the off state is stated plainly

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
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state`) + `alt-intent` — no aspect, prompt, or style here (Stage 5 owns the asset spec) (§10)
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
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
