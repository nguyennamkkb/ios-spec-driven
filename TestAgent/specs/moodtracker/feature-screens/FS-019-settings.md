# Feature Screen — `FS-019` Settings

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-019`
- **PRD feature group**: platform-data
- **Trace**: `UC-021` (cloud sync prefs) **+ `EI-006`** (value doors — account/upgrade rows route plainly to paywall/manager, never trap).
- **Status**: Draft
- **Necessity**: `top-level-area` (independently accessed control area: profile, sync, appearance, support converge here)

---

## §2. Entry / Exit

- **Entry points**: tab You → Settings gear; FS-016/FS-018/FS-020 back targets
- **Exit targets**: `FS-016` (reminders), `FS-018` (subscription), `FS-020` (privacy), support links (system browser/mail)
- **Back behavior**: pops to You tab; toggles save instantly (no save button anywhere)

---

## §3. Sections + Components

1. **Account** — sign-in state (Apple ID / anonymous), upgrade row (Free→Plus or plan), sync status line
   - touch target: rows 44pt
   - safe-area notes: top below notch
2. **Preferences** — appearance (system/light/dark), week start (Mon/Sun), units (none in MVP — omitted, not stubbed)
   - touch target: rows 44pt; pickers inline
   - safe-area notes: wraps at AX5
3. **Support** — rate app (SKStoreReview-gated), contact, FAQs, version/build line
   - touch target: rows 44pt
   - safe-area notes: bottom above home indicator

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| appearance | enum(system, light, dark) | no, default system | — | — |
| week_start | enum(mon, sun) | no, default mon | — | — |
| icloud_sync | bool | no, default true | — | — |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Toggle iCloud sync | `F-024` | tap toggle | signed in (any mode) | sync spinner | status line updates ("synced 2 min ago") | sync_fail → toggle stays + "will retry" note |
| Change appearance | `F-034` | tap row | always | none — instant apply | theme applies instantly | none — local theme flag |
| Rate app | `F-034` | tap row | SKStore gate (≥7 logs + no recent prompt) | none — system sheet when gated | system review sheet | gate_closed → row hidden (never beg) |
| Open support link | `F-034` | tap row | always | none — system opens | browser/mail opens | none — system-handled open |


---

## §6. Screen States

- **loading**: n/a (prefs instant; sync status streams)
- **content**: account + prefs + support
- **empty**: n/a
- **error**: sync_fail → status note + background retry (never error screen)
- **offline**: sync row shows "paused — offline"; everything else works
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| sync_fail | "Sync paused — will retry." | background retry, no user action |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Account + sync status | `IMMEDIATE` | Answers "who am I + is my data safe" — the trust question of settings |
| Preferences | `SECONDARY` | Set-and-forget; reachable, never prominent |
| Support | `SECONDARY` | Help path; rate row gated so it never begs |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Settings-as-dashboard (stats + tips + upsell mixed in) |
| Why it loses | Settings must answer control questions fast; mixing marketing breaks the trust contract (EI-006 spillover) |
| Chosen anchor | Account + sync status |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given offline When opening Then sync row reads "paused — offline", toggles still work locally
2. Given <7 logs When opening Then Rate row hidden (SKStore gate), never shown early
3. Given sync_fail When toggling Then toggle stays on with "will retry" note, background retry fires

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
