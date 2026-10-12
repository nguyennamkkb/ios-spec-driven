# Feature Screen — FS-018 Year in Pixels

> **Per-screen build contract (Step 4).** 365-day pixel grid in twelve columns with tap-to-highlight per mood: the whole year as one shareable picture.

---

## §1. Identity + Trace

- **ID**: `FS-018`
- **PRD feature group**: G3 Charts and Insights
- **Trace**: `UC-009` (Year in Pixels grid with tap-to-highlight and shareable render) **+ `EI-008`** (object reading is headline-first: the year verdict line dominates, the 365-cell grid is the evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-018`
- **Necessity**: `distinct-object` — the 365-cell grid is its own dense visual object with column navigation and mood highlighting; no line chart context can host its browsing pattern.

---

## §2. Entry / Exit

- **Entry points**: Year in Pixels teaser on the Stats dashboard (`FS-014`); pixels entry control on the yearly trend screen (`FS-017`); deep-link from the monthly insight report's year-context link when the full-year picture is the evidence.
- **Exit targets**: Back to the origin screen with highlight state retained; tap on a logged pixel opens that day's entries through the calendar day detail (`FS-024`); share control opens the system share flow for the rendered image.
- **Back behavior**: Back returns to the origin screen and keeps the selected highlight mood, so reopening shows the same filtered grid.

---

## §3. Sections + Components

1. **Year header** — year label with days-logged caption and the share control, grouped because completeness and sharing both describe the grid as a whole; references `COMP / AppToast` for the share confirmation.
   - touch target: smallest tappable element is the share control at 44pt.
   - safe-area notes: header clears the Dynamic Island in portrait; landscape keeps the share control clear of the side edge.
2. **Pixel grid** — twelve month columns of day cells with per-mood highlight, grouped alone because the grid is the densest surface in the product; references `COMP / MoodGrid`.
   - touch target: pixel cells are display-only below the touch floor (exception: 365 cells cannot each meet the floor, so taps land on month-column headers sized at 44pt and on the mood highlight chips at 44pt).
   - safe-area notes: grid scrolls vertically inside margins and clears the tab bar; landscape keeps all twelve columns reachable without clipping.
3. **Mood highlight row** — four mood chips that filter the grid glow per mood, grouped because they act as one filter control; references `COMP / MoodChip`.
   - touch target: smallest tappable element is a mood chip at 44pt.
   - safe-area notes: row docks above the tab bar clear of the home indicator; chips wrap under larger text sizes without truncation.

---

## §4. Fields (typed)

n/a — mood highlight and column position are transient selection state, not typed input; this screen validates nothing and stores no field values.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a (highlight is selection state) | n/a | n/a | n/a | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Highlight grid by mood | `F-013` | Tap a mood chip | Grid for the selected year is rendered | No loading state; highlight applies in place | Matching pixels glow while others dim [Haptic §3.1 Light] | pixels-render-failed → highlight clears with a retry control |
| Change grid year | `F-013` | Tap the year stepper | A further year exists within stored history | Inline grid loading shimmer | Grid re-renders for the new year keeping the active highlight [Transition §4.3 Fade] | pixels-render-failed → inline retry control over the grid |
| Share year image | `F-042` | Tap the share control in the year header | Grid for the selected year is rendered | 1080x1080 image rendering | System share surface opens with the year image plus [Toast §2.1] | `share_failed` → inline message + retry (see §7) |

---

## §6. Screen States

- **loading**: Grid-area shimmer while the year's day averages compute.
- **content**: Full 365-cell grid with month columns, including partially logged years where unlogged cells stay neutral.
- **empty**: Year with zero entries — grid area shows the empty copy with a Log now control.
- **error**: Render failed with a retry control scoped to the grid area.
- **offline**: Cached grid renders with a [Banner §2.5] noting saved data is shown; pixel data is local-only so nothing is blocked.
- **permission-denied**: N/A with reason — the pixel grid needs no system permission.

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
| pixels-render-failed | "The year grid could not be drawn." | Retry recomputes the grid; the active highlight mood is kept so no selection is lost. |
| `share_failed` | "Share image not ready — try again." | Retry re-renders the year image; cancel stays on the grid with data unchanged. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Pixel grid | `IMMEDIATE` | Answers the screen's central question — what did my whole year look like — as one picture. |
| Mood highlight row | `CONTEXTUAL` | Lets users isolate one mood's footprint once the full picture has landed. |
| Year header with share control | `SECONDARY` | Frames the grid and offers the image export; the grid already answers without it. |
| Days-logged caption | `RARE` | Serves completeness checking for sparse years; hidden in emphasis for dense years. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the mood highlight chips as the hero, leading with per-mood filtering. |
| Why it loses | Leading with filters asks users to choose before they have seen anything; the unfiltered full-year picture earns the highlight interaction, not the reverse. |
| Chosen anchor | Pixel grid. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a year with entries on 200 days When the screen appears Then 200 cells show their day moods and the rest stay neutral.
2. Given a mood chip When the user taps it Then matching pixels glow while all other cells dim.
3. Given the year stepper points at a logged year When the user taps it Then the grid re-renders keeping the active highlight.
4. Given a logged pixel When the user taps its column header day Then that day's entries open.
5. Given the device is offline When a cached year opens Then the cached grid renders with a banner noting saved data is shown.
6. Given the share control When tapped on a rendered year Then the system share surface opens with the 1080x1080 year image.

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
