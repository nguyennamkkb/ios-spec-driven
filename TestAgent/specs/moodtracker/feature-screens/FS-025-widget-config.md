# Feature Screen — `FS-025` Widget Config

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-025`
- **PRD feature group**: Integrations & Widgets
- **Trace**: `UC-014` (interactive home-screen widget for check-in and streak, 1 free / unlimited Premium) **+ `EI-001`** (the capture action dominates — the widget is capture outside the app, and its config chooses what the widget captures)
- **Status**: Draft
- **Necessity**: `distinct-object` (the widget family with sizes, content, and entitlement states is a distinct configurable object living outside the app)
- **Wireframe**: `WF-025` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-016` widget row (no params); iOS widget gallery deep link (param: size family)
- **Exit targets**: returns to `FS-016` on done; the iOS gallery completes outside the app with the choice reflected here
- **Back behavior**: back applies nothing new (preview reverts to the installed widget); confirmed choices persist immediately
- **Route table + time budget**: N/A with reason — not an entry-point screen (a companion configuration)

## §3. Sections + Components

1. **Size gallery** — small, medium, large widget previews with live streak and stamp content; minimum evidence is seeing your own state in each size before choosing
   - touch target: size cells 44pt minimum with full-cell preview tap
   - safe-area notes: gallery scrolls below the header; previews scale without clipping at AX5
2. **Content choice** — stamp-only vs streak-plus-stamp content per size; grouped as the behavior decision distinct from the size decision
   - touch target: content options 48pt with full-row selection
   - safe-area notes: below the gallery; wraps at 390pt width without overflow
3. **Entitlement marks** — one-free vs unlimited-Premium marks per size with the comparison path; grouped on the cell because entitlement is per-size truth
   - touch target: locked sizes open the paywall on the same 44pt tap (a path, never a dead end)
   - safe-area notes: marks sit inside the cell's safe region across locales

## §4. Fields (typed)

n/a — size and content choices are §5 selections; no typed input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Preview widget | `F-053` | tap size / content | always | none | live preview with user data + `[Haptic §3.0 Selection]` | never fails (local render) |
| Confirm widget choice | `F-054` | tap confirm | size chosen and entitled (one free, rest Premium) | brief apply | choice instructs the gallery + `[Toast §2.1]` | apply-failed → previous choice kept with inline retry |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — sizes render from the bundle synchronously; nothing loads
- **content**: gallery + content choice + marks (normal configuration)
- **empty**: N/A with reason — the size set is fixed inventory, never data-empty
- **error**: apply failure keeps the previous choice with inline retry; the installed widget is untouched
- **offline**: full function (widgets are local)
- **permission-denied**: N/A with reason — widget install needs no permission (gallery owns its own flow)

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| apply-failed | UI copy: "Widget choice didn't save — still on your current one." | inline retry; installed widget untouched |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Size gallery | `IMMEDIATE` | It answers the screen's central question — what lives on my home screen — with the user's own streak as the proof |
| Content choice | `CONTEXTUAL` | Behavior becomes relevant once a size is chosen; sizes constrain content, so the order must follow the constraint |
| Entitlement marks | `SECONDARY` | The one-free rule must be visible without turning configuration into a sales surface |
| Confirm control | `CONTEXTUAL` | Commitment is relevant once size and content read right; premature confirmation would lock an unseen widget |

**Counter Hypothesis** — the alternative was a text list of widget names ("Small Stamp", "Medium Streak") with no preview. It loses because home-screen objects cannot be chosen blind — size and glanceability are spatial decisions names cannot carry; live preview with real user data is the only honest evidence.

| | |
|---|---|
| Counter hypothesis | Text list of widget names, no preview |
| Why it loses | Spatial home-screen decisions cannot be made from names; blind choices get removed within a day |
| Chosen anchor | Size gallery |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the config opens When rendered Then each size previews with the user's live streak and stamp state
2. Given a locked size tap When confirmed Then the paywall opens with the widget choice preserved
3. Given an apply failure When it occurs Then the installed widget stays untouched with an inline retry
4. Given a free user When choosing Then exactly one widget applies with the upgrade path stated beside the rest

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
