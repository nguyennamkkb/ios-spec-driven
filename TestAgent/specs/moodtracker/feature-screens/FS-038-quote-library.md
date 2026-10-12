# Feature Screen — FS-038 Quote Library

## §1. Identity + Trace

- **ID**: `FS-038`
- **PRD feature group**: G9 Motivation System
- **Trace**: `UC-029` (Product Truth source, PRD §5) + `EI-006` (perceptual rationale: empty states show the next action, never blank pastel, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-038`
- **Necessity**: `distinct-object`

## §2. Entry / Exit

- **Entry points**: From Quote Card Detail through the view-all-saved navigation link; from the More tab through the saved-quotes row navigation link. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Row tap navigates to Quote Card Detail with the quote identifier param; back navigation returns to the originating screen.
- **Back behavior**: System back returns to the originating screen; unsaving a quote applies immediately so exit never loses state.

## §3. Sections + Components

1. **Saved list section** — saved quote rows in reverse-chronological save order with text preview and date, grouped as the browsable keepsake collection.
   - touch target: each saved row at 44pt height minimum; row unsave control at 44pt minimum.
   - safe-area notes: section starts below the notch and Dynamic Island; list scrolls vertically clear of the home indicator.
2. **Count header section** — saved count line with a jump-to-today control, grouped as orientation over the collection.
   - touch target: jump-to-today control at 44pt minimum; count line itself carries no target.
   - safe-area notes: header pins below the notch without underlapping the Dynamic Island; no clipping at 390pt width.
3. **Discover section** — discover-today control referencing COMP / CTAPill, grouped last as the next action when the collection runs thin.
   - touch target: discover control at 52pt height minimum inside the thumb zone.
   - safe-area notes: section floats clear of the home indicator and never overlaps the last saved row.

## §4. Fields (typed)

n/a — this screen collects no persisted input. Row selection and unsaving are transient controls handled by §5 actions, and the saved set itself is owned by Quote Card Detail saves.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — no persisted input on this screen; see reason above | — | — | — | — |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Open saved quote | `F-052` | Tap a saved row outside the unsave control | Always enabled when the list finished loading | No loading; navigation is immediate | Quote Card Detail opens for the saved quote | saved-open-failed → §7 row 2 |
| Remove saved quote | `F-051` | Tap the unsave control on a row | Always enabled | Row shows progress inline while the removal writes | Row leaves the list plus [Toast §2.1] with [Recovery §5.1 Undo toast] | saved-remove-failed → §7 row 3 |
| Refresh saved list | `F-052` | Screen appears or user pulls to refresh | Always enabled; read path with no guard | List shows skeleton rows | Saved rows render newest-first | saved-load-failed → §7 row 1 |

## §6. Screen States

- **loading**: Skeleton rows over the saved list while the saved set loads.
- **content**: Count header plus saved rows plus discover control.
- **empty**: Zero saved quotes shows a next-action line plus the discover control leading to today's quote, per the EI-006 thesis.
- **error**: Saved set unreadable → error card with Retry that re-runs the library load.
- **offline**: N/A with reason — saved quotes live in the on-device store with no network dependency.
- **permission-denied**: N/A with reason — browsing and unsaving quotes requests no system permission.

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
| saved-load-failed | Quoted copy: "Saved quotes unavailable — try again." | Retry re-runs the library load [Recovery §5.2 Retry button]; cancel returns to the originating screen |
| saved-open-failed | Quoted copy: "Quote unavailable — try again." | Retry re-opens the detail; cancel stays on the library with data unchanged |
| saved-remove-failed | Quoted copy: "Quote still saved — try again." | Retry re-attempts removal; the undo window restores the row when removal succeeded [Recovery §5.1 Undo toast] |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Saved list section | `IMMEDIATE` | Answers the screen's central question — which quotes were kept — as the collection itself |
| Count header section | `CONTEXTUAL` | Orients over the collection with the saved count once the rows have the eye |
| Discover section | `PROGRESSIVE` | Matters meaningfully when the collection is empty or thin, per the next-action thesis |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the discover section — lead with a dominant discover-today button to grow the collection daily |
| Why it loses | A discover-first layout pushes acquisition over revisiting; users open the library to re-read kept words, so the saved rows must win first glance and discovery follows |
| Chosen anchor | Saved list section |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 3 saved quotes When the library opens Then rows render newest-first with the count line showing 3.
2. Given the unsave control tapped on a row When removal completes Then the row leaves with an undo window restoring it on tap.
3. Given zero saved quotes When the library opens Then the next-action line appears with the discover control.
4. Given a saved row tapped When navigation completes Then Quote Card Detail shows that quote with saved state on.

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
