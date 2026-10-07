# Feature Screen — `FS-020` Privacy & Data

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-020`
- **PRD feature group**: trust-safety
- **Trace**: `UC-024` (export), `UC-025` (delete-all) **+ `EI-005`** (low/stress states surface calm + recovery — here: destructive power stays calm, confirmed, reversible-by-export-first).
- **Status**: Draft
- **Necessity**: `distinct-goal` (data sovereignty: consent states + export + delete-all is a safety goal apart from general settings)

---

## §2. Entry / Exit

- **Entry points**: Settings → Privacy & Data; FS-025 export "manage data" link; FS-017 paywall "how we handle data" link
- **Exit targets**: export → share sheet; delete → confirm → signed-out empty state → FS-002; back to Settings
- **Back behavior**: pops; no destructive action on back (confirm sheets dismiss safely)

---

## §3. Sections + Components

1. **Consent states** — per-source rows (HealthKit read, AI-cloud, analytics) with on/off + "what was sent" receipts
   - touch target: toggles 44pt; receipt links 44pt
   - safe-area notes: top; wraps at AX5
2. **Export** — date-range picker + format row (PDF) + export CTA (paid gate when locked)
   - touch target: CTA ≥44pt thumb zone
   - safe-area notes: picker inline; share sheet system-owned
3. **Delete-all** — "Export first?" interstitial link + delete CTA + double-confirm (type-free, two explicit taps separated by consequence copy)
   - touch target: CTA 44pt in separated danger zone
   - safe-area notes: bottom; far from Export CTA (never adjacent)

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| export_range | enum(last30, last90, all, custom) | no, default last30 | custom needs start≤end | err_range_invalid |
| delete_confirm_1 | bool (tap "I understand") | yes for delete | must be true | err_confirm_required |
| delete_confirm_2 | bool (tap "Delete everything") | yes for delete | requires confirm_1 | err_confirm_required |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Toggle consent | `F-035` | tap toggle | always | none — instant local kill-switch | AI/cloud stops immediately; receipt updated | none — local switch, cannot fail closed |
| Export PDF | `F-028` | tap CTA | range valid (+ paid for full) | generating spinner | share sheet | export_fail → retry; range_invalid → inline hint |
| Delete all data | `F-029` | two confirms | both true | wiping spinner | signed out → FS-002 | delete_fail → stay, data intact note |

---

## §6. Screen States

- **loading**: export-generating spinner only (rest instant)
- **content**: consents + export + delete
- **empty**: n/a
- **error**: export_fail / delete_fail inline + retry (delete_fail guarantees data-intact note)
- **offline**: consents + delete work locally; export-PDF works (share needs no network for files)
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| export_fail | "Export failed — try again." | inline Retry |
| delete_fail | "Couldn't delete — your data is intact." | stay + retry + support link |
| range_invalid | "Pick a valid date range." | inline hint |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Consent states | `IMMEDIATE` | Answers "what do you hold on me" — the sovereignty question leads |
| Export | `CONTEXTUAL` | Appears as the take-back path once consents are understood |
| Delete-all | `RARE` | Ultimate power, bottom-separated, double-confirmed — present, never prominent |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | One-tap delete (frictionless sovereignty) |
| Why it loses | Irreversible grief-tap risk (deleted journal at 2am); export-first interstitial + double-confirm prevents the failure mode GDPR still permits to slow down |
| Chosen anchor | Consent states |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given AI-cloud toggle off When toggled Then paid AI features visibly lock instantly + receipt updates, no background send after
2. Given delete flow When first confirm tapped Then consequence copy + export-first link appear before second confirm enables
3. Given delete_fail When wiping fails Then "data is intact" note + retry, never a half-wiped state shown as success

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
