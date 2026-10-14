# Feature Screen — `FS-024` Apple Health Connect

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-024`
- **PRD feature group**: Integrations & Widgets
- **Trace**: `UC-013` (HealthKit sleep/steps/HRV reads + State of Mind writes, Premium) **+ `EI-005`** (granular control is felt as private-by-default — each data type is asked separately, never bundled)
- **Status**: Draft
- **Necessity**: `distinct-goal` (granting health-data access type by type is its own consent goal with review scrutiny; folding it into Settings rows would bundle consent)
- **Wireframe**: `WF-024` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-012` connect control when a correlation lacks data (param: missing read); `FS-016` Health row (no params); `FS-011` Premium correlation onboarding (param: rack)
- **Exit targets**: returns to the entry surface with the grant state reflected; denied types route back with the partial-grant state stated
- **Back behavior**: back abandons nothing (grants apply per-type immediately at the OS level); partial grants are valid end states, never errors
- **Route table + time budget**: N/A with reason — not an entry-point screen (a consent destination)

## §3. Sections + Components

1. **Data-use promise** — one line per direction (reads feed correlations on-device; writes enrich Health's State of Mind); grouped first because Health consent requires purpose before permission
   - touch target: promises non-interactive; adjacent grant controls 44pt
   - safe-area notes: top-anchored below the header; wraps at AX5 without clipping
2. **Per-type grant rows** — sleep, steps, HRV reads plus State of Mind write, each with its own purpose line and state; grouped per type because bundled consent is the dark pattern this surface exists to refuse
   - touch target: rows 48pt with full-row grant toggles; denied types show their re-grant path inline
   - safe-area notes: scrollable middle region; purpose lines never truncate at 390pt width
3. **Premium scope note** — the line stating Health sync is Premium with the comparison path; grouped last as entitlement truth beside consent
   - touch target: comparison control 44pt when shown to free users
   - safe-area notes: above the bottom edge; hidden for active Premium users

## §4. Fields (typed)

n/a — grants are §5 OS-level actions; no app-side input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Authorize HealthKit read | `F-051` | tap grant on a read row | HealthKit available | OS consent flow owned by the system | read live for that type + correlations refresh + `[Haptic §3.1 Light]` | system-denied → row shows denied with re-grant path (partial grants valid) |
| Authorize State of Mind write | `F-052` | tap grant on the write row | HealthKit available | OS consent flow owned by the system | sealed moods flow to Health + `[Toast §2.1]` | system-denied → row shows denied; reads unaffected |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — grant states read synchronously; the OS flow owns its own waiting
- **content**: promise + per-type rows + scope note (normal consent surface)
- **empty**: N/A with reason — the type set is fixed inventory, never data-empty
- **error**: N/A with reason — denial is a valid consent outcome with its own row state, never an error
- **offline**: full function (HealthKit is on-device)
- **permission-denied**: this surface IS the permission surface — denied types render their re-grant path inline (soft-block per type, never a screen-level block)

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| healthkit-unavailable | UI copy: "Health isn't available on this phone — correlations use tags instead." | tag-based correlations offered as the full alternative |
| write-conflict | UI copy: "Health already has this day — kept yours, skipped the duplicate." | silent dedupe with the notice; no user decision needed |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Data-use promise | `IMMEDIATE` | It answers the screen's central question — what happens to my health data — and purpose must precede every permission |
| Per-type grant rows | `CONTEXTUAL` | Each type becomes relevant once its purpose is read; a wall of toggles before purpose would bundle consent by fatigue |
| Premium scope note | `SECONDARY` | Entitlement truth for free users; silent for Premium users who never need it |
| Denied re-grant paths | `SECONDARY` | Recovery for changed minds; visible exactly where denial happened, nowhere else |

**Counter Hypothesis** — the alternative was a single "Connect Health" button granting everything at once. It loses because bundled consent violates the granular-control promise, fails review scrutiny for health data, and leaves users unable to revoke one type without killing all; per-type purpose lines are the consent the category demands.

| | |
|---|---|
| Counter hypothesis | Single bundled connect button for all Health data |
| Why it loses | Bundled consent violates granular control; fails health-data review scrutiny; revocation becomes all-or-nothing |
| Chosen anchor | Data-use promise |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the surface opens When rendered Then each data type shows its own purpose line with a separate grant control
2. Given a partial grant When one type is denied Then the other types stay live with the denied row offering re-grant
3. Given Health unavailability When opening Then tag-based correlations are offered as the full alternative
4. Given a free user When viewing the scope note Then the comparison path is one tap away without blocking consent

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
