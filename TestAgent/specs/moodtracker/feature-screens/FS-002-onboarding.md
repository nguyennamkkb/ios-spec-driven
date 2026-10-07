# Feature Screen — `FS-002` Onboarding

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-002`
- **PRD feature group**: trust-safety
- **Trace**: `UC-023` (onboarding + consent) + `UC-019` (HealthKit permission prompt) **+ `EI-002`** (next action beats history — each page ends in one CTA toward first check-in).
- **Status**: Draft
- **Necessity**: `focus-task` (multi-step consent + permission task needs focus; must complete before any data capture)

---

## §2. Entry / Exit

- **Entry points**: FS-001 auto-route on first launch (no consent record); Settings → "Replay onboarding" link
- **Exit targets**: `FS-003` (consent done → Home); system permission sheets interrupt and return here
- **Back behavior**: swipe/pager back within pages; Skip jumps to consent page (never skips consent itself)

---

## §3. Sections + Components

1. **Value pager** — 3 swipeable pages (climate promise, honest-math proof, privacy pledge) with mascot states
   - touch target: pager dots 44pt hit area; Skip/Next pills ≥44pt height
   - safe-area notes: CTA row above home indicator; mascot clear of notch
2. **Consent cluster** — privacy consent toggle, HealthKit opt-in, notification time picker (one page, all optional except privacy ack)
   - touch target: toggles 44pt; time picker native 44pt rows
   - safe-area notes: keyboard none (pickers inline); scrolls under large text

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| privacy_ack | bool | yes (must accept to proceed) | must be true | err_consent_required |
| healthkit_optin | bool | no, default false | — | — |
| reminder_time | HH:mm | no, default 21:00 | valid time | err_time_invalid |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Next/Skip page | `F-027` | tap | always | pager animates | advance page | none — user-choice exit, not a failure |
| Accept & Continue | `F-027` | tap | privacy_ack true | brief spinner | push FS-003 | consent_save_fail → inline retry |
| Enable HealthKit | `F-022` | tap | always (optional) | system sheet | toggle on, FS stays | health_denied → toggle off + manual-tag note, no block |

---

## §6. Screen States

- **loading**: n/a (no fetch; transient spinner on Accept only)
- **content**: pager + consent cluster
- **empty**: n/a
- **error**: consent_save_fail inline message + retry button
- **offline**: fully usable (all local; HealthKit prompt still works offline)
- **permission-denied**: HealthKit denied → inline note "manual sleep tags instead", continue allowed

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| consent_save_fail | "Couldn't save — try again." | inline Retry button |
| health_denied | "No problem — log sleep with tags instead." | continue, no block |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Accept & Continue CTA | `IMMEDIATE` | Answers "how do I start" — consent is the gate to all value |
| Value pager | `SECONDARY` | Supports trust but must not delay consent past 3 swipes |
| HealthKit opt-in | `CONTEXTUAL` | Appears only on consent page when user considers data value |
| Reminder time | `CONTEXTUAL` | Appears only after privacy ack, relevant to habit setup |
| Replay link | `RARE` | Settings-only re-entry |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Single long consent wall (all permissions upfront, no value pages) |
| Why it loses | No value context → permission denial spikes; PRD research shows HealthKit denied without why |
| Chosen anchor | Accept CTA after 3 value pages |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given first launch When pager completes Then consent page shows privacy ack + 2 optional opts, nothing pre-enabled except ack unchecked
2. Given privacy ack false When Accept tapped Then Accept stays disabled with err_consent_required hint
3. Given HealthKit denied When user continues Then Home works fully with manual sleep tags, no dead end
4. Given Skip on page 1 When tapped Then jumps to consent page, consent itself never skipped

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
- [x] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [x] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [x] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [x] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [x] **[REQUIRED]** The machine handoff gate ran clean: `python .agents/scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [x] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [x] **[REQUIRED]** Every §3 section carries both `touch target` and `safe-area notes` (§10)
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

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
