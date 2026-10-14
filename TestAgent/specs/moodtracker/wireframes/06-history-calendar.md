**Design System**: VD-001 (derive) — Archetype: Discovery, Density: Medium.

# WF-006 — History Calendar

**Screen**: `WF-006`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-006 | FS-008 | UC-005 | EI-004 | F-007 | Discovery |

First Glance restate: the month-at-a-glance pattern is the review task itself — dense accumulation evidence no sequential list can compress. Day cells painted by mood with today ring, selected-day ring, and multi-entry dots win the opening glance; the count strip captions the pattern in one line without splitting it; edit, delete, and share wait past the reading task. Evidence and claim stay co-visible per EI-004.

Scan Trace mapping: month grid pattern (fixation) → count strip plus year toggle (caption) → tapped-day expansion (dated evidence) → edit/delete inside expansion (repair) → Share (scoped export).

Screen Value Contract restate: thirty logged days paint without scrolling; the year toggle rebuilds pixels plus per-anchor counts within 1 s; a multi-entry tap expands inline with tag chips and working edit/delete; zero entries never show a blank grid.

## §B. Divergent Composition Concepts

- Concept H1 — Canvas with beside-grid key: month grid dominant with a compact legend key riding beside it naming each level, count strip above the grid, selected-day expansion inline below the tapped week. Structural axes: composition spatial canvas (months across, days down); disclosure immediate pattern with detail on tap; navigation month pager plus persistent tab bar. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_01 — per-grid legend keys beside each grid, month-column orientation). differs-by: mental model (object-centric month review vs action-centric today).
- Concept H2 — Canvas plus inline day-list: same grid grammar but the tapped day expands into a tagged entry list with tag chips as the day-detail language and memo excerpt docked beneath, Week/Month toggle riding at the grid edge. Structural axes: composition two-pane rhythm in one scroll (canvas above, dated list below); disclosure selected-day expansion inline; navigation identical pager plus tabs. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_18 — canvas plus day-detail list, tag chips as day language, toggle placement). differs-by: grouping (tags attached to day objects vs global tag list).
- Concept H3 — Summary-band review with sheet detail: per-anchor count strip as the opening caption above the grid, streak band beneath it, day tap opening a bottom-sheet memo with entries instead of inline expansion. Structural axes: composition review-first frame (summary band above, entry detail separated); disclosure pattern-first with sheet detail on demand; navigation pager plus tabs plus dismissible sheet. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_17 — summary strip as accumulation caption with analysis one tap away; row canvas_24 — streak band under the grid with memo sheet on day tap). differs-by: disclosure axis (sheet detail vs inline expansion) and attention order (caption-then-pattern vs pattern-only).

## §C. Low-Fi Structural Evidence

Substance check: H1 vs H2 vs H3 differ on composition (beside-key canvas vs two-pane inline list vs summary-band plus sheet), grouping (dimension keys vs day-attached tags vs caption counts), and disclosure (inline expansion vs inline list vs sheet) — never reskins. Neutrality: no concept demotes the grid to a secondary tab or adds dashboard stat tiles; month-at-a-glance leads in all three. EI-UC fidelity: EI-004 holds in each (accumulation plus its caption co-visible); UC-005 holds (month grid, year-in-pixels, day detail with edit/delete in each); the five-level single-hue scale and localized weekday chrome hold in all three. No hero slot — the painted grid is the carrier, so no asset row is minted or cited here.

## §D. Functional Prototype Sprint

Function Visibility Matrix (from FS-008 §8):

| Element | Visibility | Prototype expression |
|---------|------------|----------------------|
| Month grid (pattern) | IMMEDIATE | painted day cells on `${surface.page}` with `${mood.scale}` fills plus text labels, cells ≥44pt |
| Count strip + year toggle | SECONDARY | one-line counts band plus segmented toggle, segments ≥44pt with selected announced |
| Day expansion | CONTEXTUAL | tapped-day entries surface on request inside the scroll (H1/H2) or sheet (H3) |
| Edit / delete | PROGRESSIVE | repair tools one level past reading, ≥44pt with separation between them |
| Share | SECONDARY | scoped export to WF-010, persists without charging the viewport |

State sequence: P0 tab arrival → cached months paint instantly, year build ≤1 s skeleton (skeleton appears after 200ms and matches grid layout so no shift occurs); P1 day tap → inline expansion or sheet with entries, chips, memo excerpt; P2 edit → inline save → repaint, failure keeps draft with Retry; P3 delete → confirm → repaint plus streak recount; P4 out-of-range page → clamp to first-entry month with hint, never an error state; P5 zero entries → preview month plus first-tap coaching.

Task path: tap chevron or swipe grid to page (tap chevrons are the single-pointer equivalent of the swipe) → tap day cell (tap) → tap edit or delete (taps; delete confirms via action sheet with clear cancel) → tap Share (tap) → WF-010 with range preset. No drag, pinch, or long-press owns any path; swipe actions on entry rows, if shown, duplicate visible edit/delete buttons. Recovery path: repaint-failed inline Retry with cached months intact and corrupt entry quarantined with repair affordance; edit/delete failures keep drafts with Retry.

Risks: grid misread by color alone (mitigated — every cell pairs fill with today/selected rings, multi-entry dots, and text labels, never hue alone); small-day-cell misses (mitigated — cells ≥44pt with 8pt separation and 16pt screen margins); sheet-vs-inline confusion across concepts (mitigated — gate picks one; both keep the grid visible or dimmed-behind, never replaced).

§D navigation targets: WF-005 (Today via tab), WF-008 (Insights via tab), WF-010 (Export via Share). No other WF id is named as a target.

## §E. Prototype Comparison + State Matrix

Per-candidate critique: H1 teaches the scale fastest (key beside grid) and keeps everything in one scroll, but the beside-key squeezes narrow months on compact phones. H2 answers "what happened Tuesday" best with chips plus memo inline, at the cost of a longer scroll past the pattern. H3 keeps the pattern viewport shortest and gives detail a focused surface, at the cost of a sheet boundary plus dismissal for a task users repeat often.

Remove 30% result: removing the count strip would leave accumulation uncaptioned and force users to count cells — the strip stays as the load-bearing 30%; the removable weight is instead duplicate summary copy inside the expansion, trimmed to chips plus memo.

Power User result: power users page months and audit days rapidly — H1's pager plus inline expansion wins with the fewest taps per month reviewed, so H1 leads the power-user read while H2's chip language is adopted inside its expansion.

Comparison + recommendation: H1 recommended — beside-key canvas with inline expansion keeps the month in one glance and the dated list one tap deep; H2's tag-chip plus memo grammar is composed into the expansion; H3's sheet is recorded for narrow-month overflow, not the default.

7-state table:

| State | Expression on WF-006 |
|-------|----------------------|
| First Visit | preview month plus first-tap coaching, never a blank grid |
| Returning | grid plus strip plus optional expansion (resting state) |
| Loading | year-grid build skeleton after 200ms; cached months instant |
| Empty | pre-first-entry preview plus coaching with shortcut to WF-005 |
| Success | repainted grid with today ring, expansion entries, recount-complete streak |
| Error | repaint-failed → inline Retry on grid; cached months stay visible |
| Disabled | N/A — review requests nothing; no permission surface exists here |

touch target row: day cells ≥44pt; month chevrons ≥44pt; toggle segments ≥44pt; entry rows ≥44pt; edit/delete ≥44pt with separation; expansion close ≥44pt. Touch-target ladder per _app-wide-patterns.md §1.8 and the WCAG floor it encodes (absolute 24px floor, 44pt build target): every tappable ≥44pt with 8pt separation so no two targets share a 24px circle.

Layout variants (≥1 for Medium/Dense): Variant A — compact phone (390pt): grid with 16pt margins, key condensed to a single wrapped line under the pager, expansion inline full-width. Variant B — large phone / landscape and iPad portrait: beside-grid key at full wording, identical group order, year grid virtualized for long scroll.

## §F. UX Direction Gate

Decision: Approve Concept H1 (beside-key canvas with inline expansion, H2 chip grammar composed in) — cite Gestalt proximity (key beside grid plus counts above it group as one pattern-caption unit so accumulation reads in a single glance), Hick (one primary task — review the month — with repair tools one level deep keeps browsing time at floor), Cowan (grid plus one caption line plus one expansion stays inside working-memory capacity where a stat dashboard overflows it), and Apple HIG (segmented toggle announces selected state; destructive delete confirms in an action sheet separated from edit). The list-first counter stays rejected per FS-008 §8: month columns compress accumulation into a glance scrolling cannot match, and the dated list survives one tap deeper.

Archive §B: three concepts — beside-key canvas vs inline day-list vs summary-band sheet, list-first rejected.
Archive §C: tiers and EI-004 fidelity verified across all three; painted grid is the carrier.
Archive §D: pager plus expansion plus repair path with pointer equivalents prototyped.
Archive §E: H1 approved with H2 chip grammar composed in; strip kept as load-bearing.

## §G. Approved Wireframe

Screen value sentence: See the whole month at a glance, then audit any day one tap deeper without losing the pattern.
Primary meaning and action: Meaning — your history is visible accumulation; action — page, tap a day, repair or share.
Minimum evidence visible now: Month grid with rings and dots, beside-grid legend key, count strip, year toggle, pager.
Supporting and deferred information: Day expansion supports the tapped date inline; edit/delete support repair one level deeper; trends depth deferred to WF-007, correlations to WF-008.
Dominant information carrier: The painted month canvas with its caption strip (pattern first, numbers as caption).
Grouping map and relationship type: Three groups — pattern (grid plus key), caption (strip plus toggle), dated evidence (expansion); relationship — glance-then-audit (pattern dominates, detail on request).
Container inventory with justification: Bare `${surface.page}` with a `${surface.section}` expansion band keeps the canvas continuous; or [Component: Standard Card §4.1] for the expansion and [Component: List Row §7.1] for entry rows.
Open-space role: Open space around the grid isolates the pattern so dots and rings read at a glance instead of dissolving into chrome.
Overload / long-content strategy: Expansion grows the scroll, never overlays; year grid virtualizes; delete confirm stays clear of the home indicator.
Empty-state value and next action: Preview month plus first-tap coaching — next action is the first log via shortcut to WF-005, never a blank grid.
Visual Hierarchy #1 → #4 (eye-priority order): #1 month grid → #2 count strip plus toggle → #3 day expansion → #4 edit/delete plus Share.
Content Zones Map (A/B/C/D): Zone A month grid; Zone B pager plus toggle; Zone C count-strip discovery caption; Zone D expansion plus Share plus tab bar (Discovery/Medium).
ASCII layout with component references:
```
+----------------------------------+
|  < month pager ≥44pt >  [toggle] |
|  strip: counts ${text.secondary} |
|  M T W T F S S (weekday header)  |
|  [grid cells ≥44pt ${mood.scale}]|
|  [key: beside-grid legend]       |
|  [expansion §4.1: chips+memo]    |
|   [edit 44pt] [delete 44pt]      |
|  [Share → WF-010]                |
|  [ tab bar §2: Today/Hist/Ins ]  |
+----------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Standard Card §4.1], [Component: List Row §7.1], [Component: Tag / Chip §10.3], [Component: Tab Bar §2], [Component: Skeleton §12.4].
Layout variants (≥1 for Medium/Dense): Variant A compact phone as drawn with condensed key line; Variant B large/landscape with full beside-grid key and virtualized year grid.
Meaning-group cap note: 3 groups (≤4 cap satisfied).
Thumb-zone note: pager chevrons and day cells span the middle reach; Share sits lower-middle in thumb reach with the tab bar path as fallback.
Link-color note: single app-wide action color `${action.primary}` used only for Share and the teaser CTA; mood fills use `${mood.scale}` with rings, dots, and labels, never hue alone and never the action color.
A11y notes: every tappable meets the 44pt touch target floor with 8pt separation (_app-wide-patterns.md §1.8); grid cells expose VoiceOver labels naming date plus mood plus entry count, and the strip reads as one caption (_app-wide-patterns.md §1.1); text holds 4.5:1 with large header at 3:1 and UI components at 3:1 (_app-wide-patterns.md §1.3); Dynamic Type scales to 200% with the key wrapping and rows growing, no clipping (_app-wide-patterns.md §1.2); keyboard focus order follows the visual order from pager through grid to expansion (_app-wide-patterns.md §1.9); Reduce Motion swaps page transitions for cross-fade (_app-wide-patterns.md §1.4).
Entry/exit: entry — tab History root with month offset, WF-005 strip overflow with week start, WF-010 scoped range; exit — day tap expands inline, Share to WF-010 with range preset, tabs to WF-005 / WF-008; back — tab root backgrounds, pager chevron moves one month, never pops.
Source cites: Source UC-005, Source EI-004, Owner F-007 (paging, year toggle, expansion, repair, scoped share advance the companion history functions alongside).
Touch-target row: touch target ladder — day cells ≥44pt, chevrons ≥44pt, toggle segments ≥44pt, entry rows ≥44pt, edit/delete ≥44pt separated, close ≥44pt; nothing below 44pt.
