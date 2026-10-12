# Feature Screen — FS-042 Privacy Lock

## §1. Identity + Trace

- **ID**: `FS-042`
- **PRD feature group**: G8 Privacy Lock Health
- **Trace**: `UC-025` (Face ID lock) + `EI-008` (object reading is headline-first: lock-status headline first, enablement path below, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-042`
- **Necessity**: `distinct-goal`

## §2. Entry / Exit

- **Entry points**: A navigation link from the Privacy and data group of FS-040; the lock row caption previews whether protection is on or off.
- **Exit targets**: The lock-now control returns the user to the launch gate flow; the enrollment guidance control opens the system Settings app at the Face ID section.
- **Back behavior**: System back returns to FS-040; toggling the lock applies immediately, so there is no unsaved state to confirm.

## §3. Sections + Components

1. **Lock status card** — current protection state with a status indicator; references `COMP / BadgeDisc` and `COMP / VerdictCard`; leads because the on/off verdict is the reason the screen exists.
   - touch target: the card is informational; the status indicator keeps a 44pt target for VoiceOver focus.
   - safe-area notes: the card clears the navigation bar and sensor housing; the verdict line never truncates at large text sizes.
2. **Biometric toggle row** — Face ID / Touch ID / device-passcode switch with a one-line scope note; grouped directly under the status card so state and control read as one unit.
   - touch target: the switch track plus its row form a single 52pt tappable area, clearing the 44pt floor.
   - safe-area notes: the row keeps readable margins in portrait and landscape; the scope note wraps without touching the switch.
3. **Lock-now control** — immediate re-lock without waiting for backgrounding; references `COMP / CTAPill`; separated from the toggle because it is a momentary command, not a persistent setting.
   - touch target: the control is 52pt tall and full width, inside the thumb zone.
   - safe-area notes: the control sits above the home indicator with clearance that survives rotation.
4. **Enrollment and fallback guidance** — steps for a device with no biometrics enrolled plus the device-passcode fallback note; shown in full only when enrollment is missing, summarized otherwise.
   - touch target: the system-Settings link is 44pt tall.
   - safe-area notes: guidance scrolls with the screen in landscape; links never hide behind the home indicator.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this screen takes no typed input; authentication executes through system biometrics and the device passcode, so no secret is ever entered or validated here | n/a | n/a | n/a | n/a |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Turn the privacy lock on or off | `F-045` | tap on the biometric toggle row | enabled when the device can evaluate policy (biometrics enrolled or passcode set) | switch animates to the new position with no blocking state | status card updates with a [Toast §2.1] confirming the new state [Haptic §3.4 Success] | biometric_not_enrolled → "No Face ID or passcode is set up on this device." + open enrollment guidance; lock_store_failed → "The lock setting could not be saved." + revert the switch and offer Retry |
| Lock the app now | `F-045` | tap on the lock-now control | enabled only while the lock is on | app gates immediately with no blocking state | launch gate appears and requires authentication [Haptic §3.3 Heavy] | lock_store_failed → "The app could not lock right now." + stay on this screen and retry |

## §6. Screen States

- **loading**: skeleton over the status card while the stored lock flag and biometric availability are read.
- **content**: status card, toggle row, lock-now control, and guidance in their applicable forms.
- **empty**: N/A — the lock flag always has a value, so there is no empty variant of this screen.
- **error**: "Lock settings could not be read." with a Retry control that re-reads the stored flag.
- **offline**: N/A — lock evaluation is entirely on-device; connectivity changes nothing on this screen.
- **permission-denied**: shown when the user refuses Face ID for the app or no biometrics are enrolled — enrollment guidance plus the device-passcode fallback, with a control that opens system Settings.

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
| biometric_not_enrolled | "No Face ID or passcode is set up on this device." | Show enrollment guidance; the system-Settings control deep-links to the Face ID section. |
| biometric_denied | "Face ID permission was refused, so the lock cannot use it." | Offer the device-passcode fallback; the system-Settings control re-requests permission. |
| lock_store_failed | "The lock setting could not be saved." | Revert the switch to its prior position; Retry re-applies the tap without leaving the screen. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Biometric toggle row | `IMMEDIATE` | The central question is whether the lock is on; the toggle both states and changes the answer. |
| Lock status card | `CONTEXTUAL` | Confirms the toggle result at a glance, secondary once the toggle position is understood. |
| Lock-now control | `SECONDARY` | A momentary command used far less often than the persistent setting. |
| Enrollment and fallback guidance | `PROGRESSIVE` | Appears in full only when enrollment is missing; summarized otherwise. |
| System-Settings link | `RARE` | Leaves the app and is needed only during initial setup or after refusal. |

| | |
|---|---|
| Counter Hypothesis | Anchor on the lock-now command as the hero, since immediate locking feels like the most protective gesture. |
| Why it loses | Most visits serve the persistent on/off decision; a command-first layout forces users past an action they rarely take to reach the setting they came to change. |
| Chosen anchor | Biometric toggle row. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the lock is off and biometrics are enrolled When the user taps the toggle Then the status card shows protected with a confirmation toast.
2. Given no biometrics are enrolled When this screen opens Then the full enrollment guidance appears with a control to system Settings.
3. Given the user refuses Face ID for the app When returning to this screen Then the permission-denied state names the device-passcode fallback.
4. Given the lock is on When the user taps the lock-now control Then the launch gate appears immediately and demands authentication.
5. Given the store write fails When the user toggles the lock Then the switch reverts and a Retry control appears on this screen.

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
