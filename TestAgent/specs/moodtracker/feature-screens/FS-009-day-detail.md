# Feature Screen — `FS-009` Day Detail

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-009`
- **PRD feature group**: History & Calendar
- **Trace**: `UC-005` (tap a day to see its entry) **+ `EI-002`** (the day's evidence reads as one frame of the color field, with its numeral subordinate)
- **Status**: Draft
- **Necessity**: `distinct-object` (one sealed entry with its mood, tags, note, and repair actions is a distinct entity deserving its own focused surface)
- **Wireframe**: `WF-009` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-008` frame tap (param: date); `FS-005` sealed-state tap for today (param: today); `FS-011` letter evidence link (param: date); widget streak tap for today (param: today)
- **Exit targets**: returns to the entry surface on close; `FS-007` for add-note; `FS-006` for amend (re-opens enrichment for that date)
- **Back behavior**: close returns to the exact reel position or home state that opened it; repair actions keep the detail open with updated content
- **Route table + time budget**: N/A with reason — not an entry-point screen (always opened for a specific date)

## §3. Sections + Components

1. **Day dominance header** — the day's mood numeral with unit-style suffix and its color cell; minimum evidence is the sealed mood at a glance, matching the reference-derived headline idiom
   - touch target: header non-interactive; adjacent edit control 44pt
   - safe-area notes: top-anchored clear of the grabber; numeral scales with Dynamic Type without clipping
2. **Evidence rows** — intensity, secondary emotions, tags, and note excerpt, each opening its repair path; grouped as the entry's verifiable facts
   - touch target: rows 48pt tall with full-row tap to amend; note excerpt opens the composer
   - safe-area notes: scrollable region between header and repair bar; no horizontal overflow at 390pt width
3. **Repair bar** — amend and remove actions; grouped at the bottom because repair is deliberate and must never sit beside casual taps
   - touch target: both actions 44pt minimum, separated from selection geometry
   - safe-area notes: bottom-pinned above the home indicator; destructive action visually and spatially last

## §4. Fields (typed)

n/a — the detail surface edits through §5 repair actions that reopen the owning surfaces; no direct input, no validation, no error keys here.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Amend entry | `F-019` | tap amend | entry exists | none | re-opens enrichment for that date | never fails (local navigation) |
| Remove entry | `F-020` | tap remove + typed-token confirm | entry exists | confirm step | entry removed, frame blanks + `[Toast §2.1]` with `[Recovery §5.1 Undo toast]` | remove-failed → entry kept, inline retry |
| Add note | `F-013` | tap note row | entry exists | none | opens `FS-007` for that entry | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: skeleton header + rows while the entry loads (brief; local read)
- **content**: header + evidence rows + repair bar (normal sealed day)
- **empty**: blank (unsealed) dates never open this surface — the blank frame stamps inline instead
- **error**: read failure shows inline retry; repair failures keep the entry intact with retry
- **offline**: full function (local-first detail and repair)
- **permission-denied**: N/A with reason — detail needs no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| remove-failed | UI copy: "Couldn't remove that day — it's still here." | inline retry on remove; entry untouched |
| read-failed | UI copy: "This day isn't loading — retry." | inline retry; back returns to the reel position |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Day dominance header | `IMMEDIATE` | It answers the screen's central question — how that day felt — in the one glance the surface exists for |
| Evidence rows | `CONTEXTUAL` | Facts become relevant once the day is recognized; leading with rows would bury the day itself |
| Repair bar | `SECONDARY` | Repair is deliberate and infrequent; proximity to casual taps would invite catastrophic mis-taps |
| Note excerpt | `PROGRESSIVE` | The note deepens the record for users who wrote one; users who didn't must never feel the gap |

**Counter Hypothesis** — the alternative was a chart-first detail (sparklines of the week around the day). It loses because surrounding analytics steal the day's own glance and answer a question (how is my week?) this surface was not opened for; the day's numeral must win, context stays one tap away in Trends.

| | |
|---|---|
| Counter hypothesis | Chart-first detail: week sparklines surrounding the day |
| Why it loses | Answers the wrong question; buries the day's own evidence under analytics |
| Chosen anchor | Day dominance header |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a sealed date When the detail opens Then the header names that date's mood with its evidence rows below
2. Given the amend action When tapped Then enrichment re-opens for exactly that date with current values preselected
3. Given the remove action When confirmed Then the frame blanks and an undo window is offered
4. Given a note exists When the detail opens Then its excerpt appears with a path to the full composer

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
