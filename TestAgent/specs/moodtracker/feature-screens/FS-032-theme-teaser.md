# Feature Screen — `FS-032` Theme Teaser

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-032`
- **PRD feature group**: Onboarding
- **Trace**: `UC-016` (theme preference) **+ `EI-007`** (locked theme breadth reads as value comparison — the teaser is where free users first meet Premium depth)
- **Status**: Draft
- **Necessity**: `distinct-object` (the theme sampler with live user-data previews and entitlement marks is a distinct browsable object, not a settings row)
- **Wireframe**: `WF-032` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-004` on either choice (post-permission breather before the trial ask); no other entry — the teaser sits late, where taste is cheap and curiosity is high
- **Exit targets**: `FS-033` on apply/skip (param: theme or none); `FS-018`-equivalent trial path on locked-theme tap (routes into `FS-033` with theme context, since the dedicated paywall moment follows immediately)
- **Back behavior**: back returns to `FS-004` context (permission state kept); theme preview reverts to stored until applied
- **Route table + time budget**: N/A with reason — not an entry-point screen (entered only late-onboarding)

## §3. Sections + Components

1. **Hero illustration (3:4)** — a vertical illustration of one reel rendered in three theme moods side by side; grouped first because taste is decided by seeing, and this is the last delight before the trial ask
   - touch target: non-interactive illustration (one VoiceOver summary element)
   - safe-area notes: vertical 3:4 field below the headline; scales at AX5 without clipping
   - imagery: `role: illustration` + `alt-intent: convey one reel wearing three theme moods so breadth is felt before the trial`
2. **Theme sampler** — three themes with live user-data previews and entitlement marks; grouped as the try-with-yours proof behind the hero feeling
   - touch target: sampler cells 44pt minimum with full-cell preview tap
   - safe-area notes: below the hero; wraps at 390pt width without overflow
3. **Apply bar** — apply plus skip; pinned so taste commits explicitly with the trial moment next
   - touch target: Apply 52pt in the thumb zone; Skip 44pt beside it
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

n/a — theme choice is a §5 selection; no typed input, no validation, no error keys, no personalization block beyond the choice itself (non-onboarding-pattern: choice, not configuration).

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Preview theme teaser | `F-068` | tap sampler cell | always | none | live preview with user data | never fails (local render) |
| Decide theme teaser | `F-069` | tap Apply or Skip | theme previewed (Apply) or always (Skip) | brief apply | theme live or default kept, opens `FS-033` | apply-failed → previous theme kept with inline retry |
| Open trial from locked theme | `F-070` | tap locked cell | theme locked | none | opens `FS-033` with theme context | never fails (local navigation) |

> Note: `F-070` is primarily claimed by `FS-033`; its cite here covers the locked-theme entry path to the same trial object.

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — sampler renders from the bundle synchronously; nothing loads
- **content**: hero + sampler + apply bar (normal teaser)
- **empty**: N/A with reason — the theme set is fixed inventory
- **error**: apply failure keeps the previous theme with inline retry; previews never corrupt state
- **offline**: full function (themes bundled; entitlement receipt-local)
- **permission-denied**: N/A with reason — taste needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| apply-failed | UI copy: "Theme didn't apply — still on your current one." | inline retry on apply; stored theme untouched |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Hero illustration (value proof: shows one reel in three theme moods with the live sampler beneath, which is evidence of Premium breadth rather than decoration) | `IMMEDIATE` | It answers the screen's central question — how much richer could this feel — at the exact moment curiosity peaks before the trial |
| Theme sampler | `CONTEXTUAL` | Trying becomes relevant once breadth is felt; leading with cells would ask choosing before convincing |
| Apply bar | `CONTEXTUAL` | Taste commits once a preview convinces; rushing apply would cheapen the delight this screen exists to stage |
| Locked marks | `SECONDARY` | Premium breadth must read as invitation at the trial's doorstep, never as a wall inside onboarding |

**Counter Hypothesis** — the alternative was skipping taste entirely (straight from permission to trial). It loses because an unbroken ask-chain (permission → money) with no delight between reads as extraction; one delightful minute of taste reframes the trial as unlocking beauty already glimpsed, which is the only honest way to ask for money on day zero.

| | |
|---|---|
| Counter hypothesis | No teaser: permission straight to trial ask |
| Why it loses | Unbroken ask-chain reads as extraction; trial converts worse without glimpsed value |
| Chosen anchor | Hero illustration |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given post-permission entry When the teaser renders Then hero, sampler, Apply and Skip are visible without scrolling on a reference phone
2. Given a sampler tap When previewed Then the theme renders with the user's own data without applying it
3. Given a locked-cell tap When confirmed Then the trial screen opens with that theme as context
4. Given an apply failure When it occurs Then the previous theme stays live with an inline retry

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
