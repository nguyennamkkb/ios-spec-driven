# Feature Screen — `FS-017` Ask-AI Chat

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-017`
- **PRD feature group**: AI Guidance
- **Trace**: `UC-016` (Product Truth source, PRD §5) **+ `EI-006`** (answers that name their entry-count basis — honesty before fluency) + `WF-017` (back-filled Step 6 post Gate).
- **Necessity**: `focus-task` — single-decision step: ask one question, get one cited answer
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Ask follow-up from `FS-016` with insight context; Insights tab chat entry (premium); tip question tap from `FS-019`.
- **Exit targets**: Citation chips push `FS-009`; Save-tip stores to `FS-019`; Close pops to origin.
- **Back behavior**: Back pops; the thread persists per week and restores on return.

---

## §3. Sections + Components

1. **Thread view** — user questions and cited answers with per-answer entry-count basis lines.
   - touch target: citation chips 44pt; answers static text.
   - safe-area notes: thread scrolls under a fading top edge, clear of the island.
2. **Suggested prompts** — 3 starter questions derived from the user's top tags.
   - touch target: prompt chips 44pt height.
   - safe-area notes: prompts sit above the composer; wrap without sideways scroll.
3. **Composer** — text field with send control and a stop-generation control during streaming.
   - touch target: send and stop 44pt square each.
   - safe-area notes: composer docks to the keyboard; stop control stays reachable in the thumb zone.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| question | string, max 500 chars | yes to send | non-blank after trim | err_question_empty |
| thread_week | YYYY-Www string | yes — internal scope | must be a generated week | err_week_missing |
| context_insight | string id or null | no — present when arriving from FS-016 | must reference an existing insight | err_context_gone |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Send question `F-054` | tap send / return | non-blank question, premium | streaming indicator | cited answer streams in | answer_failed → retry on the bubble |
| Stop generation `F-055` | tap stop | streaming active | instant halt | partial answer kept with stopped flag | none |
| Open citation `F-056` | tap chip | chip has entry id | instant push | FS-009 read-only-first | entry_gone → chip removed |
| Save as tip `F-057` | tap action | answer complete | instant confirm | tip stored, visible on FS-019 | save_failed → retry offered |

---

## §6. Screen States

- **loading**: Streaming shimmer on the answering bubble; history threads load instantly from cache.
- **content**: Thread with cited answers, basis lines, and composer.
- **empty**: New-week thread shows suggested prompts plus the thin-data notice when under 10 entries.
- **error**: Answer failure shows inline retry on the bubble; thread history untouched.
- **offline**: Cached threads readable; sending queues with a queued flag and dispatches on reconnect.
- **permission-denied**: N/A with reason — no permission involved.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| question_empty | No message — send stays disabled | n/a |
| answer_failed | UI copy: "The answer did not finish — retry." | retry resends the same question |
| entry_gone | UI copy: "A cited entry was deleted." | chip removed; answer kept |
| context_gone | UI copy: "The original insight is gone — asking generally." | context dropped, chat continues |
| week_missing | UI copy: "This week's thread closed — starting fresh." | new thread opened |
| save_failed | UI copy: "Tip did not save — retry." | retry stores again |
| chat_locked | UI copy: "Ask-AI is a Plus feature." | redirect to FS-023 |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Thread answers | `IMMEDIATE` | Answers the screen's central question: what the user asked about their patterns. |
| Citation chips | `CONTEXTUAL` | Proof attached to each answer. |
| Suggested prompts | `PROGRESSIVE` | Shown only in empty or new threads. |
| Composer | `CONTEXTUAL` | Always present but secondary to reading. |
| Stop control | `PROGRESSIVE` | Exists only while streaming. |
| Save-as-tip | `SECONDARY` | Keep-what-works action per answer. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Let the chat answer from general wellness knowledge to feel smarter on thin data. |
| Why it loses | Generic advice masquerading as personal insight is exactly the hallucination pattern the citation rule exists to prevent; thin data must say so. |
| Chosen anchor | Cited answers with an explicit thin-data notice. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 40 entries and premium When "why am I sad on Sundays" is sent Then the answer streams with citation chips and a basis line.
2. Given 5 entries When a question is sent Then the answer carries the thin-data notice and generic-labeled guidance.
3. Given streaming active When Stop is tapped Then the partial answer stays flagged stopped and no further tokens arrive.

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
