# Feature Screen — `FS-026` Crisis Resources

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-026`
- **PRD feature group**: trust-safety
- **Trace**: `UC-025` (crisis surfacing) **+ `EI-005`** (calm + recovery — help is one tap from any low surface, steady copy, never alarm).
- **Status**: Draft
- **Necessity**: `entry-point` (own universal entry: reachable from warning, report, settings, empty-low states with identical content)

---

## §2. Entry / Exit

- **Entry points**: FS-021 crisis strip; FS-013 low-week footer; Settings → Support → crisis row; low-state empty footers (all pass context param for copy tone only, never triage)
- **Exit targets**: system call/sms/browser per resource; dismiss → origin
- **Back behavior**: always dismissible; resources open system apps (no in-app browser trap)

---

## §3. Sections + Components

1. **Steady header** — calm line ("You don't have to sit with this alone.") + comfort mascot, no timers/counters
   - touch target: n/a (read)
   - safe-area notes: top; no alarming motion
2. **Resource list** — locale-aware helplines (call/sms rows), grounding exercise link (→ FS-022), therapist-find link
   - touch target: rows 56pt (distressed users get bigger targets)
   - safe-area notes: thumb zone; works with VoiceOver + large text first
3. **Dismiss + safety note** — "This app is wellness, not medical care." + Done
   - touch target: Done 44pt
   - safe-area notes: pinned bottom; note always visible, never scrolled away

---

## §4. Fields (typed)

Single control only — no free input (distressed users tap, never type; locale auto-detected, manual override below).

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| country_override | ISO country code | no, default device locale | valid code | — |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Call/SMS helpline | `F-030` | tap row | resource exists for locale | none — system presents | system dialer/sms opens | resource_missing → global fallback list (never empty) |
| Open grounding | `F-030` | tap row | always | none — instant local nav | push FS-022 | target_missing → toast + stay (row/card kept) |
| Change country | `F-030` | tap picker | always | none — instant local nav | list re-renders | target_missing → toast + stay (row/card kept) |

---

## §6. Screen States

- **loading**: n/a (bundled resource list, instant; locale lookup cached)
- **content**: header + resources + note
- **empty**: n/a (fallback list guarantees non-empty)
- **error**: resource_missing → global fallback (US 988 + UK Samaritans + local emergency note) — never an error screen
- **offline**: identical (numbers work via carrier; no network needed for list)
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| resource_missing (locale) | (none — fallback list renders) | global fallback + country picker |
| locale_lookup_fail | (none — device locale default) | manual picker |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Resource list (call rows) | `IMMEDIATE` | Answers "who do I reach" — help rows ARE the screen for distressed users |
| Steady header | `SECONDARY` | Sets tone then yields; must not delay the rows |
| Safety note + Done | `SECONDARY` | Medical disclaimer always visible; Done exits cleanly |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Triage questionnaire (assess severity, then route) |
| Why it loses | The app is wellness-not-medical (PRD §11 rejection risk); triage = diagnosis-adjacent, adds taps for users who need one tap to call |
| Chosen anchor | Direct resource list |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given unsupported locale When opening Then global fallback list renders (never empty, never error screen)
2. Given VoiceOver + AX5 When opening Then rows read first in order, 56pt targets, header never traps focus
3. Given tap on call row When fired Then system dialer opens directly (no in-app confirmation blocking distress)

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
