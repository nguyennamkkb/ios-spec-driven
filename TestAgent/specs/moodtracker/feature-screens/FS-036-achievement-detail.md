# Feature Screen — FS-036 Achievement Detail

## §1. Identity + Trace

- **ID**: `FS-036`
- **PRD feature group**: G9 Motivation System
- **Trace**: `UC-028` (Product Truth source, PRD §5) + `EI-005` (perceptual rationale: streak and progress persist as ambient proof and never alarm, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-036`
- **Necessity**: `distinct-object`

## §2. Entry / Exit

- **Entry points**: From Achievements Wall through the badge cell navigation link with badge identifier param; from the badge celebration surface through the view-details navigation link with badge identifier param. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Back navigation returns to Achievements Wall with badge states refreshed.
- **Back behavior**: System back returns to the wall; viewing a badge writes nothing so exit carries no side effects.

## §3. Sections + Components

1. **Badge hero section** — large badge disc referencing COMP / BadgeDisc with title and unlocked date, grouped to honor the earned object first.
   - touch target: exception — hero is read-only honor with no target; the adjacent share control at 44pt minimum is the section minimum.
   - safe-area notes: hero pins below the notch and Dynamic Island; disc scales with large text sizes without clipping at 390pt width.
2. **Criteria section** — requirement line plus progress-to-unlock for locked badges with progress ring referencing COMP / ProgressRing, grouped as the evidence of how the badge was or will be earned.
   - touch target: exception — criteria lines are read-only text with no targets; the section keeps 44pt row height for rhythm.
   - safe-area notes: criteria wraps under maximum text sizes clear of the home indicator.
3. **Actions section** — share control plus back-to-wall control, grouped last as the after-reading moves.
   - touch target: share control and back-to-wall control at 44pt minimum each.
   - safe-area notes: section sits clear of the home indicator; landscape keeps both controls tappable.

## §4. Fields (typed)

n/a — this screen collects no persisted input. Badge identity arrives as a navigation param, and progress toward locked badges computes from the on-device store rather than from user entry.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — no persisted input on this screen; see reason above | — | — | — | — |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| View achievement detail | `F-049` | Screen appears with badge identifier | Always enabled when the identifier resolves | Hero and criteria show skeleton placeholders | Badge hero plus criteria render with [Haptic §3.1 Light] | badge-detail-failed → §7 row 1 |
| Share badge | `F-049` | Tap share control | Enabled only for unlocked badges; locked badges keep share disabled | Share control shows progress inline [Progress Inline §2.7] | System share surface opens with the badge image plus [Toast §2.1] | badge-share-failed → §7 row 2 |
| Return to wall | `F-048` | Tap back-to-wall control or system back | Always enabled | No loading; navigation is immediate | Achievements Wall shows with refreshed states | n/a — navigation cannot fail |

## §6. Screen States

- **loading**: Skeleton over the hero disc and criteria lines while the badge record loads.
- **content**: Badge hero with unlocked date plus criteria or progress-to-unlock plus actions section.
- **empty**: N/A with reason — an unresolvable badge identifier routes to the error state instead of an empty layout.
- **error**: Badge record unreadable → error card with Retry that re-runs the detail load.
- **offline**: N/A with reason — badge records compute on-device with no network dependency.
- **permission-denied**: N/A with reason — viewing and sharing a badge image requests no system permission.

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
| badge-detail-failed | Quoted copy: "Badge details unavailable — try again." | Retry re-runs the detail load [Recovery §5.2 Retry button]; cancel returns to Achievements Wall |
| badge-share-failed | Quoted copy: "Share not ready — try again." | Retry re-renders the badge image; cancel stays on the detail with data unchanged |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Badge hero section | `IMMEDIATE` | Answers the screen's central question — which badge this is and when it was earned — as the honored object |
| Criteria section | `CONTEXTUAL` | Explains how the badge was or will be earned once the object has the eye |
| Actions section | `SECONDARY` | Offers sharing and return moves only after the badge story lands |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the progress-to-unlock bar — lead with a large remaining-effort meter to drive the next session |
| Why it loses | An effort-first layout pressures instead of honors; earned badges would read as finished chores and locked ones as deficits, which contradicts the never-alarming EI-005 thesis this detail exists to serve |
| Chosen anchor | Badge hero section |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given an unlocked 7-day streak badge When the detail opens Then the hero shows the unlocked date with its criteria met.
2. Given a locked badge at 5 of 7 days When the detail opens Then progress-to-unlock shows 5 of 7 with share disabled.
3. Given share tapped on an unlocked badge When rendering completes Then the system share surface opens with the badge image.
4. Given an unreadable badge record When the screen loads Then the error card appears with a Retry control.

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
