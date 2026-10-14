# Feature Screen — `FS-005` Home Today

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-005`
- **PRD feature group**: Logging Core
- **Trace**: `UC-001` (≤5s single-tap log), `UC-006` (week/month trend teaser), `UC-007` (free weekly insight teaser) **+ `EI-001`** (the daily capture action dominates its surface)
- **Status**: Draft
- **Necessity**: `persistent-state` (the daily destination users return to; holds today's seal state, streak, and teaser across sessions)
- **Wireframe**: `WF-005` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: tab bar Today tab (no params); `FS-002` Skip path; `FS-004` either choice; `FS-026` on resume (lands with the entry surface open); widget tap (deep entry to the stamp surface)
- **Exit targets**: tab bar to `FS-008` History and `FS-011` Insights; toolbar gear to `FS-016` Settings; `FS-006` for enriched capture
- **Back behavior**: tab root — back does nothing (already root); sheet dismissals return here with state intact
- **Route table + time budget**: N/A with reason — not an entry-point screen (first-run routing lands here but the screen itself is a persistent destination)

## §3. Sections + Components

1. **Mood stamp surface** — the 8-anchor one-tap capture with intensity quick-set; minimum evidence is today's seal state (sealed vs open), dominant carrier is the anchor row per the Day Reel attention law
   - touch target: anchors 44pt minimum; seal control 52pt tall in the thumb zone
   - safe-area notes: surface sits above the tab bar with thumb clearance; reflows at AX5 without horizontal overflow at 390pt width
2. **Streak and week strip** — current streak count plus a 7-frame mini reel linking to full History; grouped as confirmation feedback, never as the dominant anchor (Counter Hypothesis from §1: streak-first rejected)
   - touch target: strip frames 44pt; streak count non-interactive
   - safe-area notes: below the stamp surface; horizontally scrollable with visible edge affordance
3. **Insight teaser** — free weekly letter preview or day-14 countdown vessel when locked; grouped here because the value moment must be visible where the habit lives
   - touch target: teaser opens on 44pt row tap
   - safe-area notes: above the tab bar; collapses to the vessel alone when no letter exists

## §4. Fields (typed)

n/a — capture happens via §5 selection actions; no typed input, no validation, no error keys on this screen.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Stamp today's mood | `F-008` | tap anchor | today unsealed | none | seals entry, streak ticks + `[Haptic §3.4 Success]` + `[Toast §2.1]` | persist-failed → inline retry on the stamp surface |
| Open enriched capture | `F-009` | tap enrich control | always | none | opens `FS-006` with today preselected | never fails (local navigation) |
| Open insight letter | `F-012` | tap teaser | letter unlocked | none | opens `FS-011` at the letter | never fails (local navigation) |
| Review today's entry | `F-011` | tap sealed state | today sealed | none | opens `FS-009` for today | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: skeleton over the stamp surface only (brief local read); streak and teaser hold previous values, never blank
- **content**: stamp surface + streak strip + teaser (normal sealed/unsealed day)
- **empty**: day-zero variant defers to `FS-028` (this screen never renders empty itself)
- **error**: persist-failed shows inline retry on the stamp surface; selections are preserved
- **offline**: full function (local-first; nothing on this screen needs the network)
- **permission-denied**: N/A with reason — no permission gates this screen's content

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| persist-failed | UI copy: "Couldn't seal that — try again." | inline retry on the stamp surface; anchor selection preserved |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Mood stamp surface | `IMMEDIATE` | It answers the screen's central question — today's feeling — within the 5s budget the whole habit depends on |
| Streak and week strip | `SECONDARY` | Confirmation feedback that rewards the seal; promoting it would punish low-energy days, which the vision forbids |
| Insight teaser | `CONTEXTUAL` | Curiosity becomes relevant after the seal; before that it competes with the capture the user came for |
| Settings gear | `SECONDARY` | Infrequent destination reached deliberately; chrome-quiet by the arrangement law |
| Tab bar | `SECONDARY` | Persistent orientation chrome; stable and never shouting over content |

**Counter Hypothesis** — the alternative was a streak-dominant header (flame + count as the hero). It loses because streak-first framing shames missed days and contradicts the "open on your worst days" product truth; the seal action must win, the streak merely confirms.

| | |
|---|---|
| Counter hypothesis | Streak-dominant header: flame and count as the hero anchor |
| Why it loses | Shames low-energy days and inverts the capture-first attention law; retention comes from ease, not pressure |
| Chosen anchor | Mood stamp surface |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given today is unsealed When the user taps a mood anchor Then the entry seals in ≤5s end-to-end with streak feedback
2. Given today is sealed When Home renders Then the sealed state shows with review access and no second seal control
3. Given a letter unlocks When Home renders Then the teaser row opens Insights at that letter
4. Given persistence fails When stamping Then the selection is preserved and an inline retry appears on the stamp surface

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
