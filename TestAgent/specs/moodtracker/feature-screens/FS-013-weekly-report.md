# Feature Screen — `FS-013` Weekly Report

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-013`
- **PRD feature group**: ai-report-actions
- **Trace**: `UC-011` **+ `EI-004`** (letter voice about your numbers — personal headline citing the user's week, never generic advice).
- **Status**: Draft
- **Necessity**: `distinct-object` (the weekly letter with narrative + action + history is a distinct object from cards/charts)

---

## §2. Entry / Exit

- **Entry points**: tab Report; Monday-morning notification; FS-003 report teaser; FS-009 "week in a letter" link
- **Exit targets**: micro-action tap → `FS-022` (breathing) or `FS-004`; past-report pager; share → system sheet (paid)
- **Back behavior**: tab root; reading position kept per report

---

## §3. Sections + Components

1. **Letter head** — personal headline ("Your overtime week, in numbers") + week range + AI/templated badge ("what was sent" receipt link for AI version)
   - touch target: receipt link 44pt (AI only)
   - safe-area notes: top below notch; wraps at AX5
2. **Pattern narrative** — 3-5 short paragraphs (templated free / AI paid), each citing injected numbers
   - touch target: n/a (read); number taps → gloss sheet
   - safe-area notes: body text size; line length full width
3. **One action** — the single suggested micro-action card (breathing / walk / sleep wind-down) with start CTA
   - touch target: CTA ≥44pt thumb zone
   - safe-area notes: pinned mid-scroll, reachable
4. **Report archive** — past weeks list (headline + avg mood dots)
   - touch target: rows 44pt
   - safe-area notes: bottom; lazy-loaded

---

## §4. Fields (typed)

n/a — read-only letter (reason: no input; action outcome logged via target screens, not here).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Generate report | `F-014` | on appear Monday / pull | week has ≥1 entry | skeleton → (AI: background ≤8s) | letter renders | ai_fail → templated fallback + "AI unavailable" note, never blank |
| Start suggested action | `F-014` | tap CTA | action exists | none — instant local nav | push FS-022/FS-004 | action_expired → card swaps to next best |
| Open receipt | `F-014` | tap link | AI version | none — system presents | "what was sent" sheet (aggregates shown) | none — read-only open, cannot fail |
| Open past report | `F-014` | tap row | report exists | none — instant local nav | letter swaps | report_missing → row removed |

---

## §6. Screen States

- **loading**: letter skeleton (AI: progress note "writing your week…", cancellable)
- **content**: head + narrative + action + archive
- **empty**: zero-entry week → "no week to tell yet" + FS-004 CTA (never a fake letter)
- **error**: ai_fail → full templated letter + note (graceful, not error screen)
- **offline**: templated letter from cache; AI badge shows "offline version"; action works
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| ai_fail | "AI unavailable — here's your week in numbers." | templated fallback renders; retry link |
| action_expired | (card swaps silently) | next-best action shown |
| report_missing | "That report is gone." | row removed |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Letter head + narrative | `IMMEDIATE` | Answers "what was my week" — the pull-back hook lives in the headline |
| One action | `CONTEXTUAL` | Appears as the do-next once the story lands; one action only (never a list) |
| Report archive | `SECONDARY` | History for the curious; must not outrank this week's letter |
| Receipt link | `RARE` | Trust affordance for privacy-minded; invisible to others |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Dashboard-style report (stats grid + 3 action buttons) |
| Why it loses | Grids get skimmed, not read; a letter with ONE action converts reflection into behavior (GF-005), grids convert into scrolling |
| Chosen anchor | Letter narrative |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given AI fails offline When report opens Then full templated letter renders with "offline version" note, zero blank
2. Given paid AI report When opened Then every paragraph cites ≥1 injected number and receipt link shows exactly what was sent
3. Given zero-entry week When opening Then "no week to tell yet" + FS-004 CTA, never generated filler
4. Given action tapped When target unavailable Then next-best action swaps in, no dead CTA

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
