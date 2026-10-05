# Feature Screen — `FS-020` Reminder Settings

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-020`
- **PRD feature group**: Engagement and Habit
- **Trace**: `UC-019` (Product Truth source, PRD §5) **+ `EI-007`** (nudges kept quiet — silent when today is logged, at most one a day) + `WF-020` (back-filled Step 6 post Gate).
- **Necessity**: `persistent-state` — the standing reminder schedule and permission state
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Settings row from `FS-024`; onboarding handoff from `FS-001` with a preset time; streak-rescue link from `FS-021`.
- **Exit targets**: Save returns to the origin screen; Test-notification fires a sample 10 seconds out.
- **Back behavior**: Back discards unsaved time edits with no prompt when nothing changed; changed-but-unsaved shows a keep-or-discard sheet.

---

## §3. Sections + Components

1. **Master switch + time** — reminder toggle with a time wheel and quiet-days selector.
   - touch target: toggle 44pt; time wheel rows 44pt; day chips 44pt.
   - safe-area notes: wheel clears the home indicator; day chips wrap without edge clipping.
2. **Tone picker** — 3 copy styles (gentle, direct, playful) with preview lines.
   - touch target: tone rows 52pt height, single-select.
   - safe-area notes: previews wrap to 2 lines; rows never collide with the wheel above.
3. **Test + save footer** — Send-test plus `COMP / PrimaryCTA` Save.
   - touch target: Save 52pt; test link 44pt.
   - safe-area notes: footer docks above the home indicator; test arrival never steals focus.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| enabled | bool | yes — internal state | none | none |
| fire_time | HH:MM string | yes when enabled | valid 24h time | err_invalid_time |
| quiet_days | set of weekday | no — defaults none | members of Mon-Sun | err_day_unknown |
| tone | enum gentle/direct/playful | no — defaults gentle | must be a known tone | err_tone_unknown |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Save settings `F-066` | tap Save | valid time when enabled | instant persist | origin updated, schedule rebuilt | invalid_time → field flagged, save blocked |
| Send test `F-067` | tap test link | notifications authorized | 10-second wait notice | sample arrives | notif_denied → Settings-app path shown |
| Request permission `F-068` | tap enable row | not yet determined | system sheet | toggle arms when granted | notif_denied → toggle stays off with explainer |

---

## §6. Screen States

- **loading**: N/A — settings read synchronously from local defaults.
- **content**: Switch, time, quiet days, tone, footer as specified.
- **empty**: N/A — defaults always render.
- **error**: Schedule-write failure shows retry on Save; settings themselves stay editable.
- **offline**: Fully usable — local notifications need no network.
- **permission-denied**: Toggle armed-off with the Settings-app path; the rest of the screen stays editable.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| invalid_time | UI copy: "Pick a valid time for your reminder." | field flagged; save blocked |
| notif_denied | UI copy: "Notifications are off — enable them in Settings to get nudges." | redirect path to Settings app |
| day_unknown | No message — unknown day ignored | n/a |
| tone_unknown | UI copy: "That tone is unavailable — keeping gentle." | fallback to gentle |
| schedule_failed | UI copy: "Reminder did not schedule — retry." | retry rebuilds the schedule |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Master switch + time | `IMMEDIATE` | Answers the screen's central question: when do you nudge me. |
| Tone picker | `CONTEXTUAL` | Voice of the nudge, chosen once. |
| Quiet days | `CONTEXTUAL` | Exceptions to the schedule. |
| Test control | `SECONDARY` | Confidence check, used once. |
| Save CTA | `CONTEXTUAL` | Commits the schedule. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Offer 3 daily reminders to maximize logging chances. |
| Why it loses | Multiple daily pings are the nagging pattern Step 5 flags; one silent-when-logged nudge protects both habit and attention. |
| Chosen anchor | One daily reminder with quiet days. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 20:00 saved and today unlogged When 20:00 passes Then a notification arrives within 5 minutes.
2. Given today already logged When 20:00 passes Then no notification fires.
3. Given permission denied When the screen opens Then the toggle shows the Settings-app path and time stays editable.

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

- [ ] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [ ] **[REQUIRED]** Stage-3 handoff honored: §1 cites ≥1 `EI-XXX`, and every decision Stage 3 fixes for this screen (signature elements, persistent zones, RTL mirroring, `COMP /` component names) is **referenced, never restated** — no Stage-3 token, number or ratio is duplicated here (§10)
- [ ] **[REQUIRED]** No silent override of PRD §7: if this screen needs a navigation/architecture model different from PRD §7.2, a `PDR-` entry is recorded and the PRD is updated first — never applied in this file (§10)
- [ ] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [ ] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [ ] **[REQUIRED]** Every §5 action cites exactly one `F-XXX` from the frozen function map — no action without a function (§10)
- [ ] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [ ] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [ ] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [ ] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [ ] **[REQUIRED]** The machine handoff gate ran clean: `python .agents/scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [ ] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [ ] **[REQUIRED]** Every §3 section carries both `touch target` and `safe-area notes` (§10)
- [ ] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [ ] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [ ] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [ ] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [ ] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [ ] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [ ] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [ ] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [ ] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§10)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [ ] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
