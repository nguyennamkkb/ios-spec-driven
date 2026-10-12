# Wireframe — WF-038 Quote Library

**Screen**: `WF-038`
**Owner FS**: `FS-038` Quote Library | **Source UC**: UC-029 | **Source EI**: EI-006 | **Owner F**: F-052 | **Archetype**: Discovery | **Importance**: Commodity | **Density**: Light | **Group**: g9

## §A. Domain + Sources

Domain scope: G9 Motivation System — saved-quotes keepsake collection in reverse-chronological order with count orientation and a discover-today next action.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-038 | Quote Library | FS-038 | UC-029 | EI-006 | F-052 | Discovery | IMMEDIATE: saved list section; CONTEXTUAL: count header section; PROGRESSIVE: discover section |

**Selected direction First Glance (from Design_Direction)**: empty states show the next action, never blank pastel.
**Wireframe structural interpretation**: the saved rows win first glance as the revisitable collection; the count orients above; discover-today follows as the next action when the collection runs thin; zero saves render guidance plus CTA, never a blank list.

**EI-006 Scan Trace**: 1. Focal (saved rows) → 2. Supporting (count line) → 3. Decision (re-read, remove, or discover) → 4. Primary action (row tap or discover tap) → 5. Peripheral (jump-to-today).
**Wireframe compositional mapping**: Zone A carries the hero count line; Zone B carries engagement (saved row taps); Zone C carries discovery (discover-today); Zone D carries utility navigation.

**Screen Value Contract**: primary value is re-reading kept words; minimum evidence is saved rows newest-first plus the count; supporting information is the discover control; deferred information is full reading on WF-037. Dominant carrier is the native collection list.

Entry: from WF-037 via view-all-saved control; from the More tab via saved-quotes row. Exit: row tap opens WF-037 with quote param; back returns to origin with removals applied immediately.

## §B. Divergent Composition Concepts

Concept A — Native collection list (composition: count header, saved rows newest-first, discover control last; interaction: row tap drills, unsave control per row with undo window, pull to refresh; hierarchy: kept rows first, orientation second, discovery third; disclosure: discover matters progressively when the collection thins; navigation: drill to WF-037; mental model: object-centric keepsakes). Single concept only: as a Commodity screen following native list convention, no meaningful structural alternative exists — a grid or card treatment would reskin without changing composition, interaction, hierarchy, disclosure, navigation, or mental model, so divergence is skipped with this justification.

## §C. Low-Fi Structural Evidence

Concept A check: native list convention covers the collection task fully; neutral (no style claims); EI-006 fidelity holds (empty renders next-action line plus discover CTA); UC-029 fidelity holds (browse, open, remove with undo, discover placed). Single-concept coverage is sufficient for Commodity importance; no second concept carries structural difference. Pass.

Candidate selection input: Concept A proceeds directly; Functional Prototype is skipped with justification (native list behavior — drill, remove with undo, pull to refresh — carries no non-trivial, contextual, state-heavy, progressive, or gesture-based interaction beyond platform convention).

## §D. Functional Prototype Sprint

Prototype skipped for Commodity WF-038: the screen composes only native list behaviors (row drill to WF-037, per-row remove with [Recovery §5.1 Undo toast], pull-to-refresh) with no custom disclosure or progressive flow; placement follows the FS visibility tiers directly, so no prototype evidence is required. Recorded tiers: saved list IMMEDIATE, count header CONTEXTUAL, discover PROGRESSIVE.

State Sequence (declared, not prototyped): P0 entry → P1 Loading (skeleton rows) → P2 Success content (count plus rows plus discover) → P3 row tap drills to WF-037 → P4 remove tap drops the row with undo window → P5 pull refreshes newest-first. Load failure shows the retry card with [Recovery §5.2 Retry button]. All gestures pair with tap equivalents (single-pointer operation per WCAG SC 2.5.1); row drill and remove are single-pointer taps on WF-001 through WF-052 surfaces only.

Function Placement + Disclosure Model: saved rows stay visible; count stays contextual; discover stays progressive for thin or empty collections; full reading defers to WF-037.

Risks: accidental removal (mitigated by undo window); thin-collection flatness (mitigated by discover control); none beyond native convention.

## §E. Prototype Comparison

Commodity exemption: WF-038 is a Commodity screen with prototype skipped per §D justification, so Remove 30% and Power User exercises are recorded as exempt with reason — the layout is a native list whose controls (rows, remove with undo, discover) are already minimal; removing further would delete the task itself, and repeat browsing costs one tap per row by platform convention with nothing buried behind disclosure.

Comparison note: single native concept retained; no alternative direction exists that differs structurally rather than cosmetically. Recommendation: Concept A allocated as WF-038.

Seven-state coverage: First Visit shows rows with a one-line orientation; Returning restores scroll position newest-first; Error shows the retry card; Loading shows skeleton rows; Empty shows the next-action line plus discover CTA; Success is the readable collection; Disabled covers no gating beyond loading (stated).

## §F. UX Direction Gate

Decision: Approve Concept A as WF-038. Evidence complete for Commodity scope: rationale plus Low-Fi (§C) plus declared tiers and sequences (§D) plus exemption record (§E). Laws cited: Jakob's law (native list convention users already know); Cowan cap (3 groups: header, rows, discover); Hick's law (one discover CTA, one drill per row); Fitts's law (rows 44pt, discover 52pt in thumb band); WCAG touch and contrast floors; Apple HIG list minima. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-038 keeps saved quotes as a revisitable newest-first list with count orientation and a discover-today next action.
Primary meaning and action: kept words are the meaning; the row tap is the action.
Minimum evidence visible now: saved rows with text preview and date plus the saved count line.
Supporting and deferred information: supporting is the discover-today control; deferred is full reading and saving on WF-037.
Dominant information carrier: native collection list.
Grouping map and relationship type: saved rows group by proximity into one chronological collection; count frames by common region; discover separates by distance as the next action; unsave attaches per row by connectedness.
Container inventory with justification: one container for the saved collection (semantic boundary of keepsakes); header and discover unboxed as framing and action, justified because neither is list content.
Open-space role: space between rows and discover marks collection-versus-next-action; space under the header lets the count orient without competing.
Overload / long-content strategy: list scrolls vertically; count pins above; large text wraps previews without overlap.
Empty-state value and next action: zero saves show a next-action line plus the discover control leading to today's quote.
Visual Hierarchy #1 → #4 (eye-priority order): #1 saved rows; #2 count line; #3 unsave affordances; #4 discover control.
Content Zones Map (A/B/C/D): Discovery archetype — Zone A Hero (count line); Zone B Engagement (saved row taps); Zone C Discovery (discover-today); Zone D Utility (navigation).
ASCII layout with component references: top bar [Component:navBar §1]; count header with jump control [Component:btnSecondary §3.2]; saved rows [Component:listRow §7.1] with unsave controls; discover control [Component:btnPrimary §3.1]; skeleton rows [Component:skeleton §12.4]; undo toast [Component:toast §8.1].
Component list citing _common-components.md §X.Y: navBar §1, btnSecondary §3.2, listRow §7.1, btnPrimary §3.1, skeleton §12.4, toast §8.1.
Layout variants (≥1 for Medium/Dense): Light density ships one variant plus a large-text variant where previews wrap to two lines and the list scrolls with discover still anchored.
State matrix (7 states): First Visit — rows plus orientation; Returning — scroll position kept; Error — retry card; Loading — skeleton rows; Empty — next-action line plus discover CTA; Success — readable collection; Disabled — none beyond loading (stated).
Touch-target row: saved rows 44pt minimum; unsave controls 44pt; discover 52pt; jump control 44pt; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: discover in the lower-middle thumb band; rows center-screen for thumb reach; no top-only critical control.
Meaning-group cap: 3 groups (header, rows, discover) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on discover and retry with identical behavior, never decorative.
a11y notes: rows carry labels announcing quote preview and date per _app-wide-patterns.md §1.1; Dynamic Type to 200% with wrapping previews per §1.2; text contrast 4.5:1 and control contrast 3:1 per §1.3; all tappables at 44pt minimum per §1.8.
Entry / Exit points: entry from WF-037 and the More tab; exit to WF-037 on row tap, back otherwise.
Cross-references: Source UC UC-029; Source EI EI-006; Owner F F-052.
