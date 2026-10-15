# Feature Screen — `FS-005` Notification Rationale

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-005`
- **PRD feature group**: G1 — Onboarding & Consent
- **Trace**: `UC-004` (Product Truth source, PRD §5: grant notification permission after seeing the reason) + `EI-004` (perceptual rationale: forgiveness speaks louder than chrome — declining here costs nothing and the screen says so plainly; inherited from Stage 3 `Design_Direction.md` §2 EI Annex). No `WF`/`FR` links at this stage (phase-1 trace only). Back-filled at Step 5: `WF-005`.
- **Status**: In Review
- **Necessity**: `distinct-goal` (earning a system permission with a stated reason is a goal distinct from choosing the time it will serve)

---

## §2. Entry / Exit

- **Entry points**: continues from `FS-004` on Save or Skip with no params (sole entry).
- **Exit targets**: `FS-006` on Continue (whether the system prompt is granted or declined) and on Not now.
- **Back behavior**: system back returns to `FS-004`; the stored window is unaffected by anything decided here.
- **Route table + time budget**: N/A with reason (not an entry-point screen; `FS-001` owns routing).

---

## §3. Sections + Components

1. **Reason statement** — why the reminder exists (one gentle nudge at your chosen moment, never streak pressure), paired with a bell-and-faces illustration.
    - imagery: role: `evidence` (the illustration carries the value argument: what the reminder looks and feels like when it arrives) + alt-intent "a notification carrying a friendly face at the chosen hour, proving the nudge before the system asks" + source `produced`
    - touch target: n/a — non-interactive statement by design (rationale: the decision belongs to the two CTAs below, not to the prose)
    - safe-area notes: statement clears the top status region; illustration never slides under the home indicator
2. **Decision pair** — Continue (fires the system prompt) primary with Not now quiet beneath it in the thumb zone; declining is stated as consequence-free inline.
    - touch target: Continue CTA minimum 44pt height; Not now 44pt hit area
    - safe-area notes: pair clears the home-indicator zone; the consequence-free line reflows above at large text sizes

---

## §4. Fields (typed)

n/a — a permission decision is not an input. The grant/decline outcome is recorded as a preference flag by the action, not typed by the user.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Continue | `F-004` | tap Continue [Haptic §3.2 Medium] | always | none — the system prompt is presented by the OS, not by a wait state | system prompt resolves either way, then advance to `FS-006` (grant schedules the `FS-004` window; decline records no-penalty and the same advance) | `os_prompt_suppressed` → advance to `FS-006` anyway with a [Recovery §5.5 Soft block] note: enabling stays possible later from Reminder Settings (deferred screen), and the beat never blocks on it |
| Not now | `F-004` | tap Not now [Haptic §3.1 Light] | always | none — no write happens | advance to `FS-006` with permission undecided and zero consequence | none producible — declining to decide writes nothing, so nothing can fail |

---

## §6. Screen States

- **loading**: N/A — no wait exists; the OS prompt is a system surface, not this screen's state.
- **content**: reason statement + decision pair (the normal state).
- **empty**: N/A — a stated reason has no user content to be empty of.
- **error**: `os_prompt_suppressed` surfaces as the soft-block note (enabling later stays possible; the beat advances regardless).
- **offline**: N/A — identical to content; local notifications schedule on-device with no network dependency.
- **permission-denied**: the OS-level denial lands here as content, not as a dead end — the note names the later path (Reminder Settings, deferred screen) and the beat advances on either CTA.

### §6.1 WF State Crosswalk

Bridge table lives in the Stage-5 master index §2 State Crosswalk — not copied here.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| `os_prompt_suppressed` | "Notifications are off at the system level. You can switch them on anytime later." | redirect `FS-006` regardless ([Recovery §5.5 Soft block]); no retry demanded now |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Reason statement (proof of `F-004`: an informed verdict is recorded either way) | `IMMEDIATE` | The reason answers the beat's only question — why should I allow this — so it owns first glance; without it the system prompt is an ambush, with it the prompt is a confirmation |
| Continue CTA | `CONTEXTUAL` | Continuing matters once the reason is understood; the CTA follows comprehension instead of preceding it |
| Not now link | `SECONDARY` | Declining must stay visible (a hidden decline is a dark pattern), while staying quieter than the recommended path since reminders measurably protect the habit |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter hypothesis | Firing the OS system prompt first, with the rationale shown only after a denial |
| Why it loses | System permission psychology grants once: a prompt without a reason is declined by default, and the product truth (`UC-004`: grant AFTER seeing the reason) fixes this order — reversing it would trade the entire reminder habit for one saved tap |
| Chosen anchor | The reason statement before any prompt |

---

## §9. Acceptance (3–6 Given/When/Then)

1. Given arrival from `FS-004`, When `FS-005` renders, Then the reason, the consequence-free line, Continue, and Not now are visible without scrolling on a reference phone.
2. Given a tap on Continue followed by a system grant, When the prompt resolves, Then the `FS-004` window is scheduled and `FS-006` renders.
3. Given a tap on Not now, When it fires, Then `FS-006` renders with permission undecided and no penalty recorded anywhere.
4. Given an OS-suppressed prompt, When Continue is tapped, Then the soft-block note names the later path and `FS-006` still renders.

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
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10); N/A — not an entry-point screen (`FS-001` owns routing)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10); N/A — decision screen (verdict in §5), not narrative
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10); N/A — decision-only beat, no inputs to personalize
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
