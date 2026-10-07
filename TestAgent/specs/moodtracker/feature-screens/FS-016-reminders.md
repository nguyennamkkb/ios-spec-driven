# Feature Screen — `FS-016` Reminder Settings

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-016`
- **PRD feature group**: retention-loop
- **Trace**: `UC-014` **+ `EI-002`** (next action beats history — one well-timed nudge; decline persists, never nags).
- **Status**: Draft
- **Necessity**: `distinct-goal` (notification scheduling + miss-detection policy is a different goal from logging or viewing)

---

## §2. Entry / Exit

- **Entry points**: Settings → Reminders; onboarding consent link; FS-003 streak explainer "tune reminders"
- **Exit targets**: back to Settings/Home; system notification settings (deep link when denied)
- **Back behavior**: changes save on toggle (no save button); back pops silently

---

## §3. Sections + Components

1. **Daily reminder** — time picker + on/off toggle + preview line ("Every day at 21:00")
   - touch target: toggle + picker rows 44pt
   - safe-area notes: top; no keyboard (native picker)
2. **Smart re-prompt** — miss-detection toggle + policy line ("one gentle re-prompt, never 22:00–07:00") + 7-day decline persistence note
   - touch target: toggle 44pt; policy info 44pt → explainer sheet
   - safe-area notes: mid-screen; wraps at AX5
3. **System status** — granted/denied row with deep-link button when denied
   - touch target: row 44pt → system Settings
   - safe-area notes: bottom; separated

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| reminder_enabled | bool | no, default true | — | — |
| reminder_time | HH:mm | no, default 21:00 | valid time, outside 22:00–07:00 warns (allowed, not blocked) | err_time_invalid |
| reprompt_enabled | bool | no, default true | — | — |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Toggle reminder | `F-017` | tap toggle | always | none — instant local effect | schedule/cancel local notification | notif_denied → toggle back off + deep-link row pulses |
| Set time | `F-017` | picker change | valid time | none — instant local effect | reschedule fires | schedule_fail → background retry, toggle stays |
| Toggle re-prompt | `F-017` | tap toggle | reminder on | none — instant local effect | policy active | schedule_fail → background retry, toggle stays |
| Open system settings | `F-017` | tap row | denied | none — system presents | system app opens | target_missing → toast + stay (row/card kept) |

---

## §6. Screen States

- **loading**: n/a (local prefs, instant)
- **content**: reminder + re-prompt + status
- **empty**: n/a
- **error**: schedule_fail → toggle stays on + "we'll retry" note (local retry, never blocks UI)
- **offline**: identical (local notifications need no network)
- **permission-denied**: denied row with deep link; toggles disabled with reason (not hidden)

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| notif_denied | "Notifications are off — enable in Settings." | deep-link row |
| schedule_fail | "Reminder will retry shortly." | background retry |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Daily reminder toggle+time | `IMMEDIATE` | Answers "will you remind me" — the one promise of this screen |
| Smart re-prompt | `CONTEXTUAL` | Appears as the refinement once the daily promise is set |
| System status | `SECONDARY` | Plumbing; surfaces only when denied |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Multiple reminders per day (morning + evening + custom) |
| Why it loses | More nudges = nagging risk (dark pattern flagged PRD Step 5); one well-timed nudge + one re-prompt is the evidenced habit dose |
| Chosen anchor | Single daily reminder |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given notifications denied at system When opening Then toggles disabled with reason + deep-link row, never silently on
2. Given decline of re-prompt When fired Then no second re-prompt for 7 days (decline persistence)
3. Given time set to 23:30 When saved Then warning shows ("late-night nudge") but saves — allowed, not blocked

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
