# Feature Screen — `FS-004` Energy Picker

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-004`
- **PRD feature group**: Check-In and Logging
- **Trace**: `UC-002` (Product Truth source, PRD §5) **+ `EI-002`** (one feeling under decision fills the deciding surface — here the energy magnitude of the named emotion) + `WF-004` (back-filled Step 6 post Gate).
- **Necessity**: `focus-task` — single-decision step: rate energy 1-5 or skip with null
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Continue from `FS-003` carrying the picked emotion; Back from `FS-005` returns with tags intact.
- **Exit targets**: Continue advances to `FS-005`; Skip-energy link jumps straight to `FS-005` with energy null; Back pops to `FS-003`.
- **Back behavior**: Back preserves the emotion pick and any previously set energy for re-confirm.

---

## §3. Sections + Components

1. **Emotion echo header** — the picked emotion glyph plus name, confirming what the energy belongs to.
   - touch target: header static; tap returns to FS-003 at 44pt hit area.
   - safe-area notes: echo sits below the sheet grabber, clear of the status area.
2. **Energy dots row** — 5 selectable dots (`COMP / EnergyDots`) labeled Drained to Buzzing.
   - touch target: each dot 48pt with narrow gaps, single-select.
   - safe-area notes: row centered horizontally; labels wrap without touching sheet edges.
3. **Footer duo** — Skip-energy text link plus Continue `COMP / PrimaryCTA`.
   - touch target: CTA 52pt; skip link 44pt height.
   - safe-area notes: duo clears the home indicator; no overlap with the sheet drag region.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| energy | int 1-5 or null | no — null allowed via Skip | must be 1-5 when present | err_energy_range |
| emotion_carry | enum from FS-003 | yes — internal carry-over | must match the 5-emotion set | err_emotion_lost |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Set energy `F-009` | tap dot | always | instant fill | dot selected, Continue enables with value | none |
| Continue `F-010` | tap CTA | always (null allowed) | instant advance | FS-005 with energy value or null | none — skip is legal |
| Skip energy `F-011` | tap link | always | instant advance | FS-005 with energy null, charts will exclude | none |
| Back `F-012` | tap / swipe | always | instant pop | FS-003 with state kept | emotion_lost → re-pick forced on FS-003 |

---

## §6. Screen States

- **loading**: N/A — static local sheet.
- **content**: Dots unselected or one selected; Continue always available because skip is legal.
- **empty**: N/A — fixed 5-dot scale always renders.
- **error**: Emotion carry lost (process restart) shows inline notice and routes Back to re-pick.
- **offline**: Fully usable — no network touchpoint.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| energy_range | UI copy: "Energy runs 1 to 5 — tap a dot to set it." | retry selection |
| emotion_lost | UI copy: "Your emotion pick was lost — pick it again." | redirect Back to FS-003 |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Energy dots row | `IMMEDIATE` | Answers the screen's central question: how strong is this feeling. |
| Emotion echo header | `CONTEXTUAL` | Anchors the magnitude to the named emotion. |
| Continue CTA | `CONTEXTUAL` | Enabled path forward once the screen is seen. |
| Skip-energy link | `SECONDARY` | Legal escape for users who track mood only. |
| Back control | `RARE` | Correction path, rarely needed mid-flow. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Force energy as required so every chart has complete data. |
| Why it loses | Forced precision creates fake data — users guess instead of skipping, which poisons the energy correlation `UC-012` promises. |
| Chosen anchor | The energy dots with an honest skip. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given FS-003 picked Calm When FS-004 opens Then the header echoes Calm and 5 dots render unselected.
2. Given dot 4 tapped When Continue is tapped Then FS-005 receives energy 4.
3. Given Skip energy tapped When FS-005 opens Then the pending entry carries energy null.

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
