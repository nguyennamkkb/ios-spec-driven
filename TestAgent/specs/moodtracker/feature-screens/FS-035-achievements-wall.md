# Feature Screen — FS-035 Achievements Wall

## §1. Identity + Trace

- **ID**: `FS-035`
- **PRD feature group**: G9 Motivation System
- **Trace**: `UC-028` (Product Truth source, PRD §5) + `EI-005` (perceptual rationale: streak and progress persist as ambient proof and never alarm, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-035`
- **Necessity**: `distinct-object`

## §2. Entry / Exit

- **Entry points**: From the More tab through the achievements row navigation link; from Home through the badge celebration navigation link with badge identifier param. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Badge tap navigates to Achievement Detail with the badge identifier param; back navigation returns to More or Home.
- **Back behavior**: System back returns to the originating screen; browsing badges writes nothing so exit carries no side effects.

## §3. Sections + Components

1. **Progress header** — unlocked count line plus overall progress ring referencing COMP / ProgressRing, grouped to answer how far the collection has come.
   - touch target: exception — header is read-only proof with no target; the adjacent filter control at 44pt minimum is the section minimum.
   - safe-area notes: header pins below the notch and Dynamic Island; ring keeps clear of large-text growth at 390pt width.
2. **Badge grid** — 22 badge discs referencing COMP / BadgeDisc in unlocked and locked treatments, grouped as the collectible wall itself.
   - touch target: each badge cell at 44pt minimum.
   - safe-area notes: grid scrolls vertically clear of the home indicator; landscape keeps cells tappable without overlap.
3. **Filter row** — group filter controls for streak, volume, and exploration families, grouped as the lens over the wall.
   - touch target: each filter control at 44pt minimum.
   - safe-area notes: row scrolls horizontally within safe bounds and never underlaps the home indicator.

## §4. Fields (typed)

n/a — this screen collects no persisted input. Group filtering is transient selection state handled by §5 actions, and badge progress computes from the on-device store.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — no persisted input on this screen; see reason above | — | — | — | — |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Open badge detail | `F-048` | Tap a badge cell | Always enabled when the wall finished loading | No loading; navigation is immediate | Achievement Detail opens for the tapped badge | badge-open-failed → §7 row 2 |
| Filter wall by family | `F-048` | Tap a filter control | Always enabled | Grid re-renders instantly with no loading | Grid shows only the chosen family with [Haptic §3.0 Selection] | n/a — local filtering cannot fail |
| Refresh wall | `F-048` | Screen appears or user pulls to refresh | Always enabled; read path with no guard | Grid shows skeleton placeholders | Unlocked count and badge states refresh | wall-load-failed → §7 row 1 |

## §6. Screen States

- **loading**: Skeleton placeholders over the header ring and badge grid while badge progress computes.
- **content**: Progress header plus full badge grid plus filter row.
- **empty**: N/A with reason — locked badges render as the collection-to-come with progress hints, so the wall is never empty of content.
- **error**: Badge progress unreadable → error card with Retry that re-runs the wall load.
- **offline**: N/A with reason — badges compute on-device with no network dependency.
- **permission-denied**: N/A with reason — viewing the wall requests no system permission.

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
| wall-load-failed | Quoted copy: "Achievements unavailable — try again." | Retry re-runs the wall load [Recovery §5.2 Retry button]; cancel returns to More |
| badge-open-failed | Quoted copy: "Badge unavailable — try again." | Retry re-opens the detail; cancel stays on the wall with data unchanged |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Badge grid | `IMMEDIATE` | Answers the screen's central question — what is earned and what is next — as the collectible wall itself |
| Progress header | `CONTEXTUAL` | Frames the wall with the unlocked count once the collection has the eye |
| Filter row | `SECONDARY` | Narrows the wall by family only after the full collection lands |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the progress header — lead with a large unlocked-count ring celebrating collection progress |
| Why it loses | A ring-first layout celebrates the score instead of the objects; locked badges would read as missing score rather than inviting next goals, which weakens the ambient-proof EI-005 thesis the wall exists to serve |
| Chosen anchor | Badge grid |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 2 of 22 badges unlocked When the wall opens Then the header reads 2 of 22 with 2 badges in unlocked treatment.
2. Given the streak family filter active When the grid renders Then only streak-family badges appear with the rest hidden.
3. Given a badge tap When the detail opens Then it shows that badge's criteria and unlocked date.
4. Given a newly earned badge from today's entry When the wall refreshes Then the badge flips to unlocked within one refresh.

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
