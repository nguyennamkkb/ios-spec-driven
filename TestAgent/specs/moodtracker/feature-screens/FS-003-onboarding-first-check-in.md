# Feature Screen — `FS-003` Onboarding First Check-In

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-003`
- **PRD feature group**: Onboarding
- **Trace**: `UC-011` (first-run ends in first check-in), `UC-001` (≤5s single-tap log), `UC-002` (primary + secondary emotions) **+ `EI-001`** (the daily action dominates its surface) **+ `EI-004`** (value before any ask — the demo IS the check-in)
- **Status**: Draft
- **Necessity**: `focus-task` (a guided multi-step capture needs its own focused context; folding it into Welcome would mix persuasion with task)
- **Wireframe**: `WF-003` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-002` on Begin (no params); no other entry — returning users never see this screen
- **Exit targets**: `FS-004` on seal (notification ask); `FS-002` never (no back into persuasion)
- **Back behavior**: back revises the previous card within the 3-card flow; exiting the flow abandons the unsealed entry silently (nothing persisted yet)
- **Route table + time budget**: N/A with reason — not an entry-point screen (entered only from Welcome)

## §3. Sections + Components

1. **Guided question card** — single question ("How are you right now?") with the 8 mood anchors; one question per card per the Concept-C rejection carried as a constraint (no more than 8 options per card)
   - touch target: each anchor cell 44pt minimum; selected state ringed, never color-only
   - safe-area notes: card clears the Dynamic Island; option grid reflows at AX5 sizes without clipping
2. **Intensity and tags row** — 1–5 intensity control plus tag chips from the customizable list; appears as the second card after mood selection
   - touch target: intensity steps 44pt; chips 44pt tall with expanded hit areas
   - safe-area notes: sits above the thumb-zone seal control; no horizontal overflow at 390pt width
3. **Seal control** — confirms and persists the first entry with haptic feedback
   - touch target: full-width control, 52pt tall, inside the thumb zone
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

n/a — mood, intensity, and tags are captured via §5 selection actions, not typed or persisted fields; there is no free input on this screen and therefore no validation, error keys, or personalization block.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Select mood | `F-004` | tap anchor | always (anchors always available) | none | anchor highlights + advances to intensity card + `[Haptic §3.0 Selection]` | never fails (local) |
| Seal first entry | `F-005` | tap seal | mood selected (intensity/tags optional) | brief sealing confirmation | persists entry, streak ticks, opens `FS-004` + `[Toast §2.1]` "First frame sealed" + `[Haptic §3.4 Success]` | persist-failed → inline retry on the seal control |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — all options are bundled; nothing loads
- **content**: question card → intensity card → seal (the guided sequence)
- **empty**: N/A with reason — the option set is fixed and always present
- **error**: persist-failed shows inline retry on the seal control; the selected mood is never lost
- **offline**: full function (local-first; no network in the path)
- **permission-denied**: N/A with reason — no permission is requested before the seal by design

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| persist-failed | UI copy: "Couldn't seal that — your pick is kept." | inline retry on the seal control; back-revise keeps the mood selected |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Mood anchors | `IMMEDIATE` | They answer the screen's central question — how the user feels — and the ≤5s budget leaves no room for a louder element |
| Intensity and tags | `PROGRESSIVE` | Enrichment matters for future correlations, but only after the mood decision is made; early display would slow the first seal |
| Seal control | `CONTEXTUAL` | Commitment becomes relevant once a mood is chosen; before that it is a disabled promise, not a call |
| Card back control | `SECONDARY` | Revision is a safety net for mis-taps, used rarely and never competing with forward motion |

**Counter Hypothesis** — the alternative was showing mood + intensity + tags all at once (one dense capture screen). It loses because simultaneous choices triple the first-run cognitive load and break the ≤5s budget on the lowest-energy day; progressive cards protect the seal rate that activation depends on.

| | |
|---|---|
| Counter hypothesis | Single dense capture screen: mood, intensity, tags visible together |
| Why it loses | Triples first-run decisions and risks the 5s budget on day zero; mis-taps rise when anchors compete with chips |
| Chosen anchor | Mood anchors |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a first run on the question card When the user taps a mood Then the intensity card appears with the mood kept selected
2. Given a mood is selected When the user taps seal Then the entry persists and the notification ask opens
3. Given the seal control is tapped with no mood When nothing is selected Then the seal stays disabled and the anchors pulse once as guidance
4. Given persistence fails When the user taps seal Then the mood stays selected and an inline retry appears on the seal control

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
