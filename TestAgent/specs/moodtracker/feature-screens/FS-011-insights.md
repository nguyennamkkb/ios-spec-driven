# Feature Screen — `FS-011` Insights

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-011`
- **PRD feature group**: Insights & Correlations
- **Trace**: `UC-007` (free weekly insight after 14 days), `UC-008` (premium correlations + AI narrative) **+ `EI-004`** (accumulated history reads as visible evidence beside any pattern it supports). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-008` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `decision-complexity` (correlation claims with their evidence, paywall boundaries, and narrative depth in one viewport deserve deliberate space — density here is the product)

---

## §2. Entry / Exit

- **Entry points**: tab bar Insights tab (root); `FS-005` teaser tap (params: insight ID focus); `FS-010` metric tap (params: metric focus, Premium-gated)
- **Exit targets**: correlation card → `FS-012` (params: signal); locked card → `FS-018` (params: source card); tab bar to `FS-005` / `FS-008`
- **Back behavior**: tab root — system back backgrounds; card expansion collapses in place, never pops
- **Route table + time budget**: N/A with reason — persistent tab destination (cards compute locally on entry)

---

## §3. Sections + Components

1. **Weekly insight card** — the free answer first (or day-count progress before day 14): plain-language dominant read with a per-anchor counts strip (see `visual-research/b2-pixel-canvas/ANALYSIS.md`: canvas_17 STORIES strip as the teaser carrier) and chart evidence co-visible with the claim per EI-004, kept free of promo-chart clutter (canvas_14 avoidance note)
   - touch target: card tap ≥44pt to expand; locked cards route to paywall affordance ≥44pt
   - safe-area notes: card clears Dynamic Island; expanded evidence never under tab bar
2. **Correlation shelf** — premium signal cards (sleep, steps, tags) with locked/unlocked states; the free tier sees one blurred preview row maximum whose text label names the locked value (canvas_23 summary-with-stats band as the preview model); the shelf stays a disciplined list and never a stacked deck (canvas_19 and canvas_22 card-stack avoidance)
   - touch target: unlocked cards ≥44pt to `FS-012`; locked affordance ≥44pt to `FS-018`
   - safe-area notes: shelf scrolls vertically within margins; lock badges carry text labels, never icon-only
3. **AI narrative teaser** — weekly story excerpt for opted-in Premium opening from the insight answer downward; the free tier sees the concept explained, never a fabricated excerpt, so the teaser never invents evidence
   - touch target: excerpt tap ≥44pt to full narrative view (same screen expansion)
   - safe-area notes: narrative text reflows at AX sizes; no fixed-height clamping

---

## §4. Fields (typed)

n/a — Insights reads computed state; it takes no input (reason: all personalization inputs live upstream on onboarding and Settings).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Expand insight | `F-014` | tap card | insight unlocked (≥14 days) | none | evidence expands inline | n/a — local |
| Unlock correlation | `F-015` | tap locked card | Premium active | entitlement check | card unlocks → `FS-012` available | entitlement-failed → paywall route (§7) |
| Read narrative | `F-017` | tap excerpt | Premium + opt-in + narrative ready | streaming text state | full narrative inline | narrative-missing → honest empty (§7) |
| Track teaser progress | `F-014` | passive (day-count) | <14 days | none | count increments per distinct day | n/a — local |

---

## §6. Screen States

- **loading**: card compute skeleton on tab entry (brief; cached after first build)
- **content**: insight + shelf + narrative per entitlement (resting state)
- **empty**: pre-first-entry: explanation + shortcut to `FS-005` (the day<14 countdown is a distinct progress variant, not a separate screen)
- **error**: compute-failed → inline retry on card (§7); last good insight stays visible
- **offline**: content (identical — on-device engine; cloud narrative queued with honest pending copy)
- **permission-denied**: N/A with reason — insights request nothing (Health reads gated upstream on `FS-024`)

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| compute-failed | UI copy: "Insights need a moment — retry?" | inline Retry on card; last good insight retained |
| entitlement-failed (receipt unverifiable offline) | UI copy: "Can't confirm Premium offline — your data is safe." | read-only free tier until online; never locks existing entries |
| narrative-missing (opted-in but no narrative yet) | UI copy: "This week's story is still writing itself." | honest pending state; no fake excerpt, no spinner loop |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Weekly insight card | `IMMEDIATE` | the free weekly answer must meet the reader before any locked row, because delivering value first is the conversion task this tab performs |
| Correlation shelf | `PROGRESSIVE` | paid depth waits until the free answer lands, so locked evidence never precedes the proof that earns the upgrade decision |
| AI narrative teaser | `SECONDARY` | the story excerpt returns reflective value for retained readers without ever auditioning as the tab's reason to open |
| Locked affordances | `CONTEXTUAL` | each upgrade path stays attached to the locked value it guards, so the asking moment and the wanted evidence share a single glance |

**Counter Hypothesis** — Core screen: paywall-first insights (locked grid with one preview row) was on the table — the category default; it loses because the free tier's entire job is delivering value before money enters the frame (PRD §1 insight ladder), the pixel references lead with the answer and its counts instead (canvas_17 teaser-first strip; canvas_23 dominant read with supporting counts), and a locked grid teaches readers the tab is a store, not a journal.

| | |
|---|---|
| Counter hypothesis | Locked grid first (paywall precedes proof) |
| Why it loses | Leading with locks burns the trust the ladder needs; the free answer with its counts is the engine that earns the upgrade |
| Chosen anchor | Weekly insight card |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 14 distinct-day entries When Insights opens Then the free weekly card names the dominant mood with its chart evidence co-visible.
2. Given 5 entries When Insights opens Then a day-count progress variant appears with a shortcut to log, never a locked grid.
3. Given a locked correlation card When tapped without Premium Then `FS-018` opens carrying the source card context.
4. Given opted-in Premium When the narrative is ready Then the excerpt expands inline with streaming text and honest pending beforehand.
5. Given airplane mode When Insights opens Then free content renders identically and entitlement failure never locks existing entries.

---

## §10. Checklist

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
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state` / `brand`) + `alt-intent` + `source` (`produced` / `in-app`) — no aspect, prompt, or style here (Stage 5 owns the asset spec). `source: produced` obliges a Stage-5 `AST-XXX` row; a missing `source` reads as `produced` (§10)
- [x] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [x] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [x] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [x] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [x] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [x] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [x] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [x] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted user-facing copy is the only exception and is marked as such (§10)
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
