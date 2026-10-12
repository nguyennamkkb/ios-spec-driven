# Feature Screen — FS-020 Monthly Activity Count

> **Per-screen build contract (Step 4).** Per-activity bars with searchable activity picker: test whether walks lift the mood.

---

## §1. Identity + Trace

- **ID**: `FS-020`
- **PRD feature group**: G3 Charts and Insights
- **Trace**: `UC-011` (Monthly Activity Count bars with picker and top-3 callout) **+ `EI-004`** (insight cards read verdict-first: headline verdict, evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-020`
- **Necessity**: `distinct-object` — the activity count is its own countable object with a searchable picker plus bars; that picker-plus-bars pairing fits no chart screen.

---

## §2. Entry / Exit

- **Entry points**: Activity teaser on the Stats dashboard (`FS-014`); driver link inside the correlation insight (`FS-021`) that names this screen's bars as evidence; deep-link from the weekly insight report's driver section.
- **Exit targets**: Back to the origin screen; tap on a top-3 driver opens the correlation insight (`FS-021`); center check-in control stays reachable through the tab bar.
- **Back behavior**: Back returns to the origin screen keeping the selected activity, so reopening shows the same bars.

---

## §3. Sections + Components

1. **Activity picker** — searchable list of logged activities with the selected activity marked, grouped because search and selection act as one control; references `COMP / MoodChip`.
   - touch target: smallest tappable element is an activity row at 44pt height.
   - safe-area notes: picker sits below the navigation bar clear of the Dynamic Island; results scroll inside margins without side clipping.
2. **Activity bars** — per-activity count bars with count labels for the selected scope, grouped alone so bar lengths stay comparable; references `COMP / ActivityBars`.
   - touch target: smallest tappable element is a bar row at 44pt height.
   - safe-area notes: bars keep full width at narrow sizes and stretch in landscape; labels never clip at the trailing edge.
3. **Top-3 callout** — three driver rows computed on-device with delta notes, grouped because the three rows share one ranking; references `COMP / InsightCard`.
   - touch target: smallest tappable element is a driver row at 46pt height.
   - safe-area notes: callout clears the tab bar and home indicator; rows reflow under larger text sizes without truncation.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| selected-activity-id | string (activity identifier) | No — defaults to the most-logged activity of the month | Must match a logged activity of the current month; unknown values fall back to the default | activity-unknown |
| activity-search-query | string | No — empty means unfiltered picker | Trimmed to 40 characters; longer input is truncated, never rejected | n/a (truncation, no error) |

Both fields are picker state: the query narrows the list, the identifier drives the bars and the callout.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Review activity correlation | `F-016` | Screen appears or retry control tapped | On-device store reachable | Bars-area loading shimmer | Bars plus top-3 callout render current counts [Haptic §3.1 Light] | activity-compute-failed → inline retry control over the bars |
| Select activity for correlation | `F-017` | Tap an activity row or submit the search query | Picker list is loaded | No loading state; selection applies in place | Bars re-render for the chosen activity and the picker marks it [Toast §2.1] + [Haptic §3.0 Selection] | activity-unknown → picker falls back to the default activity with a notice |

---

## §6. Screen States

- **loading**: Bars-area shimmer plus placeholder picker rows while activity aggregates compute.
- **content**: Bars with count labels plus top-3 callout for the selected activity scope.
- **empty**: No logged activities this month — bars area shows the empty copy with a control that starts check-in context tagging.
- **error**: Computation failed with a retry control scoped to the bars area.
- **offline**: Cached bars render with a [Banner §2.5] noting saved data is shown; activity data is local-only so selection keeps working.
- **permission-denied**: N/A with reason — activity review needs no system permission.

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
| activity-compute-failed | "Activity counts could not be computed." | Retry recomputes from the on-device store; the selected activity is kept. |
| activity-unknown | "That activity is not logged this month." | Picker falls back to the default activity and shows a notice; no navigation occurs. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Activity bars | `IMMEDIATE` | Answers the screen's central question — which activities show up the most — in comparable lengths. |
| Top-3 callout | `CONTEXTUAL` | Turns counts into candidate drivers once the bars have landed. |
| Activity picker | `SECONDARY` | Serves users who want a different activity than the default; the default already answers on first view. |
| Search field inside picker | `PROGRESSIVE` | Helps only users with long activity lists narrow down; hidden in emphasis for short lists. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the activity picker as the hero, leading with choice. |
| Why it loses | Leading with choice asks users to decide before they have seen any evidence; the default bars earn the picker interaction by showing that activities differ at all. |
| Chosen anchor | Activity bars. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given Walk logged 9 times and Yoga 4 times this month When the screen appears Then two bars render labeled 9 and 4 with the top-3 callout listing Walk first.
2. Given the picker is loaded When the user searches and taps Yoga Then the bars re-render for Yoga and the picker marks it selected.
3. Given a month with no logged activities When the screen appears Then the empty copy with a tagging control replaces the bars.
4. Given an unknown activity identifier When selection is attempted Then the picker falls back to the default activity with a notice.
5. Given the device is offline When cached activities open Then the cached bars render with a banner noting saved data is shown.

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
