# Feature Screen — `FS-003` Local Profile Create

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-003`
- **PRD feature group**: G1 — Onboarding & Consent
- **Trace**: `UC-002` (Product Truth source, PRD §5: create a local profile without an account) + `EI-007` (perceptual rationale: entry promises exactly one thing per screen — here, one optional identity ask; inherited from Stage 3 `Design_Direction.md` §2 EI Annex). No `WF`/`FR` links at this stage (phase-1 trace only). Back-filled at Step 5: `WF-003`.
- **Status**: In Review
- **Necessity**: `distinct-object` (the local identity is a distinct entity with its own lifecycle — created once here, read everywhere, never re-asked)

---

## §2. Entry / Exit

- **Entry points**: continues from `FS-002` on Get Started with no params (sole entry).
- **Exit targets**: `FS-004` on Save or Skip.
- **Back behavior**: system back returns to `FS-002`; typed nickname text is preserved when returning forward again (entered data is redisplayed, never silently cleared).
- **Route table + time budget**: N/A with reason (not an entry-point screen; `FS-001` owns routing).

---

## §3. Sections + Components

1. **Identity ask** — nickname field plus age-band selector, one ask with two optional inputs.
    - imagery: role: `illustration` + alt-intent "a single friendly figure signalling that this profile belongs to one person and no account exists" + source `produced`
    - touch target: text field 44pt minimum height; age-band rows 44pt minimum each
    - safe-area notes: field clears the top status region; keyboard never covers the active field or Save (view adjusts, Done/Next on the keyboard)
2. **Privacy reassurance + Save** — one plain sentence (no account, everything stays on this device) with Save primary and Skip quiet beneath it in the thumb zone.
    - touch target: Save CTA minimum 44pt height; Skip link 44pt hit area
    - safe-area notes: actions clear the home-indicator zone; reassurance reflows above them at large text sizes

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key | Personalization block |
|-------|------|-----------|------------|-----------|----------------------|
| nickname | string (0–30 chars) | no (default: none — anonymous) | length ≤ 30; trims surrounding whitespace | `nickname_too_long` ([Inline Error §2.3] under the field) | Downstream payoff: personalizes the Today greeting and plan voice on `FS-007` and later check-in screens. Skip behavior: proceeds anonymous; editable later in Settings (deferred screen). |
| age_band | enum (`13-17`, `18-24`, `25-30`, `31-plus`, `undisclosed`) | no (default: `undisclosed`) | always one of the set by construction (picker control) | n/a — picker cannot produce an invalid value | Downstream payoff: tailors crisis-line routing region on the crisis path and age-appropriate copy. Skip behavior: stays `undisclosed`. |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Save profile | `F-002` | tap Save [Haptic §3.2 Medium] | always (every input is optional, so there is no invalid state to gate on) | [Progress Inline §2.7] inside Save while the local write lands | advance to `FS-004` | `save_failed` → [Inline Error §2.3] under the field group + typed text preserved + [Recovery §5.2 Retry button] on Save |
| Skip | `F-006` | tap Skip [Haptic §3.1 Light] | always | none — no write happens | advance to `FS-004` with anonymous profile and `undisclosed` band | none producible — a skip writes nothing, so nothing can fail to write |

---

## §6. Screen States

- **loading**: Save in flight ([Progress Inline §2.7] inside the CTA; the form stays interactive except Save).
- **content**: identity ask + reassurance + Save/Skip (the normal state).
- **empty**: N/A — inputs start empty by design; emptiness here is the valid default, not a missing-data state.
- **error**: `nickname_too_long` inline under the field; `save_failed` inline at the group with retry.
- **offline**: N/A — identical to content; profile creation is a local write with no network dependency.
- **permission-denied**: N/A — no permission-gated content exists on this screen.

### §6.1 WF State Crosswalk

Bridge table lives in the Stage-5 master index §2 State Crosswalk — not copied here.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| `nickname_too_long` | "Keep it to 30 characters or fewer." | inline correction; Save stays enabled; typed text preserved |
| `save_failed` | "That did not save. Nothing was lost." | retry on Save; typed values preserved; Skip remains available as an exit |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Nickname field (proof of `F-002`: the saved profile carries this value to every downstream screen) | `IMMEDIATE` | The field answers the beat's one question — who this diary belongs to — so it owns first glance and the keyboard opens onto it |
| Age-band selector | `CONTEXTUAL` | Band choice becomes relevant once identity is started; it supports tailoring without competing with the name |
| Privacy reassurance | `SECONDARY` | The no-account promise must be present for trust, yet reading it cannot be a precondition for acting since everything is optional |
| Save CTA | `CONTEXTUAL` | Saving matters the moment the user decides the identity is done; it waits on the decision instead of demanding it |
| Skip link | `SECONDARY` | Skipping must be discoverable (no trapped first-run) while staying quieter than saving, since a named profile improves everything downstream |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter hypothesis | An email + password signup form as the dominant element (account-first identity) |
| Why it loses | PRD ships no account as Product Truth, and a signup wall at beat two would spend the trust the value intro just earned — the edge persona uninstalls at exactly this wall, and recovery from that uninstall does not exist |
| Chosen anchor | The optional nickname field |

---

## §9. Acceptance (3–6 Given/When/Then)

1. Given arrival from `FS-002`, When `FS-003` renders, Then nickname field, age-band selector, reassurance, Save, and Skip are all visible without scrolling on a reference phone.
2. Given a 40-character nickname, When Save is tapped, Then an inline error names the 30-character limit and the typed text is preserved.
3. Given a tap on Skip, When it fires, Then `FS-004` renders with an anonymous profile and `undisclosed` band.
4. Given typed text and a system back-and-forth, When returning to `FS-003`, Then the typed nickname is redisplayed exactly as entered.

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
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10); N/A — input screen, not narrative
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
