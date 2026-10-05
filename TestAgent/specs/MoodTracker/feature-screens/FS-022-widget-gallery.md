# Feature Screen — `FS-022` Widget Gallery

> **Per-screen build contract (Step 4).** Says *what goes where + how it behaves* — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-022`
- **PRD feature group**: Engagement and Habit
- **Trace**: `UC-021` (Product Truth source, PRD §5) **+ `EI-007`** (the habit visible on the home screen — quiet glanceable state, never a demand) + `WF-022` (back-filled Step 6 post Gate).
- **Necessity**: `distinct-goal` — home-screen presence goal, distinct from in-app habit tracking
- **Status**: Draft

---

## §2. Entry / Exit

- **Entry points**: Settings row from `FS-024`; post-streak-milestone suggestion link from `FS-021`.
- **Exit targets**: System widget sheet opens via the Add control (leaves the app); Preview taps open `FS-002`.
- **Back behavior**: Standard push-pop; returning from the system sheet refreshes installed-status rows.

---

## §3. Sections + Components

1. **Widget previews** — small/medium rows showing today-state and streak widgets with installed badges.
   - touch target: Add buttons 44pt; preview tap 56pt row opens FS-002.
   - safe-area notes: previews keep side insets; badges never clip at the trailing edge.
2. **Setup guide** — 3 numbered steps (long-press home, tap plus, pick MoodTracker) with a system deep link.
   - touch target: deep-link row 52pt height.
   - safe-area notes: steps wrap fully; link clears the home indicator zone.
3. **Widget behavior note** — refresh cadence, lock-screen variant availability, and privacy line (today glyph only, no note text).
   - touch target: note static.
   - safe-area notes: note sits above tab clearance; readable at large text sizes.

---

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| chosen_kind | enum today/streak | no — defaults today | must be a known kind | err_kind_unknown |
| chosen_size | enum small/medium/lock | no — defaults small | must be a known size | err_kind_unknown |

---

## §5. Actions

| Action | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|---------|-------------------|---------|---------|-----------------|
| Add widget `F-072` | tap Add | always | handoff to system sheet | iOS widget sheet opens | sheet_blocked → manual steps highlighted |
| Preview today `F-073` | tap preview row | always | instant | FS-002 opens | none |
| Open system guide `F-074` | tap deep link | always | instant | iOS widget help opens | none |

---

## §6. Screen States

- **loading**: N/A — previews render from bundled mock data plus live today state.
- **content**: Previews with installed badges, guide steps, behavior note.
- **empty**: N/A — guide content is static.
- **error**: Timeline-refresh failure shows the stale badge with a refresh control.
- **offline**: Fully usable — gallery and guide are local; widget data comes from the local store.
- **permission-denied**: N/A with reason — widgets need no permission.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|------------|--------------|--------------------------------------|
| sheet_blocked | UI copy: "The system sheet did not open — follow the 3 steps below." | manual guide highlighted |
| kind_unknown | No message — unknown kind ignored | fallback to today/small |
| refresh_stale | UI copy: "Widget preview is stale — refresh." | refresh reloads timeline data |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Widget previews | `IMMEDIATE` | Answers the screen's central question: what will live on my home screen. |
| Add controls | `CONTEXTUAL` | The install act beside each preview. |
| Setup guide | `CONTEXTUAL` | Steps for users the system sheet confuses. |
| Behavior note | `SECONDARY` | Cadence and privacy detail. |

**Counter Hypothesis**

| | |
|---|---|
| Counter hypothesis | Put note text on the widget so the home screen feels alive. |
| Why it loses | Journal text on a glanceable surface leaks private content to shoulder-surfers and the lock screen; glyph-plus-count is the privacy-respecting maximum. |
| Chosen anchor | Quiet glyph/count previews with an explicit privacy line. |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given no widget installed When FS-022 opens Then both previews show Not-installed badges with Add controls.
2. Given Add tapped When the system sheet opens Then return refreshes the installed badge.
3. Given lock-screen size chosen When the preview renders Then no note text appears in the preview.

---

## §10. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

- [ ] **[REQUIRED]** §1 trace complete (UC trace recorded; `WF-XXX`/`FR-XXX` links attach at their stages); conflicts resolve toward UC (§10)
- [ ] **[REQUIRED]** Stage-3 handoff honored: §1 cites ≥1 `EI-XXX`, and every decision Stage 3 fixes for this screen (signature elements, persistent zones, RTL mirroring, `COMP /` component names) is **referenced, never restated** — no Stage-3 token, number or ratio is duplicated here (§10)
- [ ] **[REQUIRED]** No silent override of PRD §7: if this screen needs a navigation/architecture model different from PRD §7.2, a `PDR-` entry is recorded and the PRD is updated first — never applied in this file (§10)
- [ ] **[REQUIRED]** Every field typed + optional + validation + error key (no guessing left) (§10)
- [ ] **[REQUIRED]** Every action has enabled-condition + loading/success/failure (no FR links yet) (§10)
- [ ] **[REQUIRED]** Every §5 action cites exactly one `F-XXX` from the frozen function map — no action without a function (§10)
- [ ] **[REQUIRED]** All 6 screen states covered or N/A with reason (§10)
- [ ] **[REQUIRED]** Every function failure mapped to message + recovery (§10)
- [ ] **[REQUIRED]** §8 visibility classified per element, **at most one `IMMEDIATE`** (nothing permanently visible by default) (§10)
- [ ] **[REQUIRED]** §8 records a **Counter Hypothesis** with the anchor it rejects and why — `N/A` only for a Commodity screen, and only with the reason (§10)
- [ ] **[REQUIRED]** The machine handoff gate ran clean: `python .agents/scripts/validate_handoff.py <spec-dir>` reports 0 failures, and the run is in `state.validator_runs` (§10)
- [ ] **[REQUIRED]** Mobile ergonomics: touch targets ≥44pt each; primary CTA inside the thumb zone; no overflow at 390pt width — these baseline numbers are owned by `skills/ios-project-docs/SKILL.md` QC, **not** by Stage 3; never re-attribute them to `Design_Direction.md` (§10)
- [ ] **[REQUIRED]** Every §3 section carries both `touch target` and `safe-area notes` (§10)
- [ ] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [ ] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [ ] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [ ] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [ ] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [ ] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [ ] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [ ] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [ ] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§10)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [ ] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
