# Feature Screen — `FS-016` AI Insight Feed

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-016`
- **PRD feature group**: AI Guidance
- **Trace**: `UC-015` (Product Truth source, PRD §5) **+ `EI-006`** (guidance as a companion voice beside the evidence it cites) + `WF-016` (back-filled Step 6 post Gate).
- **Necessity**: `persistent-state` — the standing list of generated insight cards across weeks
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Insights tab AI section (premium); insight-available notification deep link; pattern-alert follow-up from `FS-018`.
- **Exit targets**: Insight card expands inline; citation chip opens `FS-009` read-only-first; Ask follow-up pushes `FS-017` with the insight as context.
- **Back behavior**: Standard push-pop; expanded cards collapse on back instead of popping when an expansion is open.

---

## §3. Sections + Components

1. **Current insight hero** — this week's summary text with entry-count basis line using `COMP / InsightCard`.
   - touch target: hero static; expand control 44pt; citation chips 44pt each.
   - safe-area notes: hero clears the navigation title; chips wrap without trailing-edge clipping.
2. **Citation row** — chips naming the 2+ entries the insight used, each jumping to `FS-009`.
   - touch target: chips 44pt height.
   - safe-area notes: row scrolls horizontally with leading inset preserved.
3. **Past insights shelf** — prior weeks collapsed, cached 12 weeks, regenerable on demand.
   - touch target: shelf rows 52pt height.
   - safe-area notes: shelf scrolls with the page; bottom rows clear the tab bar zone.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| week_id | YYYY-Www string | yes — internal selector | must be a generated week | err_week_missing |
| expanded | bool | no — internal UI state | none | none |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Expand insight `F-050` | tap card | always | instant expand | full text + citations shown | none |
| Open citation `F-051` | tap chip | chip has entry id | instant push | FS-009 read-only-first for that entry | entry_gone → chip removed, notice shown |
| Ask follow-up `F-052` | tap action | premium active | instant | FS-017 with insight context | none |
| Regenerate `F-053` | tap shelf action | week has 4+ days | generation spinner | fresh insight replaces stale one | generation_failed → stale kept, retry offered |

---

## §6. Screen States

- **loading**: Shimmer hero while the weekly insight generates after week close.
- **content**: Hero summary with basis line, citation chips, past shelf.
- **empty**: Shortfall variant ("3 of 4 days logged") with log CTA when the week lacks data — never an invented insight.
- **error**: Generation failure keeps the retry control; stale insight stays readable when present.
- **offline**: Cached insights readable; generation queues with a queued notice.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| generation_failed | UI copy: "Insight did not generate — retry." | retry; stale insight kept |
| entry_gone | UI copy: "A cited entry was deleted — insight kept without it." | chip removed |
| week_missing | UI copy: "That week's insight is gone — pick another." | shelf selection changes |
| insight_locked | UI copy: "AI insights are a Plus feature." | redirect to FS-023 |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Current insight hero | `IMMEDIATE` | Answers the screen's central question: what does my week mean. |
| Citation chips | `CONTEXTUAL` | Proof beside the voice, inspected on demand. |
| Ask follow-up action | `CONTEXTUAL` | Conversation entry attached to this insight. |
| Past insights shelf | `SECONDARY` | Archive, not weekly reading. |
| Regenerate control | `RARE` | Correction for stale reads only. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Show the insight as unattributed wisdom to feel magical. |
| Why it loses | Uncited machine claims about mental states destroy trust the first time one is wrong; citations are the product's trust signature. |
| Chosen anchor | The insight hero with mandatory citation chips. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 5 logged days and premium When the week closes Then the hero cites at least 2 entries by chip.
2. Given 2 logged days When FS-016 opens Then the shortfall notice shows and no insight text renders.
3. Given a free-tier user When FS-016 is requested Then the locked notice routes to FS-023.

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
