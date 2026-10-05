# Feature Screen — `FS-003` Emotion Picker

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-003`
- **PRD feature group**: Check-In and Logging
- **Trace**: `UC-001` (Product Truth source, PRD §5) **+ `EI-002`** (one feeling under decision fills the deciding surface) + `WF-003` (back-filled Step 6 post Gate).
- **Necessity**: `focus-task` — single-decision step: name exactly one of 5 emotions
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Presented as a sheet from `FS-002`; re-entry from `FS-004` via Back; widget deep link skips `FS-002` and lands straight here.
- **Exit targets**: Confirm advances to `FS-004`; Cancel dismisses back to `FS-002` with nothing stored.
- **Back behavior**: Cancel is explicit (top-left); swipe-down dismisses identically to Cancel with no partial state kept.

---

## §3. Sections + Components

1. **Question header** — "How are you right now" plus timestamp of the moment being logged.
   - touch target: header is static; timestamp tap opens a time-override stepper at 44pt.
   - safe-area notes: header clears the sheet grabber and Dynamic Island in tall-sheet detent.
2. **Emotion grid** — 5 glyph cells (Happy, Calm, Sad, Angry, Anxious) using `COMP / EmotionChip`.
   - touch target: each cell 64pt square, single-select with immediate highlight.
   - safe-area notes: grid keeps full width inside sheet margins; landscape uses two-row wrap without clipping.
3. **Confirm footer** — `COMP / PrimaryCTA` labeled Continue, disabled until one emotion is picked.
   - touch target: CTA 52pt height, thumb-zone placement at sheet bottom.
   - safe-area notes: footer floats above the home indicator with keyboard-free clearance.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| emotion | enum Happy/Calm/Sad/Angry/Anxious | yes — exactly 1 | must be a member of the 5 | err_emotion_required |
| logged_moment | ISO8601 datetime | no — defaults now | must be within today ±12h | err_moment_out_of_range |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Pick emotion `F-006` | tap cell | always | instant highlight | cell selected, CTA enables | none |
| Continue `F-007` | tap CTA | emotion non-null | instant advance | FS-004 opens with emotion carried | emotion_missing → CTA stays disabled, helper line shows |
| Cancel `F-008` | tap / swipe-down | always | instant dismiss | back to FS-002, nothing stored | none |

---

## §6. Screen States

- **loading**: N/A — sheet content is static and local.
- **content**: Grid with zero or one selection; CTA disabled until selection.
- **empty**: N/A — the 5 fixed options always render.
- **error**: Double-entry race (today logged elsewhere) shows banner and converts Continue into Review-today.
- **offline**: Fully usable — selection state never needs network.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| emotion_missing | UI copy: "Pick the closest feeling — you refine it with energy next." | cancel-blocked; user picks to proceed |
| double_entry_race | UI copy: "Today got logged on another device — review it?" | redirect to FS-009 for today's entry |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Emotion grid | `IMMEDIATE` | Answers the screen's central question: which feeling is present. |
| Continue CTA | `CONTEXTUAL` | Activates only once the decision exists. |
| Moment timestamp | `SECONDARY` | Override for night-shift loggers, rarely needed. |
| Cancel control | `RARE` | Abandon path, deliberately minimal. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Show all 5 emotions plus intensity sliders on one surface to finish faster. |
| Why it loses | Two decisions on one surface splits attention and the sheet becomes a form; the two-axis flow exists precisely to keep one feeling per surface. |
| Chosen anchor | The emotion grid as the single deciding surface. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given no selection When the sheet opens Then Continue is disabled and all 5 emotions render.
2. Given a tap on Sad When it lands Then Sad highlights and Continue enables.
3. Given today already logged elsewhere When Continue is tapped Then the user is routed to FS-009 instead of FS-004.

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
