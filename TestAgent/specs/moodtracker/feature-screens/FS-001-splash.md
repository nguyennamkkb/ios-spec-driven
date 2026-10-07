# Feature Screen — `FS-001` Splash

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-001`
- **PRD feature group**: platform-data
- **Trace**: `UC-003` (cold launch readiness) **+ `EI-001`** (today's climate dominates — splash clears toward the climate surface in <2s, never stalls here).
- **Status**: Draft
- **Necessity**: `entry-point` (own cold-launch entry; system decides routing to onboarding vs Home)

---

## §2. Entry / Exit

- **Entry points**: cold launch (app icon, widget tap with no session, notification tap when killed) — no params
- **Exit targets**: `FS-002` (first launch, no consent record) / `FS-003` (returning, consent on file) — auto-route, max 2s
- **Back behavior**: no back (transient; removed from stack after routing)

---

## §3. Sections + Components

1. **Brand mark** — mascot neutral state + wordmark, centered, no interaction
   - touch target: n/a (non-interactive)
   - safe-area notes: centered clear of notch/Dynamic Island; identical in landscape

---

## §4. Fields (typed)

n/a — no input on this screen (transient router; reason above).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Auto-route | `F-031` | on appear + store ready | store open OR timeout 2s | brand mark shown | push FS-002/FS-003, splash popped | store_fail → FS-003 with offline banner + retry in background |

---

## §6. Screen States

- **loading**: brand mark only (this IS the loading state; max 2s)
- **content**: n/a (never rests here)
- **empty**: n/a
- **error**: store_fail → route anyway with offline banner on target (never strand user here)
- **offline**: identical to loading (local store opens offline by design)
- **permission-denied**: n/a

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| store_fail | (none here — banner on target screen) | background retry, route anyway |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Brand mark | `IMMEDIATE` | Reassures launch in <2s per PRD §7.6 — the only visible element |
| Auto-route | `RARE` | Fires once per launch to reach Home/onboarding; invisible, never a destination |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Show today's climate already on splash (skip a hop) |
| Why it loses | Store may not be open; climate needs data read that belongs to Home's loading state, not a router |
| Chosen anchor | Brand mark |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given cold launch When store opens in 300ms Then FS-003 appears with no perceptible splash dwell
2. Given first launch (no consent) When routing resolves Then FS-002 appears, splash popped from stack
3. Given store fails to open When 2s timeout hits Then target screen appears with offline banner, retry runs in background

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
