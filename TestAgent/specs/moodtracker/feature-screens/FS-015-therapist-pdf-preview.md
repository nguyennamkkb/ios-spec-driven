# Feature Screen — `FS-015` Therapist PDF Preview

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-015`
- **PRD feature group**: Export & Sharing
- **Trace**: `UC-009` (one-page clinician summary generated on-device) **+ `EI-006`** (the proof reads as a calm document, not an app screenshot — this surface is that document)
- **Status**: Draft
- **Necessity**: `distinct-object` (the generated clinical document with its timeline, patterns, and share path is a distinct entity from its configuration)
- **Wireframe**: `WF-015` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-014` on generate (param: file package); `FS-011` letter share control (param: letter range)
- **Exit targets**: share sheet on share; `FS-014` on edit-range (configuration preserved); entry surface on done
- **Back behavior**: done closes to the entry surface; the generated file persists in the temporary sandbox until shared or discarded
- **Route table + time budget**: N/A with reason — not an entry-point screen (always opened with a generated package)

## §3. Sections + Components

1. **Document page** — the one-page clinician summary (mood timeline, dominant patterns, sleep overlay) rendered as paper; minimum evidence is the complete readable page before any share action
   - touch target: page is readable via pinch-zoom and VoiceOver rotor; no tap-to-edit on the page itself
   - safe-area notes: page insets clear of the header and share bar; zoom never traps content under chrome
2. **Package line** — format, range, and content summary with the edit-range path; grouped as the receipt proving this is the document the user configured
   - touch target: edit-range control 44pt
   - safe-area notes: below the page; wraps at AX5 without clipping
3. **Share bar** — share and done actions; pinned because the document exists to be handed over
   - touch target: share control 52pt tall in the thumb zone; done 44pt
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

n/a — the document is generated, not filled; corrections route back to configuration or the underlying entries, never to typing here.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Review package | `F-032` | screen open | package present | brief render | full page readable + package line | render-failed → package line with inline retry |
| Share document | `F-033` | tap share | package rendered | system share sheet owned by the OS | file handed to the chosen target + `[Haptic §3.1 Light]` | share-dismissed → returns silently (not a failure); share-failed → inline retry |
| Edit range | `F-030` | tap edit-range | always | none | returns to `FS-014` with configuration intact | never fails (local navigation) |

> FR links attach at function stage — never written here.

> Note: `F-030` is primarily claimed by `FS-014`; its cite here covers the return-to-configuration path on the same configuration object (contextual second surface, per the map's repeat rule).

## §6. Screen States

- **loading**: page render progress for heavy ranges (local render, brief)
- **content**: document page + package line + share bar (normal preview)
- **empty**: N/A with reason — a package always exists when this surface opens (empty ranges are rejected at configuration)
- **error**: render failure shows inline retry with the package line intact; share failures retry without re-rendering
- **offline**: full function (render and share sheet need no network)
- **permission-denied**: N/A with reason — preview needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| render-failed | UI copy: "The preview didn't build — retry." | inline retry; configuration and entries untouched |
| share-failed | UI copy: "Sharing hiccuped — the file is still here." | inline retry on share; file kept in sandbox |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Document page | `IMMEDIATE` | It answers the screen's central question — is this the proof I hand my therapist — and trust depends on reading it before sharing |
| Package line | `SECONDARY` | The receipt confirms scope without competing with the document it describes |
| Share bar | `CONTEXTUAL` | Handover becomes relevant once the page is verified; premature sharing risks handing over the wrong range |
| Edit-range control | `SECONDARY` | Corrections are deliberate and infrequent; a quiet path back beats reconfiguration pressure |

**Counter Hypothesis** — the alternative was share-first (system share sheet immediately on generate, preview optional behind it). It loses because unverified clinical documents get handed over with wrong ranges or unwanted notes, violating the privacy promise; verification must gate handover for a document that leaves the device.

| | |
|---|---|
| Counter hypothesis | Share-first: system sheet on generate, preview optional |
| Why it loses | Unverified ranges and notes leave the device; breaks the on-device trust contract |
| Chosen anchor | Document page |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a generated package When the preview opens Then the full one-page summary is readable before any share action
2. Given the share action When tapped Then the system sheet offers the file with the preview state preserved behind it
3. Given a render failure When it occurs Then the package line persists with an inline retry and no data loss
4. Given the edit-range action When tapped Then configuration reopens with the previous choices intact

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
