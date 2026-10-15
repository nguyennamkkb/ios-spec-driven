# Feature Screen — `FS-001` Launch

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-001`
- **PRD feature group**: G1 — Onboarding & Consent
- **Trace**: `UC-001` (Product Truth source, PRD §5) + `EI-007` (perceptual rationale: entry promises exactly one thing — here, that today is getting ready; inherited from Stage 3 `Design_Direction.md` §2 EI Annex). No `WF`/`FR` links at this stage (phase-1 trace only). Back-filled at Step 5: `WF-001`.
- **Status**: In Review
- **Necessity**: `entry-point` (cold-start routing: first-run vs returning is decided here and nowhere else)

---

## §2. Entry / Exit

- **Entry points**: cold start from the app icon with no params; warm return from background resume with no params.
- **Exit targets**: `FS-002` when no local profile flag exists (first-run); `FS-007` when a profile flag exists (returning).
- **Back behavior**: none — this screen is the stack root; system back exits the app.
- **Route table + time budget (entry-point screen)**: first-run → `FS-002`; returning → `FS-007`; interrupted first-run → resume the interrupted beat (`FS-002`–`FS-006`); cold start to interactive ≤1.5s on the oldest supported device (PRD §7.6 budget).

---

## §3. Sections + Components

1. **Launch gate** — brand wordmark centered with the face-mark illustration beside it, routing verdict beneath (no interaction, system advances automatically).
    - imagery: role: `illustration` + alt-intent "the product face-mark at first paint — the first hello of the playful direction while routing resolves" + source `produced`
    - touch target: n/a — non-interactive by design; nothing here consumes taps (rationale: any tappable would invite interaction before the route is known)
    - safe-area notes: wordmark clears the top status region; nothing sits inside the home-indicator zone
- **chrome**: version caption line, non-interactive.

---

## §4. Fields (typed)

n/a — this screen takes no input. Routing reads two local flags (profile-exists, first-run-progress) that `FS-003` writes; no user-entered value exists here.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Route on launch | `F-007` | cold start or background resume completes | always (both flags are local reads) | none — local flag read resolves instantly; no user action is needed and the system advances automatically | advance to `FS-002` (first-run) or `FS-007` (returning) with a cross-dissolve [Transition §4.6] | `store_unreadable` → keep existing data untouched, route `FS-002` as the safe default, retry the read on next foreground [Recovery §5.2 Retry button] |

---

## §6. Screen States

- **loading**: N/A — this screen IS the launch moment; there is no sub-loading state beneath it.
- **content**: brand wordmark + routing verdict (the only rendered state).
- **empty**: N/A — a launch gate has no user content to be empty of.
- **error**: `store_unreadable` message + automatic safe-default routing (retry happens silently on next foreground; the user is never asked to fix storage).
- **offline**: N/A — identical to content; entry routing has no network dependency by architecture (local-first persistence, PRD §7.2).
- **permission-denied**: N/A — no permission-gated content exists on this screen.

### §6.1 WF State Crosswalk

Bridge table lives in the Stage-5 master index §2 State Crosswalk — not copied here.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| `store_unreadable` | "Today is getting ready." (no alarm; data is untouched) | redirect `FS-002` safe default + silent retry on next foreground |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Routing verdict (proof of `F-007`: the correct destination on every launch) | `IMMEDIATE` | This single verdict answers the screen's only question — where the user goes next — so it owns the moment |
| Brand wordmark | `SECONDARY` | Orientation needs a name to attach to, but the name must never compete with the routing decision |
| Version caption | `RARE` | Support reference only; visible for diagnostics and invisible to the task |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter hypothesis | A progress bar with status text ("Loading your data…") as the dominant element |
| Why it loses | Local-first launch resolves faster than perception needs (Doherty); a progress bar would manufacture waiting and teach users that opening the app costs time |
| Chosen anchor | The routing verdict inside a quiet brand moment |

---

## §9. Acceptance (3–6 Given/When/Then)

1. Given a fresh install with no local profile flag, When cold start completes, Then `FS-002` renders within the launch budget.
2. Given an existing profile flag, When cold start completes, Then `FS-007` renders with no intermediate stop.
3. Given an unreadable local store, When cold start completes, Then existing data is untouched and `FS-002` renders as the safe default.
4. Given `FS-001` renders on a reference phone, When it renders, Then all content is visible without scrolling.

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
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10); N/A — gate screen with no inputs (routing only)
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
