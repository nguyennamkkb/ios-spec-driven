**Design System**: VD-001 (derive) — Archetype: Action, Density: Medium.

# WF-005 — Home Today

**Screen**: `WF-005`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-005 | FS-005 | UC-001 | EI-001 | F-001 | Action |

First Glance restate: the mood instrument dominates — today's state and the single-tap action win the first second while streak and the insight teaser sit below the fold of attention, deliberately quiet. Intensity plus tags refine the chosen anchor only after it exists; the note branch stays a rare link off the adjustment group, never a step; the toolbar gear persists without spending decision attention.

Scan Trace mapping: anchor pad single decision (fixation) → intensity plus tag adjustment (refinement) → Save commit (close) → week strip plus streak (continuity evidence) → insight teaser (deferred discovery) → tab bar and gear (chrome).

Screen Value Contract restate: the anchor pad carries the day's check-in inside the 5-second retention budget — returning users finish the task before any other section demands attention; Trends and History one tab away keep the depth while the pad keeps the speed.

## §B. Divergent Composition Concepts

- Concept T1 — Carousel single-decision: 8 anchors as one horizontally reachable carousel with peeking neighbors, chosen anchor enlarging with inline label; intensity lane plus tag row subordinate beneath; Save closes the task. Structural axes: composition single-question editorial (headline plus one control group plus quiet secondary); disclosure immediate decision with contextual adjustment; navigation tab root with no stack. informed-by: visual-research/b1-thumb-instrument/ANALYSIS.md (row instrument_05 — one decision per viewport, carousel keeps 8 anchors reachable without grid density). differs-by: information carrier (carousel-as-instrument vs grid wall).
- Concept T2 — Arc gesture instrument: the pad rendered as a continuous arc where horizontal swipe sets intensity in the same gesture that selects mood, inline state label mirrors back ("Feeling Calm"), Save nested as the gesture-surface commit. Structural axes: composition object-centric instrument (the arc IS the control); disclosure immediate with inline result and no confirmation screen; navigation tab bar persistent. informed-by: visual-research/b1-thumb-instrument/ANALYSIS.md (row instrument_07 — continuous gesture maps to intensity, inline result removes a step). differs-by: interaction model (drag-arc vs tap-select-then-adjust).
- Concept T3 — Guided commit instrument: pad plus explicit Save sized to the thumb zone as two deliberate beats (choose, then confirm), intensity lane between them, tag row last; close affordance present as quiet escape. Structural axes: composition guided single question with explicit commit; disclosure progressive (select first, commit second, still inside 5 s); navigation dismissible focus with tab root beneath. informed-by: visual-research/b1-thumb-instrument/ANALYSIS.md (row instrument_10 — slide first then explicit commit, tooltip coaching on first run only). differs-by: commitment pacing (explicit two-beat commit vs implicit gesture commit).

## §C. Low-Fi Structural Evidence

Substance check: T1 vs T2 vs T3 differ on composition (carousel vs arc-object vs guided-commit), interaction model (tap vs drag vs two-beat), and disclosure (immediate-contextual vs inline-immediate vs progressive) — never reskins. Neutrality: no concept adds dashboard panels, charts above the fold, or promo cards; the strip, teaser, and gear stay subordinate in all three. EI-UC fidelity: EI-001 single-action dominance holds in each (pad owns arrival in all three); UC-001 plus UC-002 plus UC-003 hold (mood, intensity 1–5, tags completable in one flow in each); UC-004 stays opt-in branch in each (note link rare, never a step). No hero slot on this screen — the instrument is the carrier, so no asset row is minted or cited here.

## §D. Functional Prototype Sprint

Function Visibility Matrix (from FS-005 §8):

| Element | Visibility | Prototype expression |
|---------|------------|----------------------|
| Anchor pad (single decision) | IMMEDIATE | 8-anchor pad on `${surface.page}` with `${mood.scale}` fills, anchors ≥44pt |
| Intensity + tag adjustment | CONTEXTUAL | `${surface.section}` lane band 56pt plus wrapping chips, subordinate to pad |
| Week strip + streak | SECONDARY | quiet evidence dock below the decision, day cells ≥44pt |
| Insight teaser | SECONDARY | single `${surface.card}` teaser to WF-008, never bidding first |
| Note branch link | RARE | text/voice branch link off the adjustment group |
| Toolbar gear | SECONDARY | 44pt gear to WF-011, persistent chrome |

State sequence: P0 unlogged day → pad answers single mood tap with highlight plus tick → intensity plus tags → Save → streak tick plus teaser refresh, stay on Today; P1 widget preset arrival → anchor pre-selected → one Save completes; P2 save-failed → inline Retry with selections intact, second failure offers keep-draft-and-continue; P3 mic-denied → voice chip swaps to text link plus Settings path; P4 day-0 state → instrument plus value preview plus first-tap coaching, never blank.

Task path: tap or swipe anchor across the carousel with snap (tap is the single-pointer equivalent of swipe) → slide lane or tap-to-position (tap-to-position plus Back/Next stepping is the single-pointer equivalent of the arc drag) → tap chips, or drag a chip onto the entry (tap toggles identically — the single-pointer equivalent of the drag) → tap Save or hold-to-save (tap is the single-pointer equivalent of hold) → streak tick. Recovery path: inline Retry on Save; emotion-over-limit gentle refuse; note-too-long trim guidance; mic-denied text fallback.

Risks: competing panels splitting the opening second (mitigated — dashboard rejected; teaser and strip subordinate by contract); thumb fatigue on small phones (mitigated — ≥44pt anchors, 56pt lane, wrapping chips, no horizontal overflow at 390pt); VoiceOver gesture gap (mitigated — adjustable intensity, labeled anchors, identical save path).

§D navigation targets: WF-006 (History via tab and strip overflow), WF-008 (Insights via teaser), WF-011 (Settings via gear). No other WF id is named as a target.

## §E. Prototype Comparison + State Matrix

Per-candidate critique: T1 is the most reachable — carousel keeps all 8 anchors thumb-close without grid density — but needs the peek affordance to teach swipeability. T2 is the fastest — selection and intensity in one gesture — but risks discoverability for users who only tap. T3 is the clearest — two deliberate beats with an unmissable commit — but adds a beat the other two fold into gesture.

Remove 30% result: removing the week strip would erase continuity evidence and weaken return habit — the strip stays docked and quiet rather than removed; the removable 30% is instead the teaser skeleton's extra copy, trimmed to one line.

Power User result: power users repeat one anchor plus Save daily — T2's single-gesture path wins the 200th check-in, so the approved instrument keeps swipe-to-set live alongside tap even though T1 wins the arrival frame.

Comparison + recommendation: T1 recommended as the arrival composition (carousel single-decision owns the first second per EI-001), with T2's swipe-intensity adopted as the gesture layer and T3's explicit Save retained as the commit — the three concepts compose rather than compete, and the dashboard counter-hypothesis stays rejected per FS-005 §8.

7-state table:

| State | Expression on WF-005 |
|-------|----------------------|
| First Visit | day-0 instrument plus value preview plus first-tap coaching (Skip fast-path landing) |
| Returning | logged or unlogged instrument plus strip plus teaser (resting state) |
| Loading | cold-render skeleton for teaser only, appearing after 200ms and capped so layout never shifts; pad renders instantly from cache |
| Empty | day-0 coaching state, never a blank screen |
| Success | saved entry plus haptic plus streak tick plus teaser refresh |
| Error | save-failed → inline Retry on Save row, selections intact |
| Disabled | microphone denied → voice chip swaps to text link with Settings path |

touch target row: anchors ≥44pt (same area enlarged); lane 56pt with ≥44pt thumb; chips 36pt height / 44pt min-width; day cells ≥44pt; teaser card one 44pt+ target; tabs and gear ≥44pt. Touch-target ladder per _app-wide-patterns.md §1.8: every tappable ≥44pt with 8pt separation.

Layout variants (≥1 for Medium/Dense): Variant A — compact phone (390pt): carousel pad with snap and peeking neighbors inside 16pt side margins, lane plus chips stacked, strip plus teaser below fold of attention, tab bar persistent. Variant B — large phone / landscape: same order with wider margins, lane spans full width minus 16pt margins, strip scrolls horizontally within margins.

## §F. UX Direction Gate

Decision: Approve Concept T1 (carousel single-decision) with T2 gesture layer and T3 explicit commit — cite Fitts (oversized pad plus 56pt lane in lower-middle thumb reach minimizes acquisition time for the ≤5 s budget), Hick (one visible decision with progressive adjustment keeps choice time at floor on low-energy evenings), Gestalt similarity (single app-wide action color reserved for Save so color always means commit), and Apple HIG (44pt floors, swipe and hold each paired with tap equivalents). The dashboard-home counter stays rejected per FS-005 §8: equal-weight panels split the opening second three ways while depth one tab away survives.

Archive §B: three concepts — carousel vs arc vs guided commit, dashboard rejected.
Archive §C: tiers and EI-001 fidelity verified across all three; no hero slot.
Archive §D: 5-second task path with pointer equivalents and four recoveries prototyped.
Archive §E: T1 arrival approved with T2 gesture plus T3 commit composed in.

## §G. Approved Wireframe

Screen value sentence: Log today in seconds on the worst evening, then see the habit accumulate without being asked to browse.
Primary meaning and action: Meaning — today is loggable in one decision; action — pick a mood, refine, Save.
Minimum evidence visible now: Anchor pad, intensity plus tag adjustment, Save, week strip plus streak, single insight teaser, tab bar, gear.
Supporting and deferred information: Strip and teaser support continuity below the decision; note branch, correlations, exports — deferred to branch, WF-008, WF-010.
Dominant information carrier: The playable instrument (pad plus gesture lane), sole protagonist of the first viewport.
Grouping map and relationship type: Four groups — decision (pad), adjustment (lane plus tags), evidence (strip plus streak), discovery (teaser); relationship — dominance gradient (decide, refine, witness, discover).
Container inventory with justification: `${surface.page}` base with `${surface.section}` lane band and `${surface.card}` teaser keeps tonal hierarchy without card-stack boxing; or [Component: Standard Card §4.1] for the teaser and [Component: Tab Bar §2] for chrome.
Open-space role: Open space between adjustment and evidence separates doing from witnessing so the teaser never bids against the check-in.
Overload / long-content strategy: Long content scrolls beneath floating chrome; teaser skeleton reserves identical layout while computing; chips wrap instead of overflowing.
Empty-state value and next action: Day-0 coaching plus value preview with the instrument live — next action is the first tap, never a blank.
Visual Hierarchy #1 → #4 (eye-priority order): #1 anchor pad → #2 intensity plus tags → #3 Save → #4 strip, teaser, chrome.
Content Zones Map (A/B/C/D): Zone A anchor pad; Zone B adjustment plus Save; Zone C teaser discovery; Zone D strip plus tab bar plus gear (Action/Medium).
ASCII layout with component references:
```
+----------------------------------+
|  greeting ${text.secondary} [gear|
|  +----------------------------+  |
|  | pad carousel (8 ≥44pt)     |  |
|  +----------------------------+  |
|  [ lane 56pt ${surface.section}] |
|  [ chips §10.3 36/44pt ]         |
|  [ Save §3.1 52pt ]              |
|  [ strip: 7 cells ≥44pt ]        |
|  [ teaser card §4.1 → WF-008 ]   |
|  [ tab bar §2: Today/Hist/Ins ]  |
+----------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Primary Button §3.1], [Component: Standard Card §4.1], [Component: Tab Bar §2], [Component: Tag / Chip §10.3], [Component: Icon Button §3.4].
Layout variants (≥1 for Medium/Dense): Variant A compact phone stacked as drawn; Variant B large phone / landscape with wider margins and identical group order.
Meaning-group cap note: 4 groups (≤4 cap satisfied exactly).
Thumb-zone note: pad plus Save sit lower-middle in thumb reach; top-placed gear carries a reachability fallback via the tab bar path.
Link-color note: single app-wide action color `${action.primary}` used only for Save and the teaser CTA; mood fills use `${mood.scale}` with labels, never the action hue.
A11y notes: every tappable meets the 44pt touch target floor with 8pt spacing (_app-wide-patterns.md §1.8); anchors labeled with adjustable lane and Back/Next equivalents for the identical 5-second task, and keyboard focus travels the visual order from pad through adjustment to Save (_app-wide-patterns.md §1.1); text holds 4.5:1 with large labels at 3:1 and UI components at 3:1 (_app-wide-patterns.md §1.3); Dynamic Type scales to 200% with wrapping rows and no clipping (_app-wide-patterns.md §1.2); haptic pairs with visual tick, never vibration alone; Reduce Motion swaps transitions for cross-fade (_app-wide-patterns.md §1.4).
Entry/exit: entry — tab Today root, WF-021 landing, widget tap with preset or blank, WF-027 handoff, WF-002 Skip empty-day; exit — tab to WF-006 / WF-008, gear to WF-011, day-tap scrolls strip without navigating; back — tab root backgrounds, no pop stack.
Source cites: Source UC-001, Source EI-001, Owner F-001 (intensity, emotions, tags, notes advance the companion logging functions alongside).
Touch-target row: touch target ladder — anchors ≥44pt, lane 56pt / thumb ≥44pt, chips 36pt by 44pt min, day cells ≥44pt, teaser 44pt+, tabs and gear ≥44pt; nothing below 44pt.
