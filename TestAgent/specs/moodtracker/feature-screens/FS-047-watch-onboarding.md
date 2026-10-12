# Feature Screen — FS-047 Watch Onboarding

## §1. Identity + Trace

- **ID**: `FS-047`
- **PRD feature group**: G6 Watch Companion
- **Trace**: `UC-019` (watch quick log) + `UC-020` (watch complications) + `EI-008` (object reading is headline-first: pairing-status headline first, steps below, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-047`
- **Necessity**: `focus-task`

## §2. Entry / Exit

- **Entry points**: A navigation link from the Companion group of FS-040; a first headset-free pairing completion on the watch side also routes here for the complication guide.
- **Exit targets**: A successful pairing check ends on this screen with the guide unlocked; the troubleshooting control stays inline with no onward screen.
- **Back behavior**: System back returns to FS-040; pairing progress is re-readable on every visit, so nothing is lost by leaving.

## §3. Sections + Components

1. **Pairing status card** — whether a watch is reachable and which model surface it exposes; references `COMP / VerdictCard`; leads because every guide step depends on reachability.
   - touch target: the re-check affordance inside keeps a 44pt target; status text is non-tappable.
   - safe-area notes: the card clears the navigation bar and sensor housing; status lines wrap at large text sizes.
2. **Complication guide steps** — ordered placements for circular and corner surfaces with plain-language positions; grouped as numbered steps because order matters and skipping breaks the outcome.
   - touch target: each step row is 48pt tall; position descriptions are non-tappable text.
   - safe-area notes: steps scroll with content in landscape; rows keep readable margins at compact widths.
3. **Pairing verification control** — re-checks reachability and unlocks the guide on success; references `COMP / CTAPill`; separated from status because it is the screen's single command.
   - touch target: the control is 52pt tall and full width, inside the thumb zone.
   - safe-area notes: the control pins above the home indicator; it stays reachable in landscape.
4. **Troubleshooting row** — common causes for an unreachable watch with inline fixes; placed last because most visits end at the guide.
   - touch target: each fix row is 48pt tall with the full row tappable.
   - safe-area notes: fix rows clear the home indicator; they never hide behind the tab bar.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this screen guides a pairing task with no typed input; watch identity comes from the system link and placements are single-tap confirmations, so no field exists to validate here | n/a | n/a | n/a | n/a |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Re-check watch pairing | `F-033` | tap on the verification control | always enabled | control shows an inline progress state while reachability is probed | status card shows reachable and the guide unlocks with a [Toast §2.1] [Haptic §3.4 Success] | watch_unreachable → "No watch could be reached." + show troubleshooting fixes; pairing_failed → "Pairing could not be verified." + offer Retry |
| Confirm a complication placement | `F-033` | tap on a guide step once the placement is done on the watch | enabled only while a watch is reachable | step marks complete immediately with no blocking state | step shows a checkmark and the next step emphasizes [Haptic §3.1 Light] | watch_unreachable → "No watch could be reached." + collapse the guide back to the status card |

## §6. Screen States

- **loading**: skeleton over the status card while watch reachability is probed.
- **content**: status card, guide steps, verification control, and troubleshooting in their applicable forms.
- **empty**: N/A — the status card always reports a reachability verdict, so there is no empty variant.
- **error**: "Pairing could not be verified." with a Retry control that re-probes reachability.
- **offline**: N/A — the phone-watch link is local; phone network state does not gate pairing or the guide.
- **permission-denied**: N/A — watch pairing uses the system link with no app-level permission state on this screen.

### §6.1 WF State Crosswalk

> WF (Stage 5) uses 7 terms against this section's 6. Same bridge as `Wireframes.md` §2 State Crosswalk — one mapping, stated twice.

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| watch_unreachable | "No watch could be reached." | Show troubleshooting fixes inline; the guide stays collapsed until reachability returns. |
| pairing_failed | "Pairing could not be verified." | Retry re-probes reachability; leaving and returning re-reads the state. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Pairing status card | `IMMEDIATE` | The central question is whether the watch is reachable; nothing else on this screen works until that is answered. |
| Verification control | `CONTEXTUAL` | Becomes the answer the moment the status shows unreachable. |
| Complication guide steps | `PROGRESSIVE` | Unlock in order only after reachability; showing them early invites placements that cannot verify. |
| Troubleshooting row | `SECONDARY` | Needed only on failure; hidden emphasis keeps success visits short. |
| Placement checkmarks | `RARE` | Micro-confirmations glanced at once per step, then ignored. |

| | |
|---|---|
| Counter Hypothesis | Anchor on the complication gallery as the hero, since placements are the visible payoff. |
| Why it loses | Placements cannot verify without reachability; a gallery-first layout invites users into steps that silently fail on an unreachable watch. |
| Chosen anchor | Pairing status card. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given no watch is reachable When FS-047 opens Then the status card shows unreachable with the verification control emphasized.
2. Given the user taps verification When the watch answers Then the guide unlocks with a confirmation toast.
3. Given the watch stays unreachable When probing ends Then troubleshooting fixes appear inline and the guide stays collapsed.
4. Given a reachable watch When the user confirms a placement Then the step shows a checkmark and the next step emphasizes.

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

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
