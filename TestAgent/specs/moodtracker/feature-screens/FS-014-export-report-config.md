# Feature Screen — `FS-014` Export Report Config

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-014`
- **PRD feature group**: Export & Sharing
- **Trace**: `UC-009` (CSV/JSON export + one-page therapist PDF, Premium) **+ `EI-006`** (the proof reads as a calm document — configuration chooses what the document contains)
- **Status**: Draft
- **Necessity**: `focus-task` (choosing format, range, and content for a clinical document needs focused configuration; folding it into History would mix browsing with document design)
- **Wireframe**: `WF-014` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-008` History export control (no params); `FS-011` letter export control (param: letter range); `FS-017` data-export control (param: full range)
- **Exit targets**: `FS-015` on generate (param: configured package); back to the entry surface on cancel with configuration kept for the session
- **Back behavior**: cancel preserves the configuration for the session; completed exports clear the one-shot package but keep format preferences
- **Route table + time budget**: N/A with reason — not an entry-point screen (always opened with an export intent)

## §3. Sections + Components

1. **Format choice** — clinician PDF vs CSV vs JSON, with the one-line consequence of each (therapist-ready page vs raw data vs backup); grouped first because format decides every option below
   - touch target: format options 48pt tall with full-row hit areas
   - safe-area notes: top-anchored below the header; options reflow at AX5 without clipping
2. **Range and content pickers** — date range plus content toggles (sleep overlay, tags, notes inclusion); grouped because the document's clinical value is range × content
   - touch target: range control and toggles 44pt minimum; toggles expose labels, never icon-only
   - safe-area notes: scrollable middle region; no horizontal overflow at 390pt width
3. **Generate bar** — the single commitment with the on-device note ("generated on this phone, nothing uploaded"); the trust line belongs to the commitment it qualifies
   - touch target: full-width control, 52pt tall, inside the thumb zone
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| range-start | ISO8601 date | yes — defaults to 30 days ago | must precede range-end and lie within sealed history | range-invalid |
| range-end | ISO8601 date | yes — defaults to today | must not be future | range-invalid |
| content-flags | set of enum (sleep-overlay, tags, notes) | no — defaults to sleep-overlay on, notes off | at least the mood series is always included | (none — flags cannot invalidate) |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Configure export | `F-030` | change format / range / flags | always | live validation per §4 | configuration preview updates | range-invalid → `[Inline Error §2.3]` under the range control |
| Generate file | `F-031` | tap generate | range valid; Premium for PDF (free for CSV/JSON per PRD freemium line) | progress with cancel past 1s | opens `FS-015` with the package + `[Haptic §3.4 Success]` | generate-failed → inline retry on generate; entitlement-locked → paywall path at the value moment |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: generation progress with cancel (the only loading state; configuration itself never loads)
- **content**: format + range + generate bar (normal configuration)
- **empty**: N/A with reason — with zero sealed days the entry surfaces route here never; the CTA to log appears instead at the source
- **error**: generation failure shows inline retry on generate; configuration preserved
- **offline**: full function (on-device generation, no network)
- **permission-denied**: N/A with reason — export needs no permission (share sheet owns its own target permissions)

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| range-invalid | UI copy: "That range has no sealed days — widen it." | inline correction under the range control; generate disabled until valid |
| generate-failed | UI copy: "The file didn't build — retry." | inline retry on generate; configuration kept |
| entitlement-locked | UI copy: "Clinician PDFs are Premium — see what's inside." | paywall comparison at the value moment; CSV/JSON remain available |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Format choice | `IMMEDIATE` | It answers the screen's central question — what kind of proof am I making — and every option below depends on it |
| Range and content pickers | `CONTEXTUAL` | Document scope becomes relevant once the format is chosen; leading with ranges would configure a document of unknown kind |
| Generate bar | `CONTEXTUAL` | Commitment is relevant once the package is valid; the on-device trust line earns its place beside the commitment |
| Entitlement note | `SECONDARY` | Premium scoping must be visible but never louder than configuration; free paths stay obviously available |

**Counter Hypothesis** — the alternative was a one-tap "Export PDF" button with no configuration (smart defaults, zero choices). It loses because therapists need bounded ranges and patients need notes control; unconfigurable exports leak either too much or too little, and privacy (notes off by default) requires an explicit choice the user can see.

| | |
|---|---|
| Counter hypothesis | One-tap export with smart defaults, no configuration |
| Why it loses | Unbounded ranges leak too much; notes inclusion needs explicit consent; no visible privacy choice |
| Chosen anchor | Format choice |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the config opens from History When the user picks PDF + last 30 days Then the preview line names exactly that package
2. Given an invalid range When entered Then generate disables with an inline correction under the range control
3. Given a free user picks clinician PDF When generating Then the paywall comparison appears with CSV/JSON still one tap away
4. Given generation succeeds When complete Then the clinician preview opens with the configured package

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
