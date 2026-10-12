# Feature Screen — FS-037 Quote Card Detail

## §1. Identity + Trace

- **ID**: `FS-037`
- **PRD feature group**: G9 Motivation System
- **Trace**: `UC-029`, `UC-030` (Product Truth source, PRD §5) + `EI-008` (perceptual rationale: object reading is headline-first — the quote card dominates, response and keep-share follow, inherited from Design Direction §2 EI Annex)
- **Status**: Draft
- **WF back-fill** (Stage 5): `WF-037`
- **Necessity**: `distinct-object`

## §2. Entry / Exit

- **Entry points**: From Home through the daily quote card navigation link with date param; from Quote Library through the saved quote navigation link with quote identifier param. Top-level access follows PRD §7.2: the tab bar carries 4 tabs (Today, Stats, Calendar, More) plus the center check-in button, and this screen introduces no alternative navigation model.
- **Exit targets**: Back navigation returns to Home or Quote Library depending on origin.
- **Back behavior**: System back returns to the originating screen; save state persists immediately so exit never loses the favorite mark.

## §3. Sections + Components

1. **Quote card section** — full quote text with author line on a quote card referencing COMP / VerdictCard single-level grammar, grouped as the readable object itself.
   - touch target: exception — quote text is read-only with no target; the adjacent save control at 44pt minimum is the section minimum.
   - safe-area notes: card pins below the notch and Dynamic Island; long quotes scroll within safe bounds at 390pt width.
2. **Reflection section** — the day's reflection prompt with a short answer row, grouped as the optional response the quote invites.
   - touch target: answer row at 44pt height minimum; prompt text itself carries no target.
   - safe-area notes: answer row stays above the keyboard and clear of the home indicator.
3. **Keep-share section** — save control plus share control referencing COMP / CTAPill, grouped last as the keep-or-spread moves.
   - touch target: save control and share control at 44pt minimum each.
   - safe-area notes: section sits clear of the home indicator; landscape keeps both controls tappable.

## §4. Fields (typed)

| Field | Type | Required? | Validation | Error key |
|-------|------|-----------|------------|-----------|
| reflection_answer | string | no — reflection is an optional response to the prompt | At most 280 characters after trimming when present | err_reflection_long |

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| View daily quote | `F-050` | Screen appears with date or quote identifier | Always enabled; read path with no guard | Quote card shows skeleton placeholders | Full quote with author renders | quote-load-failed → §7 row 1 |
| Save quote | `F-051` | Tap save control | Enabled when the quote finished loading and is not yet saved | Save control shows progress inline [Progress Inline §2.7] | Control flips to saved state plus [Toast §2.1] and [Haptic §3.4 Success] | quote-save-failed → §7 row 2 |
| Share quote | `F-051` | Tap share control | Enabled when the quote finished loading | Share control shows progress inline | System share surface opens with the quote image | quote-share-failed → §7 row 3 |
| Save reflection answer | `F-053` | Commit the answer row | Answer present and within 280 characters | Answer persisting inline | Answer stored with the day; row shows saved state plus [Toast §2.1] | reflection-save-failed → §7 row 4; err_reflection_long → §7 row 5 |

## §6. Screen States

- **loading**: Skeleton over the quote card while the daily or saved quote loads from the local bundle.
- **content**: Full quote card plus reflection prompt plus keep-share controls.
- **empty**: N/A with reason — the 300-item local bundle always yields a quote for the date, so a no-quote layout cannot occur.
- **error**: Quote record unreadable → error card with Retry that re-runs the quote load.
- **offline**: N/A with reason — quotes come from the on-device bundle with no network dependency.
- **permission-denied**: N/A with reason — reading, saving, and sharing a quote image requests no system permission.

### §6.1 WF State Crosswalk

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| quote-load-failed | Quoted copy: "Quote unavailable — try again." | Retry re-runs the quote load [Recovery §5.2 Retry button]; cancel returns to the originating screen |
| quote-save-failed | Quoted copy: "Quote not saved — try again." | Retry re-attempts the save; cancel leaves the quote unsaved with no side effect |
| quote-share-failed | Quoted copy: "Share image not ready — try again." | Retry re-renders the quote image; cancel stays on the detail with data unchanged |
| reflection-save-failed | Quoted copy: "Reflection not saved — try again." | Retry re-attempts the save; the typed answer is kept in the row |
| err_reflection_long | Quoted copy: "Reflection is too long — 280 characters max." | Stay on the row for trimming; nothing is discarded |

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Quote card section | `IMMEDIATE` | Answers the screen's central question — today's words — as the readable object itself |
| Keep-share section | `CONTEXTUAL` | Offers saving and spreading once the quote has been read |
| Reflection section | `SECONDARY` | Invites an optional response only after the quote lands |

**Counter Hypothesis** — the alternative attention anchor this screen actually considered, and why the chosen one wins.

| | |
|---|---|
| Counter Hypothesis | Anchor on the keep-share section — lead with large save and share controls to maximize library growth and virality |
| Why it loses | A controls-first layout asks users to act before reading; quotes earn saves through resonance, so the words must win first glance and the controls follow |
| Chosen anchor | Quote card section |

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given today's date When the detail opens from Home Then it shows today's bundled quote with its author line.
2. Given an unsaved quote When the user taps save Then the control flips to saved and the library gains one entry.
3. Given a saved quote When the user taps share Then the system share surface opens with the rendered quote image.
4. Given an unreadable quote record When the screen loads Then the error card appears with a Retry control.
5. Given a reflection answer within 280 characters When committed Then the answer stores with the day and the row shows saved state.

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
