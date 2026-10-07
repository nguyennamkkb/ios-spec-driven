# Feature Screen — `FS-007` Check-In: Journal Attach

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-007`
- **PRD feature group**: journal
- **Trace**: `UC-005`, `UC-006` **+ `EI-002`** (next action beats history — free/guided choice then write; save never blocked by writing).
- **Status**: Draft
- **Necessity**: `focus-task` (writing needs keyboard focus; separated from tap-flow so tappers can skip in one tap)

---

## §2. Entry / Exit

- **Entry points**: FS-006 Continue (draft params); FS-014 "add journal to untagged entry" (entry param)
- **Exit targets**: `FS-008` (save with/without journal); back to `FS-006`
- **Back behavior**: back keeps written text as draft; Skip saves entry without journal

---

## §3. Sections + Components

1. **Mode switch** — Free vs Guided segmented control (guided shows today's data-driven prompt)
   - touch target: segments 44pt each
   - safe-area notes: top, below notch
2. **Prompt card (guided only)** — today's prompt citing recent tags ("Overtime again — what differed from last time?"); free tier rotates 3 static packs, paid dynamic
   - touch target: refresh-prompt 44pt (paid only; free shows lock hint)
   - safe-area notes: collapses when keyboard opens
3. **Editor** — multiline text, live char count, free-tier 500/day meter
   - touch target: editor fills; Save/Skip pills ≥44pt in thumb zone
   - safe-area notes: keyboard avoidance; count above keyboard

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| journal_text | string | no (skippable) | ≤500 chars/day free, unlimited paid | err_journal_limit |
| journal_mode | enum(free, guided) | no, default free | — | — |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Write free journal | `F-008` | typing | always | char count live | draft updated | journal_limit → counter warns + gate to paywall (free) |
| Answer guided prompt | `F-009` | typing under prompt | always | none — instant local nav | draft updated | same limit path as free |
| Refresh prompt | `F-009` | tap | paid OR free-pack rotate | brief skeleton | new prompt | prompt_locked → paywall sheet (dynamic prompts paid) |
| Save with journal | `F-008` | tap Save | always | saving spinner | push FS-008 | save_fail → stay + retry |
| Skip journal | `F-003` | tap Skip | always | none — instant local nav | push FS-008 (no journal) | none — user-choice exit, not a failure |

---

## §6. Screen States

- **loading**: prompt skeleton (guided, < 1s local; paid-dynamic needs connectivity)
- **content**: switch + editor (+ prompt when guided)
- **empty**: n/a (editor starts empty by design — that IS the state, with prompt as invitation)
- **error**: save_fail inline + retry; prompt_locked → paywall sheet
- **offline**: free mode + static packs fully work; paid-dynamic prompt falls back to static pack with note
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| journal_limit (free 500/day) | "Daily free limit reached — upgrade for unlimited." | paywall sheet; text preserved |
| prompt_locked | "Dynamic prompts are Plus." | paywall sheet; static pack offered |
| save_fail | "Couldn't save — try again." | inline Retry; draft kept |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Editor | `IMMEDIATE` | Answers "say it in your words" — writing IS the task here |
| Mode switch | `CONTEXTUAL` | Appears for users who want guidance; default free keeps tappers fast |
| Prompt card | `CONTEXTUAL` | Appears in guided mode; cites user's own tags (Reflectly-lesson: never generic) |
| Save / Skip | `SECONDARY` | Both always available; Skip must be as easy as Save (journal never blocks) |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Journal-first check-in (write then tap axes) |
| Why it loses | Blank page is the #1 drop point (EchoReset churn evidence); taps-first warms recall, so words come easier and skippers still log |
| Chosen anchor | Editor (after taps) |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given free user at 500 chars When typing continues Then counter warns + paywall sheet offers upgrade, text preserved verbatim
2. Given offline paid user When guided mode opens Then static pack prompt appears with "offline pack" note, writing fully works
3. Given Skip When tapped Then entry saves without journal and FS-008 confirms in same time as with-journal path
4. Given guided prompt When shown Then prompt names ≥1 of the user's recent tags (never generic horoscope text)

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
