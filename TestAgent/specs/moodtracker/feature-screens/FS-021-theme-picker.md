# Feature Screen — `FS-021` Theme Picker

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-021`
- **PRD feature group**: Settings & Data
- **Trace**: `UC-016` (theme setting), `UC-015` (premium seasonal themes gate the entitlement behind the paywall comparison) **+ `EI-007`** (locked themes read as value comparison — the picker is where free users meet Premium breadth)
- **Status**: Draft
- **Necessity**: `distinct-object` (the theme collection with live preview and entitlement states is a distinct browsable object, not a settings row)
- **Wireframe**: `WF-021` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-016` theme row (no params); `FS-019` unlock-list theme row for new Premium users (param: premium)
- **Exit targets**: returns to `FS-016` on done with the theme applied; `FS-018` on locked-theme tap (value-moment comparison)
- **Back behavior**: back applies nothing new (preview reverts to the stored theme); applied themes persist immediately on apply
- **Route table + time budget**: N/A with reason — not an entry-point screen (a preference destination)

## §3. Sections + Components

1. **Theme gallery** — available themes with live reel-and-letter preview per theme; minimum evidence is seeing your own data in each theme before choosing
   - touch target: theme cells 44pt minimum with full-cell preview tap
   - safe-area notes: gallery scrolls below the header; previews never clip at AX5 sizes
2. **Entitlement marks** — free vs Premium badges on each theme with the locked tap path; grouped on the cell because entitlement is per-theme truth, not a footnote
   - touch target: locked cells open the paywall on the same 44pt tap (no dead taps — locked is a path, not a wall)
   - safe-area notes: marks sit inside the cell's safe region across locales
3. **Apply bar** — apply action with the current-theme state; pinned so commitment is explicit, never ambient
   - touch target: full-width control, 52pt tall, inside the thumb zone
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

n/a — theme choice is a §5 selection; no typed input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Preview theme | `F-045` | tap theme cell | always | none | live preview with user data + `[Haptic §3.0 Selection]` | never fails (local render) |
| Apply theme | `F-046` | tap apply | theme previewed and entitled (free, or Premium active) | brief apply | theme live everywhere + `[Toast §2.1]` | apply-failed → previous theme kept with inline retry |
| Open paywall from locked theme | `F-040` | tap locked cell | theme locked | none | opens `FS-018` framed on theme value | never fails (local navigation) |

> Note: `F-040` is primarily claimed by `FS-018`; its cite here covers the locked-theme entry path to the same restore/purchase object.

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — themes render from the bundle synchronously; nothing loads
- **content**: gallery + marks + apply bar (normal browsing)
- **empty**: N/A with reason — the theme set is fixed inventory, never data-dependent
- **error**: apply failure keeps the previous theme with inline retry; previews never corrupt state
- **offline**: full function (themes are bundled; entitlement checks are receipt-local)
- **permission-denied**: N/A with reason — themes need no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| apply-failed | UI copy: "Theme didn't apply — still on your current one." | inline retry on apply; stored theme untouched |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Theme gallery | `IMMEDIATE` | It answers the screen's central question — what could my app look like — with the user's own data as the proof |
| Entitlement marks | `SECONDARY` | Premium breadth must be visible as value comparison without turning browsing into a sales pitch |
| Apply bar | `CONTEXTUAL` | Commitment is relevant once a preview convinces; an always-loud apply would rush a taste decision |
| Current-theme state | `SECONDARY` | Orientation for return visits; quiet confirmation, never competing with discovery |

**Counter Hypothesis** — the alternative was a settings dropdown (theme names in a list, no preview). It loses because taste decisions without live preview produce regret-applies and support burden; seeing your own reel in each theme is the decision evidence a name list cannot give.

| | |
|---|---|
| Counter hypothesis | Name-list dropdown: theme names without preview |
| Why it loses | Taste without evidence produces regret-applies; names cannot carry visual decisions |
| Chosen anchor | Theme gallery |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the gallery opens When rendered Then each theme previews with the user's own reel data
2. Given a locked theme tap When confirmed Then the paywall opens framed on theme value with the gallery state kept
3. Given an apply failure When it occurs Then the previous theme stays live with an inline retry
4. Given a Premium user When browsing Then no locked marks appear and apply is immediate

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
