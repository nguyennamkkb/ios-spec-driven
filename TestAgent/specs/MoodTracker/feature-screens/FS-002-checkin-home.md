# Feature Screen — `FS-002` Check-In Home

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-002`
- **PRD feature group**: Check-In and Logging
- **Trace**: `UC-001` (Product Truth source, PRD §5) **+ `EI-001`** (today's unfinished business plus its single next action dominates) + `WF-002` (back-filled Step 6 post Gate).
- **Necessity**: `top-level-area` — Today tab root; the daily-logging home all flows return to
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Today tab root after onboarding; return from `FS-006` after confirmation collapses back here; widget deep link `moodtracker://checkin` lands here with today preselected.
- **Exit targets**: Start-check-in CTA presents `FS-003`; past-day rows push `FS-009`; streak pill pushes `FS-021`.
- **Back behavior**: Tab root — no back control; system back gesture does nothing here.

---

## §3. Sections + Components

1. **Today banner** — date line, logged/unlogged state, and the start-or-review CTA (`COMP / PrimaryCTA`).
   - touch target: CTA 52pt height; banner itself is not tappable.
   - safe-area notes: banner starts below the top safe area; content never slides under Dynamic Island.
2. **This-week strip** — 7 day cells with emotion glyph or hollow ring for missing days.
   - touch target: each day cell 44pt square.
   - safe-area notes: horizontal scroll keeps a small leading inset; no clipping at the trailing safe edge.
3. **Streak pill row** — flame count plus milestone hint text, quiet placement under the strip.
   - touch target: whole pill 44pt height, single tap target.
   - safe-area notes: pill row respects bottom tab clearance so it never collides with the tab bar.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — this launcher holds no inputs; selections happen downstream | none | no | none | none |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Start check-in `F-003` | tap CTA | today has no entry yet | sheet presentation, no spinner | FS-003 presented | none — presentation cannot fail offline |
| Review today `F-004` | tap CTA variant | today already logged | instant | FS-009 for today's entry | entry_missing → CTA falls back to start mode |
| Open day cell `F-005` | tap cell | cell has an entry | instant push | FS-009 for that date | none |

---

## §6. Screen States

- **loading**: Skeleton over banner and strip for under half a second on cold start while SwiftData warms.
- **content**: Banner reflects logged/unlogged today; strip shows logged days filled, missing days hollow.
- **empty**: First-launch variant — strip fully hollow with the helper line UI copy: "Your week fills in as you log."
- **error**: Store-read failure shows banner retry row; strip stays cached.
- **offline**: Fully usable — all data is local; sync badge hidden, not errored.
- **permission-denied**: N/A with reason — this screen requests no permission.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| entry_missing | UI copy: "Today is not logged yet — start your check-in." | redirect into start mode |
| store_read_fail | UI copy: "Could not load your week — retry." | retry button reloads SwiftData fetch |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Start/review CTA | `IMMEDIATE` | Answers the screen's central question: log today or see today. |
| Today banner state line | `CONTEXTUAL` | Changes meaning only between logged and unlogged. |
| Week strip | `CONTEXTUAL` | Supporting evidence for the streak story. |
| Streak pill | `SECONDARY` | Quiet proof of continuity, never the headline. |
| Past day cells | `SECONDARY` | Drill-down access, not daily reading. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Make the streak flame the hero so users chase continuity. |
| Why it loses | A flame-first home teaches streak anxiety — the exact dark pattern Step 5 screens for — and punishes honest missed days. |
| Chosen anchor | The start/review CTA answering today's unfinished business. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given today is unlogged When FS-002 opens Then the CTA reads Start and taps present FS-003.
2. Given today is logged When FS-002 opens Then the CTA reads Review and taps push FS-009 for today.
3. Given 3 logged days this week When the strip renders Then exactly those 3 cells show glyphs and 4 stay hollow.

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
