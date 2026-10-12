# Feature Screen — FS-019 Mood Count Detail

> **Per-screen build contract (Step 4).** Per-mood counts with average chip and mood filter: quantify the month, then narrow the timeline to one mood.

---

## §1. Identity + Trace

- **ID**: `FS-019`
- **PRD feature group**: G3 Charts and Insights
- **Trace**: `UC-010` (Mood Count plus average with badge-tap timeline filter) **+ `EI-004`** (insight cards read verdict-first: headline verdict, evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-019`
- **Necessity**: `distinct-object` — the mood distribution is its own countable object with badges that double as timeline filters; that count-plus-filter pairing belongs nowhere else.

---

## §2. Entry / Exit

- **Entry points**: Mood Count teaser on the Stats dashboard (`FS-014`); count link inside the weekly insight report when the distribution is cited as evidence; deep-link from the monthly insight report's distribution section.
- **Exit targets**: Back to the origin screen; tap on an active mood badge opens the timeline filtered to that mood; clear control returns the badges to the unfiltered state without leaving.
- **Back behavior**: Back returns to the origin screen keeping the active badge filter, so reopening shows the same distribution emphasis.

---

## §3. Sections + Components

1. **Count verdict header** — total entries plus average mood chip, grouped because both quantify the same range in one line; references `COMP / VerdictCard`.
   - touch target: smallest tappable element is the average chip at 44pt.
   - safe-area notes: header sits below the navigation bar clear of the Dynamic Island; landscape keeps the chip beside the total without clipping.
2. **Distribution chart** — per-mood proportion ring with four count badges, grouped because the ring and badges show one distribution in two encodings; references `COMP / DonutCount`.
   - touch target: smallest tappable element is a mood badge at 44pt.
   - safe-area notes: badges wrap inside margins at narrow widths; the ring keeps clear of the side edges in landscape.
3. **Filtered timeline link** — result count line with an open control for the active badge, grouped because the count explains what the open control will show; references `COMP / CTAPill`.
   - touch target: smallest tappable element is the open control at 48pt height.
   - safe-area notes: section docks above the tab bar clear of the home indicator; text reflows under larger sizes without truncation.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| mood-filter | enum (Great / Good / Low / Down / none) | No — defaults to none meaning unfiltered distribution | Must be one of the four moods or none; unknown values reset to none | count-filter-invalid |

The filter is the only state this screen owns: badge taps set it, the clear control resets it to none, and the timeline link reads it.

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Review mood counts | `F-014` | Screen appears or retry control tapped | On-device store reachable | Chart-area loading shimmer | Ring, badges, and average chip render current counts [Haptic §3.1 Light] | count-compute-failed → inline retry control over the chart |
| Filter timeline by mood | `F-015` | Tap a mood badge | That mood has a nonzero count | No loading state; badge activates in place | Badge activates and the timeline link shows that mood's result count [Toast §2.1] + [Haptic §3.0 Selection] | count-compute-failed → badges stay inactive with a retry control |

---

## §6. Screen States

- **loading**: Chart-area shimmer plus placeholder badges while counts compute.
- **content**: Ring with four nonzero-or-zero badges plus average chip; zero-count badges render dimmed but visible.
- **empty**: No entries in range — chart area shows the empty copy with a Log now control; distinct from a valid distribution where one mood simply has zero.
- **error**: Computation failed with a retry control scoped to the chart area.
- **offline**: Cached counts render with a [Banner §2.5] noting saved data is shown; counts are local-only so filtering keeps working.
- **permission-denied**: N/A with reason — count review needs no system permission.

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
| count-compute-failed | "Counts could not be computed." | Retry recomputes from the on-device store; the active badge filter is kept so no selection is lost. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Distribution ring with counts | `IMMEDIATE` | Answers the screen's central question — how do my moods split — in one shape. |
| Average mood chip | `CONTEXTUAL` | Condenses the split into one comparable value once the distribution has landed. |
| Mood filter badges | `PROGRESSIVE` | Invite narrowing the timeline per mood after the split is understood. |
| Filtered timeline link | `SECONDARY` | Serves the follow-through into history for engaged users; the count already answers on first view. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the average mood chip as the hero, leading with one number. |
| Why it loses | One average erases the split this screen exists to quantify — equal parts Great and Down reads the same as all Good; the distribution keeps the truth the average hides. |
| Chosen anchor | Distribution ring with counts. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given 12 Great, 8 Good, 5 Low, and 3 Down entries When the screen appears Then the ring shows four badges with those counts plus an average chip.
2. Given a mood badge with a nonzero count When the user taps it Then the badge activates and the timeline link shows that mood's result count.
3. Given an active badge When the user taps the clear control Then the filter resets to none and all badges return to inactive.
4. Given zero entries in range When the screen appears Then the empty copy with a Log now control replaces the ring.
5. Given the device is offline When cached counts open Then the cached ring renders with a banner noting saved data is shown.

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
