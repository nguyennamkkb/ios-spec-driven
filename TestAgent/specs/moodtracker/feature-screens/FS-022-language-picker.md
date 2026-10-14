# Feature Screen — `FS-022` Language Picker

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-022`
- **PRD feature group**: Settings & Data
- **Trace**: `UC-016` (language setting), `UC-015 (loc)` (PRD §8 records locale selection under the subscription/localization row) **+ `EI-005`** (locale applies on-device instantly with no account — belonging felt before explanation)
- **Status**: Draft
- **Necessity**: `distinct-object` (the 5-launch-locale set with per-locale emotion-vocabulary preview is a distinct browsable object, not a settings row)
- **Wireframe**: `WF-022` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: `FS-016` language row (no params)
- **Exit targets**: returns to `FS-016` on apply with the locale live everywhere
- **Back behavior**: back applies nothing new (preview reverts to the stored locale); applied locales persist immediately on apply
- **Route table + time budget**: N/A with reason — not an entry-point screen (a preference destination)

## §3. Sections + Components

1. **Locale list** — the 5 launch locales with native names plus the device-locale match mark; minimum evidence is seeing your own emotion words in each locale before choosing
   - touch target: locale rows 48pt with full-row preview tap
   - safe-area notes: list scrolls below the header; native names never truncate at AX5
2. **Vocabulary preview** — the 8 mood anchors rendered in the previewed locale; grouped as the belonging proof, since translated emotion words carry the decision a locale name cannot
   - touch target: preview non-interactive; adjacent apply control 44pt
   - safe-area notes: below the list; wraps within the readable width at 390pt width
3. **Apply bar** — apply action with the current-locale state; pinned so the switch is explicit
   - touch target: full-width control, 52pt tall, inside the thumb zone
   - safe-area notes: bottom-pinned above the home indicator

## §4. Fields (typed)

n/a — locale choice is a §5 selection; no typed input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Preview locale | `F-047` | tap locale row | locale bundled | none | anchors render in that locale + `[Haptic §3.0 Selection]` | never fails (bundled data) |
| Apply locale | `F-048` | tap apply | locale previewed | brief apply | whole app re-renders in the locale + `[Toast §2.1]` | apply-failed → previous locale kept with inline retry |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: N/A with reason — locales render from the bundle synchronously; nothing loads
- **content**: list + vocabulary preview + apply bar (normal browsing)
- **empty**: N/A with reason — the locale set is fixed inventory, never data-dependent
- **error**: apply failure keeps the previous locale with inline retry; previews never corrupt state
- **offline**: full function (locales are bundled)
- **permission-denied**: N/A with reason — locales need no permission

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| apply-failed | UI copy: "Language didn't switch — still on your current one." | inline retry on apply; stored locale untouched |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Vocabulary preview | `IMMEDIATE` | It answers the screen's central question — will tracking feel native to me — with the user's own emotion words as proof |
| Locale list | `CONTEXTUAL` | The choice set frames the preview, but names alone cannot carry a belonging decision for non-English users |
| Apply bar | `CONTEXTUAL` | Commitment is relevant once a preview convinces; rushing the switch risks stranding users in an unreadable locale |
| Current-locale state | `SECONDARY` | Orientation for return visits; quiet confirmation, never competing with discovery |

**Counter Hypothesis** — the alternative was a system-locale mirror (no in-app picker; follow the device). It loses because multilingual users and learners need app-level control the device cannot give, and the PRD's 5-locale promise needs a surface where vocabulary quality is visible; belonging deserves its own object.

| | |
|---|---|
| Counter hypothesis | System mirror: no picker, follow device locale only |
| Why it loses | Denies app-level control to multilingual users; hides vocabulary quality the launch promise depends on |
| Chosen anchor | Vocabulary preview |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given the picker opens When rendered Then each locale shows its native name with the anchors previewable per locale
2. Given a locale preview When tapped Then the 8 anchors render in that locale without applying it
3. Given an apply failure When it occurs Then the previous locale stays live with an inline retry
4. Given a successful apply When complete Then every surface including the reel renders in the new locale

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
