# Feature Screen — FS-022 Weekly Report

> **Per-screen build contract (Step 4).** Monday summary with best day and top driver: the week's story in one verdict-first card set.

---

## §1. Identity + Trace

- **ID**: `FS-022`
- **PRD feature group**: G3 Charts and Insights
- **Trace**: `UC-012` (weekly insight generated on-device every Monday when 4 or more entries exist) **+ `EI-004`** (insight cards read verdict-first: headline verdict, evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-022`
- **Necessity**: `distinct-goal` — absorbing the week's story is its own goal with its own cadence and threshold; it is neither browsing a chart nor ranking drivers.

---

## §2. Entry / Exit

- **Entry points**: Weekly insight card on the Stats dashboard (`FS-014`); Monday-morning reminder that lands directly on this week's report; history entry inside the reports list when a past week's story is reopened.
- **Exit targets**: Back to the origin screen; best-day link opens the weekly chart (`FS-015`) at the reported week; driver link opens the correlation insight (`FS-021`); center check-in control stays reachable through the tab bar.
- **Back behavior**: Back returns to the origin screen with the reported week retained, so reopening shows the same story.

---

## §3. Sections + Components

1. **Report verdict card** — week headline with best day and average direction, grouped alone because it is the story's one-line moral; references `COMP / InsightCard`.
   - touch target: smallest tappable element is the best-day link inside the card at 44pt.
   - safe-area notes: card sits below the navigation bar clear of the Dynamic Island; landscape keeps the headline leading.
2. **Best-day evidence** — the best day's entries summary with its mood values, grouped because it proves the headline with the week's own data; references `COMP / VerdictCard`.
   - touch target: smallest tappable element is the open-week control at 48pt height.
   - safe-area notes: section scrolls inside margins; values reflow under larger text sizes without truncation.
3. **Top-driver evidence** — the week's top driver with its delta note plus a link to the full ranking, grouped because the driver explains the headline; references `COMP / SparkTile`.
   - touch target: smallest tappable element is the driver link at 44pt.
   - safe-area notes: section clears the tab bar and home indicator; landscape keeps the driver note beside its link without clipping.

---

## §4. Fields (typed)

n/a — the report is generated output gated by the 4-entry threshold; readers change nothing here, so no field, validation, or error key exists.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a (generated report is read-only) | n/a | n/a | n/a | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| View weekly insight report | `F-019` | Screen appears or retry control tapped | On-device store reachable | Report-area loading shimmer | Verdict plus both evidence sections render for the reported week [Haptic §3.1 Light] | report-compute-failed → inline retry control over the report area |
| Open best-day week evidence | `F-019` | Tap the best-day link | The reported week is still in stored history | No loading state; chart opens from cache | Weekly chart opens at the reported week [Transition §4.2 Ease] | report-week-missing → link shows the archive note instead of navigating |

---

## §6. Screen States

- **loading**: Report-area shimmer while the week's story computes.
- **content**: Verdict plus best-day and driver evidence for a week meeting the entry threshold.
- **empty**: Fewer than 4 entries in the week — report area shows the below-threshold copy with a Log now control; distinct from a failed computation.
- **error**: Generation failed with a retry control scoped to the report area.
- **offline**: Cached report renders with a [Banner §2.5] noting saved data is shown; reports are local-only so nothing is blocked.
- **permission-denied**: N/A with reason — report review needs no system permission.

## §6.1 WF State Crosswalk

> WF (Stage 5) uses 7 terms against this section's 6. Same bridge as `Wireframes.md` §2 State Crosswalk — one mapping, stated twice.

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| report-compute-failed | "This week's story could not be written." | Retry regenerates from the on-device store; the reported week stays selected. |
| report-week-missing | "That week has aged out of history." | Link keeps the archive note; redirect into the current week's chart instead. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Report verdict card | `IMMEDIATE` | Answers the screen's central question — what was the story of my week — in one headline. |
| Best-day evidence | `CONTEXTUAL` | Proves the headline with the week's own best day once the story has landed. |
| Top-driver evidence | `CONTEXTUAL` | Explains the headline with the week's top driver alongside the best day. |
| Method caption (Monday cadence + threshold note) | `RARE` | Serves trust for first-time readers; returning readers need only the story. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the two evidence sections side by side as the hero, leading with proof. |
| Why it loses | Proof before the claim reads as homework — users must assemble the story themselves every Monday; the verdict-first card delivers the takeaway and lets evidence serve confirmation. |
| Chosen anchor | Report verdict card. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a week with 5 entries peaking on Friday When the report opens Then the verdict names Friday as best day with the week's direction.
2. Given the best-day link When the user taps it Then the weekly chart opens at the reported week.
3. Given a week with 2 entries When the report opens Then the below-threshold copy with a Log now control replaces the story.
4. Given the device is offline When a cached report opens Then the cached story renders with a banner noting saved data is shown.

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
- [x] **[REQUIRED]** No screen inflation: this `FS-XXX` marks a change of context — Modal / Bottom Sheet / Accordion / Dialog / Tooltip and Error/Empty/Loading states are UI States of the parent screen, never a separate FS (§10)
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
