# Feature Screen — `FS-015` Journal Editor

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-015`
- **PRD feature group**: journal
- **Trace**: `UC-005` **+ `EI-004`** (letter voice — editor preserves the user's own words; prompt context cites their data, never generic).
- **Status**: Draft
- **Necessity**: `focus-task` (long-form reading/editing needs keyboard focus apart from the timeline)

---

## §2. Entry / Exit

- **Entry points**: FS-014 row / swipe-edit (entry param, required); FS-008 "add journal after" (entry param, empty text)
- **Exit targets**: save → back to `FS-014` (position kept); delete → confirm → `FS-014`
- **Back behavior**: dirty text → "discard?" sheet; clean → pop silently

---

## §3. Sections + Components

1. **Entry context** — date + emotion/energy/tags chips (read-only; tap → FS-014 metadata edit, not here)
   - touch target: n/a (read); metadata link 44pt
   - safe-area notes: top below notch; collapses on scroll
2. **Full editor** — multiline text with same limit rules as FS-007 (500/day free meter shared)
   - touch target: editor fills; Save pill ≥44pt thumb zone
   - safe-area notes: keyboard avoidance; count above keyboard
3. **Danger row** — delete entry (confirm sheet, type-free confirm)
   - touch target: row 44pt; confirm buttons 44pt
   - safe-area notes: bottom, separated zone

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| journal_text | string | no | ≤500 chars/day free, unlimited paid (shared meter with FS-007) | err_journal_limit |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save journal edit | `F-033` | tap Save / autosave 5s | dirty | saving indicator | toast + pop to FS-014 | save_fail → stay + retry, text kept |
| Delete entry | `F-005` | tap danger → confirm | entry exists | confirm sheet | pop to FS-014, row gone | delete_fail → stay + retry |

---

## §6. Screen States

- **loading**: editor skeleton (entry fetch < 200ms local)
- **content**: context + editor
- **empty**: n/a (empty text IS valid content here — invitation state with prompt hint)
- **error**: save_fail inline + retry; entry_missing → pop with toast
- **offline**: identical (local autosave; sync queued)
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| save_fail | "Couldn't save — try again." | stay, text kept, retry |
| delete_fail | "Couldn't delete — try again." | stay + retry |
| journal_limit | "Daily free limit reached." | paywall sheet; text preserved |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Full editor | `IMMEDIATE` | Answers "what did I mean" — the words ARE the screen |
| Entry context | `SECONDARY` | Orientation; collapses so words win |
| Danger row | `RARE` | Destructive, bottom-separated, confirmed |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Inline-expand editing inside FS-014 rows (no separate screen) |
| Why it loses | Keyboard + 50-row list + autosave conflicts destroy scroll state; focus screen keeps timeline position intact on return |
| Chosen anchor | Full editor |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given dirty text When back tapped Then "discard?" sheet appears; cancel keeps text, discard pops
2. Given autosave every 5s When offline Then "saved locally" note shows, sync queued, zero loss on kill
3. Given delete confirm When accepted Then FS-014 row animates out; on delete_fail editor stays with retry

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
