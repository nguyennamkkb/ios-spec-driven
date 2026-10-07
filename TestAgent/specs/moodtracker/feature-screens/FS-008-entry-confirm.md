# Feature Screen — `FS-008` Entry Confirm / Success

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-008`
- **PRD feature group**: checkin
- **Trace**: `UC-003` (save + confirm) **+ `EI-002`** (next action done — confirmation closes the loop and returns to stream).
- **Status**: Draft
- **Necessity**: `distinct-goal` (the commit moment: persist + acknowledge + streak update is a different goal from capturing)

---

## §2. Entry / Exit

- **Entry points**: FS-006 Skip / FS-007 Save (draft params); Watch/Widget quick-log commit
- **Exit targets**: `FS-003` (auto-return after 1.2s or tap Done); `FS-021` (if save triggers burnout-run detection → warning instead)
- **Back behavior**: no back into check-in (entry committed; edits go via FS-014)

---

## §3. Sections + Components

1. **Confirmation** — saved summary (emotion+energy+tag count) + streak state (continued / recovered / day 1)
   - touch target: Done pill ≥44pt; "Add journal" link 44pt (when saved without journal)
   - safe-area notes: centered; Done in thumb zone
2. **Next nudge (conditional)** — burnout-run hint or weekly-report teaser, max one, dismissible
   - touch target: card 44pt → target screen; dismiss 44pt
   - safe-area notes: below confirmation; never above it

---

## §4. Fields (typed)

n/a — commit screen, no input (reason: draft already validated upstream; this screen only persists).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Commit entry | `F-003` | on appear | draft valid | saving spinner ≤1s | confirmation renders, streak updates | save_fail → stay + Retry (draft kept) |
| Done | `F-003` | tap or 1.2s auto | committed | none — instant local nav | pop to FS-003 | none — user-choice exit, not a failure |
| Add journal after | `F-008` | tap link | saved without journal | none — instant local nav | push FS-007 (entry param) | none — documented no-fail path |

---

## §6. Screen States

- **loading**: saving spinner (commit in progress; local write, offline-safe)
- **content**: confirmation + optional nudge
- **empty**: n/a
- **error**: save_fail → inline retry (never lose the draft)
- **offline**: commits locally, "will sync" note; identical flow
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| save_fail | "Couldn't save — try again." | inline Retry; draft preserved verbatim |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Confirmation summary | `IMMEDIATE` | Answers "did it count" — commit reassurance closes the habit loop |
| Done | `SECONDARY` | Auto-fires; manual path for slow readers |
| Next nudge | `CONTEXTUAL` | Appears only when detection/report state warrants one pull |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Silent save (no confirmation, straight back to Home) |
| Why it loses | No acknowledgment starves the habit loop (streak/recovery feedback is the retention reward); 1.2s confirmation costs nothing |
| Chosen anchor | Confirmation summary |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given valid draft When FS-008 appears Then entry commits locally in ≤1s and streak badge updates (continued/recovered/day-1)
2. Given save_fail (disk error) When commit runs Then inline Retry appears and draft text/tags are preserved verbatim
3. Given entry saved without journal When confirmation shows Then "Add journal" link offers FS-007 with entry param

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
