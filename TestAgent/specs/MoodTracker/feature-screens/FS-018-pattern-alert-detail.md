# Feature Screen — `FS-018` Pattern Alert Detail

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-018`
- **PRD feature group**: AI Guidance
- **Trace**: `UC-017` (Product Truth source, PRD §5) **+ `EI-006`** (a slump named kindly, with a recovery path and a real dismissal) + `WF-018` (back-filled Step 6 post Gate).
- **Necessity**: `distinct-object` — the single delivered alert with evidence, dismiss, and silence controls
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Pattern-alert notification deep link; alerts row inside `FS-016` when an alert is live.
- **Exit targets**: View-evidence jumps to `FS-011` on the declining span; Dismiss closes with a 7-day silence; Talk-about-it pushes `FS-017` prefilled.
- **Back behavior**: Dismiss is terminal for this alert instance; Back from evidence returns here while the alert is live.

---

## §3. Sections + Components

1. **Alert headline** — what declined, over which days, with the entry-count basis.
   - touch target: headline static; no tap target.
   - safe-area notes: headline clears the navigation title and island.
2. **Evidence strip** — mini trend of the declining span plus the two lowest days.
   - touch target: strip 64pt height, tappable to FS-011 on that span.
   - safe-area notes: strip keeps side insets; labels survive large-text wrapping.
3. **Recovery + dismiss footer** — one gentle suggestion plus Dismiss and Talk-about-it controls.
   - touch target: both controls 48pt height, separated against mis-taps.
   - safe-area notes: footer docks above the home indicator; nothing overlaps the sheet edge.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| alert_id | UUID string | yes — internal instance | must reference a live alert | err_alert_expired |
| dismissed_until | ISO8601 date or null | no — set on dismiss | must be 7 days ahead | err_none_internal |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| View evidence `F-058` | tap strip | alert live | instant | FS-011 on the declining span | alert_expired → notice, screen closes |
| Talk about it `F-059` | tap control | premium active | instant | FS-017 prefilled with the alert | chat_locked → FS-023 route offered |
| Dismiss `F-060` | tap Dismiss | alert live | instant | alert silenced 7 days, screen closes | alert_expired → close silently |
| Silence pattern `F-061` | tap secondary | alert live | instant confirm | same-pattern alerts off 30 days | none |

---

## §6. Screen States

- **loading**: Brief skeleton while the alert instance resolves from the notification.
- **content**: Headline + evidence strip + recovery suggestion + dismiss controls.
- **empty**: N/A — the screen only exists for a live alert.
- **error**: Expired-alert arrival shows the gone notice and closes — never a dead screen.
- **offline**: Cached evidence renders; Talk-about-it queues like FS-017 offline.
- **permission-denied**: N/A with reason — notification permission handled upstream on FS-020.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| alert_expired | UI copy: "That alert already passed — glad to see you checking in." | close screen |
| chat_locked | UI copy: "Talking it through is a Plus feature." | offer FS-023 route |
| evidence_thin | UI copy: "The dip rested on few entries — keep logging to confirm." | stay; strip flagged low-basis |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Alert headline | `IMMEDIATE` | Answers the screen's central question: what slipped. |
| Recovery suggestion | `CONTEXTUAL` | The one helpful next step, not a treatment plan. |
| Evidence strip | `CONTEXTUAL` | Proof the alert is real, inspectable. |
| Dismiss control | `CONTEXTUAL` | Real exit from the nudge, always present. |
| Silence-pattern control | `SECONDARY` | Longer exit for the sensitive. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Repeat the alert daily until mood recovers to force attention. |
| Why it loses | Repeated un-dismissable prompts are the nagging dark pattern Step 5 must flag; one alert plus 7-day silence respects autonomy and keeps the signal credible. |
| Chosen anchor | The headline with a real, lasting dismissal. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 4 declining days with 8 entries When the trigger fires Then FS-018 shows the headline with basis and one suggestion.
2. Given Dismiss tapped When it lands Then no same-pattern alert appears for 7 days.
3. Given an expired alert id in the deep link When opened Then the gone notice shows and the screen closes.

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
