# Feature Screen — `FS-006` Analytics Consent

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-006`
- **PRD feature group**: G1 — Onboarding & Consent
- **Trace**: `UC-005` (Product Truth source, PRD §5: decline analytics without losing any feature) + `EI-004` (perceptual rationale: forgiveness speaks louder than chrome — the decline path is a first-class equal citizen here; inherited from Stage 3 `Design_Direction.md` §2 EI Annex). No `WF`/`FR` links at this stage (phase-1 trace only). Back-filled at Step 5: `WF-006`.
- **Status**: In Review
- **Necessity**: `distinct-goal` (making an informed data choice is a goal distinct from granting a device capability)

---

## §2. Entry / Exit

- **Entry points**: continues from `FS-005` on Continue or Not now with no params (sole entry).
- **Exit targets**: `FS-007` on Allow or Decline (the first-run chain ends here either way).
- **Back behavior**: system back returns to `FS-005`; the recorded notification verdict is unaffected by anything decided here.
- **Route table + time budget**: N/A with reason (not an entry-point screen; `FS-001` owns routing).

---

## §3. Sections + Components

1. **Consequence statement** — what analytics counts (aggregate counts only, never feelings, never note text) and what declining costs (nothing — every feature works identically), paired with a shield illustration.
    - imagery: role: `illustration` + alt-intent "a shield around an anonymous counter, showing that counting happens without watching" + source `produced`
    - touch target: n/a — non-interactive statement by design (rationale: consent belongs to the two CTAs below)
    - safe-area notes: statement clears the top status region; illustration never slides under the home indicator
2. **Choice pair** — Allow and Decline at equal prominence in the thumb zone (no false hierarchy: same size, same weight, Decline never greyed into a confession).
    - touch target: both CTAs minimum 44pt height with 44pt hit areas
    - safe-area notes: pair clears the home-indicator zone; the consequence line reflows above at large text sizes

---

## §4. Fields (typed)

n/a — an explicit either/or choice is not an input. The verdict is recorded as a consent flag by the action, not typed by the user.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Allow | `F-005` | tap Allow [Haptic §3.2 Medium] | always | none — local flag write resolves instantly | advance to `FS-007` with aggregate-count analytics on | `save_failed` → inline message + verdict held unrecorded + [Recovery §5.2 Retry button] on Allow (the user stays on this beat until the flag lands) |
| Decline | `F-005` | tap Decline [Haptic §3.1 Light] | always | none — local flag write resolves instantly | advance to `FS-007` with analytics off and zero feature loss | `save_failed` → inline message + verdict held unrecorded + retry on Decline (declining must never fail silently into opt-in) |

---

## §6. Screen States

- **loading**: N/A — flag writes are local and instant; no wait exists to indicate.
- **content**: consequence statement + equal choice pair (the normal state).
- **empty**: N/A — a stated choice has no user content to be empty of.
- **error**: `save_failed` inline with retry; the verdict is held, never assumed — a failed Allow never becomes consent, a failed Decline never becomes opt-in.
- **offline**: N/A — identical to content; consent is a local flag with no network dependency.
- **permission-denied**: N/A — analytics consent is a product choice, not a system permission surface.

### §6.1 WF State Crosswalk

Bridge table lives in the Stage-5 master index §2 State Crosswalk — not copied here.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| `save_failed` (Allow) | "Your choice was not recorded. Please try again." | retry on Allow; no advance until the flag lands; data collection stays off until then |
| `save_failed` (Decline) | "Your choice was not recorded. Please try again." | retry on Decline; nothing is collected until the flag lands |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Consequence statement (proof of `F-005`: the explicit verdict reaches `FS-007`) | `IMMEDIATE` | The consequence answers the beat's only question — what happens if I say yes or no — so informed consent owns first glance; a choice without its price is theater, not consent |
| Allow CTA | `CONTEXTUAL` | Allowing matters once the price is understood; the CTA follows comprehension instead of harvesting a blind tap |
| Decline CTA | `CONTEXTUAL` | Declining carries the same decision weight as allowing (no false hierarchy), so it shares the tier — equal size, equal weight, quiet order second |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter hypothesis | A pre-ticked analytics toggle buried in Settings, consented by default |
| Why it loses | Consent by inertia is not consent, and the product truth (`UC-005`: decline costs nothing) cannot be proven by a default-on switch — the GDPR posture in PRD §7.4 requires an explicit, revocable, default-off choice, and trust lost here never returns |
| Chosen anchor | The consequence statement with an equal choice pair |

---

## §9. Acceptance (3–6 Given/When/Then)

1. Given arrival from `FS-005`, When `FS-006` renders, Then the consequence statement, Allow, and Decline at equal prominence are visible without scrolling on a reference phone.
2. Given a tap on Decline, When it fires, Then `FS-007` renders with analytics off and every feature working identically.
3. Given a failed flag write on Allow, When it fails, Then the user stays on `FS-006`, no collection starts, and retry is offered.
4. Given a failed flag write on Decline, When it fails, Then nothing is collected and retry is offered (silence never becomes opt-in).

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
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10); N/A — choice screen (verdict in §5), not narrative
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10); N/A — choice-only beat, no inputs to personalize
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
