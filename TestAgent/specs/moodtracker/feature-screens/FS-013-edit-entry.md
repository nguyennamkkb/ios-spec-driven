# Feature Screen — FS-013 Edit Entry

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-013`
- **PRD feature group**: G7 History and Export
- **Trace**: `UC-003` (Product Truth source, PRD §5) + `EI-008` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: object reading is headline-first — current values headline first, editable fields below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-013`
- **Necessity**: `focus-task`
- **PRD §8 position**: Row 13, Edit Entry, prefilled editor with timestamp change, follows Entry Detail.

---

## §2. Entry / Exit

- **Entry points**: Single path — arrival from `FS-012` through the Edit control carrying the entry identifier; all editors prefill from the stored entry.
- **Exit targets**: Save returns to `FS-012` with updated values and recomputed charts; discard returns to `FS-012` with the entry unchanged.
- **Back behavior**: Returns to `FS-012`; unsaved changes trigger an unsaved-changes guard offering keep-editing versus discard before leaving.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: editing is a companion step of history review beside the 4-tab structure (Today, Stats, Calendar, More) and never alters it.

---

## §3. Sections + Components

1. **Prefilled mood and context zone** — Mood selector plus tag grid plus energy, sleep, and stress rows, all prefilled from the stored entry and referencing `COMP / MoodChip`.
   - touch target: mood and tag chips padded to 44pt; meter thumbs grab across 48pt track areas; smallest element meets the minimum.
   - safe-area notes: top-anchored below the notch and Dynamic Island; editors wrap within leading and trailing insets; landscape keeps the selector visible.
2. **Timestamp adjustment zone** — Date and time row for correcting when the entry happened, constrained to the 30-day edit window.
   - touch target: date-time row is a 52pt tappable area; picker items each meet 44pt row height.
   - safe-area notes: mid-body band with no notch interaction; picker expands downward clear of the home indicator; landscape keeps row and picker together.
3. **Journal correction and save zone** — Prefilled journal input up to 500 characters plus Save and Discard controls.
   - touch target: input area starts at 88pt height; Save at 52pt inside the thumb zone; Discard padded to a 44pt row.
   - safe-area notes: input avoids the home indicator via keyboard-avoidance offset; Save stays pinned above the bottom inset; landscape keeps input and Save visible together.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| edited_mood | enum (Great / Good / Low / Down) | yes — an entry always holds exactly one mood | One option selected | edited_mood_required |
| edited_tags | list of string (tag identifiers) | no — empty means untagged | Each id exists in the tag registry; duplicates collapsed | edited_tag_unknown |
| edited_note | string, max 500 chars | no — empty clears the note | Length within 500 chars | edited_note_too_long |
| edited_timestamp | ISO8601 local datetime | no — unset keeps the original timestamp | Within 30 days before now and not in the future | timestamp_out_of_range |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save edits | `F-006` | Tap on the Save control | At least one value changed and all fields valid | Entry updating and charts recomputing; Save shows waiting state | Return to `FS-012` with updated entry, confirmed with [Toast §2.1] | `edit_save_failed` → inline message + retry with edits preserved; `timestamp_out_of_range` → inline message + row focus (see §7) |

---

## §6. Screen States

- **loading**: Entry updating — Save shows a waiting state while the edit persists and charts recompute.
- **content**: Prefilled editors reflecting the stored entry, with changed rows marked.
- **empty**: N/A — editors always prefill from an existing entry; there is no unbound state.
- **error**: Edit save failure — inline message plus retry with edits preserved (see §7).
- **offline**: Fully operational — edits persist locally and charts recompute on-device per PRD §7.3; identical behavior offline.
- **permission-denied**: N/A — editing a stored entry requests no permission.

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
| `edit_save_failed` | "Your changes could not save. Try again." | Retry on Save re-attempts with all edits preserved; discard stays available. |
| `timestamp_out_of_range` | "Entries can move within the last 30 days only." | Inline message with the timestamp row focused; Save stays disabled until valid. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Prefilled mood editor | `IMMEDIATE` | Answers the screen's central question — what changes — since mood correction is the dominant edit and drives chart recompute. |
| Context editors | `CONTEXTUAL` | Secondary corrections that ride along with the mood fix; visible without rivaling it. |
| Timestamp row | `SECONDARY` | Rare correction path (wrong-day logging); present but quiet. |
| Save control | `PROGRESSIVE` | The commit that follows corrections; enabled only when something valid changed. |
| Discard control | `RARE` | Escape hatch for abandoned edits; guarded so it is never tapped by accident. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Timestamp-first anchor: date-time correction dominating, mood as a preset row. |
| Why it loses | Wrong-day entries are rare while wrong-mood taps are the common regret; leading with the timestamp optimizes the editor for the exception and buries the fix users actually come for. |
| Chosen anchor | Prefilled mood editor |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival from `FS-012` When the editor opens Then every editor prefills from the stored entry with Save disabled until a valid change is made.
2. Given a changed mood When Save is tapped Then return lands on `FS-012` with the updated entry and charts recomputed.
3. Given a timestamp beyond the 30-day window When Save is attempted Then the `timestamp_out_of_range` message appears and the entry stays unchanged.
4. Given a save failure When retry is tapped Then the save re-attempts with all edits preserved.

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
