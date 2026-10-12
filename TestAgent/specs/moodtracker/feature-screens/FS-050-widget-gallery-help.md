# Feature Screen — FS-050 Widget Gallery Help

## §1. Identity + Trace

- **ID**: `FS-050`
- **PRD feature group**: G5 Widgets and Reminders
- **Trace**: `UC-016` (Home / Lock / StandBy widgets) + `EI-008` (object reading is headline-first: layout previews first, instructions follow, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-050`
- **Necessity**: `distinct-goal`

## §2. Entry / Exit

- **Entry points**: A navigation link from the Companion group of FS-040; installation itself happens in the system gallery, so no system-gallery control is offered here.
- **Exit targets**: The layout instructions stay inline on this screen; the deep-link test control opens the check-in view to prove the tap-through works.
- **Back behavior**: System back returns to FS-040; reading guidance leaves no state behind.

## §3. Sections + Components

1. **Layout previews with family switcher** — Home, Lock, and StandBy family switcher plus small and medium Home, rectangular and circular Lock, and StandBy presentations described with tap-through behavior; grouped first because choosing a surface precedes all instructions.
   - touch target: the family switcher keeps 44pt segment targets; each layout card is 52pt tall with the full card tappable to reveal its steps, clearing the 44pt floor.
   - safe-area notes: cards clear the navigation bar and sensor housing; preview lines wrap at large text sizes without clipping.
2. **Add instructions** — ordered system steps per selected layout; shown for one layout at a time so Home, Lock, and StandBy steps never mix.
   - touch target: instruction rows are non-tappable text; the layout switcher above keeps 44pt targets.
   - safe-area notes: steps scroll with content in landscape; rows keep readable margins at compact widths.
3. **Deep-link test control** — fires the widget tap-through to prove installation works; references `COMP / CTAPill`; separated from guidance because it tests the device, not reading comprehension.
   - touch target: the control is 52pt tall and full width, inside the thumb zone.
   - safe-area notes: the control pins above the home indicator; it stays reachable in landscape.
4. **Refresh note row** — one-line statement of the timeline refresh behavior after a new entry; placed last as background truth for users wondering why a widget lags.
   - touch target: static text only, no tappable element in this section.
   - safe-area notes: the note clears the home indicator and wraps cleanly at large text sizes.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this screen teaches installation with no input; layout choice is a single-tap preview switch and system installation happens outside the app, so no field exists to validate here | n/a | n/a | n/a | n/a |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Preview a layout family | `F-038` | tap on a layout card | always enabled | steps swap immediately with no blocking state | the chosen layout's add steps appear [Haptic §3.0 Selection] | gallery_content_missing → "Those instructions are unavailable." + keep the prior layout visible |
| Test the widget tap-through | `F-038` | tap on the deep-link test control | always enabled | control shows an inline progress state briefly | the check-in view opens as a widget tap would open it [Haptic §3.1 Light] | deeplink_failed → "The check-in view could not open." + stay on this screen and offer Retry |

## §6. Screen States

- **loading**: skeleton over the layout cards while the bundled guidance content is read.
- **content**: layout previews, add steps, test control, and refresh note all visible.
- **empty**: N/A — guidance is bundled content that always renders; the no-widget-installed case is the normal start, not an empty screen.
- **error**: "Widget help could not be loaded." with a Retry control that re-reads the bundled content.
- **offline**: N/A — all guidance is on-device bundled content with no network dependency.
- **permission-denied**: N/A — reading installation guidance requires no system permission.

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
| gallery_content_missing | "Those instructions are unavailable." | Keep the prior layout's steps visible; Retry re-reads the bundled content. |
| deeplink_failed | "The check-in view could not open." | Stay on this screen; Retry re-fires the tap-through without changing guidance state. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Layout previews | `IMMEDIATE` | The central question is which surface to install on; the previews answer it before any instruction is read. |
| Add instructions | `CONTEXTUAL` | Read the moment a layout is chosen, never before. |
| Deep-link test control | `SECONDARY` | Verification for users who installed already; first-time readers skip it. |
| Refresh note row | `RARE` | Background truth consulted only when a widget looks stale. |

| | |
|---|---|
| Counter Hypothesis | Anchor on the add instructions as the hero, since installation steps are the actionable content. |
| Why it loses | Steps differ per surface; leading with one family's steps forces Home users past Lock instructions (and vice versa), while previews let each user pick their surface first. |
| Chosen anchor | Layout previews. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the screen opens When guidance loads Then all layout families appear with the Home steps shown first.
2. Given the user taps the Lock layout card When the swap completes Then the Lock add steps replace the Home steps.
3. Given the user taps the test control When the tap-through fires Then the check-in view opens exactly as a widget tap would open it.
4. Given bundled content cannot be read When loading finishes Then the error message with Retry appears.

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
