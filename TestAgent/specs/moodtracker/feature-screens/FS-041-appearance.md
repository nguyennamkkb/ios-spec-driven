# Feature Screen — FS-041 Appearance

## §1. Identity + Trace

- **ID**: `FS-041`
- **PRD feature group**: G10 Onboarding Premium
- **Trace**: `UC-033` (settings and appearance) + `EI-008` (object reading is headline-first: live preview first, option rows follow, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-041`
- **Necessity**: `distinct-goal`

## §2. Entry / Exit

- **Entry points**: A navigation link from the Personalization group of FS-040; the appearance row carries no parameters because there is a single theme to preview.
- **Exit targets**: The text-size control applies within this screen with no onward navigation; the theme-lock explainer returns to FS-040 on back navigation.
- **Back behavior**: System back returns to FS-040 with the chosen text size already applied; nothing is discarded.

## §3. Sections + Components

1. **Theme lock card** — statement that the single light theme is fixed for readability, with a static preview composition; references `COMP / VerdictCard`; placed first because the lock decision frames everything below it.
   - touch target: the card itself is non-tappable; the explainer link inside keeps a 44pt target.
   - safe-area notes: the preview composition clears the sensor housing; nothing clips at compact widths.
2. **Text-size preview** — sample headline, body, and caption lines rendered at the current size step; references `COMP / SparkTile` for the paired before/after sample tiles; grouped as one card so the effect of a step change reads instantly.
   - touch target: sample lines are non-tappable; surrounding card keeps content clear of the edges.
   - safe-area notes: the tallest size step grows the card downward by scroll, never sideways past the margins.
3. **Size step control** — decrease / increase stepper plus reset; references `COMP / MoodChip` for the step indicator options; kept directly under the preview so cause and effect stay adjacent.
   - touch target: each stepper control is 48pt square, clearing the 44pt floor; the reset control is 44pt tall.
   - safe-area notes: the stepper row stays clear of the home indicator; landscape keeps both controls on one line.
4. **Readability note row** — one-line statement that body text keeps its contrast guarantee at every size step; grouped last as reassurance, not a control.
   - touch target: static text only, no tappable element in this section.
   - safe-area notes: the note wraps to two lines at the largest sizes without colliding with the stepper above.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this screen offers no typed or numeric entry; text size moves through single-tap stepper controls only, so there is no field to type, validate, or reject | n/a | n/a | n/a | n/a |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Step the preview text size up or down | `F-059` | tap on the increase or decrease stepper control | enabled unless the smallest or largest step is already active | preview lines re-render immediately with no blocking state | new size applies across the app with a [Toast §2.1] naming the step [Haptic §3.0 Selection] | appearance_store_failed → "Text size could not be saved." + keep the previous size and offer Retry |
| Reset appearance to defaults | `F-059` | tap on the reset control | enabled whenever the current step differs from the default | preview re-renders immediately with no blocking state | default size restored with a [Toast §2.1] [Haptic §3.1 Light] | appearance_store_failed → "Text size could not be saved." + keep the current size and offer Retry |

## §6. Screen States

- **loading**: brief skeleton over the preview card while the stored size step is read.
- **content**: theme lock card, live preview, and stepper all visible.
- **empty**: N/A — the preview renders built-in sample lines, so there is no user data that could be empty.
- **error**: "Appearance settings could not be read." with a Retry control that re-reads the stored step.
- **offline**: N/A — theme and size live entirely on-device; no network call exists on this screen.
- **permission-denied**: N/A — changing text size requires no system permission.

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
| appearance_store_failed | "Text size could not be saved." | Keep the previous size; Retry re-applies the chosen step without leaving the screen. |
| appearance_read_failed | "Appearance settings could not be read." | Retry re-reads the stored step; the preview shows the default step until it succeeds. |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Text-size preview card | `IMMEDIATE` | The central question is what the new size looks like; the live preview answers it before any control is touched. |
| Size step control | `CONTEXTUAL` | Matters the moment the preview looks wrong, not before. |
| Theme lock card | `CONTEXTUAL` | Explains why no theme switcher exists, read once and then ignored. |
| Reset control | `SECONDARY` | Used rarely, only to undo experimentation. |
| Readability note row | `RARE` | Reassurance copy with no task value on repeat visits. |

| | |
|---|---|
| Counter Hypothesis | Anchor on the theme lock statement as the hero, since the locked theme is the unusual decision. |
| Why it loses | Users open this screen to fix readability; leading with a policy statement forces them past non-actionable copy to reach the preview that actually serves their goal. |
| Chosen anchor | Text-size preview card. |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the stored size step is mid-range When FS-041 opens Then the preview renders sample lines at that step with both stepper directions enabled.
2. Given the user taps the increase control When the largest step is already active Then the control stays disabled and the preview does not change.
3. Given the user changes the step When the store write fails Then the previous size is kept and a Retry control appears.
4. Given the user returns to FS-040 When a new step was applied Then the settings rows reflect the new size without relaunching the app.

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
