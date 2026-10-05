# Feature Screen — `FS-019` Tips Library

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-019`
- **PRD feature group**: AI Guidance
- **Trace**: `UC-018` (Product Truth source, PRD §5) **+ `EI-006`** (tips ordered by the user's own impacts — every tip traces to its chart) + `WF-019` (back-filled Step 6 post Gate).
- **Necessity**: `distinct-object` — the ordered tip collection with tried-state per tip
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Insights tab tips section; saved-tip action from `FS-017`; weekly-report suggestion link from `FS-015`.
- **Exit targets**: Tip row expands inline; chart-source link jumps to `FS-014`; tried-it marks the tip done for the week.
- **Back behavior**: Standard push-pop; expanded tips collapse on back first.

---

## §3. Sections + Components

1. **Top-tip hero** — the single highest-impact suggestion with its basis line.
   - touch target: hero static; chart-source link 44pt.
   - safe-area notes: hero clears the navigation title and island.
2. **Tips list** — remaining tips ordered by the user's tag impacts, each with tried-it control.
   - touch target: tip rows 64pt minimum; tried-it buttons 44pt square.
   - safe-area notes: rows keep side insets; controls never crowd the trailing edge.
3. **Saved shelf** — tips kept from `FS-017` with their original answers attached.
   - touch target: saved rows 56pt height.
   - safe-area notes: shelf sits below the list; bottom rows clear the tab bar zone.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| tried_state | map tip-id to bool | no — internal weekly state | tip-id must exist | err_tip_unknown |
| saved_filter | enum all/mine | no — defaults all | must be a known filter | err_none |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Expand tip `F-062` | tap row | always | instant expand | steps + chart-source link shown | none |
| Open chart source `F-063` | tap link | tip has source chart | instant | FS-014 on the driving tag | source_gone → link hidden, tip stays |
| Mark tried `F-064` | tap tried-it | tip not yet tried this week | instant confirm | tip checked for the week | tip_unknown → notice, list refreshes |
| Remove saved `F-065` | swipe on saved row | row is user-saved | instant remove | row gone with undo window | none |

---

## §6. Screen States

- **loading**: Shimmer list while tips order against tag impacts.
- **content**: Hero + ordered list + saved shelf.
- **empty**: No computable tips (thin data) shows the log-more CTA; no saved tips shows the save-hint line.
- **error**: Ordering failure shows retry; alphabetical fallback list renders meanwhile.
- **offline**: Fully usable — tips and impacts are local.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| tip_unknown | UI copy: "That tip retired — the list refreshed." | list refreshes |
| source_gone | No message — source link hidden | tip stays readable |
| order_failed | UI copy: "Tips did not order — retry." | retry; fallback list shown |
| thin_tip_data | UI copy: "Log a few tagged days to unlock personal tips." | redirect CTA into FS-002 |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Top-tip hero | `IMMEDIATE` | Answers the screen's central question: what should I try. |
| Tips list | `CONTEXTUAL` | Ordered alternatives behind the top pick. |
| Tried-it controls | `CONTEXTUAL` | Weekly follow-through attached to each tip. |
| Chart-source links | `SECONDARY` | Proof for the skeptical, tucked per tip. |
| Saved shelf | `SECONDARY` | Personal keeps, consulted rarely. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Show an endless feed of wellness tips to maximize engagement. |
| Why it loses | Endless generic tips train skimming and bury the one suggestion grounded in the user's data; the library is ranked and finite by design. |
| Chosen anchor | The top-tip hero over a finite ranked list. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given "late coffee" as top negative tag When FS-019 renders Then the hero suggests the coffee change with the FS-014 source link.
2. Given tried-it tapped on a tip When the week changes Then the tip returns to untried.
3. Given zero tagged entries When FS-019 opens Then the log-more CTA shows instead of tips.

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
