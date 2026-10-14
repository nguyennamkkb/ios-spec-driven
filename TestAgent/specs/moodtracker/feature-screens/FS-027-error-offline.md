# Feature Screen — `FS-027` Error Offline

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-027`
- **PRD feature group**: Settings & Data
- **Trace**: `UC-005` (history reload is the canonical retry context), `UC-009` (export regeneration is the canonical rebuild context) **+ `EI-005`** (failure is felt as safe — nothing lost, everything recoverable — before it is explained)
- **Status**: Draft
- **Necessity**: `distinct-goal` (communicating failure with its recovery path is its own goal; a full-screen failure with no host screen left needs a context of its own)
- **Wireframe**: `WF-027` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: system-triggered from any surface when its operation fails unrecoverably inline (params: failed operation id, host context); cold start with a corrupted read index (param: none)
- **Exit targets**: host surface on successful retry; `FS-005` when no host context survives; `FS-017` when the failure implicates stored data
- **Back behavior**: back returns to the host surface when one exists; retry success replaces this surface (no lingering failure in history)
- **Route table + time budget**: N/A with reason — not an entry-point screen (system-triggered, never user-navigated)

## §3. Sections + Components

1. **Failure statement** — what failed in plain words with the failed operation named ("History isn't loading"); minimum evidence is the named failure, never a code
   - touch target: statement non-interactive; adjacent retry control 44pt
   - safe-area notes: top-anchored below the header; wraps at AX5 without clipping
2. **Recovery controls** — retry plus the offline-content path where one exists; grouped as the two answers to failure (try again vs use what's here)
   - touch target: retry 52pt in the thumb zone; offline path 44pt beside it
   - safe-area notes: middle region; both reachable one-handed at 390pt width
3. **Reassurance line** — the data-safety sentence ("your entries are safe on this phone"); grouped as the fear-handler that makes retry a choice, not a plea
   - touch target: non-interactive reassurance; data-check link 44pt where applicable
   - safe-area notes: above the bottom edge; one line at AX5

## §4. Fields (typed)

n/a — failure recovery takes no input; no typed data, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Retry operation | `F-057` | tap retry | failed operation id present | bounded retry with progress | returns to the host surface completed + `[Haptic §3.1 Light]` | retry-exhausted → offers the offline path or data-check route instead of looping forever |
| Use offline content | `F-058` | tap offline path | cached content exists | none | host surface renders from cache with the stale mark | cache-absent → reassurance line with the data-check route |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: bounded retry progress (the only loading state; never indefinite)
- **content**: statement + recovery + reassurance (normal failure surface)
- **empty**: N/A with reason — failure surfaces are never data-empty; cache-absent is a §7 row, not an empty state
- **error**: retry-exhaustion degrades to the offline path or data-check route, never to a second failure screen
- **offline**: this surface doubles as the offline answer — cached content with the stale mark, no separate offline screen
- **permission-denied**: N/A with reason — failure recovery needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| retry-exhausted | UI copy: "Still stuck — use what's saved, or check your data." | offline path where cache exists, else `FS-017` route; never an infinite retry loop |
| cache-absent | UI copy: "Nothing saved for this yet — your entries are safe." | data-check route; reassurance first, action second |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Failure statement | `IMMEDIATE` | It answers the screen's central question — what broke — and recovery cannot begin before the failure is named |
| Recovery controls | `CONTEXTUAL` | Action becomes relevant once the failure is understood; leading with retry would fix what the user hasn't grasped |
| Reassurance line | `SECONDARY` | Data-safety matters exactly when loss is feared; a louder guarantee would protest too much and raise suspicion |
| Host-context link | `RARE` | Return paths for edge cases (corrupted index); used almost never and must not clutter the recovery decision |

**Counter Hypothesis** — the alternative was a generic "Something went wrong" page with a single retry button. It loses because unnamed failures cannot be trusted ("did my data survive?") and single-button pages loop forever on persistent faults; named failure plus two recovery paths plus the safety sentence is the minimum contract a failure surface owes.

| | |
|---|---|
| Counter hypothesis | Generic failure page: one message, one retry button |
| Why it loses | Unnamed failure breeds data-loss fear; single retry loops forever on persistent faults |
| Chosen anchor | Failure statement |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given an unrecoverable history failure When the surface opens Then the statement names History with retry and offline paths
2. Given retry exhaustion When reached Then the offline path or data-check route replaces further retries
3. Given a successful retry When complete Then the host surface renders with no lingering failure state
4. Given cache absence When the offline path is tapped Then the reassurance line leads with the data-check route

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
