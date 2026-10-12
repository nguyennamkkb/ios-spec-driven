# Feature Screen — FS-014 Stats Dashboard

> **Per-screen build contract (Step 4).** Verdict-first dashboard for the Stats tab: headline direction first, chart teasers as evidence below.

---

## §1. Identity + Trace

- **ID**: `FS-014`
- **PRD feature group**: G3 Charts and Insights
- **Trace**: `UC-008` (weekly and monthly line-bar review) + `UC-035` (local-model analysis entry) **+ `EI-004`** (insight cards read verdict-first: headline verdict, evidence below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-014`
- **Necessity**: `persistent-state` — the Stats tab is the durable assessment context users return to across launches; its verdict plus teasers persist as one stable place that answers which direction the week is heading, which only a long-lived screen can carry.

---

## §2. Entry / Exit

- **Entry points**: Stats tab in the 4-tab bar (Today, Stats, Calendar, More with center check-in control, per PRD §7.2); return from any child detail screen (`FS-015` through `FS-022`) via back navigation that restores the dashboard scroll position; deep-link from the streak-at-risk evening reminder that lands on the verdict hero.
- **Exit targets**: `FS-015` on weekly teaser tap; `FS-016` on monthly teaser tap; `FS-017` on yearly teaser tap; `FS-018` on Year in Pixels teaser tap; `FS-019` on Mood Count teaser tap; `FS-020` on activity teaser tap; `FS-022` on weekly insight card tap; center check-in control stays reachable throughout.
- **Back behavior**: Tab root — the dashboard is the root of the Stats stack, so back from here never leaves the tab; the previously selected tab is restored only through the tab bar itself.

---

## §3. Sections + Components

1. **Verdict hero** — headline direction line (best day plus week average trend) with the on-device analysis entry control beneath it, grouped because both answer the verdict question before any evidence shows.
   - touch target: smallest tappable element is the analysis entry pill at 48pt height.
   - safe-area notes: pinned below the navigation bar, clear of the Dynamic Island in portrait; in landscape the verdict stays leading while evidence flows beside it.
2. **Chart teaser stack** — weekly, monthly, and yearly teasers in fixed order, each showing a miniature chart plus a range label, grouped because they are parallel doors into the same time-scale evidence.
   - touch target: smallest tappable element is a teaser row at 48pt height.
   - safe-area notes: full width inside screen margins; rows never slide under the tab bar; landscape keeps each teaser tappable without horizontal clipping.
3. **Insight card list** — weekly insight card plus activity correlation teaser, grouped because both translate charts into plain-language takeaways; references `COMP / InsightCard` and `COMP / SparkTile`.
   - touch target: smallest tappable element is an insight card at 48pt height.
   - safe-area notes: final card keeps clearance above the tab bar and home indicator; content scrolls vertically while the tab bar stays fixed.

---

## §4. Fields (typed)

n/a — this screen carries no typed inputs. Range paging and analysis triggering live on the child detail screens; the dashboard itself only navigates, so there is nothing to type, validate, or reject here.

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| n/a (navigation-only dashboard) | n/a | n/a | n/a | n/a |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Open weekly chart detail | `F-063` | Tap weekly teaser | Teaser rendered with cached week aggregates | Inline loading shimmer inside the teaser row | Weekly chart detail opens at the current week [Transition §4.2 Ease] + [Haptic §3.1 Light] | chart-aggregate-failed → inline retry control inside the teaser row |
| Open activity correlation teaser | `F-017` | Tap activity teaser | At least one logged activity exists in the current month | Inline loading shimmer inside the teaser row | Activity count screen opens with the top activity preselected [Haptic §3.1 Light] | activity-data-missing → teaser stays on empty copy, no navigation occurs |

---

## §6. Screen States

- **loading**: Skeleton blocks over the verdict hero plus teaser rows while week aggregates compute.
- **content**: Verdict headline plus at least one teaser rendering cached or fresh data.
- **empty**: No entries logged yet — verdict card shows the first-run copy with a Log now control that starts check-in.
- **error**: Aggregation failed with a retry control that recomputes from the on-device store.
- **offline**: Cached verdict plus cached teasers with a persistent [Banner §2.5] stating saved charts are shown; all charts are local-only so nothing is blocked.
- **permission-denied**: N/A with reason — no system permission gates this screen; HealthKit and notification states surface on their own settings screens.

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
| chart-aggregate-failed | "Charts could not be computed." | Retry recomputes from the on-device store; cached values stay visible until it succeeds. |
| activity-data-missing | "Log an activity to see this teaser." | Redirect into check-in context tagging; teaser remains in empty copy otherwise. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Verdict headline (best day + week direction) | `IMMEDIATE` | Answers the screen's central question — which direction is my week heading — for every user including those with too few entries for deeper charts. |
| Chart teaser stack | `CONTEXTUAL` | Gives time-scale doors only after the verdict lands, keeping evidence one tap away without competing with the headline. |
| Analysis entry control | `PROGRESSIVE` | Serves users who want a plain-language summary once enough entries exist; hidden behind the verdict for first-run users. |
| Insight card list | `SECONDARY` | Translates charts for engaged readers; valuable on return visits, not needed for the first glance. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the on-device analysis summary control as the hero, leading with generated prose. |
| Why it loses | First-run and low-entry users get no summary at all, so the hero would be hollow for the exact users retention depends on; a computed verdict headline answers for everyone from the first week. |
| Chosen anchor | Verdict headline (best day + week direction). |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given a week with 4 logged days When the dashboard appears Then the verdict headline names the best day and the week direction.
2. Given the weekly teaser is visible When the user taps it Then the weekly chart detail opens at the current week.
3. Given the device is offline When the dashboard appears Then cached verdict and teasers render with a banner stating saved charts are shown.
4. Given zero logged entries When the dashboard appears Then the empty copy with a Log now control replaces the verdict.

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
