# Feature Screen — `FS-006` Check-In Confirmation

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-006`
- **PRD feature group**: Check-In and Logging
- **Trace**: `UC-001` (Product Truth source, PRD §5) **+ `EI-001`** (today's unfinished business resolved — the loop visibly closes) + `WF-006` (back-filled Step 6 post Gate).
- **Necessity**: `focus-task` — close-the-loop result: confirm the save and route next
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Save Entry from `FS-005`; no other entry — deep links cannot land here.
- **Exit targets**: Done collapses the sheet to `FS-002` in logged state; View-insight link (premium, sufficient data) jumps to `FS-011`.
- **Back behavior**: No Back — the entry is already persisted; the sheet dismisses forward only.

---

## §3. Sections + Components

1. **Confirmation hero** — large glyph of the logged emotion, one-line summary ("Calm · energy 4"), haptic tick on appear.
   - touch target: hero is static, 64pt glyph, no tap target.
   - safe-area notes: hero centers in the upper sheet area, clear of the grabber and island.
2. **Streak delta line** — "Day 6 in a row" or first-day encouragement, with `COMP / StreakFlame` mini.
   - touch target: line taps through to FS-021 at 44pt height.
   - safe-area notes: line sits mid-sheet; never overlaps the sheet drag handle.
3. **Done footer** — `COMP / PrimaryCTA` Done plus a quiet View-insight link when eligible.
   - touch target: Done 52pt; insight link 44pt.
   - safe-area notes: footer docks above the home indicator; sheet detent fixed so content never scrolls under it.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — confirmation displays the persisted entry; no inputs exist | none | no | none | none |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Done `F-017` | tap CTA | always | instant dismiss | sheet collapses to FS-002 logged | none |
| View streak `F-018` | tap delta line | always | instant | FS-021 pushed after dismiss | none |
| View insight `F-019` | tap link | premium + 5+ entries | instant | FS-011 pushed after dismiss | insight_locked → link hidden, not errored |

---

## §6. Screen States

- **loading**: N/A — entry is already saved when this screen appears.
- **content**: Hero summary + streak line + Done; insight link conditional on eligibility.
- **empty**: N/A — always rendered from a just-saved entry.
- **error**: N/A with reason — no failing operation originates here.
- **offline**: Fully rendered — nothing fetches.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| insight_locked | No message — link hidden when ineligible | n/a; upsell lives on FS-023, not here |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Done CTA | `IMMEDIATE` | Answers the screen's central question: close the loop. |
| Confirmation hero | `CONTEXTUAL` | Proof of what was recorded, glanced once. |
| Streak delta line | `CONTEXTUAL` | Continuity feedback tied to this exact save. |
| View-insight link | `PROGRESSIVE` | Appears only when data and entitlement allow. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Show AI insight inline here to reward the fresh log. |
| Why it loses | Insights need weekly aggregates; a same-minute pseudo-insight would invent signal from one entry and break the citation promise. |
| Chosen anchor | Done closing the loop, insight deferred to its own surface. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a saved Happy + energy 5 entry When FS-006 appears Then the hero echoes Happy with 5 dots and Done is tappable.
2. Given Done tapped When the sheet collapses Then FS-002 shows today as logged.
3. Given a free-tier user with 2 entries When FS-006 appears Then no insight link renders.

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
