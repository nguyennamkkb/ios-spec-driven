# Feature Screen — `FS-007` Note Composer

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-007`
- **PRD feature group**: Logging Core
- **Trace**: `UC-004` (optional free-text or voice note on a check-in) **+ `EI-001`** (capture dominates — the note is the one optional enrichment that still belongs to the capture moment)
- **Status**: Draft
- **Necessity**: `focus-task` (composing text/voice needs a focused input context with keyboard and transcription state; folding it into the picker would break the ≤5s capture path)
- **Wireframe**: `WF-007` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-006` post-seal add-note affordance (param: entry id); `FS-009` day-detail add-note for an existing entry (param: entry id)
- **Exit targets**: returns to the entry surface with the note attached; discard returns with the entry unchanged
- **Back behavior**: back with an unsaved draft offers keep-or-discard choice (draft loss is user data); back with a saved note returns directly
- **Route table + time budget**: N/A with reason — not an entry-point screen (always opened for a specific entry)

## §3. Sections + Components

1. **Entry reminder line** — the sealed mood + date the note will attach to; grouped as context so the user never annotates the wrong day
   - touch target: non-interactive context line
   - safe-area notes: top-anchored clear of the grabber; single line at AX5
2. **Note input** — text area with voice-input option; the only free-text surface in the product, so keyboard, dictation, and Dynamic Type behavior are specified here and nowhere else
   - touch target: input region fills available space; voice toggle 44pt; formatting none (plain text only)
   - safe-area notes: input avoids the keyboard via the keyboard-avoiding layout; no content hidden behind the home indicator
3. **Save bar** — save action with draft state; pinned so commitment survives keyboard presentation
   - touch target: full-width control, 52pt tall, inside the thumb zone above the keyboard
   - safe-area notes: docks above the keyboard; never under the home indicator

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| note-text | string (plain, max 2000 chars) | no — empty note means "no note", entry stays valid | length cap only; no content rules | note-too-long |
| note-voice-transcript | string (from on-device dictation) | no — alternative input path to typing | transcript replaces draft on confirm | dictation-failed |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save note | `F-013` | tap save | entry id present (always in this context) | brief save confirmation | attaches note, returns + `[Toast §2.1]` + `[Haptic §3.1 Light]` | save-failed → draft kept, inline retry on save |
| Discard draft | `F-014` | tap discard / back with draft | unsaved changes exist | keep-or-discard choice | returns with entry unchanged | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: transcription working state while dictation processes (bounded, cancellable)
- **content**: reminder + input + save bar (normal composing)
- **empty**: blank draft is the normal start — framed as invitation copy, not as missing data
- **error**: save-failed keeps the draft with inline retry; dictation-failed keeps typed text with a re-try voice option
- **offline**: full function (notes and transcription stay on-device)
- **permission-denied**: microphone-denied shows the typed path as the full alternative with a settings shortcut (soft-block pattern, never a dead end)

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| save-failed | UI copy: "Note not saved — your words are still here." | inline retry on save; draft never cleared |
| dictation-failed | UI copy: "Didn't catch that — type instead or retry." | retry voice toggle or continue typing |
| note-too-long | UI copy: "Notes hold 2000 characters — trim to save." | inline counter; save disabled until within cap |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Note input | `IMMEDIATE` | It answers the screen's central question — what the user wants to remember — and the keyboard contract exists for this surface alone |
| Entry reminder line | `SECONDARY` | Wrong-day annotation is the failure to prevent, but context must stay subordinate to composition |
| Save bar | `CONTEXTUAL` | Commitment is relevant once words exist; an always-loud save would pressure empty drafts |
| Voice toggle | `SECONDARY` | An alternative input path for low-typing moments; discoverable without competing with the keyboard path |

**Counter Hypothesis** — the alternative was an inline expanding field inside the picker (note without leaving capture). It loses because the keyboard would cover the picker summary, destroying the confirm context, and voice transcription needs focused state the picker cannot give; optionality deserves its own surface so the fast path stays fast.

| | |
|---|---|
| Counter hypothesis | Inline expanding note field inside the picker |
| Why it loses | Keyboard covers the confirm context; transcription needs focused state; the fast path pays for an optional feature |
| Chosen anchor | Note input |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a sealed entry When the composer opens Then the reminder names that entry's mood and date
2. Given typed text When the user taps save Then the note attaches and the entry surface reflects its presence
3. Given microphone denial When the composer opens Then typing remains fully available with a settings shortcut
4. Given a save failure When retrying Then the draft text is intact and no duplicate note is created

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
