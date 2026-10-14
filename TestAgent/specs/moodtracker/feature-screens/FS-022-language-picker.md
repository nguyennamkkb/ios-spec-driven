# Feature Screen — `FS-022` Language Picker

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-022`
- **PRD feature group**: Settings & Data
- **Trace**: `UC-016` (locale selection across 5 launch locales) **+ `EI-008`** (every control exposes its options with the consequence visible — each language previews in its own script). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-017` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-goal` (comprehension context: choosing the language the whole app thinks in, with restart consequences stated upfront)

---

## §2. Entry / Exit

- **Entry points**: `FS-016` language row (no params)
- **Exit targets**: apply → stay with app re-rendered (restart-free where possible; stated restart when required); Back → `FS-016`
- **Back behavior**: Back pops to Settings; applied locale persists immediately
- **Route table + time budget**: N/A with reason — control destination, not a gated entry point

---

## §3. Sections + Components

1. **Locale options** — English, Spanish, Portuguese (BR), French, German; each row renders its name in its own script plus the current language's gloss (the consequence: you can read what you pick even before switching)
   - touch target: option rows ≥44pt; applied marker text-accompanied
   - safe-area notes: dual-script rows wrap at AX sizes; 16pt margins hold
2. **Consequence notice** — what re-renders instantly vs what needs restart; emotion-vocabulary note (16–24 localized secondary emotions per locale)
   - touch target: notice non-interactive; restart affordance (if needed) ≥44pt
   - safe-area notes: notice sits below options; never above the decision

---

## §4. Fields (typed)

n/a — locale choice is a §5 selection action with instant effect (reason: one-tap apply with immediate revert, same contract shape as theme).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Preview locale | `F-043` | tap option row | always | none | chrome re-renders in locale (reversible) | n/a — local |
| Apply locale | `F-043` | tap Apply on previewed row | always | brief re-render (or stated restart) | app thinks in the new locale; marker moves | apply-failed → revert (§7) |

---

## §6. Screen States

- **loading**: re-render shimmer on apply (brief); options render synchronously
- **content**: options + notice (resting state)
- **empty**: N/A with reason — 5 locales always ship
- **error**: apply-failed → automatic revert + inline note (§7)
- **offline**: content (identical — locales are bundled)
- **permission-denied**: N/A with reason — language requests nothing

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| apply-failed (locale bundle unreadable) | UI copy: "That language won't apply — kept yours." | automatic revert to prior locale + inline note |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Dual-script options | `IMMEDIATE` | readability in both scripts is the decision — a language you cannot recognize is a choice you cannot make |
| Apply | `CONTEXTUAL` | commit attaches to the previewed locale once its effect is seen |
| Consequence notice | `SECONDARY` | restart/vocabulary facts support the decision without preceding it |
| Applied marker | `SECONDARY` | current-state evidence that answers "what am I in" at a glance |

**Counter Hypothesis** — Supporting screen (short): system-locale-only (no in-app picker, follow iOS) was on the table; it loses because bilingual users genuinely keep a second locale for emotional vocabulary (the How We Feel lineage shows words shape tracking) — an in-app picker serves the user whose feelings live in Portuguese while their phone lives in English.

| | |
|---|---|
| Counter hypothesis | Follow-system-locale only (no in-app picker) |
| Why it loses | Feelings live in a different language than phones for real bilinguals; vocabulary choice is product value, not redundancy |
| Chosen anchor | Dual-script options |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given entry When the screen opens Then all 5 locales render in own-script plus gloss with the applied marker.
2. Given a preview tap When applied Then the app re-renders (or stated-restarts) with marker moved and no data touched.
3. Given a corrupt bundle When applying Then the prior locale restores automatically with an inline note.
4. Given AX5 text When the screen opens Then dual-script rows wrap with zero truncation.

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
