# Feature Screen — `FS-024` Apple Health Connect

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-024`
- **PRD feature group**: Integrations & Widgets
- **Trace**: `UC-013` (read sleep/steps/HRV + write State of Mind, Premium, granular consent) **+ `EI-008`** (every control exposes its options with the consequence visible — each signal shows what it feeds). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-019` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-goal` (health-data consent context: per-signal grants with stated payoffs, distinct from generic settings)

---

## §2. Entry / Exit

- **Entry points**: `FS-016` health row (no params); `FS-012` missing-signal grant path (params: signal ID highlight); `FS-011` correlation upsell (params: signal ID highlight)
- **Exit targets**: grant flows → OS Health authorization (terminal per signal); Back → origin with grants applied as decided
- **Back behavior**: Back pops to origin; granted signals stay granted, denied stay denied (no staging)
- **Route table + time budget**: N/A with reason — consent destination, not a gated entry point

---

## §3. Sections + Components

1. **Read signals** — sleep, steps, HRV rows each with payoff line (which correlation card this feeds) and grant state; consequence visible per EI-008
   - touch target: rows ≥44pt; grant affordances ≥44pt
   - safe-area notes: payoff lines wrap at AX sizes; rows keep 16pt margins
2. **Write-back** — State of Mind export toggle with plain explanation (mood leaves this app into Health only with consent, Premium-gated)
   - touch target: toggle ≥44pt with state label
   - safe-area notes: sits below reads; explanation never above the decision rows
3. **Revoke + status** — per-signal revoke plus overall linkage state; revocation effect stated (cards depending on it degrade honestly)
   - touch target: revoke rows ≥44pt with confirm inline
   - safe-area notes: revoke confirmations stay clear of home indicator

---

## §4. Fields (typed)

n/a — consent is per-signal grant actions contracted in §5 (reason: HealthKit authorization is OS-mediated per signal; no typed input exists).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Grant signal read | `F-035` | tap grant on signal row | signal ungranted | OS authorization flow (OS-owned) | signal feeds correlations; row shows granted | grant-refused → limited state (§7) |
| Toggle State of Mind write | `F-035` | flip write toggle | Premium + write authorized | OS authorization if needed | mood exports to Health on save | write-refused → toggle stays off (§7) |
| Revoke signal | `F-035` | tap revoke → confirm inline | signal granted | none | signal stops feeding; dependent cards degrade honestly | n/a — local |

---

## §6. Screen States

- **loading**: N/A with reason — grant states render from cached authorization synchronously
- **content**: reads + write-back + revoke (resting state)
- **empty**: N/A with reason — three signals always listed regardless of state
- **error**: authorization transport failure → inline retry (§7)
- **offline**: content (identical — HealthKit is on-device)
- **permission-denied**: signal-level denial → limited row with payoff preserved as "would feed X" + re-grant path (the honest degraded state, not a block)

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| grant-refused (user denies OS prompt) | UI copy: "Without sleep access, sleep cards stay general." | limited row + persistent re-grant path; correlations degrade, app never walls |
| write-refused | UI copy: "Mood won't write to Health until allowed." | toggle stays off; re-grant path persists |
| auth-transport-failed | UI copy: "Health didn't answer — retry?" | inline Retry on row; states unchanged meanwhile |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Read signals + payoffs | `IMMEDIATE` | the consent decision needs its payoff co-visible — grants without stated use are dark patterns in health data |
| Write-back toggle | `CONTEXTUAL` | outbound flow appears after inbound grants are understood, as the reciprocal beat |
| Revoke rows | `SECONDARY` | withdrawal persists quietly; revocation must exist without taxing the granting read |
| Linkage status | `SECONDARY` | overall state evidence that answers "what flows" at a glance for the privacy-minded |

**Counter Hypothesis** — Supporting screen (short): all-or-nothing connect (one button grants everything) was on the table; it loses because health-data trust is per-signal (sleep yes, HRV not yet) and a bundle forces false refusals — granular consent converts signal by signal while the bundle converts nothing for the cautious.

| | |
|---|---|
| Counter hypothesis | One-button bundle grant (all signals at once) |
| Why it loses | Trust is per-signal; bundles force false refusals from cautious users who would grant sleep alone |
| Chosen anchor | Read signals + payoffs |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given entry When the screen opens Then all three signals show grant state plus the correlation card each feeds.
2. Given a grant tap When the OS prompt denies Then the row degrades to limited state with a persistent re-grant path and no wall.
3. Given write toggle When flipped on Premium Then authorization precedes any mood export and refusal leaves the toggle off.
4. Given revoke When confirmed Then the signal stops feeding and dependent cards degrade honestly with their limited copy.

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
