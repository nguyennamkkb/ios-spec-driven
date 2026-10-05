# Feature Screen — `FS-021` Streaks and Milestones

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-021`
- **PRD feature group**: Engagement and Habit
- **Trace**: `UC-020` (Product Truth source, PRD §5) **+ `EI-007`** (continuity recorded without streak-anxiety theater) + `WF-021` (back-filled Step 6 post Gate).
- **Necessity**: `distinct-object` — the streak count plus milestone shelf object
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Streak pill from `FS-002`; milestone notification deep link; confirmation delta line from `FS-006`.
- **Exit targets**: Milestone card share opens the system sheet; rescue link (broken streak) pushes `FS-020`.
- **Back behavior**: Standard push-pop; share returns here with the milestone intact.

---

## §3. Sections + Components

1. **Streak counter** — current run with `COMP / StreakFlame`, longest run, and freeze-day note.
   - touch target: counter static; share glyph 44pt beside milestones only.
   - safe-area notes: counter clears the navigation title and island.
2. **Milestone shelf** — 7/30/100/365 badges earned and locked with dates.
   - touch target: earned badges 56pt, tappable for share; locked badges static.
   - safe-area notes: shelf wraps in-grid; no horizontal scroll, no edge clipping.
3. **Broken-streak note** — appears only after a miss: kind copy plus the rescue link to reminders.
   - touch target: rescue link 44pt height.
   - safe-area notes: note sits above tab clearance; never a full-screen takeover.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a — streaks derive from entries; no inputs exist | none | no | none | none |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Share milestone `F-069` | tap earned badge | badge earned | share-sheet spinner | system sheet with milestone card | share_failed → inline retry notice |
| Open rescue `F-070` | tap rescue link | streak broken | instant | FS-020 opens | none |
| View longest run `F-071` | tap counter detail | longest run exists | instant expand | run span + dates shown | none |

---

## §6. Screen States

- **loading**: Skeleton counter while the streak recomputes at midnight boundary.
- **content**: Counter + shelf + conditional broken-streak note.
- **empty**: Zero-day variant with the starter CTA into `FS-003` and no shaming copy.
- **error**: Recompute failure shows retry; last known count stays with a stale flag.
- **offline**: Fully usable — streaks compute locally.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| share_failed | UI copy: "Share did not open — retry." | retry re-presents the sheet |
| recompute_failed | UI copy: "Streak did not update — retry." | retry; stale count flagged |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Streak counter | `IMMEDIATE` | Answers the screen's central question: how unbroken is my habit. |
| Milestone shelf | `CONTEXTUAL` | Proof of distance traveled. |
| Broken-streak note | `PROGRESSIVE` | Appears only on a miss, with kindness. |
| Share control | `SECONDARY` | Celebration export, not the loop. |
| Rescue link | `SECONDARY` | Repair path for the lapsed. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Add streak-freeze purchases and countdown pressure to boost retention metrics. |
| Why it loses | Monetized continuity plus countdowns manufacture the streak-anxiety the product promises to avoid; a missed day must cost nothing but the count. |
| Chosen anchor | The counter with a kind broken-streak note. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 6 consecutive logged days When FS-021 opens Then the counter reads 6 with no milestone earned yet.
2. Given day 7 logged When FS-021 opens Then the 7-day badge shows earned with its date.
3. Given a missed day When FS-021 opens Then the counter resets with the rescue link and no shaming copy.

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
