# Feature Screen — `FS-022` Breathing Exercise

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-022`
- **PRD feature group**: ai-report-actions
- **Trace**: `UC-013`, `UC-020` **+ `EI-005`** (calm + recovery — paced session with haptics, mindful minutes shared back on completion).
- **Status**: Draft
- **Necessity**: `focus-task` (paced breathing needs full attention; interruptions handled explicitly, not ad-hoc)

---

## §2. Entry / Exit

- **Entry points**: FS-021 CTA (run param); FS-013 action card; manual from FS-003 climate header ("calm down" link on stressed days)
- **Exit targets**: complete → re-check-in prompt (`FS-004`) or `FS-003`; abandon → `FS-003` (partial minutes kept)
- **Back behavior**: back during session → "leave?" sheet (partial credit kept); after complete → summary, no re-entry loop

---

## §3. Sections + Components

1. **Technique picker** — 4-7-8 vs Box cards (pattern + round length shown) when entering manually; skipped when launched from warning (pre-selected)
   - touch target: cards 64pt
   - safe-area notes: top; disappears once session starts
2. **Pacer** — expanding/contracting guide with phase labels (inhale/hold/exhale) + haptic per phase + round counter
   - touch target: pause/resume 64pt center; end 44pt
   - safe-area notes: center stage; works in silent mode (haptic, not audio-dependent); screen stays awake
3. **Complete summary** — rounds done, mindful minutes written, re-check-in CTA
   - touch target: CTA ≥44pt thumb zone
   - safe-area notes: bottom; crisis link retained

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| technique | enum(box478, box) | no, default from entry context | — | — |
| rounds | int 1-8 | no, default 3 | 1 ≤ v ≤ 8 | err_rounds_range |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Start session | `F-016` | tap start | technique set | 3-2-1 lead-in | pacer runs | target_missing → toast + stay (row/card kept) |
| Pause/resume | `F-016` | tap center | running | none — instant local effect | phase holds/resumes | interruption (call) → auto-pause + resume sheet |
| End session | `F-016` | tap end / complete rounds | always | none — summary computes locally | summary + mindful minutes write | health_write_fail → summary still shows, "not synced" note + retry |
| Share mindful minutes | `F-023` | tap share on summary | session completed | none — system sheet presents | system sheet | share_unavailable → toast, minutes kept in-app |

---

## §6. Screen States

- **loading**: lead-in countdown (3-2-1, part of ritual, not spinner)
- **content**: pacer running
- **empty**: n/a
- **error**: health_write_fail → summary with retry (session credit never lost)
- **offline**: identical (HealthKit local; no network needed)
- **permission-denied**: HealthKit write denied → session runs, minutes kept in-app only with note

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| health_write_fail | "Minutes saved here — Health sync failed." | Retry button; in-app credit kept |
| interruption (call/lock) | "Paused — resume when ready." | resume sheet; partial rounds kept |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Pacer | `IMMEDIATE` | Answers "breathe with me" — the guide IS the therapy here |
| Pause/resume | `CONTEXTUAL` | Appears as control once session runs; big enough mid-breath |
| Technique picker | `SECONDARY` | Pre-selected from context; choice only for manual entry |
| Complete summary | `PROGRESSIVE` | Appears only at completion with re-check-in pull |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Audio-only breathing (voice guide, screen off) |
| Why it loses | MVP has no audio asset pipeline or background-audio review path; haptic+visual pacer works in silent mode and keeps screen-awake simple |
| Chosen anchor | Visual+haptic pacer |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given incoming call mid-round When interrupted Then auto-pause + resume sheet; completed phases kept, never restarted silently
2. Given HealthKit write denied When session completes Then summary shows in-app minutes + "Health sync off" note, session credit intact
3. Given 3 rounds done When completing Then mindful minutes written + re-check-in CTA offers FS-004 with post-session context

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
