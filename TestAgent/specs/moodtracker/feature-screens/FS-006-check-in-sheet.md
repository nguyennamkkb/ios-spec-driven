# Feature Screen — FS-006 Check-in Sheet

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-006`
- **PRD feature group**: G1 Quick Check-in
- **Trace**: `UC-001`, `UC-016` (Product Truth source, PRD §5) + `EI-002` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: the one-tap check-in entry wins over all navigation chrome)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-006`
- **Necessity**: `focus-task`
- **PRD §8 position**: Row 6, Check-in entry, 4-mood picker with tags plus energy plus journal row, follows Home Today.

---

## §2. Entry / Exit

- **Entry points**: Arrival from `FS-005` through the center check-in control or the quick-log CTA (one step); widget deep link landing directly here with widget context attached; return from `FS-007` and `FS-008` with the in-progress draft preserved.
- **Exit targets**: Save with a mood selected completes the entry and hands to the `FS-009` confirmation over `FS-005`; context rows open `FS-007`; media row opens `FS-008`; cancel returns to `FS-005` with the draft discarded.
- **Back behavior**: Returns to `FS-005`; a draft with a selected mood keeps its selection when re-entered from the context and media companions, while cancel clears it.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: this entry is reached from the Today tab and its center control, and it never alters the 4-tab structure (Today, Stats, Calendar, More).

---

## §3. Sections + Components

1. **Mood selector zone** — Four mood options (Great, Good, Low, Down) as selectable chips referencing `COMP / MoodChip`, single-select, nothing preselected.
   - touch target: each mood chip padded to 56pt; gaps prevent mistaps; selection state is tappable to change.
   - safe-area notes: top-anchored below the notch and Dynamic Island; full-width within leading and trailing insets; landscape keeps all four options visible.
2. **Context rows zone** — Energy plus tags preview row opening `FS-007` and journal preview row, summarizing attached context without editing it here.
   - touch target: each row is a 48pt tappable area; smallest element meets the minimum.
   - safe-area notes: mid-body band with no notch interaction; rows span insets without overflow; landscape preserves row legibility.
3. **Media row and save zone** — Media preview row opening `FS-008` plus the Save control referencing `COMP / CTAPill`, disabled until a mood is selected.
   - touch target: Save control at 52pt height inside the thumb zone; media row at 48pt; disabled Save remains full-size so layout never shifts.
   - safe-area notes: Save pinned above the bottom safe-area inset clear of the home indicator; landscape keeps Save reachable with one thumb.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| mood | enum (Great / Good / Low / Down) | yes — save is disabled until one is selected | Exactly one option selected | mood_required |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save mood entry | `F-001` | Tap on the Save control | `mood` selected | Entry persisting; Save shows waiting state | Handoff to the `FS-009` confirmation over `FS-005`, confirmed with [Toast §2.1] and [Haptic §3.4 Success] | `entry_save_failed` → inline message + retry (see §7) |
| Complete widget-initiated log | `F-002` | Tap on Save when entry began from a widget deep link | `mood` selected and widget context present | Entry persisting; Save shows waiting state | Same confirmation handoff as above, plus widget timeline refresh requested | `widget_context_expired` → inline message + restart from `FS-005` (see §7) |

---

## §6. Screen States

- **loading**: Entry persisting — Save shows a waiting state while the draft writes to the local store.
- **content**: Mood selector plus context rows plus media row plus Save, with draft state reflected.
- **empty**: N/A — the four mood options are fixed content, always present; there is no collection to empty.
- **error**: Save failure — inline message with retry on the Save control (see §7).
- **offline**: Fully operational — entries queue in the local store per PRD §7.6 with identical confirmation behavior; no banner needed.
- **permission-denied**: N/A — no permission is requested here; media permissions surface on `FS-008`.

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
| `entry_save_failed` | "Your entry could not save. Try again." | Retry on the Save control re-attempts the write; the selected mood is preserved. |
| `widget_context_expired` | "The widget request expired. Start again from Today." | Redirect to `FS-005`; the user re-opens check-in with one tap. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Four-mood selector | `IMMEDIATE` | Answers the screen's central question — which mood — and is the single decision the sub-10-second budget exists for. |
| Save control | `PROGRESSIVE` | The commit step that follows the mood decision; disabled until the decision exists, so it cannot lead. |
| Context rows | `CONTEXTUAL` | Enrichment for users with seconds to spare; must not slow the two-tap core path. |
| Media row | `SECONDARY` | Rare attachment path; present for discoverability, quiet by design. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Save-first anchor: oversized Save control dominating, mood options as compact picks above. |
| Why it loses | Save with no mood chosen is disabled, so leading with it spotlights a dead control; the mood decision is the task, and PRD AC requires the mood selectable in 2 taps — the selector must win. |
| Chosen anchor | Four-mood selector |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival from `FS-005` When the entry opens Then four unselected mood chips and a disabled Save are visible with no scrolling required.
2. Given no mood selected When the entry shows Then Save is disabled and tapping it performs no action.
3. Given a mood selected When Save is tapped Then the entry persists and the `FS-009` confirmation appears over `FS-005`.
4. Given arrival from a widget deep link When save completes Then the confirmation appears and the widget timeline refresh is requested.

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
