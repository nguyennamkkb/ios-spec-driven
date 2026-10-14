# Feature Screen — `FS-017` Data Management

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-017`
- **PRD feature group**: Settings & Data
- **Trace**: `UC-016` (delete-all ≤3 taps, export JSON/CSV on-device) **+ `EI-005`** (control is felt as private-by-default — data leaves only by explicit hand)
- **Status**: Draft
- **Necessity**: `distinct-goal` (data portability and destruction is its own goal with its own gravity; folding it into Settings rows would put erasure beside casual toggles)
- **Wireframe**: `WF-017` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-016` data row (no params); `FS-014` full-range entry for personal-data export (param: full range)
- **Exit targets**: returns to `FS-016` on done; share sheet on export; app reset to `FS-001` path after confirmed erasure
- **Back behavior**: back abandons nothing (exports complete independently; erasure requires its own confirm, never inherited)
- **Route table + time budget**: N/A with reason — not an entry-point screen (a trust destination inside Settings)

## §3. Sections + Components

1. **Storage readout** — local store size with entry count and sync state; minimum evidence is the honest number before any destructive decision
   - touch target: readout informational; adjacent export control 44pt
   - safe-area notes: top-anchored below the header; numbers wrap at AX5 without clipping
2. **Portability controls** — JSON/CSV export with the on-device note; grouped as the "take your data" path that must be easier than deletion
   - touch target: export controls 48pt with full-row hit areas
   - safe-area notes: middle region; share handoff owned by the OS after generation
3. **Erasure zone** — delete-all with typed-token confirm, spatially last and visually separated; grouped apart because destruction must never sit beside casual controls
   - touch target: erasure entry 48pt; confirm requires typed token plus explicit confirm (no single-tap destruction)
   - safe-area notes: bottom region with extra separation; confirm step never pre-filled

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| erase-confirm-token | string (literal token shown on screen) | yes — must match exactly to arm erasure | exact match, case-sensitive | token-mismatch |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Export personal data | `F-036` | tap export | entries exist | progress with cancel past 1s | share sheet with the file + `[Haptic §3.1 Light]` | generate-failed → inline retry; entries untouched |
| Erase all data | `F-037` | tap erase + token + confirm | token matches | brief wipe confirmation | store wiped, HealthKit revoked, app resets to first-run + `[Haptic §3.3 Heavy]` | wipe-failed → store intact with inline retry; token-mismatch → `[Inline Error §2.3]` under the token field |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: export/wipe progress with cancel (the only loading states)
- **content**: readout + portability + erasure zone (normal trust room)
- **empty**: zero entries shows the readout at zero with export disabled and a logging CTA (erasure hidden — nothing to erase)
- **error**: generation/wipe failures keep all data with inline retry; the store is never half-wiped (atomic per-entry transaction)
- **offline**: full function (all operations local)
- **permission-denied**: N/A with reason — data control needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| token-mismatch | UI copy: "That token doesn't match — check and retry." | inline correction; erasure stays disarmed |
| generate-failed | UI copy: "Export didn't build — retry." | inline retry; entries untouched |
| wipe-failed | UI copy: "Wipe didn't complete — nothing was deleted." | inline retry; store verified intact before reporting |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Storage readout | `IMMEDIATE` | It answers the screen's central question — what of mine is here — before any portability or destruction decision |
| Portability controls | `CONTEXTUAL` | Taking data becomes relevant once its extent is known; leading with export would skip the informed part of consent |
| Erasure zone | `SECONDARY` | Destruction must be findable but spatially and attentionally last; prominence here would invite catastrophe |
| Token field | `PROGRESSIVE` | The token step appears only inside the erasure flow, where friction is the safety feature, not a cost |

**Counter Hypothesis** — the alternative was a single "Delete my data" button beside Export (symmetric danger/utility pair). It loses because symmetry equates destruction with portability and a single tap can end years of history; erasure must be a deliberate multi-step descent while export stays one tap, encoding reversibility into the layout itself.

| | |
|---|---|
| Counter hypothesis | Symmetric pair: Export and Delete as equal sibling buttons |
| Why it loses | Equates destruction with portability; single-tap erasure risks catastrophic mis-taps |
| Chosen anchor | Storage readout |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given stored entries When the surface opens Then the readout names exact size and count before any action
2. Given the export action When it completes Then the share sheet offers the on-device file
3. Given a mismatched token When confirming erasure Then erasure stays disarmed with an inline correction
4. Given confirmed erasure When the wipe completes Then the store is empty, HealthKit is revoked, and first-run begins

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
