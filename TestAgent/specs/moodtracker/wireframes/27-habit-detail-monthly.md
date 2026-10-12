# Wireframe — WF-027 Habit Detail Monthly

**Screen**: `WF-027`
**Owner FS**: `FS-027` Habit Detail Monthly | **Source UC**: UC-014 | **Source EI**: EI-005 | **Owner F**: F-064 | **Archetype**: Management | **Importance**: Supporting | **Density**: Medium | **Group**: g4

## §A. Domain + Sources

Domain scope: G4 Habits and Streaks — monthly proof surface for one habit. This screen answers how the current month went and where repair is still possible, one level below Habit Detail Weekly.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-027 | Habit Detail Monthly | FS-027 | UC-014 | EI-005 | F-064 | Management | IMMEDIATE: monthly calendar grid; CONTEXTUAL: month verdict header; SECONDARY: month counters row; PROGRESSIVE: backfill hint |

**Selected direction First Glance (from Design_Direction)**: streak and progress persist as ambient proof and never alarm.
**Wireframe structural interpretation**: the month grid occupies the central zone as calm pattern evidence; the verdict percent sits above it as a quiet line, never as an alarming score; repair affordance appears only on eligible days.

**EI-005 Scan Trace**: 1. Focal (month grid pattern) → 2. Supporting (verdict percent line) → 3. Decision (which missed day to repair) → 4. Primary action (tap eligible day cell) → 5. Peripheral (counters row, pager).
**Wireframe compositional mapping**: Zone B carries focal plus supporting; the day cell is the decision point and the primary action target; counters sit peripheral beneath the grid.

**Screen Value Contract**: primary value is monthly habit proof at a glance; minimum evidence is the marked day grid plus met percent; supporting information is completions count and longest run; deferred information is weekly detail (lives on WF-026). Dominant carrier is the calendar grid object.

Entry: from WF-025 Habit List via habit row; from WF-026 Habit Detail Weekly via month segment. Exit: system back to origin with selected month retained for the session.

## §B. Divergent Composition Concepts

Concept A — Grid-dominant month board (composition: vertical stack; hierarchy: single focal grid; disclosure: immediate grid, progressive backfill hint; navigation: drill from WF-026; mental model: object-centric calendar). Verdict header is a slim line; counters collapse to one wrapped row; eligible missed days carry an underline repair cue plus a hint line that appears only when the 7-day window holds misses.

Concept B — Verdict-led summary (composition: outcome-first stack; hierarchy: hero numeral percent; disclosure: counters immediate, grid compressed to a scrolled strip; navigation: drill from WF-025 only; mental model: outcome-centric score). Backfill moves to a separate list of missed days under the hero. Differs from A on hierarchy (score first vs pattern first), carrier (numeral vs grid object), and disclosure (backfill as list vs inline cell tap).

## §C. Low-Fi Structural Evidence

Concept A check: distinct from B on focal carrier and disclosure path; neutral (no style claims, structure only); EI-005 fidelity holds (ambient pattern, no alarm language); UC-014 fidelity holds (grid plus percent plus repair). Pass.

Concept B check: structurally distinct (hero-first vs grid-first); neutral; EI-005 fidelity weak (hero percent reads as score pressure, closer to alarm than proof); UC-014 repair path costs an extra list scan. Pass with fidelity concern.

Candidate selection input: prototype Concept A; Concept B is the documented loser because a score-first layout hides which days to repair, which UC-014 exists to serve.

## §D. Functional Prototype Sprint

Prototype: FS-027 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here month paging plus window-gated backfill plus disabled out-of-window cells make placement state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| Review habit statistics monthly grid (F-064) render | IMMEDIATE | high | high | month view open | central question of the screen |
| Switch month pager | CONTEXTUAL | medium | medium | header zone | frames the grid once it has the eye |
| Review month totals counters | SECONDARY | medium | medium | below grid | exact numbers after pattern lands |
| Open day backfill (F-023 supporting) | PROGRESSIVE | low | high | eligible missed cell only | appears meaningfully only inside repair window |

State Sequence: P0 entry with habit and month params → P1 Loading (skeleton over grid and counters) → P2 Success content (grid plus verdict plus counters; eligible misses show repair cue) → P3 tap eligible day (pressed state, write runs) → P4 day marked plus counters recompute with [Toast §2.1] and [Haptic §3.4 Success] → P5 pager tap (skeleton, grid re-renders with [Haptic §3.0 Selection]). Every transition preserves the selected month; failure at P1/P3 routes to the Error state with [Recovery §5.2 Retry button].

Task Path: 1 decision (which day to repair) → 1 tap on the day cell → inline confirm by mark. Pager path: tap chevron (single-pointer tap; swipe pager also offered with chevron tap as the single-pointer equivalent per WCAG SC 2.5.1). No dead ends; out-of-window taps are Disabled with no navigation.

Function Placement + Disclosure Model: grid stays visible always; verdict header stays contextual; counters stay secondary; backfill hint defers until misses exist in window; nothing needs a separate screen — WF-026 covers weekly, WF-025 covers the list.

Risks: discoverability of the 7-day window (mitigated by hint line); density of 31 cells on compact width (mitigated by 44pt-minimum cells with vertical scroll); VoiceOver order grid → verdict → counters.

## §E. Prototype Comparison

Concept A critique: strengths are one-glance pattern plus inline repair in one tap; weakness is grid density on small widths, handled by scroll. Concept B critique: strengths are fast percent read; weaknesses are hidden repair targets and score-pressure tone against EI-005.

Remove 30% stress test: removed the longest-run tile and merged completions plus percent into one wrapped line; the grid plus backfill task stays intact while the counters row loses one number. Kept: grid, verdict line, completions count. Deferred: longest run (recoverable on WF-026). Result: focal task unaffected, power cost unchanged.

Power User stress test: daily repair stays one tap on the cell with no sheet or mode switch; month paging stays one chevron tap; repeated review costs nothing buried. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Repair speed | 1 tap inline | 2+ taps via list |
| EI-005 calm proof | holds | weak (score pressure) |
| Density risk | medium, scroll handles | low but hides pattern |

Recommendation: Concept A wins; allocated as WF-027.

Seven-state coverage: First Visit shows the grid with a one-line repair hint; Returning restores the selected month; Error shows the retry card; Loading shows skeleton cells; Empty never renders blank (zero-completion months still show the grid with hint); Success is the marked grid plus counters; Disabled covers out-of-window and completed cells.

## §F. UX Direction Gate

Decision: Approve Concept A as WF-027. Evidence complete: rationale plus Low-Fi (§C) plus prototype state sequence (§D) plus visibility matrix plus Remove 30% plus Power User (§E). Laws cited: Gestalt proximity (day cells group as one month object); Cowan working-memory cap (3 meaning groups: header, grid, counters); Fitts's law (pager chevrons at 44pt near thumb); Hick's law (one primary repair action, no competing CTAs); WCAG SC 2.5.1 (chevron tap beside swipe pager); Apple HIG 44pt minimum holds. No silent override of the approved direction; no product behavior invented.

## §G. Approved Wireframes

Screen value sentence: WF-027 shows one habit as a calm monthly grid with met percent and one-tap repair for eligible misses.
Primary meaning and action: the month pattern is the meaning; tapping an eligible missed day is the action.
Minimum evidence visible now: marked day cells, month verdict percent, completions count.
Supporting and deferred information: supporting is longest run; deferred is weekly detail on WF-026 and the full list on WF-025.
Dominant information carrier: calendar grid object with day-cell grammar.
Grouping map and relationship type: header groups identity with pager by common region; grid groups 28–31 cells by proximity into one month object; counters group by similarity into one evidence row; repair hint attaches to eligible cells by connectedness.
Container inventory with justification: one list container for the grid (semantic boundary of the month object) plus one row container for counters (interaction boundary, read-only); no nested containers; verdict header is unboxed text, justified because it frames rather than groups.
Open-space role: breathing room between grid and counters separates evidence from proof; space around the hint line isolates the repair decision.
Overload / long-content strategy: grid scrolls vertically; counters wrap to two lines; Dynamic Type growth expands rows without overlap.
Empty-state value and next action: zero-completion months render the grid with a backfill hint line; the next action is tapping an eligible day, never a blank screen.
Visual Hierarchy #1 → #4 (eye-priority order): #1 month grid pattern; #2 verdict percent line; #3 eligible-day repair cue; #4 counters row.
Content Zones Map (A/B/C/D): Management archetype — Zone B Actionable List (grid plus counters); Zone D Navigation plus pager plus edit affordance; Zone A and Zone C not required by this archetype.
ASCII layout with component references: header row [Component:navBar §1] with pager chevrons [Component:iconButton §3.4]; verdict line; grid of day cells [Component:tag §10.3]; repair hint line; counters row [Component:badge §8.6]; skeleton placeholders [Component:skeleton §12.4] during Loading; error card with retry [Component:btnSecondary §3.2].
Component list citing _common-components.md §X.Y: navBar §1, iconButton §3.4, tag §10.3, badge §8.6, btnSecondary §3.2, skeleton §12.4, toast §8.1.
Layout variants (≥1 for Medium/Dense): compact 375pt stacks header above grid with vertical scroll; regular width keeps the same single column with wider grid; Dynamic Type 200% wraps counters and hint without clipping.
State matrix (7 states): First Visit — grid plus one-line repair hint; Returning — selected month retained; Error — month-load card with Retry; Loading — skeleton cells; Empty — grid with hint, never blank; Success — marked grid plus recomputed counters; Disabled — out-of-window and completed cells non-tappable.
Touch-target row: pager chevrons 44pt each; day cells 44pt minimum; counters read-only with the hint row at 44pt height as section minimum; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: pager chevrons sit in the reachable header band with tap targets at 44pt; primary repair action (day cell) lives in the central grid, reachable in both grips; no top-only critical action without the chevron fallback.
Meaning-group cap: 3 groups (header, grid, counters) within the ~4-chunk Cowan cap; more would force disclosure or a split.
Link/CTA color: the single app-wide link color is used only for the repair hint and retry action, same behavior everywhere, never decorative.
a11y notes: VoiceOver order grid → verdict → counters per _app-wide-patterns.md §1.1; Dynamic Type to 200% with fluid rows per §1.2; body text contrast 4.5:1 and large numerals 3:1 per §1.3; every tappable at 44pt minimum per §1.8; Reduce Motion replaces shimmer with static placeholders per §1.4.
Entry / Exit points: entry from WF-025 and WF-026; exit by system back to origin.
Cross-references: Source UC UC-014; Source EI EI-005; Owner F F-064.
