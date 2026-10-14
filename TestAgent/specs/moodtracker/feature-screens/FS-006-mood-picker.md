# Feature Screen — `FS-006` Mood Picker

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-006`
- **PRD feature group**: Logging Core
- **Trace**: `UC-001` (seal within budget), `UC-002` (8 anchors × secondary emotions), `UC-003` (activity/trigger tags) **+ `EI-001`** (the capture action dominates its surface)
- **Status**: Draft
- **Necessity**: `focus-task` (enriched capture with intensity + tags needs a focused surface; inline stamping covers the fast path, this surface covers the expressive path)
- **Wireframe**: `WF-006` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-005` enrich control (param: entry date, default today); `FS-008` blank-frame stamp (param: frame date); `FS-026` landing resume (param: today)
- **Exit targets**: back to the entry surface on seal or cancel, with the sealed state reflected; `FS-007` for the optional note after seal
- **Back behavior**: cancel discards unsealed enrichment silently; an already-sealed entry is never unsealed by backing out
- **Route table + time budget**: N/A with reason — not an entry-point screen (always opened from a capture surface)

## §3. Sections + Components

1. **Mood and intensity selector** — 8 anchors with primary + up to 3 secondary emotions and the 1–5 intensity control; grouped because intensity qualifies the mood it sits beside
   - touch target: anchors and steps 44pt minimum; secondary emotions multi-select with visible selected state
   - safe-area notes: top content clears the grabber and title; grid reflows at AX5 without clipping
2. **Tag cluster** — activity/trigger tags from the customizable list; grouped separately because tags explain the mood rather than grade it
   - touch target: chips 44pt tall with expanded hit areas; selected count announced to VoiceOver
   - safe-area notes: wraps within the scrollable region; no horizontal overflow at 390pt width
3. **Confirm bar** — seal action with the running summary (mood + intensity + tag count); pinned so the commitment is always reachable
   - touch target: full-width control, 52pt tall, inside the thumb zone
   - safe-area notes: bottom-pinned above the home indicator; keyboard never appears here

## §4. Fields (typed)

n/a — anchors, intensity, and tags are §5 selections, not persisted fields; no free input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Compose enriched entry | `F-009` | tap anchor / step / chip | always (defaults: first anchor unselected, intensity unset) | none | live summary updates + `[Haptic §3.0 Selection]` per change | never fails (local state) |
| Seal enriched entry | `F-010` | tap confirm | mood selected | brief sealing confirmation | persists, returns to entry surface + `[Toast §2.1]` + `[Haptic §3.4 Success]` | persist-failed → inline retry on confirm, selections kept |
| Cancel enrichment | `F-061` | tap close / swipe down | always | none | discards unsealed enrichment, returns | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — anchors, tags, and defaults are bundled; nothing loads
- **content**: selector + tags + confirm bar (the enrichment surface)
- **empty**: N/A with reason — the option sets are fixed inventory, never data-dependent
- **error**: persist-failed shows inline retry on confirm; all selections preserved
- **offline**: full function (local-first enrichment)
- **permission-denied**: N/A with reason — no permission gates enrichment

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| persist-failed | UI copy: "Couldn't seal that — your picks are kept." | inline retry on confirm; cancel keeps the underlying day unsealed |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Mood and intensity selector | `IMMEDIATE` | It answers the screen's central question — what and how strongly — and enrichment quality decides correlation value later |
| Tag cluster | `CONTEXTUAL` | Tags explain the mood, so they earn attention only after the mood exists; leading with tags slows expressive capture |
| Confirm bar | `CONTEXTUAL` | Commitment is relevant once a mood is chosen; the live summary earns its place by proving nothing is lost |
| Close control | `SECONDARY` | Abandonment must be possible but never inviting; a quiet exit protects sealed data from mis-taps |

**Counter Hypothesis** — the alternative was a single scrolling form (mood, then intensity, then tags, then note, then save stacked). It loses because stacked forms read as paperwork and inflate the enrichment path past the budget the habit allows; the selector-first surface with a pinned confirm keeps expressive logging feeling like one decision, not five.

| | |
|---|---|
| Counter hypothesis | Single stacked form: all enrichment inputs in one scroll |
| Why it loses | Reads as paperwork; confirm scrolls out of reach and the path exceeds the capture budget |
| Chosen anchor | Mood and intensity selector |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the picker opens for today When the user picks mood, intensity, and two tags Then the confirm summary names all three before sealing
2. Given no mood is picked When the picker renders Then confirm stays disabled with the selector as the dominant element
3. Given the user seals When persistence succeeds Then the entry surface shows the sealed state for that date
4. Given the user cancels mid-enrichment When closing Then no partial entry persists for that date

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
