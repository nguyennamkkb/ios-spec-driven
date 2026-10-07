# Feature Screen — `FS-024` Watch Quick-Log

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-024`
- **PRD feature group**: platform-data
- **Trace**: `UC-022` (Watch 2-tap log) **+ `EI-002`** (next action beats history — two taps, syncs to phone, done).
- **Status**: Draft
- **Necessity**: `entry-point` (own device entry with independent re-entry; wrist capture differs from phone flow)

---

## §2. Entry / Exit

- **Entry points**: Watch app launch; Watch complication tap
- **Exit targets**: save → confirmation + haptic → dismiss to watch face; "continue on phone" → handoff to `FS-006` (tags) on iPhone
- **Back behavior**: paged back (energy → emotion); saved state exits, never loops

---

## §3. Sections + Components

1. **Emotion page** — 4 large cells (digital-crown scrollable list alternative for small wrists)
   - touch target: cells fill width, 44pt+ rows (watch rule: full-width rows)
   - safe-area notes: round + rectangular faces; always-on dimmed state shows last pick
2. **Energy page** — 5 stops, crown-scrubbable with haptic ticks
   - touch target: stops 44pt rows; crown scrubs
   - safe-area notes: same faces; water-lock disables (session blocked with note)

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| emotion | enum(joyful, calm, low, stressed) | yes | one of 4 | err_emotion_required |
| energy | int 1-5 | yes | 1 ≤ v ≤ 5 | err_energy_required |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save watch log | `F-026` | tap Done | both axes set | sending spinner | confirmation + haptic, queued sync | watch_send_fail → queued retry, confirmation still shows "saved on watch" |
| Continue on phone | `F-026` | tap link | axes set | none — instant local effect | handoff userInfo → FS-006 opens on phone | handoff_fail → axes stay on watch, toast |

---

## §6. Screen States

- **loading**: sending spinner (WatchConnectivity transfer)
- **content**: emotion → energy pages
- **empty**: n/a
- **error**: watch_send_fail → queued (confirmation honest: "saved on watch, syncing")
- **offline**: identical (Bluetooth/local; phone sync later)
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| watch_send_fail | "Saved on watch — syncing." | background retry, no user action |
| handoff_fail | "Couldn't reach iPhone." | axes kept on watch |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Emotion page | `IMMEDIATE` | First question wins the glance on-wrist; nothing else competes |
| Energy page | `PROGRESSIVE` | Appears after emotion is answered; second tap completes the log |
| Continue on phone | `SECONDARY` | Tags/journal need the phone; offered, never pushed |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Full check-in on Watch (tags + journal dictation) |
| Why it loses | Wrist typing/speaking tags breaks the 2-tap promise and duplicates phone strengths; handoff keeps wrist fast, phone deep |
| Chosen anchor | Emotion page |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given both axes set When Done tapped Then confirmation + haptic fires even before phone sync completes
2. Given phone unreachable When saving Then "saved on watch — syncing" shows honestly, retry queued
3. Given water-lock active When opening Then session blocked with note, never a dead control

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
