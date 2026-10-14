# Feature Screen — `FS-026` Notification Landing

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-026`
- **PRD feature group**: Engagement & Reminders
- **Trace**: `UC-010` (reminder deep-link target entering the entry surface), `UC-001` (the landing exists to seal today's mood) **+ `EI-001`** (capture dominates — the landing is capture with zero preamble)
- **Status**: Draft
- **Necessity**: `entry-point` (a cold arrival from outside the app with its own route table and zero-preamble budget; distinct from in-app navigation)
- **Wireframe**: `WF-026` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: local notification tap (param: today); widget stamp tap when the app is cold (param: today)
- **Exit targets**: `FS-005` on seal (landing dissolves into Today); `FS-006` on enrich; `FS-020` on manage link; dismissal returns to the previous app state
- **Back behavior**: no back stack — the landing is a transient bridge, and closing it lands on Today with the day state intact
- **Route table + time budget (entry-point screens only)**: notification → stamp surface directly (never via an interstitial); widget → same. Budget: tappable capture ≤1s after app foreground; sealed-to-Today handoff immediate

## §3. Sections + Components

1. **Zero-preamble stamp** — the mood anchors open and tappable on arrival; a one-line live preview of the pending day state (today unsealed, streak at stake) proves the nudge's purpose at a glance; minimum evidence is capturability itself, with no headline, greeting, or recap between the tap and the choice
   - touch target: anchors 44pt minimum; the surface is interactive before any other element paints
   - safe-area notes: anchors clear the Dynamic Island and home indicator; usable one-handed from a cold start
2. **Manage link** — quiet path to reminder settings for users who want to change the nudge that brought them; grouped as the footnote of the bridge, never its content
   - touch target: link row 44pt
   - safe-area notes: below the stamp surface; reachable without scrolling at 390pt width
3. **Dismiss control** — closes the bridge to Today without sealing; grouped as the guilt-free exit for accidental taps
   - touch target: 44pt minimum, visually quiet
   - safe-area notes: top corner clear of the Dynamic Island; never overlapping anchors

## §4. Fields (typed)

n/a — stamping is a §5 action; no typed input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Seal from landing | `F-055` | tap anchor | today unsealed | none | seals, dissolves into `FS-005` + `[Haptic §3.4 Success]` | persist-failed → inline retry on the landing surface |
| Dismiss landing | `F-056` | tap dismiss | always | none | closes to `FS-005` with the day unsealed | never fails (local navigation) |
| Manage reminder | `F-043` | tap manage link | always | none | opens `FS-020` | never fails (local navigation) |

> Note: `F-043` is primarily claimed by `FS-020`; its cite here covers the manage path from the bridge to the same schedule object.

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — the stamp surface paints from bundled options; foreground restore needs no load
- **content**: stamp + manage link + dismiss (normal bridge)
- **empty**: N/A with reason — anchors are fixed inventory; the bridge is never data-empty
- **error**: persist failure retries inline on the landing; the bridge stays until seal or dismiss
- **offline**: full function (local-first seal)
- **permission-denied**: N/A with reason — the notification already fired; nothing further is gated

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| persist-failed | UI copy: "Couldn't seal that — try again." | inline retry on the landing; anchor choice kept |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Zero-preamble stamp | `IMMEDIATE` | It answers the screen's central question — seal from the notification — and every millisecond of preamble leaks the nudge's intent |
| Manage link | `SECONDARY` | Schedule changes are deliberate follow-ups, never the reason the bridge exists |
| Dismiss control | `SECONDARY` | Accidental taps need a guilt-free exit, but prominence would invite abandoning the seal the nudge earned |

**Counter Hypothesis** — the alternative was landing on Home first (notification opens Today, user finds the stamp). It loses because every extra glance between nudge and capture loses seals, and the notification's promise ("tap to log") would break on arrival; the bridge must BE the stamp, not lead to it.

| | |
|---|---|
| Counter hypothesis | Land on Home: notification opens Today, user finds the stamp |
| Why it loses | Extra glances leak seals; the nudge's promise breaks on arrival |
| Chosen anchor | Zero-preamble stamp |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a notification tap When the app foregrounds Then tappable anchors are on screen within 1s with no interstitial
2. Given a sealed day When the landing is tapped Then it dissolves to Today showing the sealed state, never a second stamp
3. Given a seal from the landing When it succeeds Then Today shows the ticked streak for that seal
4. Given dismissal When tapped Then Today opens with the day unsealed and no penalty copy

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
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state`) + `alt-intent` — no aspect, prompt, or style here (Stage 5 owns the asset spec) (§10)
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
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
