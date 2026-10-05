# Feature Screen — `FS-005` Tags and Note

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-005`
- **PRD feature group**: Check-In and Logging
- **Trace**: `UC-003` (Product Truth source, PRD §5) **+ `EI-003`** (context gathers around the feeling after it is named) + `WF-005` (back-filled Step 6 post Gate).
- **Necessity**: `focus-task` — single-decision step: attach context then persist the entry
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Continue or Skip-energy from `FS-004`; Back from `FS-006` is not allowed — confirmation is terminal for this flow.
- **Exit targets**: Save Entry persists and lands on `FS-006`; Back pops to `FS-004` with tags and note kept as draft.
- **Back behavior**: Back keeps the draft in memory only; dismissing the whole sheet discards it.

---

## §3. Sections + Components

1. **Summary strip** — emotion glyph plus energy dots recap of the pending entry.
   - touch target: strip static; tap jumps back to FS-003 at 44pt.
   - safe-area notes: strip pins under the sheet grabber, clear of the notch zone.
2. **Tag grid** — suggested plus recent tags as `COMP / TagChip`, multi-select up to 8, with a custom-tag entry row.
   - touch target: chips 44pt height; custom-tag add button 44pt square.
   - safe-area notes: grid scrolls internally so the footer never collides with the home indicator.
3. **Note composer** — 280-character field with live counter and an optional voice-dictate button.
   - touch target: dictate button 44pt; field itself full-width tappable.
   - safe-area notes: composer lifts with the keyboard; counter stays above the keyboard toolbar.
4. **Save footer** — `COMP / PrimaryCTA` labeled Save Entry, always enabled (tags and note optional).
   - touch target: CTA 52pt height in the thumb zone.
   - safe-area notes: footer docks to the keyboard toolbar when the keyboard is up, to the safe area otherwise.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| tags | string array, max 8 | no | each 1-24 chars; duplicates rejected | err_tag_invalid |
| custom_tag | string | no — only when adding | 1-24 chars, no emoji-only | err_tag_invalid |
| note | string, max 280 chars | no | length cap enforced live | err_note_too_long |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Toggle tag `F-013` | tap chip | fewer than 8 selected, or deselect | instant toggle | chip selected/deselected | tag_limit → inline notice, selection refused |
| Add custom tag `F-014` | tap add / return | valid 1-24 char text | instant insert | chip appears selected | tag_invalid → inline message, text kept |
| Dictate note `F-015` | tap mic | speech permission granted or requestable | listening indicator | transcript appended | dictation_denied → keyboard fallback note |
| Save Entry `F-016` | tap CTA | always | brief spinner | entry persisted, FS-006 | save_failed → retry inline, draft kept |

---

## §6. Screen States

- **loading**: Brief spinner inside Save only; the form itself never skeleton-loads.
- **content**: Tag grid with suggestions + recents; note field with counter at 0/280.
- **empty**: N/A — suggestions always populate from the 40-tag library.
- **error**: Save failure keeps the draft and shows retry on the CTA.
- **offline**: Fully usable — tags and notes store locally.
- **permission-denied**: Mic denied hides the dictate button and notes the keyboard path; screen otherwise complete.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| tag_limit | UI copy: "Up to 8 tags — remove one to add another." | cancel-blocked; user deselects |
| tag_invalid | UI copy: "Tags need 1-24 characters." | retry with corrected text |
| note_too_long | UI copy: "Notes cap at 280 characters." | retry by trimming; counter shows overage |
| dictation_denied | UI copy: "Dictation is off — type instead." | cancel dictation, keyboard stays |
| save_failed | UI copy: "Save did not go through — retry." | retry; draft preserved |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Save Entry CTA | `IMMEDIATE` | Answers the screen's central question: finish the check-in. |
| Tag grid | `CONTEXTUAL` | The explanatory context this step exists to collect. |
| Note composer | `CONTEXTUAL` | Optional depth beside tags. |
| Summary strip | `SECONDARY` | Quiet confirmation of what is being annotated. |
| Dictate button | `SECONDARY` | Alternate input, not the primary path. |
| Custom-tag row | `PROGRESSIVE` | Revealed only when suggestions fall short. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Require at least one tag so every entry feeds correlations. |
| Why it loses | Mandatory context turns a 10-second flow into homework; `UC-013` already handles thin data with low-confidence labels. |
| Chosen anchor | Save Entry with fully optional context. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given FS-004 passed Sad + energy 2 When FS-005 opens Then the strip echoes Sad with 2 dots filled.
2. Given 8 tags selected When a 9th chip is tapped Then the tap is refused with the limit notice.
3. Given a 300-character note When Save Entry is tapped Then the overage notice shows and nothing persists yet.
4. Given tags plus note filled When Save Entry succeeds Then FS-006 opens for the new entry.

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
