# Feature Screen — `FS-004` Reminder Window

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-004`
- **PRD feature group**: G1 — Onboarding & Consent
- **Trace**: `UC-003` (Product Truth source, PRD §5: choose a reminder window) + `EI-007` (perceptual rationale: entry promises exactly one thing per screen — here, one daily moment; inherited from Stage 3 `Design_Direction.md` §2 EI Annex). No `WF`/`FR` links at this stage (phase-1 trace only). Back-filled at Step 5: `WF-004`.
- **Status**: In Review
- **Necessity**: `distinct-goal` (choosing the habit's daily moment is a goal distinct from identity setup and from permission asks)

---

## §2. Entry / Exit

- **Entry points**: continues from `FS-003` on Save or Skip with no params (sole entry).
- **Exit targets**: `FS-005` on Save or Skip.
- **Back behavior**: system back returns to `FS-003`; the selected window is preserved when advancing forward again.
- **Route table + time budget**: N/A with reason (not an entry-point screen; `FS-001` owns routing).

---

## §3. Sections + Components

1. **Window picker** — one time-of-day choice across four windows (Morning, Midday, Evening, Night) with the concrete default hour shown beneath the selection.
    - imagery: role: `illustration` + alt-intent "a day arc from morning to night with one highlighted moment, showing that the reminder is a moment not a demand" + source `produced`
    - touch target: each window row 44pt minimum; the picker never demands finer precision than a row tap
    - safe-area notes: picker clears the top status region; rows stay clear of the home-indicator zone
2. **Cadence note + Save** — one sentence (one gentle reminder daily, changeable anytime) with Save primary and Skip quiet beneath it in the thumb zone.
    - touch target: Save CTA minimum 44pt height; Skip link 44pt hit area
    - safe-area notes: actions clear the home-indicator zone; the note reflows above them at large text sizes

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key | Personalization block |
|-------|------|-----------|------------|-----------|----------------------|
| reminder_window | enum (`morning`, `midday`, `evening`, `night`) + derived hour (integer 0–23, default 21) | no (default: `evening` at 21:00 local — the reflection hour) | always one of the set by construction (row picker) | n/a — the picker cannot produce an invalid value | Downstream payoff: schedules the local notification consumed by the `FS-005` rationale and the daily habit loop on `FS-007`. Skip behavior: `evening` 21:00 applies; changeable anytime in Reminder Settings (deferred screen). |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save window | `F-003` | tap Save [Haptic §3.2 Medium] | always (a default is always selected, so there is no invalid state) | none — local preference write resolves instantly | advance to `FS-005` | `save_failed` → inline message under the picker + selection preserved + [Recovery §5.2 Retry button] on Save |
| Skip | `F-006` | tap Skip [Haptic §3.1 Light] | always | none — the default applies without a write | advance to `FS-005` with `evening` 21:00 | none producible — applying the default cannot fail |

---

## §6. Screen States

- **loading**: N/A — preference writes are local and instant; no wait exists to indicate.
- **content**: window picker + cadence note + Save/Skip (the normal state).
- **empty**: N/A — the default selection means this screen is never without a value.
- **error**: `save_failed` inline under the picker with retry; selection preserved.
- **offline**: N/A — identical to content; scheduling is local with no network dependency.
- **permission-denied**: N/A — choosing a time is not granting permission (the grant lives on `FS-005`).

### §6.1 WF State Crosswalk

Bridge table lives in the Stage-5 master index §2 State Crosswalk — not copied here.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| `save_failed` | "That time was not kept. Your pick is still selected." | retry on Save; selection preserved; Skip remains available as an exit |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Window picker (proof of `F-003`: the stored window drives the daily nudge) | `IMMEDIATE` | The picker answers the beat's one question — which moment is yours — so the four windows own first glance and the default answers it before any tap |
| Cadence note | `SECONDARY` | One-reminder-daily must be stated for honesty, yet reading the policy cannot gate choosing the moment |
| Save CTA | `CONTEXTUAL` | Saving matters once the moment feels right; the CTA waits on that feeling instead of rushing a habit that does not exist yet |
| Skip link | `SECONDARY` | Skipping stays discoverable so the beat never traps, while staying quieter than the committed choice |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter hypothesis | An exact-time wheel plus repeat-day multi-select as the dominant control |
| Why it loses | Option count multiplies decision time (Hick) for a habit the user has not formed yet — precision belongs to Settings after the habit exists, not to the first meeting; one window now beats a cron expression that gets abandoned |
| Chosen anchor | The single window picker with an honest default |

---

## §9. Acceptance (3–6 Given/When/Then)

1. Given arrival from `FS-003`, When `FS-004` renders, Then four windows with `evening` preselected, the cadence note, Save, and Skip are visible without scrolling on a reference phone.
2. Given a tap on Morning, When Save fires, Then `FS-005` renders and the morning window is stored.
3. Given a tap on Skip, When it fires, Then `FS-005` renders with `evening` 21:00 applied and marked changeable later.
4. Given a system back-and-forth, When returning to `FS-004`, Then the previously selected window is still selected.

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
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10); N/A — choice screen, not narrative
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
