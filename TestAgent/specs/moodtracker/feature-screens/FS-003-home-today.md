# Feature Screen — `FS-003` Home / Today

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-003`
- **PRD feature group**: checkin
- **Trace**: `UC-001`, `UC-002`, `UC-003`, `UC-015` **+ `EI-001`** (today's climate dominates) **+ `EI-002`** (composer CTA beats history).
- **Status**: Draft
- **Necessity**: `persistent-state` (the daily return surface; today-status + streak + stream live here)

---

## §2. Entry / Exit

- **Entry points**: FS-001 route; tab Home; notification tap (reminder/insight/warning with entry params); widget tap; FS-008 save returns here
- **Exit targets**: `FS-004` (start check-in); `FS-009` (insight drill); `FS-013` (report); `FS-014` (entry detail from stream)
- **Back behavior**: tab root — no back; stream scroll position preserved per day

---

## §3. Sections + Components

1. **Climate header** — weather-word + matrix state + mascot state for today (or pre-log neutral)
   - touch target: header tap 44pt → opens FS-004 when unlogged
   - safe-area notes: below notch/Dynamic Island; sticky under scroll
2. **Composer CTA stage** — check-in CTA (or resume-draft when draft exists) + streak badge
   - touch target: CTA pill ≥44pt; streak badge 44pt hit → streak explainer sheet
   - safe-area notes: CTA in thumb zone (bottom two-thirds); above home indicator
3. **Honest-math feed** — top 3 correlation cards (suppressed below n=5)
   - touch target: cards 44pt rows → FS-009/FS-010 detail
   - safe-area notes: full-width; no horizontal scroll at 390pt
4. **History stream** — past moment cards, newest first, lazy-loaded
   - touch target: moment rows 44pt → FS-014 detail; swipe-left edit
   - safe-area notes: paginated; bottom inset above tab bar

---

## §4. Fields (typed)

n/a — no input here; capture lives in FS-004..007 (reason: Home is orientation + navigation, keeps First Glance on climate per EI-001).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Start check-in | `F-001` | tap CTA | always (new or resume) | none — instant local nav | push FS-004 | none — read-only open, cannot fail |
| Open insight | `F-012` | tap card | card exists | skeleton on target | push FS-009 | insight_stale → card hidden, feed refreshes |
| Open moment | `F-004` | tap row | entry exists | none — instant local nav | push FS-014 | entry_missing → row removed + toast |
| View streak | `F-018` | tap badge | always | none — system presents | explainer sheet | none — read-only open, cannot fail |

---

## §6. Screen States

- **loading**: skeleton climate + composer (store read < 500ms target)
- **content**: header + CTA + feed + stream
- **empty**: Day-1: comfort mascot + "Log your first climate" CTA (feed hidden, never blank skeleton forever)
- **error**: store read fail → cached yesterday + retry banner (never fully blank)
- **offline**: full local content + subtle offline badge; sync queued
- **permission-denied**: n/a (no permission gated here)

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| store_read_fail | "Couldn't load — showing yesterday." | Retry banner; background re-read |
| insight_stale | (card silently hidden) | feed refreshes |
| entry_missing | "That entry is gone." | row removed |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Climate header | `IMMEDIATE` | Answers "how am I today" — the climate must win first glance per EI-001 |
| Composer CTA | `CONTEXTUAL` | Appears as the do-next once climate lands; the retention action one tap away |
| Honest-math feed | `CONTEXTUAL` | Appears once n≥5; supports why-question after today's state lands |
| History stream | `SECONDARY` | Reference value; must not outrank today's action (EI-002) |
| Streak badge | `SECONDARY` | Encouragement, never shame — recovery streak logic, no countdown alarm |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Week chart as hero (data-first home) |
| Why it loses | Day-1 users see an empty chart (meaningless emptiness); cold for stressed users who need today's mirror first |
| Chosen anchor | Climate header |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given unlogged today When Home opens Then climate header shows neutral state + CTA "Log today's climate" above all history
2. Given fewer than 5 samples When Home opens Then honest-math feed is hidden, not skeletons
3. Given stored draft exists When Home opens Then CTA reads "Resume check-in" and restores FS-004..007 state
4. Given offline When Home opens Then full local content renders with offline badge, no error screen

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
