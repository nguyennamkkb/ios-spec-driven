# Feature Screen — `FS-009` Entry Detail

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-009`
- **PRD feature group**: History and Journal
- **Trace**: `UC-009`, `UC-004`, `UC-005` (Product Truth sources, PRD §5) **+ `EI-003`** (context gathered around the named feeling — the entry's full annotation in one place) + `WF-009` (back-filled Step 6 post Gate).
- **Necessity**: `distinct-object` — the single journal entry as a full object with edit/delete/sync state
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Entry row from `FS-007`; day-cell drill from `FS-008`; today-review CTA from `FS-002`; AI citation link from `FS-016` opens the cited entry read-only first.
- **Exit targets**: Back pops to the origin screen; Delete removes and pops with a toast; Edit sheet saves inline without leaving.
- **Back behavior**: Back always pops; after delete the origin list refreshes minus the row.

---

## §3. Sections + Components

1. **Entry hero** — emotion glyph, energy dots, timestamp, and Health-sync badge.
   - touch target: hero static; sync badge 44pt tappable for sync explanation.
   - safe-area notes: hero clears the navigation bar and island; badge never sits under the clock.
2. **Context block** — tag chips plus full note text with expandable truncation past 3 lines.
   - touch target: note expand control 44pt; tags static here.
   - safe-area notes: block wraps to any length; scrolls inside the screen, never sideways.
3. **Edit/Delete toolbar** — Edit opens the inline editor; Delete opens the double-confirm.
   - touch target: both buttons 48pt height, separated to prevent mis-taps.
   - safe-area notes: toolbar docks above the home indicator; delete confirm sheet clears the bottom edge.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| emotion_edit | enum Happy/Calm/Sad/Angry/Anxious | yes when editing | member of the 5; locked when entry older than 7 days | err_entry_locked |
| energy_edit | int 1-5 or null | no | 1-5 when present; same 7-day lock | err_entry_locked |
| tags_edit | string array, max 8 | no | same rules as FS-005 | err_tag_invalid |
| note_edit | string, max 280 chars | no — append allowed past 7 days | length cap | err_note_too_long |
| delete_confirm | bool double-confirm | yes to delete | two explicit taps | err_none |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Edit entry `F-027` | tap Edit, modify, save | entry within 7 days, or note-append when older | brief spinner | fields update, charts recompute | entry_locked → lock notice, note-append offered |
| Delete entry `F-028` | tap Delete + confirm twice | always | brief spinner | soft-deleted 30 days, pop with toast | delete_failed → entry kept, retry offered |
| Restore (from toast) `F-029` | tap toast action | within 10 seconds of delete | instant | entry restored in place | none |
| Open sync explanation `F-030` | tap badge | always | instant popover | sync status text shown | none |

---

## §6. Screen States

- **loading**: Skeleton hero while the entry fetch resolves from a deep link.
- **content**: Full hero + context + toolbar; AI-cited entries open with a cited-by banner.
- **empty**: N/A — the screen only opens for an existing entry id.
- **error**: Fetch of a deleted-elsewhere entry shows a gone notice with a pop action.
- **offline**: Fully usable — edits queue into the local store and sync later.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| entry_locked | UI copy: "Entries older than 7 days lock — you can still append to the note." | offer note-append |
| entry_gone | UI copy: "This entry was deleted on another device." | pop back to origin |
| delete_failed | UI copy: "Delete did not complete — retry." | retry; entry untouched |
| tag_invalid | UI copy: "Tags need 1-24 characters." | retry with corrected text |
| note_too_long | UI copy: "Notes cap at 280 characters." | trim and retry |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Entry hero | `IMMEDIATE` | Answers the screen's central question: what was this moment. |
| Context block | `CONTEXTUAL` | The annotation detail the user came to read. |
| Edit toolbar button | `CONTEXTUAL` | Correction path for recent entries. |
| Delete control | `SECONDARY` | Destructive, quiet by design. |
| Sync badge | `SECONDARY` | Provenance detail, not daily reading. |
| Cited-by banner | `PROGRESSIVE` | Appears only when opened from an AI citation. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Put Edit and Delete as equal twin buttons for symmetry. |
| Why it loses | Equal weight invites catastrophic mis-taps and contradicts the quiet-destructive convention; hierarchy must mirror consequence. |
| Chosen anchor | The entry hero with a quieted delete path. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a 3-day-old entry When emotion is changed to Anxious and saved Then charts recompute and the hero shows Anxious.
2. Given a 30-day-old entry When Edit opens Then emotion and energy lock while note-append stays available.
3. Given Delete confirmed twice When it completes Then the origin list loses the row and a 10-second restore toast shows.
4. Given an entry opened from an AI citation When it renders Then the cited-by banner names the insight week.

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

- [ ] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [ ] **[REQUIRED]** Stage-3 handoff honored: §1 cites ≥1 `EI-XXX`, and every decision Stage 3 fixes for this screen (signature elements, persistent zones, RTL mirroring, `COMP /` component names) is **referenced, never restated** — no Stage-3 token, number or ratio is duplicated here (§10)
- [ ] **[REQUIRED]** No silent override of PRD §7: if this screen needs a navigation/architecture model different from PRD §7.2, a `PDR-` entry is recorded and the PRD is updated first — never applied in this file (§10)
- [ ] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [ ] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [ ] **[REQUIRED]** Every §5 action cites exactly one `F-XXX` from the frozen function map — no action without a function (§10)
- [ ] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [ ] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [ ] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [ ] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [ ] **[REQUIRED]** The machine handoff gate ran clean: `python .agents/scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [ ] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [ ] **[REQUIRED]** Every §3 section carries both `touch target` and `safe-area notes` (§10)
- [ ] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [ ] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [ ] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [ ] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [ ] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [ ] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [ ] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [ ] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [ ] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§10)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [ ] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
