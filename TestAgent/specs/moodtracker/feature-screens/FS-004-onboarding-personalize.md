# Feature Screen — FS-004 Onboarding Personalize

> Per-screen build contract (Step 4). Produced from approved PRD + Design Direction, BEFORE function derivation. One file per screen under `feature-screens/`. Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-004`
- **PRD feature group**: G10 Onboarding Premium
- **Trace**: `UC-031` (Product Truth source, PRD §5) + `EI-008` (perceptual rationale, inherited from Stage 3 Design Direction §2 EI Annex: object reading is headline-first — personalize headline first, option rows below)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-004`
- **Necessity**: `focus-task`
- **PRD §8 position**: Row 4, Onboarding Personalize, reminder times plus first mood pick, follows Permissions.

---

## §2. Entry / Exit

- **Entry points**: Single path — arrival from `FS-003` through the Continue control, carrying recorded grant flags. No tab entry and no deep-link entry; personalization happens once inside first-run onboarding.
- **Exit targets**: Finish control completes onboarding and lands on `FS-005` Home Today with the tab structure activated; chosen reminder times schedule local notifications and the starter mood seeds the first check-in draft.
- **Back behavior**: Returns to `FS-003`; entered times and the starter mood selection are preserved across the round trip.
- **Navigation model**: Follows PRD §7.2. This file adds no navigation model: the 4-tab structure (Today, Stats, Calendar, More) with the center check-in control activates on arrival at `FS-005`, never inside onboarding.

---

## §3. Sections + Components

1. **Reminder times zone** — Morning and evening time rows with inline time wheels, referencing `COMP / SparkTile` pairing of label plus value.
   - touch target: each time row is a 52pt tappable area; wheel items each meet 44pt row height.
   - safe-area notes: top-anchored below the notch and Dynamic Island; wheels expand downward without crossing the home-indicator zone; landscape keeps both rows visible.
2. **Starter mood zone** — Four mood options (Great, Good, Low, Down) as selectable chips referencing `COMP / MoodChip`, preselected to no default so the choice is deliberate.
   - touch target: each mood chip padded to 48pt; inter-chip gaps prevent mistaps.
   - safe-area notes: centered band clear of notch and home indicator; wraps to two rows at narrow widths without overflow; landscape keeps all four reachable.
3. **Finish controls zone** — Finish control referencing `COMP / CTAPill` plus a secondary "skip for now" link that finishes with defaults.
   - touch target: Finish control at 52pt height inside the thumb zone; secondary link padded to a 44pt row.
   - safe-area notes: pinned above the bottom safe-area inset so the home indicator never covers Finish; landscape keeps both controls reachable.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| morning_reminder | time (HH:MM local) | no — defaults to 08:00 when unset | Valid 24h time; must differ from evening_reminder by at least one hour | reminder_clash |
| evening_reminder | time (HH:MM local) | no — defaults to 20:00 when unset | Valid 24h time; must differ from morning_reminder by at least one hour | reminder_clash |

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Finish personalization | `F-056` | Tap on the Finish control (or the skip-for-now link, which submits defaults) | Always (defaults cover unset fields; starter mood may remain unpicked, which simply skips draft seeding) | Preferences saving; control shows waiting state | Arrival at `FS-005` with reminders scheduled and starter draft seeded when a mood was picked, confirmed with [Toast §2.1] | `prefs_save_failed` → inline message + retry (see §7) |

---

## §6. Screen States

- **loading**: Preferences saving — Finish control shows a waiting state while reminder times persist.
- **content**: Reminder rows plus starter mood chips plus finish controls, with entered values reflected.
- **empty**: N/A — defaults prefill every row, so no empty collection exists.
- **error**: Preferences save failure — inline message plus retry on the Finish control (see §7).
- **offline**: N/A — preferences and reminders are local-only per PRD §7.6; identical behavior offline.
- **permission-denied**: N/A — notification grants were decided on `FS-003`; unset times here simply leave reminders unscheduled.

### §6.1 WF State Crosswalk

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
| `prefs_save_failed` | "Your preferences could not save. Try again." | Retry on the Finish control re-attempts the save; values stay on screen so nothing is lost. |
| `reminder_clash` | "Pick reminder times at least an hour apart." | Inline field message; the offending row stays focused until times differ. |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Starter mood options | `IMMEDIATE` | Answers the screen's central question — the first personal verdict — and delivers the first value moment by seeding a draft. |
| Reminder time rows | `CONTEXTUAL` | Scheduling matters only after the user has made the screen personal; administration follows identity. |
| Finish control | `PROGRESSIVE` | The exit that completes onboarding; shown as the next step once choices are visible. |
| Skip-for-now link | `SECONDARY` | Defaults path for users who want value first; quiet by design. |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Reminder-first anchor: time pickers dominating as the headline, mood pick as a small extra. |
| Why it loses | Time pickers feel administrative and delay the first emotional payoff; onboarding completion data favors a value moment (the mood pick) over configuration, and reminders can be edited later in settings. |
| Chosen anchor | Starter mood options |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given arrival from `FS-003` When the screen renders Then morning and evening rows show default times and four unpicked mood chips are visible.
2. Given a starter mood picked When Finish is tapped Then arrival lands on `FS-005` with reminders scheduled and a seeded draft for the picked mood.
3. Given clashing reminder times When Finish is tapped Then the `reminder_clash` message appears and onboarding does not complete.
4. Given the skip-for-now link tapped When it activates Then arrival lands on `FS-005` with default times and no seeded draft.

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
