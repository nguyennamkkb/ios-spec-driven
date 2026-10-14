# Feature Screen — `FS-011` Insights

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens (those live in `Design_Direction.md` §§4–5).

## §1. Identity + Trace

- **ID**: `FS-011`
- **PRD feature group**: Insights & Correlations
- **Trace**: `UC-007` (rules-based insights after 14 distinct days), `UC-008` (mood correlations, Premium depth) **+ `EI-003`** (insight arrives as an earned reward, never an interruption)
- **Status**: Draft
- **Necessity**: `top-level-area` (an independently accessed product area with its own tab; the shelf where earned value accumulates)
- **Wireframe**: `WF-011` (Stage-5 back-fill; Step-5 sole-exception write into feature-screens)

> two-phase trace rule: phase 1 records UC trace only — NO `WF-XXX`/`FR-XXX` links. Back-fill receptacle: links are written into §1 by the wireframe stage (Step 5).

## §2. Entry / Exit

- **Entry points**: tab bar Insights tab (no params); `FS-005` teaser link (param: letter id); `FS-019` unlock tour link (param: premium letter id)
- **Exit targets**: `FS-012` on correlation letter tap; `FS-008` on evidence-date tap; `FS-018` on locked premium letter tap (at the value moment, per the paywall rule); tab bar to Today and History
- **Back behavior**: tab root — letter reads collapse in place; returning restores the shelf position
- **Route table + time budget**: N/A with reason — not an entry-point screen (a persistent top-level destination)

## §3. Sections + Components

1. **Letter shelf** — earned weekly letters in date order with the newest first; minimum evidence is the dominant-mood line plus best/worst-day signal per letter; dominant carrier is the letter masthead per EI-003
   - touch target: letter rows 56pt tall with full-row tap to read
   - safe-area notes: shelf scrolls below the header; letters never hide behind the tab bar
2. **Correlation rack** — Premium correlation cards (sleep, steps, tags) plus locked-card previews for free users; grouped after letters because depth follows the earned reward, never precedes it
   - touch target: cards 44pt minimum tap; locked cards open the paywall at the value moment
   - safe-area notes: rack sits below the shelf; locked previews are clearly marked, never masquerading as readable content
3. **Countdown vessel** — day-14 progress for users below the unlock threshold; grouped as the honest "not yet" that replaces both hype and silence
   - touch target: vessel is informational; its companion CTA (log today) is 52pt in the thumb zone
   - safe-area notes: shown only while locked; removed entirely once the first letter arrives

## §4. Fields (typed)

n/a — letters are read, not filled; no typed input, no validation, no error keys.

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Read letter | `F-023` | tap letter | letter unlocked | brief letter expansion | letter reads in place + `[Haptic §3.1 Light]` | never fails (local content) |
| Open correlation | `F-024` | tap correlation card | Premium unlocked, or preview tap | brief card expansion | opens `FS-012`; locked preview opens `FS-018` | never fails (local navigation) |
| Log from vessel | `F-029` | tap vessel CTA | days logged < 14 | none | opens `FS-005` stamp surface | never fails (local navigation) |

> FR links attach at function stage — never written here.

## §6. Screen States

- **loading**: skeleton letters while the engine evaluates (local compute, brief)
- **content**: shelf + rack (+ vessel while locked) — the normal accumulating shelf
- **empty**: zero letters and zero progress history defers to `FS-013` (this screen renders the empty variant only when progress exists but no letter does)
- **error**: engine failure keeps the last shelf with an inline retry; letters never vanish on failure
- **offline**: full function (on-device engine)
- **permission-denied**: N/A with reason — letters need no permission (Health-gated correlations show a connect prompt inline, not a screen state)

### §6.1 WF State Crosswalk

Pointer only — full bridge lives in the per-screen template §6.1: `loading`→`Loading`, `content`→`Success`, `empty`→`Empty`, `error`→`Error`, `offline`→`Error` (network), `permission-denied`→`Disabled`.

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| engine-failed | UI copy: "Insights are catching up — your letters are safe." | inline retry; last shelf preserved |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Letter shelf | `IMMEDIATE` | It answers the screen's central question — what my logging earned me — and the earned-reward thesis fails if anything outranks it |
| Correlation rack | `PROGRESSIVE` | Depth is the premium payoff, relevant after the free letter proves the engine's worth; leading with it would gate value behind curiosity |
| Countdown vessel | `CONTEXTUAL` | The "not yet" matters exactly while locked; after unlock it must vanish so earned value owns the surface |
| Locked previews | `SECONDARY` | Honest teasers of depth for free users; subordinate so they read as invitation, never as withheld ransom |

**Counter Hypothesis** — the alternative was a dashboard of metric tiles (averages, counts, streaks as competing tiles). It loses because tiles flatten earned narrative into interchangeable numbers and let the upsell tile shout as loud as the reward; letters must win as a sequence the user earned, with depth disclosed progressively.

| | |
|---|---|
| Counter hypothesis | Metric-tile dashboard: averages and counts as competing tiles |
| Why it loses | Flattens earned narrative into numbers; lets upsell tiles match the reward's weight |
| Chosen anchor | Letter shelf |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 14 distinct-day entries When Insights opens Then the first earned letter is on the shelf with its dominant-mood line
2. Given fewer than 14 days When Insights opens Then the countdown vessel shows exact progress with a logging CTA
3. Given a free user taps a locked correlation preview When confirmed Then the paywall opens as a value comparison, not an ambush
4. Given an engine failure When Insights opens Then the last shelf persists with an inline retry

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
