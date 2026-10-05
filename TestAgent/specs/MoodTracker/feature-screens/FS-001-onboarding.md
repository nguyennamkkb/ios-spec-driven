# Feature Screen — `FS-001` Onboarding

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-001`
- **PRD feature group**: Account and Growth
- **Trace**: `UC-022` (Product Truth source, PRD §5) **+ `EI-007`** (progress feels kept and quiet — onboarding promises a calm habit, never a loud game) + `WF-001` (back-filled Step 6 post Gate).
- **Necessity**: `entry-point` — first-run gate; the only screen reachable with no app state, everything else depends on passing it
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Cold launch with no completed-onboarding flag; deep link `moodtracker://onboarding` from TestFlight invites carries no params.
- **Exit targets**: Completion or Skip lands on `FS-002` with a fresh-today state; reminder opt-in step pushes the system permission sheet inline.
- **Back behavior**: Horizontal swipe-back moves one slide earlier; on slide 1 swipe-back is disabled and the Skip control stays visible.

---

## §3. Sections + Components

1. **Slide viewport** — one promise illustration plus headline per slide, paging dots below; `COMP / PrimaryCTA` advances.
   - touch target: paging dots are indicators only; smallest tappable is Skip at 48pt height.
   - safe-area notes: viewport avoids Dynamic Island by starting below the top safe area; dots sit clear of the home indicator with breathing room.
2. **Reminder opt-in row** — system-style toggle plus time preset chips, shown on slide 4 only.
   - touch target: preset chips 44pt minimum height.
   - safe-area notes: row lifts above the home indicator; landscape keeps it clear of the camera housing.
3. **Persistent footer** — Skip (text) left, Continue (`COMP / PrimaryCTA`) right.
   - touch target: Continue 52pt height full-width-friendly; Skip 44pt.
   - safe-area notes: footer pins to the bottom safe-area edge, never floats over the indicator.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| reminder_time | HH:MM string | no — defaults 20:00 when opt-in accepted | must be a valid 24h time | err_invalid_time |
| slide_position | int 1-4 | yes — internal pager state | clamped to 1-4 | err_none_internal |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Continue/Skip `F-001` | tap | always | none — instant pager move | advance slide or land on FS-002 | none — no failure surface |
| Accept reminder opt-in `F-002` | toggle + tap preset | notification permission resolved or requested | system sheet spinner | flag stored, FS-020 prefilled | notif_denied → inline explainer + manual path |

---

## §6. Screen States

- **loading**: N/A — all slides are bundled assets, nothing fetches.
- **content**: 4 slides (promise, two-axis demo, privacy pledge, reminder opt-in) with Skip always visible.
- **empty**: N/A — static content cannot be empty.
- **error**: Permission-sheet dismissal shows the inline manual-path note; no blocking error.
- **offline**: Fully functional — no network dependency anywhere on this screen.
- **permission-denied**: Reminder toggle shows the Settings-app path note; onboarding itself still completes.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| notif_denied | UI copy: "Reminders stay off — turn them on later in Reminder Settings." | redirect to FS-002; path noted |
| pager_stall | UI copy: "Slide did not advance — tap Skip to continue." | retry tap / Skip forward |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Continue CTA | `IMMEDIATE` | Answers the screen's central question: move forward through the promise. |
| Slide illustration + headline | `CONTEXTUAL` | Supports the current slide's single promise, changes per slide. |
| Reminder opt-in row | `PROGRESSIVE` | Appears only on slide 4 after value is established. |
| Skip control | `SECONDARY` | Escape hatch, deliberately quiet. |
| Paging dots | `SECONDARY` | Orientation only, never tappable. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Lead with the reminder-permission ask on slide 1 to maximize opt-in rate. |
| Why it loses | Asking before value is shown repeats the exact consent-first pattern users distrust; opt-in would come from pressure, not promise. |
| Chosen anchor | The Continue CTA carrying the product promise forward. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a fresh install When the app launches Then 4 onboarding slides show with Skip visible on each.
2. Given slide 4 When the user accepts the reminder opt-in Then FS-020 holds the chosen time after onboarding ends.
3. Given any slide When the user taps Skip Then FS-002 opens with today marked unlogged.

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
