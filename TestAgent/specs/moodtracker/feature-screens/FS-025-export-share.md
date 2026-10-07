# Feature Screen — `FS-025` Export / Share

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-025`
- **PRD feature group**: trust-safety
- **Trace**: `UC-024` **+ `EI-004`** (letter voice — export reads as your month in numbers + words, therapist-ready).
- **Status**: Draft
- **Necessity**: `distinct-goal` (date-ranged document generation + share is a different goal from browsing or managing data)

---

## §2. Entry / Exit

- **Entry points**: FS-020 Export CTA (range param); FS-013 archive "export this month"; FS-014 filtered list "export results"
- **Exit targets**: share sheet (system); back to origin with range kept
- **Back behavior**: back keeps range + format; generated file cached 24h for re-share

---

## §3. Sections + Components

1. **Range picker** — presets (last 30/90, all) + custom start/end + entry count preview ("42 entries")
   - touch target: presets 44pt; date wheels native
   - safe-area notes: top; count updates live
2. **Content toggles** — include charts / journal text / tags (all on default; journal off warns "therapist version usually includes words")
   - touch target: toggles 44pt
   - safe-area notes: mid; wraps at AX5
3. **Generate + share** — Generate CTA (paid gate when locked) → preview → system share sheet
   - touch target: CTA ≥44pt thumb zone
   - safe-area notes: pinned bottom; preview scrolls above

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| export_range | enum(last30, last90, all, custom) + start/end ISO8601 | yes | start ≤ end, range ≤ 366 days | err_range_invalid |
| include_charts | bool | no, default true | — | — |
| include_journal | bool | no, default true | — | — |
| include_tags | bool | no, default true | — | — |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Preview count | `F-028` | range/toggle change | range valid | none — instant local nav | count updates live | range_invalid → inline hint, CTA disabled |
| Generate PDF | `F-028` | tap CTA | valid + paid (free → paywall sheet) | generating spinner ≤5s | preview renders | export_fail → retry; gate_locked → paywall sheet |
| Share file | `F-028` | tap share | file exists | none — system presents | system sheet | none — documented no-fail path |

---

## §6. Screen States

- **loading**: generating spinner (PDF render ≤5s for 366-day max)
- **content**: picker + toggles + CTA (+ preview after generate)
- **empty**: zero entries in range → "nothing in this range" + range suggest (never generate blank PDF)
- **error**: export_fail inline + retry; file cached so retry is cheap
- **offline**: identical (local render; share via files works offline)
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| range_invalid | "Pick a valid date range." | inline hint, CTA disabled with reason |
| export_fail | "Couldn't build the PDF — try again." | inline Retry (cached inputs) |
| gate_locked | (paywall sheet) | unlock or narrow to free preview (first page) |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Range picker + count | `IMMEDIATE` | Answers "what's inside" — count preview is the trust anchor before generating |
| Content toggles | `CONTEXTUAL` | Appear as the shape-choice once range is set |
| Generate CTA | `CONTEXTUAL` | Appears as the commit once scope is clear |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | One-tap "export everything" (no range/toggles) |
| Why it loses | Therapist-prep needs bounded ranges (David persona: "last month since meds changed"); all-or-nothing leaks over-sharing and builds huge PDFs |
| Chosen anchor | Range picker + live count |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given range with 0 entries When selected Then "nothing in this range" + suggest nearest non-empty month, CTA disabled (never blank PDF)
2. Given free user When Generate tapped Then paywall sheet offers upgrade; first-page preview still viewable free
3. Given 366-day range When generating Then completes ≤5s on iPhone 12-class or progress note shows (never silent stall)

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
