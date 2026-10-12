# Feature Screen — FS-007 Context Editor

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-007`
- **PRD feature group**: G2 Context Enrichment
- **Trace**: `UC-004`, `UC-005`, `UC-006` (Product Truth source, PRD §5) + `EI-002` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: the one-tap check-in entry wins over all navigation chrome)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-007`
- **Necessity**: `focus-task`
- **PRD §8 position**: Row 7, Context Editor, tags plus energy slider plus sleep plus stress plus journal inputs, follows the check-in entry.

---

## §2. Entry / Exit

- **Entry points**: Arrival from `FS-006` through any context row (energy, tags, journal); return from `FS-008` with entered context preserved; deep link from the tag manager for tag creation that returns here.
- **Exit targets**: Done control returns to `FS-006` with all entered context attached to the in-progress draft; media row opens `FS-008`.
- **Back behavior**: Returns to `FS-006`; every entered value (tags, slider positions, journal text) is kept on the draft so nothing is lost.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: this editor is a companion step of the check-in flow rooted at the Today tab, and it never alters the 4-tab structure (Today, Stats, Calendar, More).

---

## §3. Sections + Components

1. **Tags zone** — Tag chip grid with the 24 default tags plus created custom tags, multi-select, referencing `COMP / MoodChip`.
   - touch target: each tag chip padded to 44pt; selected state toggles on tap with immediate visual change.
   - safe-area notes: top-anchored below the notch and Dynamic Island; grid wraps within leading and trailing insets; landscape keeps the grid scrollable without clipping.
2. **Meters zone** — Energy slider (1–5), sleep stepper (0–16h in half-hour steps), and stress slider (1–5), each a labeled row referencing `COMP / SegmentBar` value display.
   - touch target: each slider thumb grabs across a 48pt track area; steppers use 44pt increment controls.
   - safe-area notes: mid-body band with no notch interaction; full-width rows inside insets; landscape preserves thumb reachability.
3. **Journal zone** — Multi-line journal input up to 500 characters with live counter, plus the Done control.
   - touch target: input area starts at 88pt height; Done control at 52pt inside the thumb zone; keyboard return submits.
   - safe-area notes: input avoids the home indicator via keyboard-avoidance offset; counter sits above the keyboard; landscape keeps input and Done visible together.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| tag_ids | list of string (tag identifiers) | no — empty means untagged | Each id exists in the tag registry; duplicates collapsed | tag_unknown |
| energy | int 1–5 | no — unset means unrated | Integer within 1–5 | energy_out_of_range |
| sleep_hours | decimal 0–16 in 0.5 steps | no — unset means unlogged | Multiple of 0.5 within 0–16 | sleep_out_of_range |
| stress_level | int 1–5 | no — unset means unrated | Integer within 1–5 | stress_out_of_range |
| journal_note | string, max 500 chars | no — empty means no note | Length within 500 chars | journal_too_long |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Attach context | `F-003` | Tap on Done with tags or meter values set | In-progress draft exists on `FS-006` | Context persisting; Done shows waiting state | Return to `FS-006` with context rows updated, confirmed with [Haptic §3.1 Light] | `context_save_failed` → inline message + retry (see §7) |
| Save journal note | `F-004` | Tap on Done with journal text present (or auto-carried with Attach context) | In-progress draft exists; note within 500 chars | Note persisting; counter shows waiting state | Return to `FS-006` with the journal preview row updated | `journal_save_failed` → inline message + retry with text preserved (see §7) |

---

## §6. Screen States

- **loading**: Context persisting — Done shows a waiting state while values attach to the draft.
- **content**: Tags plus meters plus journal input reflecting current draft values.
- **empty**: Fresh draft — all rows unset with hint copy ("Add what shaped today"); distinct from cleared-after-entry because the draft is still open.
- **error**: Context or note save failure — inline message plus retry (see §7).
- **offline**: Fully operational — context attaches to the local draft per PRD §7.3 with no network dependency.
- **permission-denied**: N/A — no permission is requested here; this editor touches no protected resource.

### §6.1 WF State Crosswalk

> WF (Stage 5) uses 7 terms against this section's 6. Same bridge as `Wireframes.md` §2 State Crosswalk — one mapping, stated twice.

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| `context_save_failed` | "Context could not attach. Try again." | Retry on Done re-attempts the attach; selections stay on screen. |
| `journal_save_failed` | "Your note could not save. Try again." | Retry re-attempts with typed text preserved; cancel keeps the text on the draft. |
| `tag_unknown` | "One tag is no longer available and was removed." | Inline notice; remaining selections attach normally. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Tag chip grid | `IMMEDIATE` | Answers the screen's central question — what shaped today — in the fastest possible interaction (one tap per tag, no typing). |
| Meter rows | `CONTEXTUAL` | Numeric depth for users with seconds to spare; supports the tags without slowing them. |
| Journal input | `SECONDARY` | Richest but slowest input; present for therapy value yet quiet so it never stretches the sub-10-second path. |
| Done control | `PROGRESSIVE` | The exit that appears as the next step once context is visible. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Journal-first anchor: large text input dominating, tags as an accessory strip. |
| Why it loses | Typing is the slowest input on this screen and breaks the PRD sub-10-second logging budget for the majority who only need tags; journal-first also buries the energy and sleep meters that power correlation charts. |
| Chosen anchor | Tag chip grid |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival from `FS-006` When the editor opens Then the tag grid, three meter rows, and the journal input all reflect current draft values.
2. Given tags selected and meters set When Done is tapped Then return lands on `FS-006` with context rows updated.
3. Given a 500+ character note When Done is tapped Then the `journal_too_long` message appears and the text is preserved for editing.
4. Given a save failure When retry is tapped Then the attach re-attempts with all selections intact.

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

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

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
