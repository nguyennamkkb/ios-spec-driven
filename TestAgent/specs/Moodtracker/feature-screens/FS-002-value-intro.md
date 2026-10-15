# Feature Screen — `FS-002` Value Intro

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-002`
- **PRD feature group**: G1 — Onboarding & Consent
- **Trace**: `UC-001` (Product Truth source, PRD §5: see the value before any data entry) + `EI-003` (perceptual rationale: first-run value is understood before any input is asked; inherited from Stage 3 `Design_Direction.md` §2 EI Annex). No `WF`/`FR` links at this stage (phase-1 trace only). Back-filled at Step 5: `WF-002`.
- **Status**: In Review
- **Necessity**: `distinct-goal` (proving value before any ask is a goal distinct from every data-collecting beat that follows)

---

## §2. Entry / Exit

- **Entry points**: continues from `FS-001` on first-run routing with no params (sole entry; no other path reaches this beat).
- **Exit targets**: `FS-003` on Get Started.
- **Back behavior**: system back returns to `FS-001`, which sees the unfinished first-run flag and advances here again — no trap, no skipped beat.
- **Route table + time budget**: N/A with reason (not an entry-point screen; `FS-001` owns entry routing).

---

## §3. Sections + Components

1. **Hero faces** — floating face cluster previewing the two-tap check-in verb, non-interactive.
    - imagery: role: `evidence` (the hero carries the screen's value argument: the verb proved before the ask) + alt-intent "faces you will tap to record energy and emotion, shown before any input is requested" + source `produced`
    - touch target: n/a — non-interactive preview by design (rationale: taps belong to the real check-in, not its preview)
    - safe-area notes: clears the top status region; cluster never hides behind the home indicator
2. **Promise statement + Get Started** — one plain-spoken promise (15-second daily habit, one thing to do differently) with the single CTA beneath it in the thumb zone.
    - touch target: Get Started CTA, minimum 44pt height, full-width with side margins
    - safe-area notes: CTA clears the home-indicator zone; statement reflows above it at large text sizes

---

## §4. Fields (typed)

n/a — zero data entry is the entire point of this beat (`EI-003`: value before input). No field from any other screen is declared here.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Get Started | `F-001` | tap Get Started [Haptic §3.1 Light] | always (nothing to validate) | none — local advance is instant | advance to `FS-003` | `stack_reset` → remains on `FS-002` with Get Started still enabled (no user data exists yet, so nothing can be lost) |

---

## §6. Screen States

- **loading**: N/A — all content is local and renders with the screen; no wait exists to indicate.
- **content**: hero faces + promise + Get Started (the only rendered state).
- **empty**: N/A — a value statement has no user content to be empty of.
- **error**: `stack_reset` keeps the user on this screen with the CTA enabled (recovery is retrying the tap; nothing to restore).
- **offline**: N/A — identical to content; this beat has no network dependency by architecture.
- **permission-denied**: N/A — no permission-gated content exists on this screen.

### §6.1 WF State Crosswalk

Bridge table lives in the Stage-5 master index §2 State Crosswalk — not copied here.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| `stack_reset` | none shown (user stays where they are) | retry the tap; first-run flag keeps this beat as the resume point |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Hero faces (value preview for `F-001`) | `IMMEDIATE` | The preview answers the beat's central question — what this will ask of me — so it wins first glance; this is evidence for `F-001` (a P0 function), not decoration, because it demonstrates the two-tap verb instead of describing it |
| Promise statement | `CONTEXTUAL` | The sentence becomes relevant the moment the faces raise the question, supporting comprehension without competing with the preview |
| Get Started CTA | `CONTEXTUAL` | The commitment is relevant only after the value lands; placing it second enforces value-before-ask in the layout itself |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter hypothesis | A three-bullet feature list (track, insights, plans) as the dominant element |
| Why it loses | A list argues while faces prove — replacing the demonstration with claims forces reading before belief (Jakob: offload text into the image of the verb itself), and three bullets triple the first-run cognitive bill for zero additional trust |
| Chosen anchor | The hero faces preview |

---

## §9. Acceptance (3–6 Given/When/Then)

1. Given first-run routing from `FS-001`, When `FS-002` renders, Then hero faces, one promise, and Get Started are all visible without scrolling on a reference phone.
2. Given `FS-002` renders, When the user has entered nothing (nothing can be entered), Then Get Started is already enabled.
3. Given a tap on Get Started, When the advance fires, Then `FS-003` renders and no data collection has happened yet.
4. Given a system back action, When taken from `FS-002`, Then the user lands on `FS-001`, which advances here again with no beat skipped.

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
- [ ] **[REQUIRED]** The machine handoff gate ran clean: `python {{IDE_CONFIG_DIR}}scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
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
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§10)
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10); N/A — not an entry-point screen (`FS-001` owns routing)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10); N/A — zero-input beat by contract
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
