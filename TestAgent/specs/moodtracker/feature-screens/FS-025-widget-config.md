# Feature Screen — `FS-025` Widget Config

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-025`
- **PRD feature group**: Integrations & Widgets
- **Trace**: `UC-014` (interactive home-screen widget: check-in ≤2 taps, streak reflection; 1 free, unlimited Premium) **+ `EI-001`, `EI-006`** (single daily action dominates its surface; no typing demanded — the widget is the instrument's smallest surface). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-020` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-object` (the widget entity — size, content, check-in binding — configured outside the app, previewed inside it)

---

## §2. Entry / Exit

- **Entry points**: `FS-016` widget row (no params); iOS home-screen edit flow surfaces this config via deeplink (params: size hint)
- **Exit targets**: Done → `FS-016`; preview tap → `FS-005` with today state (params: none)
- **Back behavior**: Back pops to Settings; size/content choices apply on selection (no staging)
- **Route table + time budget**: N/A with reason — configuration destination, not a gated entry point

---

## §3. Sections + Components

1. **Size + content choice** — the two honest options (streak glance vs check-in shortcut) as aligned comparison cards, each carrying its own live miniature preview so shape and job are judged together; locked sizes stay visible with honest text labels, de-emphasized so they never bid against the choosable one (see `visual-research/b1-thumb-instrument/ANALYSIS.md`: instrument_09 docked card with switched views; instrument_05 deferred secondary cards; against instrument_16 card-stack density)
   - touch target: option rows ≥44pt; previews non-interactive
   - safe-area notes: previews keep 16pt margins; lock labels text-accompanied
2. **Check-in binding** — tap behavior stated inline on the chosen size (shortcut taps on the compact shape, full instrument handoff on the large one); the binding reads where the size is chosen so no hidden behavior survives installation
   - touch target: binding rows ≥44pt
   - safe-area notes: binding text wraps at AX sizes; rows clear home indicator
3. **Confirm handoff** — Done fires the OS gallery intent only after a choice; the handoff follows the decision and never precedes it, keeping the explicit-confirmation discipline of a commit pinned after a dense choice set (see `visual-research/b1-thumb-instrument/ANALYSIS.md`: instrument_12 SELECT commit pinned after the choice grid)
   - touch target: Done row ≥44pt
   - safe-area notes: pinned above home indicator; reachable in the thumb zone at 390pt width

---

## §4. Fields (typed)

n/a — widget configuration is size/content selections contracted in §5 (reason: two taps maximum by UC-014; a form would already violate the widget's own budget).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Choose size + content | `F-036` | tap option row | size unlocked for tier | none | binding preview updates | locked-size → paywall info (§7) |
| Confirm widget | `F-036` | tap Done | option chosen | none | iOS widget gallery intent (OS-owned) | n/a — OS-owned |
| Preview streak binding | `F-037` | tap preview | streak exists | none | `FS-005` opens with today state | n/a — local route |

---

## §6. Screen States

- **loading**: N/A with reason — two options render synchronously from tier state
- **content**: choices + binding (resting state)
- **empty**: N/A with reason — options always exist (locks are states, not absence)
- **error**: N/A with reason — no fallible operation (OS owns installation)
- **offline**: content (identical — nothing fetched)
- **permission-denied**: N/A with reason — widgets request nothing

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| locked-size (free tier picks Premium size) | UI copy: "Bigger widgets are Premium — the small one checks in just as fast." | honest info + paywall path; small widget stays available |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Size + content choice | `IMMEDIATE` | the widget's shape decides its glance job, so the placement decision must lead or the 2-tap installation budget fails silently |
| Check-in binding | `CONTEXTUAL` | tap behavior belongs to the chosen size and is stated there, giving installers certainty about what each tap will do |
| Done | `CONTEXTUAL` | the OS gallery handoff answers the choice after it is made, never inviting confirmation before a configuration exists |

**Counter Hypothesis** — Supporting screen (short): no-config widget (one fixed widget, zero choice) was on the table; it loses because lock-screen glances and home-screen shortcuts ask different jobs of one shape — the scout's switched-view cards show one surface serves both only when the chosen view is explicit, while a fixed shape serves neither placement perfectly and two honest options avoid a settings maze.

| | |
|---|---|
| Counter hypothesis | Zero-config single widget (no choice at all) |
| Why it loses | A fixed shape serves neither placement's glance job perfectly; two explicit options cover both jobs without maze-like settings |
| Chosen anchor | Size + content choice |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given free tier When the screen opens Then the small widget option is choosable with binding stated and larger sizes honestly locked.
2. Given a size choice When Done tapped Then the iOS widget gallery intent fires for that configuration.
3. Given a locked size tap When picked Then the honest Premium note plus paywall path appear with the small option intact.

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
