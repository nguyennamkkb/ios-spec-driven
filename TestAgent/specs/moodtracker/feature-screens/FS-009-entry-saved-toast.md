# Feature Screen — FS-009 Entry Saved Toast

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-009`
- **PRD feature group**: G1 Quick Check-in
- **Trace**: `UC-001`, `UC-015` (Product Truth source, PRD §5) + `EI-001` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: today's headline numeral dominates Home)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-009`
- **Necessity**: `distinct-goal`
- **PRD §8 position**: Row 9, Entry Saved confirmation plus streak delta, follows the check-in entry. This is a transient confirmation over Today with auto-dismiss — a distinct goal (confirm + reward), never a full takeover of the Today context.

---

## §2. Entry / Exit

- **Entry points**: Single path — save completion on `FS-006` surfaces this confirmation over `FS-005`. No tab entry, no deep-link entry, no direct arrival; it exists only as the outcome of a save.
- **Exit targets**: Auto-dismiss returns focus to `FS-005` with today state and streak refreshed underneath; there is no user-navigated destination and no control leading elsewhere.
- **Back behavior**: N/A — transient element with no navigation history; system back during visibility affects `FS-005` underneath, never this confirmation.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: the confirmation floats over the Today tab of the 4-tab structure (Today, Stats, Calendar, More) and changes nothing about it.

---

## §3. Sections + Components

1. **Confirmation element** — Saved text with entry time plus success icon, referencing `COMP / AppToast`, auto-clearing without user action.
   - touch target: exception — non-interactive by design; no target required because tapping performs no action and the element clears on its own.
   - safe-area notes: bottom-anchored above the tab bar and home indicator so it never covers the center check-in control; landscape keeps it inside the bottom inset.
2. **Streak delta readout** — Streak count change ("streak 12, +1 today") beneath the confirmation text, fed by the recomputed counters.
   - touch target: exception — read-only reward text, not a control; no target required because it carries no action.
   - safe-area notes: travels with the confirmation element; shares the same tab-bar and home-indicator clearance; landscape keeps it legible at one glance.

---

## §4. Fields (typed)

n/a — this confirmation captures no input. It reports the outcome of a save decided on `FS-006` and a streak recompute owned by the counters; timers and dismissal are system behavior, not fields.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Confirm saved entry | `F-062` | Save completion on `FS-006` | Entry persisted | No waiting state; confirmation renders at once | Confirmation visible over `FS-005` with [Toast §2.1] and [Haptic §3.4 Success], then auto-clears | `streak_delta_unavailable` → confirmation still shows, delta hidden (see §7) |
| Present streak delta | `F-027` | Streak recompute finishes after save | Counters readable | Counters recomputing; confirmation shows without delta meanwhile | Delta readout appears beneath the confirmation text | `streak_delta_unavailable` → delta stays hidden, confirmation unaffected (see §7) |

---

## §6. Screen States

- **loading**: N/A — local save and recompute render the confirmation at once; no waiting state exists by design.
- **content**: Confirmation text with entry time, plus streak delta when counters resolve.
- **empty**: N/A — this confirmation never lists a collection.
- **error**: N/A — save errors surface on `FS-006` before this confirmation can appear; nothing here can fail into an error view.
- **offline**: N/A — local-only save per PRD §7.3 shows the identical confirmation offline; no distinct state needed.
- **permission-denied**: N/A — no permission gates a save confirmation.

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
| `streak_delta_unavailable` | No user message — the confirmation "Saved" still shows; only the delta line is hidden. | No recovery needed; counters refresh on the next visit to `FS-005`. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Confirmation text ("Saved" + entry time) | `IMMEDIATE` | Answers the screen's central question — did it save — in the one glance the auto-dismiss window allows. |
| Streak delta readout | `CONTEXTUAL` | Reward that deepens the save moment; meaningful only beside the confirmation it celebrates. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Streak-first anchor: large "+1 streak 12" dominating, "Saved" as small print. |
| Why it loses | The delta is absent on non-streak days and delayed when counters recompute, so leading with it makes the confirmation flicker; certainty of save is the universal need, streak is the bonus. |
| Chosen anchor | Confirmation text ("Saved" + entry time) |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a completed save on `FS-006` When the handoff runs Then the "Saved" confirmation with entry time appears over `FS-005` without any user action.
2. Given the confirmation visible When its interval elapses Then it clears on its own and `FS-005` underneath shows refreshed today state.
3. Given counters unresolvable after save When the confirmation shows Then "Saved" still appears while the streak delta line stays hidden.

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
