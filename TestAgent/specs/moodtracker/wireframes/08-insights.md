**Design System**: VD-001 (derive) — Archetype Discovery, Density Medium

# WF-008 Insights

**Screen**: `WF-008`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-008 | FS-011 | UC-007 (free weekly insight after 14 days; UC-008 sibling for premium depth) | EI-004 | F-014 | Discovery |

**First Glance restate (Concept-A Thumb Instrument):** On Today the mood instrument owns the first second; Insights is an evidence drawer one tab away, so its glance anchor is the free weekly answer card — dominant mood in plain words with its counts strip and chart evidence co-visible — never a locked grid. The correlation shelf and narrative teaser sit below the fold of attention, deliberately quiet, per the §2B attention law (primary content first, teaser strip quiet, tab bar last).

**Scan Trace mapping:** weekly answer headline → per-anchor counts strip → inline chart evidence → correlation shelf rows (unlocked, then one blurred preview row with a named locked value) → AI narrative teaser excerpt → tab bar. Locked affordances attach to the exact card they guard so the asking moment and the wanted evidence share one glance.

**Screen Value Contract restate:** A reader with 14 distinct-day entries meets the free weekly answer with its evidence before money enters the frame; a reader under 14 days meets an honest day-count progress variant with a logging shortcut, never a store-like locked grid. Premium depth (correlations, narrative) is earned by the free answer, not gated ahead of it.

## §B. Divergent Composition Concepts

**Concept B1 — Answer-first scroll (single column, expand in place).** Weekly card on top with counts strip; tap expands chart evidence inline; shelf follows as a disciplined vertical list; narrative teaser closes the scroll. Structural axes: composition single-column scroll; disclosure progressive (tap-to-expand, collapse in place); hierarchy answer > evidence > shelf > story; mental model journal-first. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_17: STORIES summary strip as teaser carrier) + (row canvas_23: dominant read with supporting counts). differs-by: attention order (drawer-second-glance vs canvas-first frame).

**Concept B2 — Persisting answer header with shelf tabs.** Answer card pinned as a compact header; a three-way switcher (Answer / Correlations / Story) swaps the pane below without leaving the tab. Structural axes: composition header-plus-swapped-pane; disclosure tabbed rather than scrolled; navigation lateral within one tab; mental model file-with-tabs. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_01: per-dimension legend keys beside each grid, here per-pane evidence keys). differs-by: disclosure axis (tabbed panes vs immediate canvas).

**Concept B3 — Accordion stack with honest pending states.** Answer, each shelf card, and the narrative each render as an expanding section; only one expands at a time and expansion never pops navigation. Structural axes: composition stacked sections; interaction accordion; hierarchy enforced by single-expansion; mental model unfolding report. informed-by: visual-research/b2-pixel-canvas/ANALYSIS.md (row canvas_14: guided choice feeding a goal object with progressive disclosure). differs-by: commitment pacing (expand-and-collapse in place vs choose-then-Next).

## §C. Low-Fi Structural Evidence

**B1 substance check:** Distinct in composition (scroll vs tabs vs accordions) and disclosure (inline expansion vs pane swap). Neutrally described: no styling claims, only placement and order. EI-004 fidelity: claim and chart co-visible by construction; UC-007 fidelity: free answer precedes locked rows, day-count variant replaces the answer slot pre-day-14.

**B2 substance check:** Distinct in navigation (lateral switching inside one tab) and mental model (file-with-tabs vs journal scroll). Neutrally described. EI-004 fidelity holds only if each pane keeps its own evidence beside its claim — the pane swap must never strand a claim without its chart. UC-007 risk: tabs can hide the free answer behind a second tap, so the header must carry the full answer, not a title.

**B3 substance check:** Distinct in interaction (single-expansion accordion) and hierarchy enforcement (only one open section). Neutrally described. EI-004 fidelity: expansion reveals chart beside claim; collapsed cards still show counts. UC-007 risk: accordions can bury the free answer if the shelf section defaults open — the answer section must default open on First Visit.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-011 §8):**

| Element | Visibility | Prototype treatment |
|---------|-----------|---------------------|
| Weekly insight card | IMMEDIATE | Top card, full answer + counts strip + chart on expand |
| Locked affordances | CONTEXTUAL | Attached to the exact locked card (paywall route affordance) |
| Correlation shelf | PROGRESSIVE | List below the answer; one blurred preview row max with named value |
| AI narrative teaser | SECONDARY | Excerpt block at scroll end; expands inline, never navigates away |

**State sequence:** P0 resting content per entitlement (answer + shelf + teaser). P1 Loading skeleton on tab entry plus the day-count progress variant (pre-day-14) and narrative pending copy. P2 Error inline retry on compute failure with last good insight retained; offline identical content; entitlement failure keeps free tier readable.

**Task path (taps + single-pointer equivalents):** Tab bar Insights tap → WF-008 renders → tap weekly card (≥44pt touch target) expands evidence inline; tap again or Back collapses in place. Tap unlocked shelf card (≥44pt) → WF-009 with signal param. Tap locked affordance (≥44pt) → WF-013 paywall carrying source-card context. Tap narrative excerpt (≥44pt) → expands inline. Every gesture is a plain tap; no swipe, pinch, or long-press-drag exists on this screen, so the single-pointer equivalent is the tap itself.

**Risks:** Free tier must never see a fabricated narrative excerpt (honest pending only). The single blurred preview row must name its locked value in text, never icon-only. Offline entitlement checks must never lock existing entries.

## §E. Prototype Comparison + State Matrix

**Per-candidate critique:** B1 is the most faithful to value-before-paywall (answer meets the reader with zero navigation) but the longest scroll on small phones. B2 shortens the scroll yet risks hiding the answer behind pane switches and adds a switcher control to maintain. B3 enforces hierarchy mechanically but single-expansion can feel constraining when comparing two shelf cards side by side.

**Remove 30% result:** Dropping the narrative teaser and the preview row from the prototype leaves answer + shelf only; the conversion path survives (locked affordance still routes to WF-013) but returning Premium readers lose their reflective reason to reopen — acceptable for a first prototype slice, not for release.

**Power User result:** A Premium reader with full history gets unlocked shelf cards plus streaming narrative; B1 serves this best because expansion state is per-card and comparable by scrolling, while B2 forces pane-hopping between story and evidence.

**Comparison + recommendation:** B1 recommended — it carries EI-004 with the least machinery (claim and evidence share one card), honors the FS-011 counter-hypothesis anchor (weekly insight card), and keeps every navigation target a plain tap. B2/B3 archived as disclosure alternatives if scroll-depth data shows the shelf never gets seen.

**7-state table:**

| State | WF-008 treatment |
|-------|------------------|
| First Visit | Answer card fully visible with counts strip; shelf collapsed below; coachmark-free |
| Returning | Restores scroll and expansion state; cached insight renders instantly |
| Loading | Skeleton blocks on answer card and first shelf row; brief, cached after first build |
| Empty | Pre-first-entry explanation + shortcut to WF-005; day-count progress variant under 14 days |
| Error | Inline retry on the failed card; last good insight stays visible |
| Success | Insight + shelf + narrative per entitlement (resting state) |
| Disabled | Locked cards show named-value preview + paywall affordance; narrative shows honest pending when not opted in |

**touch target row:** every tappable (card expand, shelf cards, locked affordances, excerpt, retry) ≥ 44pt on the 44–48 ladder with ≥ 8pt spacing; claim text and counts non-interactive. Number trace: 24px WCAG 2.5.8 floor beneath the 44pt Apple HIG build target, 48dp Material as headroom, spacing ≥ 8pt per _app-wide-patterns.md §1.8.

**Layout variant (≥1 for Medium):** V1 default 390pt single column. V2 Dynamic Type AX5 reflow: counts strip wraps to two lines, lock badges stack under card titles, nothing truncates. V3 iPad portrait: answer card full-width on top, shelf in two columns below, narrative full-width at end.

## §F. UX Direction Gate

**Approve: Concept B1 (answer-first scroll).** Key choices with research law cites: (1) Free answer card first, locked shelf below — Gestalt proximity + similarity (claim and evidence grouped in one card read as one true statement; locks grouped below read as a separate commercial zone), plus the FS-011 counter-hypothesis record. (2) Single IMMEDIATE element — Hick's Law (one dominant answer minimizes decision time on a reward tab) and Cowan's 4-group cap (answer, shelf, teaser = 3 meaning groups). (3) Expand-in-place, never push — Doherty Threshold (inline expansion under 400 ms keeps the reader in flow; a push would tax the evidence-checking loop). (4) 44pt card touch targets in the lower-middle thumb reach with Back-collapse fallback — Fitts's Law + Apple HIG 44pt minimum; WCAG contrast 4.5:1 body text / 3:1 large text and UI holds on card labels.

**Archive (one line each, full content lives in §G):** §B archive: three divergent compositions logged (scroll, tabbed panes, accordion) with precedent rows and differs-by axes. §C archive: per-concept substance checks passed on distinctness, neutrality, and EI-004/UC-007 fidelity. §D archive: prototype sprint ran the FS-011 visibility matrix with tap-only task paths to WF-009 and WF-013. §E archive: comparison recommends B1; 7-state table, touch-target row, and three layout variants recorded.

## §G. Approved Wireframe

Screen value sentence: The free weekly answer with its evidence lands before any locked row, so the tab reads as a journal that earns an upgrade rather than a store.
Primary meaning and action: Read this week's dominant mood; tap the card to see the chart that proves it, tap a shelf card to open its detail.
Minimum evidence visible now: Dominant-mood statement, per-anchor counts strip, one unlocked-or-preview shelf row, honest pending or excerpt line for the narrative.
Supporting and deferred information: Full correlation list, streaming narrative body, and paywall detail defer behind tap; nothing consequential hides — locked rows name their value in words.
Dominant information carrier: Plain-language claim text paired with a compact chart; counts strip as the secondary carrier.
Grouping map and relationship type: Answer card (claim + counts + chart, proximity group) → shelf list (similar rows, similarity group) → narrative teaser (enclosed excerpt, enclosure group); locked affordances attach to their own cards (containment).
Container inventory with justification: One answer card [Component: Standard Card §4.1] because the claim-evidence pair must read as one unit; shelf rows [Component: List Row §7.1] because uniform rows scan as a list, not a deck; excerpt block [Component: Standard Card §4.1]; paywall affordance [Component: Secondary Button §3.2]; inline retry [Component: Inline Error §8.3]; loading skeleton [Component: Skeleton §12.4].
Open-space role: Breathing room between answer card and shelf separates free value from commercial depth; space inside the answer card keeps claim and chart co-visible without crowding at large text sizes.
Overload / long-content strategy: Single vertical scroll; shelf capped visually by the one-preview-row rule; narrative excerpt clamps with inline expansion, never a second screen; no horizontal carousels.
Empty-state value and next action: Pre-entry explanation plus a logging shortcut to WF-005; pre-day-14 day-count progress variant; thin-data cards stay honest with pending copy instead of fabricated charts.
Visual Hierarchy #1 → #4 (eye-priority order): #1 weekly answer headline; #2 counts strip + expanded chart; #3 correlation shelf rows; #4 narrative teaser and paywall affordances.
Content Zones Map (A/B/C/D): Discovery archetype — A answer card (hero evidence), B shelf rows (engagement), C narrative teaser (discovery), D retry/pending/tab utilities.
ASCII layout with component references:
```
+--------------------------------------+
| Nav: Insights              [§1]      |
+--------------------------------------+
| ANSWER CARD ${surface.card} [§4.1]   |
| ${type.headline} Dominant mood line  |
| counts strip: 5 anchors + n [§10.3]  |
| [tap ≥44pt: expands chart evidence]  |
|  chart claim-evidence pair [§15]     |
+--------------------------------------+
| CORRELATION SHELF                    |
| > unlocked row sleep [§7.1] → WF-009 |
| > unlocked row steps [§7.1] → WF-009 |
| > locked row (named value) [§7.1]    |
|   [Upgrade affordance §3.2] → WF-013 |
+--------------------------------------+
| NARRATIVE TEASER ${surface.section}  |
| excerpt lines ${text.secondary}      |
| [tap ≥44pt: expand inline]           |
+--------------------------------------+
| Tab bar: Today/History/Insights [§2] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Nav Bar §1]; [Component: Tab Bar §2]; [Component: Standard Card §4.1]; [Component: List Row §7.1]; [Component: Secondary Button §3.2]; [Component: Inline Error §8.3]; [Component: Skeleton §12.4]; [Component: Tag §10.3]; [Component: LineChart §15].
Layout variants (≥1 for Medium/Dense): V1 390pt single column; V2 AX5 reflow with wrapped counts and stacked badges; V3 iPad portrait with two-column shelf under a full-width answer card.
Meaning groups: 3 (answer, shelf, teaser) within the ≤4 cap.
Thumb-zone note: card expand and primary shelf taps sit in the lower-middle thumb reach; top-placed excerpt expansion has a scroll-down fallback, and Back collapses any expansion.
Link-color note: the single app-wide action color appears only on interactive elements (upgrade affordance, shortcuts, retry) — never on claim text, counts, or decorative marks.
A11y notes (_app-wide-patterns.md §1.8 touch targets ≥ 44pt; §1.3 contrast 4.5:1 body text, 3:1 large text and UI components; §1.2 Dynamic Type to 200% with reflow, no truncation; §1.1 VoiceOver labels on every card and lock badge with text, never icon-only status; Reduce Motion renders card expansions instantly with no spring per _app-wide-patterns.md §1.4).
Entry/exit matching FS §2: entry from tab bar Insights root, WF-005 teaser tap (insight focus), WF-007 metric tap (Premium-gated); exit correlation card → WF-009, locked card → WF-013, tab bar → WF-005 / WF-006; tab root so Back backgrounds and expansion collapses in place.
Source UC/EI/F cites: Source UC-007 with UC-008 sibling; Source EI-004 (evidence beside every pattern); Owner F-014 with sibling F-015 unlock and F-017 narrative actions present per FS-011 §5.
touch target row: card expand ≥ 44pt; shelf cards ≥ 44pt; locked affordances ≥ 44pt; excerpt ≥ 44pt; retry ≥ 44pt; all on the 44–48 ladder, spacing ≥ 8pt; 24px floor under the 44pt build target with 48dp headroom.
