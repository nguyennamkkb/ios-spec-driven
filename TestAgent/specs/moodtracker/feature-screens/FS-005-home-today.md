# Feature Screen — `FS-005` Home Today

> Per-screen build contract (Step 4). Says what goes where + how it behaves — never visual tokens.

---

## §1. Identity + Trace

- **ID**: `FS-005`
- **PRD feature group**: Logging Core
- **Trace**: `UC-001`, `UC-002`, `UC-003`, `UC-004` (the daily check-in with intensity, emotions, tags, optional note), `UC-006` (streak), `UC-017` (assistive-tech access to the core habit) **+ `EI-001`, `EI-002`, `EI-003`, `EI-006`** (single action dominates; intensity by gesture; haptic-final save; no typing demanded). `WF-XXX` / `FR-XXX` links attach at their stages, not here.
- **Wireframe**: `WF-005` (back-filled Stage 5 — two-phase trace phase 2; allocated in `wireframes/`)
- **Status**: Draft
- **Necessity**: `persistent-state` (the daily return surface: today's entry state persists and re-renders across launches, widget taps, and notification arrivals)

---

## §2. Entry / Exit

- **Entry points**: tab bar Today tab (root); `FS-026` notification landing (params: entry-sheet target); `FS-025` widget tap (params: preset mood or blank); `FS-034` onboarding handoff (first-run only); `FS-002` Skip fast path (empty-day state)
- **Exit targets**: tab bar to `FS-008` / `FS-011`; toolbar gear to `FS-016`; day-tap on week strip scrolls strip (no nav)
- **Back behavior**: tab root — system back backgrounds; no pop stack owned here
- **Route table + time budget**: N/A with reason — persistent tab destination, not a gated entry point (cold-start budget lives on `FS-001`)

---

## §3. Sections + Components

1. **Anchor pad (the single decision)** — 8 anchors as one horizontally reachable group; the chosen anchor enlarges with its label while neighbors peek to signal more without a dense grid (see `visual-research/b1-thumb-instrument/ANALYSIS.md`: instrument_05 carousel single-decision; against instrument_12 grid density)
   - touch target: anchors ≥44pt; selected anchor keeps the same ≥44pt hit area when enlarged
   - safe-area notes: pad starts below Dynamic Island; peeking neighbors never cause horizontal overflow at 390pt width
2. **Intensity + tag adjustment** — intensity lane coupled with the tag row as one subordinate adjustment group beneath the decision; levels are set together in one scan for the chosen anchor, then a single save closes the task. Note branch (text/voice) stays a quiet link off this group, never a step (see `visual-research/b1-thumb-instrument/ANALYSIS.md`: instrument_15 intensity-per-anchor scan collapsed to one anchor; instrument_07 commit nested inside the gesture surface)
   - touch target: intensity lane 56pt with ≥44pt thumb; chips 36pt height / 44pt min-width
   - safe-area notes: full-width lane keeps 16pt margins at 390pt width; tag row wraps instead of scrolling under the home indicator
3. **Today strip** — week strip (continuity from widget) + streak tick; quiet evidence docked below the decision that the habit accumulates, never a driver of it (see `visual-research/b1-thumb-instrument/ANALYSIS.md`: instrument_07 week context; instrument_09 docked evidence card)
   - touch target: day cells ≥44pt; strip scrolls horizontally with visible affordance
   - safe-area notes: strip never under home indicator; horizontal scroll region announced to VoiceOver
4. **Insight teaser** — single teaser card (free weekly insight when unlocked, locked-countdown otherwise); deliberately subordinate, visible but never bidding against the first-second decision (see `visual-research/b1-thumb-instrument/ANALYSIS.md`: instrument_05 deferred bottom cards)
   - touch target: whole card one 44pt+ target to `FS-011`
   - safe-area notes: teaser clears tab bar; skeleton variant reserves identical layout while computing
5. **Chrome** — tab bar (Today/History/Insights) + toolbar gear to Settings; persistent, never re-decided here
   - touch target: tab targets ≥44pt; gear ≥44pt
   - safe-area notes: chrome respects home indicator; content scrolls beneath floating chrome

---

## §4. Fields (typed)

n/a — Today takes no typed input (reason: EI-006; text/voice notes attach via the §5 branch actions, and typing never blocks the save path).

---

## §5. Actions

| Action | Function | Trigger | Enabled condition | Loading | Success | Failure mapping |
|--------|----------|---------|-------------------|---------|---------|-----------------|
| Select mood anchor | `F-001` | tap / swipe across pad | always | none | highlight + tick | n/a — local |
| Set intensity | `F-002` | slide lane / arc drag | mood selected (middle default) | none | label + fill update | n/a — local |
| Name secondary emotions | `F-003` | tap up to 3 secondary | mood selected | none | chips toggle | over-limit refuse (§7) |
| Attach tags | `F-004` | tap / drag chips | mood selected | none | chips toggle | n/a — local |
| Save check-in | `F-001` | tap Save / hold-to-save | mood selected | brief saving + haptic | streak tick + teaser refresh, stay on Today | save-failed → inline retry (§7) |
| Attach text note | `F-006` | tap branch link → inline field | entry exists (saved or draft) | none | note saved with entry | note-too-long → trim guidance (§7) |
| Dictate voice note | `F-005` | hold microphone chip | entry exists; microphone granted | recording indicator | transcription attached on release | mic-denied → text fallback (§7) |
| Open day in strip | `F-013` | tap day cell | day has entry | none | strip highlights; detail preview inline | n/a — local |

---

## §6. Screen States

- **loading**: cold render skeleton for teaser only (pad renders instantly from cache); skeleton capped, identical layout
- **content**: instrument + strip + teaser (resting state, logged or unlogged today)
- **empty**: day-0 state — instrument + value preview + first-tap coaching (merged PRD §8 #28; no separate screen)
- **error**: save-failed → inline retry on Save row, selections intact (§7)
- **offline**: content (identical — local-first; cloud narrative queued, never blocking)
- **permission-denied**: microphone denied → voice chip swaps to text link with one-tap Settings path (the only permission surface here)

### §6.1 WF State Crosswalk

WF (Stage 5) uses 7 terms against this section's 6 — bridge at the master index §6.1.

---

## §7. Error Mapping

| Failure (function failure) | User message | Recovery (retry / cancel / redirect) |
|----------------------------|--------------|--------------------------------------|
| save-failed | UI copy: "Couldn't save that — try again." | inline Retry; selections intact; 2nd failure offers keep-draft-and-continue |
| emotion-over-limit | UI copy: "Three extras is plenty — drop one?" | refuse 4th toggle; prior three kept |
| note-too-long | UI copy: "That note runs long — trim to save." | inline counter + trim; entry itself already safe |
| mic-denied | UI copy: "Microphone is off — type instead?" | one-tap text field swap + Settings deeplink |

---

## §8. Function Visibility Matrix (per-screen)

| Element | Visibility (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Rationale |
|---------|--------------------------------------------------------------------------------|-----------|
| Anchor pad (single decision) | `IMMEDIATE` | carries the day's check-in decision so returning users finish the task inside the 5-second retention budget |
| Intensity + tag adjustment | `CONTEXTUAL` | refines the chosen anchor only after it exists, keeping adjustment effort subordinate to the mood decision |
| Week strip + streak | `SECONDARY` | habit continuity evidence that encourages return visits without taxing the first second of task attention |
| Insight teaser | `SECONDARY` | deferred value discovery that earns its tap after logging instead of bidding against the check-in decision |
| Note branch link | `RARE` | typing demand stays out of reach for low-energy users unless they deliberately seek the note task |
| Toolbar gear | `SECONDARY` | settings passage persists on the habit surface without spending decision attention that belongs to logging |

**Assistive path:** every gesture above exposes an equivalent action for `F-046` (adjustable intensity, labeled anchors, Back/Next equivalents), so assistive tech completes the same 5-second task.

**Counter Hypothesis** — Core screen: a dashboard home (streak ring + charts + diary cards sharing the viewport) was genuinely on the table — the category defaults to it and the scout's densest board shows why it tempts; it loses because equal-weight panels split the opening second three ways and the median check-in time behind D7 retention pays for every competing panel — Trends and History one tab away keep the depth while the pad keeps the speed.

| | |
|---|---|
| Counter hypothesis | Dashboard home (ring + charts + cards share first viewport) |
| Why it loses | Equal-weight panels split the opening second three ways so median check-in time pays for each; depth one tab away survives, shared-viewport speed does not |
| Chosen anchor | Anchor pad (single decision) |

---

## §9. Acceptance (3–6 Given/When/Then — checked by `scripts/validate_handoff.py`)

1. Given an unlogged day When Today renders Then the pad answers a single mood tap with highlight plus tick and no other section demands attention first.
2. Given mood plus intensity plus tags When Save fires Then persistence, streak tick, and teaser refresh complete within the 5-second end-to-end budget.
3. Given VoiceOver When completing check-in Then adjustable intensity, labeled anchors, and the same save path finish the identical task.
4. Given microphone denied When holding the voice chip Then a text field swaps in with a Settings path and the entry stays intact.
5. Given day-0 state When Today renders Then instrument plus value preview plus coaching appear with no dead blank.
6. Given a widget tap with preset mood When Today opens Then the anchor arrives pre-selected and one Save completes the entry.

---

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
- [x] **[REQUIRED]** Any §3 section whose minimum evidence / dominant carrier is an image carries an `imagery` sub-line: `role` (`evidence` / `illustration` / `empty-state` / `brand`) + `alt-intent` + `source` (`produced` / `in-app`) — no aspect, prompt, or style here (Stage 5 owns the asset spec). `source: produced` obliges a Stage-5 `AST-XXX` row; a missing `source` reads as `produced` (§10)
- [x] **[REQUIRED]** `FS-NNN` matches this screen's position in PRD §8, or `Feature_Screen.md` records it as `deferred` with the reason (§10)
- [x] **[REQUIRED]** §1 names the PRD §5 feature group this screen belongs to (§10)
- [x] **[REQUIRED]** §1 cites the `EI-XXX` whose perceptual thesis actually describes this screen (§10)
- [x] **[REQUIRED]** §1 records exactly one Necessity reason from the closed list (`distinct-goal` / `focus-task` / `distinct-object` / `entry-point` / `persistent-state` / `decision-complexity` / `top-level-area`) (§10)
- [x] **[REQUIRED]** Per-screen specificity: §2, §4, §5, §7 and §9 read differently from every other screen's — the test is whether the line would change if this screen were a different one (§10)
- [x] **[REQUIRED]** §8 is one row per element, each row's Visibility cell holding exactly one class token (§10)
- [x] **[REQUIRED]** No VD tokens, colors, fonts, spacing values, or motion curves anywhere (§10)
- [x] **[REQUIRED]** Acceptance: 3–6 hand-checkable Given/When/Then (§10)
- [x] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — `[..]`, `[name]`, `[N]pt` filled with a sentence that would fit any screen is still a placeholder (§10)
- [x] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted user-facing copy is the only exception and is marked as such (§10)
- [x] **[REQUIRED]** Entry-point screens: §2 route table + time budget recorded, or N/A with reason for non-entry screens (§10)
- [x] **[REQUIRED]** Narrative screens (no §4 input): §8 value-proof row + §9 no-scroll acceptance recorded, or N/A with reason for non-narrative screens (§10)
- [x] **[REQUIRED]** Onboarding configurable inputs: §4 personalization block (Required? + default + downstream payoff + skip behavior) complete, or N/A with reason for non-onboarding screens (§10)
- [x] **[REQUIRED]** Onboarding set scale: zero onboarding screens beside a concept no-entry record, or ≥6 distinctly named ones with PRD §8 positions — a 1-to-5-screen onboarding is a carousel, not a contract (see `references/_onboarding.md` §2 Rule 1) (§10)
- [x] **[REQUIRED]** Every onboarding screen carries a §3 hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) (§10)
- [x] **[REQUIRED]** Every onboarding screen's §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen function map and states why it is evidence for that function (§10)

### Cross-Document (downstream consumers)

- [x] **[REQUIRED]** UX Flows (Step 7) will cite §6 states + §7 recovery for `TF-XXX` / `SF-XXX` error cover (§10)
- [x] **[REQUIRED]** Roadmap (Step 8) ships this screen only with its FR set complete (no half-screen phases) (§10)
