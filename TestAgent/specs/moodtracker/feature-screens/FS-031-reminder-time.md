# Feature Screen — `FS-031` Reminder Time

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-031`
- **PRD feature group**: Onboarding
- **Trace**: `UC-010` (reminder schedule), `UC-018` (time personalization with defaults + skip) **+ `EI-004`** (the question serves value — a nudge tuned to the user's day, asked after proof, never before)
- **Status**: Draft
- **Necessity**: `distinct-goal` (choosing when the nudge arrives is its own scheduling decision with quiet-hours implications; folding it into Goal would mix profiling with timing)
- **Wireframe**: `WF-031` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-030` on choose or skip (param: goal or default); no other entry — timing follows motivation, never precedes it
- **Exit targets**: `FS-003` on set or skip (first check-in opens with the schedule stored); `FS-005` on fast-path skip-all
- **Back behavior**: back returns to `FS-030` (goal kept as draft until Continue there... goal already stored; back revises it without losing the time draft)
- **Route table + time budget**: N/A with reason — not an entry-point screen (entered only mid-onboarding)

## §3. Sections + Components

1. **Time question** — one line ("When should we nudge you?") with the stepper + day chips in compact form; compact by rule (config screens carry no hero — the spoken sentence is the carrier here)
   - touch target: stepper and day chips 44pt minimum
   - safe-area notes: top-anchored below the header; stepper in the thumb zone per the reference grammar
2. **Spoken sentence** — the live schedule sentence ("Daily at 21:30"); grouped as the contract the user verifies before continuing
   - touch target: sentence non-interactive
   - safe-area notes: below the picker; one line at AX5
3. **Continue bar** — Continue plus Skip; pinned so the schedule commits explicitly, never ambiently
   - touch target: Continue 52pt in the thumb zone; Skip 44pt beside it
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| reminder-time | ISO8601 time (HH:MM) | no — defaults to 21:30 | valid time | time-invalid (unreachable by construction — stepper only) |
| active-days | set of enum (Mon..Sun) | no — defaults to daily | at least one day (chips enforce) | no-days-selected (unreachable by construction) |

> **Onboarding personalization block:** Required? no + defaults (21:30 daily) | Downstream payoff (`FS-020` schedule prefilled; first nudge fires at the chosen time) | Skip behavior (defaults apply silently; `FS-003` opens with the schedule stored).

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Set reminder time | `F-066` | adjust stepper/chips + Continue | always (defaults complete) | none | schedule stored, opens `FS-003` | never fails (local state) |
| Skip reminder time | `F-067` | tap Skip | always | none | defaults apply, opens `FS-003` (or `FS-005` on skip-all) | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — stepper and defaults are bundled; nothing loads
- **content**: question + sentence + continue bar (normal timing profiling)
- **empty**: N/A with reason — defaults always render a complete sentence
- **error**: N/A with reason — stepper-constrained input cannot invalidate; storage failure retries silently with the schedule kept
- **offline**: full function (local-first scheduling)
- **permission-denied**: N/A with reason — timing precedes the permission ask by design (permission comes at `FS-004`)

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| store-failed | none (silent) | silent retry; schedule kept, flow continues (timing never blocks onboarding) |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Time stepper + day chips | `IMMEDIATE` | They answer the screen's central question — when the nudge arrives — and the schedule is the only decision here |
| Spoken sentence | `SECONDARY` | The contract confirms the composition but must not lecture; users verify it in passing, not by reading |
| Continue bar | `CONTEXTUAL` | Commitment is relevant once the sentence reads right; defaults keep it honest without pressure |
| Skip control | `SECONDARY` | Declining must be effortless or timing feels like interrogation; quiet parity with Continue |

**Counter Hypothesis** — the alternative was deferring timing entirely to Settings (no onboarding question). It loses because unnarrated defaults fire at 21:30 for night-shift users and morning people alike, producing instant opt-outs; one timed question with defaults + Skip earns relevance the default cannot guess.

| | |
|---|---|
| Counter hypothesis | No timing question — defaults only, tune later in Settings |
| Why it loses | Blind defaults misfire across chronotypes and trigger opt-outs; relevance must be asked once |
| Chosen anchor | Time stepper + day chips |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the screen opens When rendered Then the stepper shows 21:30 with daily preselected and the sentence matching
2. Given a time change When confirmed Then the schedule stores and First Check-In opens
3. Given Skip When tapped Then defaults apply silently with no penalty copy
4. Given the stored schedule When Reminder Config later opens Then time and days arrive prefilled from onboarding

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
