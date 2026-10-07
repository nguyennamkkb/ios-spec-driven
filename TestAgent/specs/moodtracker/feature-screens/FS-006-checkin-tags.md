# Feature Screen — `FS-006` Check-In: Tags

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-006`
- **PRD feature group**: checkin
- **Trace**: `UC-002` (tags shape the day) **+ `EI-002`** (next action beats history — last-used-first recall keeps this step under 10s).
- **Status**: Draft
- **Necessity**: `focus-task` (multi-select recall task; separated so emotion/energy stay one-question screens)

---

## §2. Entry / Exit

- **Entry points**: FS-005 auto-advance (emotion+energy params); draft resume jumps here when axes already set
- **Exit targets**: `FS-007` (continue, tags optional) / `FS-008` (skip journal → save); back to `FS-005`
- **Back behavior**: back keeps selected tags; axes preserved

---

## §3. Sections + Components

1. **Suggested tags** — last-used-first chips + smart suggestions from history (max 12 visible, search narrows)
   - touch target: chips ≥44pt; multi-toggle with check state
   - safe-area notes: wraps vertically (no horizontal scroll); search field above keyboard
2. **Custom tag creator** — inline text row ("+ New tag") with dedup warning
   - touch target: row 44pt; create button 44pt
   - safe-area notes: keyboard avoidance; name max 24 chars counter
3. **Continue / skip** — Continue pill + "Skip tags" text
   - touch target: pill ≥44pt in thumb zone
   - safe-area notes: pinned above home indicator

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| selected_tags | string[] (ids) | no (tags optional per PRD) | each id exists | err_tag_unknown |
| custom_tag_name | string ≤24 chars | no | unique case-insensitive; no emoji-only | err_tag_duplicate |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Toggle tag | `F-006` | tap chip | tag exists | chip fills | counter updates | tag_unknown → chip removed + toast |
| Create custom tag | `F-007` | tap create | name valid + unique | brief spinner | chip added + selected | tag_duplicate → inline warning, no dup created |
| Continue | `F-006` | tap pill | always (zero tags allowed) | none — instant local nav | push FS-007 | none — local select, cannot fail |
| Skip tags | `F-006` | tap text | always | none — instant local nav | push FS-008 (save) | none — user-choice exit, not a failure |

---

## §6. Screen States

- **loading**: n/a (tags cached locally; suggestions computed < 100ms)
- **content**: suggestions + creator + continue
- **empty**: no tags ever → suggestions show starter pack (work, sleep, exercise, family, health), creator emphasized
- **error**: tag store read fail → creator only + retry banner
- **offline**: identical (all local)
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| tag_unknown | "That tag is gone." | chip removed |
| tag_duplicate | "You already have this tag." | select existing instead |
| tagstore_fail | "Tags didn't load — try again." | Retry banner; creator still works |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Suggested tag chips | `IMMEDIATE` | Answers "what shaped today" — recall-first keeps step <10s |
| Continue pill | `CONTEXTUAL` | Appears as the done-path once chips scan; zero-tag allowed |
| Custom creator | `CONTEXTUAL` | Appears when suggestion misses; power path, not default |
| Skip tags | `SECONDARY` | Escape for fastest loggers; must not outrank chips |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Mandatory ≥1 tag (forces correlation data) |
| Why it loses | Forced tagging breaks sub-30s promise on hectic days and punishes honest "nothing special" days; min-sample guard (n=5) already protects insight quality |
| Chosen anchor | Suggested chips (optional) |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given history with overtime×7 When FS-006 opens Then overtime chip ranks first in suggestions
2. Given duplicate name "Overtime" (exists "overtime") When create tapped Then inline warning, no duplicate row created
3. Given zero tags selected When Continue tapped Then FS-007 opens (tags optional, no block)
4. Given first-ever user When FS-006 opens Then starter pack shows + creator emphasized, never an empty chip area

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
