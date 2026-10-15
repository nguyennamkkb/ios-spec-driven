# Feature Screen — `FS-007` Today Home

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-007`
- **PRD feature group**: G2 — Daily Check-in
- **Trace**: `UC-008` (complete a full check-in in under fifteen seconds — the prompt hands off here), `UC-018` (see today's summary on open — the checked-in state renders here) + `EI-001` (the feeling itself is the biggest tappable object) + `EI-002` (the current state reads as one image plus one word at first glance); all inherited from Stage 3 `Design_Direction.md` §2 EI Annex. No `WF`/`FR` links at this stage (phase-1 trace only). Back-filled at Step 5: `WF-007`.
- **Status**: In Review
- **Necessity**: `persistent-state` (the daily state users return to; the one place the product is always "now")

---

## §2. Entry / Exit

- **Entry points**: continues from `FS-006` on Allow or Decline (first-run completion); returns from `FS-001` on every returning cold start (the persistent home).
- **Exit targets**: `FS-008` Energy Picker on Begin check-in (deferred screen — the check-in chain continues beyond this pass).
- **Back behavior**: none — this screen is the stack home; system back exits the app.
- **Route table + time budget**: N/A with reason (not an entry-point screen under the closed list; `FS-001` owns entry routing and lands here).

---

## §3. Sections + Components

1. **Today stage** — the feeling-object (recorded energy and emotion with their word when checked in; the check-in prompt with Begin when not), composed live from local data.
    - imagery: role: `evidence` (the stage carries the screen's value argument: proof the loop opens onto something useful) + alt-intent "today's recorded energy and emotion as one image plus one word, or the empty prompt inviting the two-tap check-in" + source: `in-app` (composed from live readings — no produced asset)
    - touch target: Begin prompt CTA minimum 64pt height; recorded state is non-interactive reading
    - safe-area notes: stage clears the top status region; the prompt CTA stays clear of the home-indicator zone
2. **Week strip** — seven ambient day cells showing check-in presence (face or dot per recorded day, hollow for missing days with no penalty marks).
    - touch target: each cell 44pt hit area with a 28pt visual (rationale: seven 44pt hits fit the content width; the visual stays subordinate to the stage)
    - safe-area notes: strip scrolls horizontally within its lane if text scaling grows it; never underlaps system regions
3. **Depth entries** — quiet rows into Insights and History (deferred screens: `FS-020`, `FS-015`; shown as forthcoming depth, disabled until their pass lands).
    - touch target: rows 44pt minimum, currently non-committal (rationale: visible so the product's depth is honest, inert so nothing leads to an unbuilt screen)
    - safe-area notes: rows sit above the home-indicator zone with list-standard insets

---

## §4. Fields (typed)

n/a — Today takes no input. Energy, emotion, tags, and note inputs live on the deferred check-in chain (`FS-008` onward); declaring them here would duplicate their owners.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Begin check-in | `F-009` | tap Begin [Haptic §3.1 Light] | today has no saved check-in (the prompt renders only in the unchecked state) | none — local advance is instant | advance to `FS-008` (deferred) | `stack_reset` → remains on `FS-007` with the prompt still enabled (no user data exists for today yet, so nothing can be lost) |

---

## §6. Screen States

- **loading**: N/A — the local store renders the stage instantly; no wait exists to indicate.
- **content**: checked-in summary (energy, emotion, tags with no extra tap) or the returning-day stage; the normal inhabited state.
- **empty**: first-ever arrival (from `FS-006`): the prompt plus one explainer line (what two taps do) — never-created copy, distinct from the returning unchecked-day prompt.
- **error**: `store_read_failed` message + retry action on the stage (recovery keeps the prompt reachable; the day is never lost because nothing was entered).
- **offline**: N/A — identical to content and empty; every state here renders from the local store with no network attempt.
- **permission-denied**: N/A — no permission-gated content exists on this screen (notification and analytics verdicts affect scheduling and counting, never Today's rendering).

### §6.1 WF State Crosswalk

Bridge table lives in the Stage-5 master index §2 State Crosswalk — not copied here.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| `store_read_failed` | "Today could not be read. Your data is safe." | retry on the stage; prompt stays reachable; nothing entered means nothing lost |
| `stack_reset` | none shown (user stays where they are) | retry the tap; `FS-001` routing keeps `FS-007` as home |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Today stage (state preview for `F-008`) | `IMMEDIATE` | The stage answers the home question — what is today — so the feeling-object owns first glance; this previews `F-008` (a P0 function) as evidence that the loop opens onto something useful, not decoration |
| Begin check-in CTA | `CONTEXTUAL` | Beginning matters once today reads as unchecked; the CTA follows the reading instead of shouting over a checked-in summary |
| Week strip | `SECONDARY` | Presence evidence supports the stage without competing — ambient by contract, never scored, never streaked |
| Depth entries (Insights, History) | `SECONDARY` | Forthcoming depth must be honestly visible yet quiet; inert rows promise without overcommitting the unbuilt passes |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter hypothesis | A stats dashboard (streak count, weekly average, rings) as the dominant element |
| Why it loses | A dashboard reproduces the exact Daylio failure the PRD exists to fix — data without action — while violating the zero-scores anti-goal and packing more than four meaning groups into one viewport (Cowan); numbers about feelings also re-gamify the state the forgiving voice just de-penalized |
| Chosen anchor | The today stage with its one image plus one word |

---

## §9. Acceptance (3–6 Given/When/Then)

1. Given first-run arrival from `FS-006`, When `FS-007` renders, Then the empty prompt with its explainer, the week strip, and depth entries are visible without scrolling on a reference phone.
2. Given a returning checked-in day, When `FS-007` renders, Then today's energy, emotion, and tags show with no extra tap and no Begin CTA.
3. Given an unchecked day, When Begin is tapped, Then `FS-008` is the advance target (deferred).
4. Given a store read failure, When it fails, Then the error names safety, retry is offered, and the prompt stays reachable.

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
- [x] **[REQUIRED]** No screen inflation: this `FS-XXX` marks a change of context — Modal / Bottom Sheet / Accordion / Dialog / Tooltip and Error/Empty/Loading states are UI States of the parent screen, never a separate FS (§10)
- [x] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [x] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [x] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [x] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [ ] **[REQUIRED]** The machine handoff gate ran clean: `python {{IDE_CONFIG_DIR}}scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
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
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§10)
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10); N/A — persistent-state home, not the entry-point role (`FS-001` owns routing)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10); N/A — no inputs (check-in inputs belong to the deferred chain)
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10); N/A — not a first-run beat screen (stage is `in-app` composed, no produced asset obliged)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
