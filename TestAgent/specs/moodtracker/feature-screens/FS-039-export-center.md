# Feature Screen — FS-039 Export Center

## §1. Identity + Trace

- **ID**: `FS-039`
- **PRD feature group**: G7 History and Export
- **Trace**: `UC-024` (Product Truth source, PRD §5) + `EI-004` (perceptual rationale: insight cards read verdict-first with headline verdict and evidence below, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-039`
- **Necessity**: `focus-task`

## §2. Entry / Exit

- **Entry points**: From the More tab through the export row navigation link; from Timeline through the export navigation link with month filter param; from Stats Dashboard through the share navigation link with chart range param. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Completed export opens the system share surface; cancel returns to the originating screen with options unchanged.
- **Back behavior**: System back abandons option changes and returns; a finished file stays in the temporary store regardless of exit path.

## §3. Sections + Components

1. **Summary section** — verdict line stating what the export will contain with entry count and range, referencing COMP / InsightCard verdict-first grammar, grouped to confirm scope before format choice.
   - touch target: exception — summary is read-only confirmation with no target; the adjacent format control at 44pt minimum is the section minimum.
   - safe-area notes: summary pins below the notch and Dynamic Island; verdict line wraps without clipping at 390pt width.
2. **Format section** — format options for chart image, therapy document, and data file, grouped as the single choice that shapes the output.
   - touch target: each format option at 44pt height minimum.
   - safe-area notes: options keep clear of the home indicator; landscape keeps all three tappable.
3. **Generate section** — range row plus generate control referencing COMP / CTAPill, grouped last as the commit point that renders the file.
   - touch target: range row at 44pt height minimum; generate control at 52pt height minimum inside the thumb zone.
   - safe-area notes: generate control floats clear of the home indicator and stays reachable under large text sizes.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| export_format | enum of image, document, data | yes — the renderer needs a target shape | Must be one of the three offered formats | err_export_format_unknown |
| export_range | YYYY-MM month or trailing-30-days | yes — defaults to trailing 30 days so therapy documents match the PRD table | Month must not be in the future; range must contain at least 1 entry | err_export_range_empty |
| include_photos | boolean | no — defaults to no so files stay light unless asked | Boolean only | err_export_option_invalid |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Share chart image | `F-042` | Tap generate with the image format selected | Enabled when export_range contains at least 1 entry | Generate control shows progress inline [Progress Inline §2.7] | System share surface opens with the rendered image plus [Toast §2.1] and [Haptic §3.4 Success] | export-render-failed → §7 row 1 |
| Export document-data file | `F-043` | Tap generate with the document or data format selected | Enabled when export_range contains at least 1 entry | Generate control shows progress inline with a cancellable state | System share surface opens with the finished file | export-render-failed → §7 row 1 |
| Change export range | `F-043` | Tap the range row | Always enabled | Summary re-derives instantly with no loading | Summary shows the new range with entry count and [Haptic §3.0 Selection] | export-range-empty → §7 row 2 |

## §6. Screen States

- **loading**: Skeleton over the summary while the entry count for the range derives; option rows render immediately.
- **content**: Verdict summary plus format options plus range row plus generate control.
- **empty**: N/A with reason — a range with zero entries disables generation with guidance instead of an empty layout; the options stay visible.
- **error**: Render failure keeps all options with an inline error and Retry on the generate control.
- **offline**: N/A with reason — rendering and sharing run fully on-device with no network dependency.
- **permission-denied**: N/A with reason — generating and sharing a user-initiated file requests no system permission.

### §6.1 WF State Crosswalk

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
| export-render-failed | Quoted copy: "Export not ready — try again." | Retry re-renders with options intact [Recovery §5.2 Retry button]; cancel returns with options unchanged |
| export-range-empty | Quoted copy: "No entries in this range — pick another." | Guidance only; recovery is choosing a range with entries, no retry applies |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Generate section | `IMMEDIATE` | Answers the screen's central question — producing the file — as the single commit point of the focus task |
| Summary section | `CONTEXTUAL` | Confirms what the file will contain once generation intent is set, verdict-first per EI-004 |
| Format section | `SECONDARY` | Shapes the output only after scope is confirmed |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the format section — lead with three large format cards celebrating output choice |
| Why it loses | A format-first layout asks users to choose shape before confirming scope; therapy documents with an empty range would fail late, while the verdict summary plus generate control confirms scope first and fails never |
| Chosen anchor | Generate section |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given trailing 30 days with 20 entries and the image format When the user taps generate Then the share surface opens with the rendered chart image.
2. Given the document format with photos included When the user taps generate Then the finished file contains the 30-day table with photo references.
3. Given a range with zero entries When the screen renders Then generation stays disabled with the empty-range guidance.
4. Given a failed render with options set When the user taps Retry Then options persist and rendering re-attempts.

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
- [x] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIMATE`** (nothing permanently visible by default) (§10)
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
