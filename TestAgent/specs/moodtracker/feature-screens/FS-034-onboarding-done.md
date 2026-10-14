# Feature Screen — `FS-034` Onboarding Done

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-034`
- **PRD feature group**: Onboarding
- **Trace**: `UC-011` (guided path ends in shelf handoff to Today) **+ `EI-004`** (the arrival is value, not asking — trial state only changes which shelf renders)
- **Status**: Draft
- **Necessity**: `distinct-goal` (closing the guided path with the shelf preview and handoff is its own arrival goal, separate from the trial decision that preceded it)
- **Wireframe**: `WF-034` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-033` on trial start, decline, or restore (param: trial state); no other entry — Done closes the guided path, never stands alone
- **Exit targets**: `FS-005` on begin (with the shelf state reflected: trial unlocks the rack preview, free shows the vessel); tabs never (handoff owns the exit)
- **Back behavior**: no back into the trial (the decision is closed); back into the teaser is disabled — Done is forward-only by design
- **Route table + time budget**: N/A with reason — not an entry-point screen (entered only at guided-path end)

## §3. Sections + Components

1. **Hero illustration (3:4)** — a vertical illustration of the shelf filling with dated letters above an open Today; grouped first because arrival should feel like entering a library built for one reader
   - touch target: non-interactive illustration (one VoiceOver summary element)
   - safe-area notes: vertical 3:4 field below the headline; scales at AX5 without clipping
   - imagery: `role: illustration` + `alt-intent: convey a filling letter shelf above an open today screen as the arrival reward`
2. **Shelf preview** — the actual shelf state (trial: unlocked rack preview; free: vessel with exact count); grouped as the honest inventory of what the path earned
   - touch target: preview non-interactive here (reading continues in the app, not on this screen)
   - safe-area notes: below the hero; wraps at 390pt width without overflow
   - value proof: the trial/free state rendered exactly (rack preview vs vessel count) proves the path ended truthfully — evidence of arrival state, not decoration
3. **Begin bar** — the single handoff into Today; pinned as the only forward motion left
   - touch target: full-width control, 52pt tall, inside the thumb zone
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

n/a — arrival is read, not filled; no typed input, no validation, no error keys, no personalization block (all personalization closed upstream).

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Begin in Today | `F-072` | tap begin | always | none | opens `FS-005` with shelf state reflected + `[Haptic §3.4 Success]` | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — arrival content is bundled/computed locally; nothing loads
- **content**: hero + shelf preview + begin bar (normal arrival, trial or free variant)
- **empty**: N/A with reason — both variants always render (vessel is the free variant, never emptiness)
- **error**: N/A with reason — no fallible operation exists here
- **offline**: full content (local-first arrival)
- **permission-denied**: N/A with reason — arrival needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| (none — Done performs no fallible operation; Begin is a local handoff) | — | — |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Hero illustration | `IMMEDIATE` | It answers the screen's central question — "I arrived somewhere" — with the feeling nine screens of guidance promised |
| Shelf preview (value proof: trial/free state rendered exactly, which is evidence of truthful arrival rather than decoration) | `CONTEXTUAL` | The inventory lands after the feeling; leading with state rows would itemize an arrival that should first be felt |
| Begin bar | `CONTEXTUAL` | Forward motion matters once arrival registers; a louder begin would rush the shelf the path earned |

**Counter Hypothesis** — the alternative was a checklist recap ("You did: goal ✓, reminder ✓, trial ✓") with Begin. It loses because administrative recaps close processes while arrivals open habits; the shelf preview continues the product's own visual language where a checklist speaks office, and continuity into Today matters more than auditability of setup.

| | |
|---|---|
| Counter hypothesis | Checklist recap of setup steps with Begin |
| Why it loses | Closes a process instead of opening a habit; breaks the product's visual language at the handoff moment |
| Chosen anchor | Hero illustration |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given trial-start entry When Done renders Then hero, rack preview, and Begin are visible without scrolling on a reference phone
2. Given decline entry When Done renders Then the vessel with the exact count shows instead of the rack, with no penalty copy
3. Given the Begin tap When confirmed Then Today opens with the shelf state reflected (trial or free)
4. Given VoiceOver When the hero renders Then it is exposed as one summary element with the preview next in rotor order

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
