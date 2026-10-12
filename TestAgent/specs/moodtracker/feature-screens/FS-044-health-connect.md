# Feature Screen — FS-044 Health Connect

## §1. Identity + Trace

- **ID**: `FS-044`
- **PRD feature group**: G8 Privacy Lock Health
- **Trace**: `UC-027` (HealthKit two-way sync) + `EI-008` (object reading is headline-first: authorization-status headline first, re-auth path below, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-044`
- **Necessity**: `focus-task`

## §2. Entry / Exit

- **Entry points**: A navigation link from the Privacy and data group of FS-040; the health row caption previews whether authorization is active.
- **Exit targets**: The authorization control opens the system Health app for category approval and returns here on completion; the revoked-state guidance control opens system Settings for re-authorization.
- **Back behavior**: System back returns to FS-040; authorization results apply on return with no confirmation step.

## §3. Sections + Components

1. **Authorization status card** — whether State of Mind read and write are active, with a status indicator; references `COMP / BadgeDisc` and `COMP / VerdictCard`; leads because authorization is the gate for everything below.
   - touch target: informational card; the indicator keeps a 44pt target for VoiceOver focus.
   - safe-area notes: the card clears the navigation bar and sensor housing; status lines wrap without truncation at large text sizes.
2. **Sample merge preview** — counts of recently merged Health samples and the last merge time; grouped under the status card as evidence that the link is alive.
   - touch target: static figures only, no tappable element in this section.
   - safe-area notes: figures keep readable margins at compact widths; the section scrolls with content in landscape.
3. **Authorization control** — request or manage HealthKit access; references `COMP / CTAPill`; separated from status because it is the single command of this screen.
   - touch target: the control is 52pt tall and full width, inside the thumb zone.
   - safe-area notes: the control sits above the home indicator with clearance that survives rotation.
4. **Revoked-state guidance** — what stops working when permission is revoked and how to restore it; shown in full only while authorization is missing, summarized otherwise.
   - touch target: the system-Settings link is 44pt tall.
   - safe-area notes: guidance never hides behind the home indicator; links stay reachable by scroll in landscape.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this screen takes no typed input; category approval happens in the system Health app and merge results are system-recorded, so no field exists to validate here | n/a | n/a | n/a | n/a |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Request HealthKit authorization | `F-047` | tap on the authorization control | always enabled | control shows an inline progress state until the system flow returns | status card shows active authorization with a [Toast §2.1] [Haptic §3.4 Success] | health_denied → "Health access was not granted." + show revoked-state guidance; health_unavailable → "Health data is unavailable on this device." + keep prior state |
| Re-check authorization status | `F-047` | tap on the re-check affordance in the status card | enabled only after returning from the system flow or guidance | card shows skeleton values briefly | status and merge preview refresh from the store [Haptic §3.1 Light] | merge_failed → "Recent Health samples could not be merged." + keep prior preview and offer Retry |

## §6. Screen States

- **loading**: skeleton over the status card while authorization state and merge metadata are read.
- **content**: status card, merge preview, authorization control, and guidance in their applicable forms.
- **empty**: N/A — authorization state always has a value; the no-samples case is covered by the merge preview line, not an empty screen.
- **error**: "Health status could not be read." with a Retry control that re-reads local authorization metadata.
- **offline**: N/A — HealthKit lives on-device; this screen performs no network call.
- **permission-denied**: shown when Health access is refused or revoked — full revoked-state guidance with the re-authorization path and a plain-language list of paused behaviors.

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
| health_denied | "Health access was not granted." | Show revoked-state guidance; the system-Settings control offers the re-authorization path. |
| health_unavailable | "Health data is unavailable on this device." | Keep prior state; guidance explains the device limitation with no retry. |
| merge_failed | "Recent Health samples could not be merged." | Keep the prior preview; Retry re-runs the merge without leaving the screen. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Authorization status card | `IMMEDIATE` | The central question is whether the Health link is active; the card answers it before anything else. |
| Authorization control | `CONTEXTUAL` | Becomes the answer the moment the status shows inactive. |
| Sample merge preview | `SECONDARY` | Proof of life for users who want evidence, not needed for the authorization decision. |
| Revoked-state guidance | `PROGRESSIVE` | Expands only while authorization is missing; summarized otherwise. |
| System-Settings link | `RARE` | Leaves the app and is needed only after refusal or revocation. |

| | |
|---|---|
| Counter Hypothesis | Anchor on the sample merge preview as the hero, since merge counts prove the integration works. |
| Why it loses | Counts mean nothing while authorization is unresolved; leading with evidence forces unauthenticated users past numbers to find the control that unblocks them. |
| Chosen anchor | Authorization status card. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given Health access was never requested When FS-044 opens Then the status card shows inactive with the authorization control emphasized.
2. Given the user completes the system flow When returning to this screen Then the status card shows active with a confirmation toast.
3. Given the user refuses access When the result returns Then the permission-denied state lists paused behaviors with the re-authorization path.
4. Given a merge failure When the re-check completes Then prior preview values stay visible with a Retry control.
5. Given authorization is active When the merge preview loads Then it shows sample counts with the last merge time.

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
