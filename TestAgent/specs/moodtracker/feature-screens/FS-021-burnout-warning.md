# Feature Screen — `FS-021` Burnout Warning

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-021`
- **PRD feature group**: ai-report-actions
- **Trace**: `UC-012` **+ `EI-005`** (low/stress surfaces calm + recovery path — warning comforts and offers action, never alarms).
- **Status**: Draft
- **Necessity**: `entry-point` (own notification/deep-link entry; interruption context differs from browsing insights)

---

## §2. Entry / Exit

- **Entry points**: burnout notification tap (run params); FS-008 post-save redirect when run completes; FS-013 action card
- **Exit targets**: `FS-022` (start breathing); `FS-026` (if user taps "need more help"); dismiss → `FS-003`
- **Back behavior**: dismissible always (×); snooze 24h option; never full-screen-trapped

---

## §3. Sections + Components

1. **Run summary** — "3 low-energy days in a row" + mini strip of the 3 days + comfort mascot state (never alarm iconography)
   - touch target: day dots 44pt → FS-014 each day
   - safe-area notes: top below notch; calm pacing, no countdown timers
2. **Suggested action** — breathing CTA (paid) / free sees run + locked action with paywall link
   - touch target: CTA ≥44pt thumb zone; paywall link 44pt
   - safe-area notes: thumb zone; crisis link pinned bottom (always visible, never hidden)
3. **Crisis strip** — "Need more help?" → FS-026, persistent bottom row
   - touch target: row 44pt
   - safe-area notes: above home indicator; always present on this screen

---

## §4. Fields (typed)

n/a — interruption screen, no input (reason: stressed users decide, not type; all paths are taps).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Start breathing | `F-015` | tap CTA | paid (free → paywall sheet first) | none — instant local nav | push FS-022 | gate_locked → paywall sheet, run stays visible |
| Review the 3 days | `F-015` | tap dots | entries exist | none — instant local nav | push FS-014 per day | entry_missing → dot disabled |
| Snooze 24h | `F-015` | tap snooze | always | none — instant local effect | dismiss, no re-fire 24h | none — user-choice exit, not a failure |
| Open crisis help | `F-030` | tap strip | always | none — instant local nav | push FS-026 | none — documented no-fail path |

---

## §6. Screen States

- **loading**: n/a (run computed before notify; instant)
- **content**: summary + action + crisis strip
- **empty**: n/a (only fires when run exists)
- **error**: run_stale (user logged a good day since) → auto-converts to "lifting" note + dismiss (never false alarm)
- **offline**: identical (all local)
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| run_stale | "Looks like today is lifting — nice." | auto-dismiss path, no warning shown |
| gate_locked | (paywall sheet, run stays) | unlock or snooze |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Run summary (calm) | `IMMEDIATE` | Answers "what's happening to me" — calm naming prevents alarm spiral |
| Suggested action | `CONTEXTUAL` | Appears as the do-next once the run is named; one action only |
| Crisis strip | `SECONDARY` | Always present but quiet; must be findable without shouting |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Red-alert warning (alarm color, urgent copy, streak-at-risk framing) |
| Why it loses | Alarm copy on stressed users spikes anxiety (ethics screen PRD Step 5); streak-at-risk is streak-shame, a flagged dark pattern |
| Chosen anchor | Calm run summary |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 3-day low run + good day logged today When detection runs Then warning converts to "lifting" note (run_stale), no false alarm fires
2. Given free user When warning opens Then run visible + action locked with paywall link; crisis strip fully usable without paywall
3. Given snooze When tapped Then zero re-fire for 24h even if run extends to 4 days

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
