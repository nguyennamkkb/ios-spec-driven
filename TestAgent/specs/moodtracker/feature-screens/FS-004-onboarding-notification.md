# Feature Screen — `FS-004` Onboarding Notification

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-004`
- **PRD feature group**: Onboarding
- **Trace**: `UC-010` (reminders keep the habit alive) + `UC-011` (permission asked after the first check-in, never before) **+ `EI-005`** (value lands before any ask — the entry just saved is the proof). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-004` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `distinct-goal` (system-permission decision deserves its own context: grant-or-defer with consequence, never bundled into a value screen)
- **Onboarding chain**: OB-6 of 9 (`FS-003` → OB-7 Theme Teaser); carries the first-entry ID as context, never as content

---

## §2. Entry / Exit

- **Entry points**: `FS-003` post-save (params: first-entry ID, used only to personalize copy — "yesterday's entry" framing)
- **Exit targets**: Allow → system prompt → `FS-032`; Not now → `FS-032` (reminder stays unset; settable later in `FS-020`)
- **Back behavior**: Back pops to `FS-003` with the saved entry intact (no duplicate on return)
- **Route table + time budget**: N/A with reason — mid-funnel screen, not an entry point (chain entry is `FS-002`)

---

## §3. Sections + Components

1. **Ask framing** — why reminders exist (protecting the entry just saved) + the chosen hour carried forward; one question paired with its evidence, asked at the moment of need after the first check-in rather than before any value, per the Headspace value-before-permission ordering
   - touch target: none (copy only)
   - safe-area notes: copy clears Dynamic Island; no overlap with prompt sheet when it appears
   - imagery: role: illustration | alt-intent: a morning bell beside one painted day-cell holding the just-saved entry, showing the reminder guards today's evidence without promising streaks it cannot keep | source: produced
2. **Decision actions** — Allow notifications primary + Not now text action kept frictionless; the OS prompt fires only from Allow, never on arrival, so denial can never be accidental
   - touch target: Allow 52pt height; Not now 44pt min
   - safe-area notes: actions pinned above home indicator; system sheet overlaps freely (OS chrome)

---

## §4. Fields (typed)

n/a — the decision is a binary grant recorded by the OS prompt, not an app input (reason: time-of-day was already captured on `FS-031`; this screen asks permission, not data).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Allow notifications | `F-027` | tap Allow → OS system prompt | always | awaiting OS verdict (no spinner; copy holds) | granted → schedule at chosen time → `FS-032`; denied → record deferral → `FS-032` | prompt-undeliverable → treat as deferral (§7) |
| Not now | `F-027` | tap Not now | always | none | deferral recorded → `FS-032`, reminder unset | n/a — local advance |

---

## §6. Screen States

- **loading**: N/A with reason — static ask; the OS verdict arrives as a callback, not a fetch
- **content**: framing + decision (the resting state)
- **empty**: N/A with reason — no data surface
- **error**: prompt-undeliverable → silent deferral path (§7)
- **offline**: content (identical — permission is OS-local)
- **permission-denied**: N/A with reason — this screen IS the pre-prompt; denial is handled as deferral, and true OS-denial recovery lives in `FS-020`

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| prompt-undeliverable (OS refuses the prompt call) | none (silent) | treat as deferral → `FS-032`; surfacing lives in `FS-020` on next visit |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Ask framing (why + chosen time) | `IMMEDIATE` | the grant decision needs its reason and its evidence co-visible, because unexplained prompts are the top cause of sticky OS-level denial |
| Allow | `CONTEXTUAL` | offered as the answer once the saved-entry evidence lands, so allowing extends a proven habit rather than gambling on a stranger's ask |
| Not now | `SECONDARY` | frictionless deferral keeps declining a valid decision, which is what makes a later yes trustworthy |
**Value proof:** the just-saved entry citation names `F-027` (P1) — framing the ask as protection for today's logged evidence shows reminders serve the reader's own continuity decision, not the app's retention ledger: the proof precedes the permission.

**Counter Hypothesis** — Supporting screen (short): firing the OS prompt on arrival (no pre-screen) was on the table; it loses because Headspace and the daylight settings pattern both earn the ask with visible reason first — an unframed prompt denies at the highest rate and the OS remembers denial permanently, while one screen of evidence buys a durable yes.

| | |
|---|---|
| Counter hypothesis | Prompt-on-arrival (no framing screen) |
| Why it loses | Unframed prompts deny most and the OS remembers denial permanently; one screen of earned-reason evidence converts a durable yes the shortcut destroys |
| Chosen anchor | Ask framing |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival from `FS-003` When the screen renders Then framing, Allow, and Not now are visible without scrolling and no OS prompt has fired yet.
2. Given Allow When tapped Then exactly one OS prompt appears and no second prompt follows either verdict.
3. Given OS denial When returned Then the chain continues to `FS-032` with deferral recorded and zero blame copy.
4. Given Not now When tapped Then `FS-032` opens and the reminder remains settable in `FS-020`.

---

## §10. Checklist

- [x] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [x] **[REQUIRED]** Stage-3 handoff honored: §1 cites ≥1 `EI-XXX`, and every decision Stage 3 fixes for this screen (signature elements, persistent zones, RTL mirroring, `COMP /` component names) is **referenced, never restated** — no Stage-3 token, number or ratio is duplicated here (§10)
- [x] **[REQUIRED]** No silent override of PRD §7: if this screen needs a navigation/architecture model different from PRD §7.2, a `PDR-` entry is recorded and the PRD is updated first — never applied in this file (§10)
- [x] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [x] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [x] **[REQUIRED]** Every §5 action cites exactly one `F-XXX` from the frozen function map — no action without a function (§10)
- [x] **[REQUIRED]** No screen inflation: this `FS-XXX` marks a change of context — Modal / Bottom Sheet / Accordion / Dialog / Tooltip and Error/Empty/Loading states are UI States of the parent screen, never a separate FS (§10)
- [x] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [x] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [x] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [x] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [x] **[REQUIRED]** The machine handoff gate ran clean: `python .agents/scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [x] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [x] **[REQUIRED]** Every §3 section carries both `touch target` and `safe-area notes` (§10)
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state` / `brand`) + `alt-intent` + `source` (`produced` / `in-app`) — no aspect, prompt, or style here (Stage 5 owns the asset spec). `source: produced` obliges a Stage-5 `AST-XXX` row; a missing `source` reads as `produced` (§10)
- [x] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [x] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [x] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [x] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [x] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [x] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [x] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [x] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted user-facing copy is the only exception and is marked as such (§10)
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
