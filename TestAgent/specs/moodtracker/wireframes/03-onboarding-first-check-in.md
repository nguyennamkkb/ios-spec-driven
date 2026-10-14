**Design System**: VD-001 (derive) — Archetype: Action, Density: Light (Zone C as Proof allowed: the coached-instrument evidence slot).

# WF-003 — Onboarding First Check-In (OB-2)

**Screen**: `WF-003`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-003 | FS-003 | UC-011 | EI-001 | F-026 | Action |

First Glance restate: one coached question plus the mood pad owns the viewport — the day-0 newcomer meets exactly one guided decision and converts it into the first saved entry. Intensity and tags arrive as later beats only after a mood exists; Save answers the flow once a mood is chosen and never shouts before anything is decided. No typing is demanded anywhere on this pass.

Scan Trace mapping: time-aware greeting plus question (orientation) → coaching hint aimed at the pad (first-gesture guidance) → mood pad anchors (decision) → intensity lane as second beat (refinement) → tag row as third beat (context) → Save in the thumb zone (commit) → Back as quiet escape.

Screen Value Contract restate: the saved-entry confirmation names F-026 — haptic tick plus streak increment turns the onboarding promise into a persisted day-0 entry the newcomer can revisit, and the entry ID carries forward as context for WF-004.

## §B. Divergent Composition Concepts

- Concept G1 — Progressive beats: question plus pad visible at arrival; intensity lane reveals after a mood exists; tag row reveals after intensity; Save arms once a mood is chosen with middle-intensity default. Structural axes: composition single-question guided stack; disclosure strictly progressive (one decision at a time); navigation forward-to-save with Back escape. informed-by: visual-research/b1-thumb-instrument/ANALYSIS.md (row instrument_10 — guided single question with explicit commit, slide first then commit). differs-by: commitment pacing (progressive reveal vs all-visible slide-then-commit).
- Concept G2 — Anchored mirror instrument: pad plus chosen-anchor mirror (enlarged anchor with inline label) always co-visible; intensity and tags dock beneath the mirror once a mood exists so confirmation needs no detour screen. Structural axes: composition object-centric instrument with inline result; disclosure progressive with a persistent mirror; navigation same forward-to-save shape. informed-by: visual-research/b1-thumb-instrument/ANALYSIS.md (row instrument_07 — inline result removes a confirmation step, continuous gesture maps intensity). differs-by: interaction model (mirror-backed tap flow vs drag-arc gesture).

## §C. Low-Fi Structural Evidence

Substance check: G1 vs G2 differ on disclosure architecture (staged reveal vs persistent mirror) and interaction model (beat-sequenced vs mirror-backed), not reskin — both keep FS-003 §8 tiers (pad IMMEDIATE, lane and tags PROGRESSIVE, Save CONTEXTUAL, Back SECONDARY) and both reject the everything-visible wall neutrally (no simultaneous control wall in either). EI-UC fidelity: EI-001 single-action dominance holds in both (pad owns arrival in each); UC-011 first-check-in-is-real holds (Save persists a genuine day-0 entry in both, never a demo).

Hero slot: AST-002 (role evidence, aspect 4:3, see wireframes/_asset-registry.md) — the guided pad with transient coaching pointer and enlarged anchor, carried as the coaching-evidence band above the live pad in both concepts at identical size.

## §D. Functional Prototype Sprint

Function Visibility Matrix (from FS-003 §8):

| Element | Visibility | Prototype expression |
|---------|------------|----------------------|
| Coached question + mood pad | IMMEDIATE | `${type.headline}` question plus anchor pad on `${surface.page}`, anchors ≥44pt |
| Intensity lane | PROGRESSIVE | 56pt lane revealing as second beat, thumb ≥44pt |
| Tag row | PROGRESSIVE | chips 36pt height / 44pt min-width as third beat |
| Save | CONTEXTUAL | `${action.primary}` Save 52pt, pinned thumb zone, armed on mood |
| Back | SECONDARY | quiet text action, 44pt min |

State sequence: P0 arrival from WF-024 → question plus pad → mood tap → lane beat → optional tags → Save → entry persists with haptic → WF-004 carrying entry ID; P1 save-failed → inline Retry with selections intact → second failure offers Continue-without-saving to WF-004 with pending flag; P2 tag-over-limit → gentle refuse of the fourth toggle with hint, no error state; P3 Back → WF-024 with goal/time answers preserved; P4 VoiceOver arrival → the transient coaching hint is mirrored in the pad's accessibility hint so first-tap guidance survives without sight.

Task path: tap mood anchor (tap; swipe-across-pad also selects — single-pointer equivalent is the tap itself) → slide lane (slide; single-pointer equivalent is tap-to-position on the lane plus Back/Next stepping per the assistive path) → tap up to 3 chips plus primary emotion (taps) → tap Save (tap; hold-to-save also commits — tap is the single-pointer equivalent) → WF-004. Recovery path: save-failed inline Retry; over-limit gentle refuse; Back preserves everything.

Risks: novelty-loaded abandonment mid-beats (mitigated — Save stays armed with middle default so one tap can finish); lane discovered late (mitigated — lane animates in on mood select with the coaching hint); Save tapped with no mood (mitigated — Save arms only on mood; pre-mood tap nudges back to the pad, never an error).

§D navigation targets: WF-004 (Notify permission via save), WF-024 (Reminder Time via Back). No other WF id is named as a target.

## §E. Prototype Comparison + State Matrix

Per-candidate critique: G1 protects the first save best for novelty-loaded newcomers — one decision at a time, nothing to scan — but hides the shape of the full check-in until beat two. G2 shows the mechanism's full shape earlier via the mirror and removes any confirmation doubt, at the cost of a busier arrival frame that risks reading as a wall on small phones.

Remove 30% result: removing the transient coaching hint would leave first-tap guidance to chance — the hint stays as the load-bearing 30% and dismisses after first gesture.

Power User result: power users finish in one tap plus Save (middle default) under both concepts; G1's armed-Save path is marginally faster, so G1 wins the power-user read.

Comparison + recommendation: G1 recommended — progressive beats guard the one metric this screen owns (first save), the bare Today instrument waits one step beyond for returners, and the mirror's inline-label learning is kept as a refinement inside G2's record, not lost.

7-state table:

| State | Expression on WF-003 |
|-------|----------------------|
| First Visit | coached question plus pad with transient hint (resting state) |
| Returning | Back-return from WF-004 restores selections intact, no duplicate entry |
| Loading | N/A — fully local render, nothing fetches |
| Empty | N/A — first-run screen has no history to be empty of |
| Success | entry persisted plus haptic tick plus streak increment → WF-004 |
| Error | save-failed → inline Retry on Save, selections preserved |
| Disabled | N/A — nothing requested here; microphone option absent on this pass |

touch target row: anchors ≥44pt (same hit area when enlarged); lane 56pt with ≥44pt thumb; chips 36pt height / 44pt min-width; Save 52pt; Back 44pt min. Touch-target ladder per _app-wide-patterns.md §1.8: every tappable ≥44pt with 8pt separation; chip rows wrap instead of crowding.

Layout variant: Light density — single variant required: progressive-beats (G1) default; mirror-instrument (G2) kept as the small-phone caution record. No Medium/Dense obligation.

## §F. UX Direction Gate

Decision: Approve Concept G1 (progressive beats) — cite Cowan (working memory holds roughly four chunks; one guided decision per beat keeps novelty-loaded newcomers inside capacity where a simultaneous wall overflows it), Hick (a single visible decision minimizes choice time on the screen that owns the first save), and Apple HIG (touch-hold and swipe actions ship with tap equivalents so the gesture vocabulary never strands single-pointer users). The everything-visible wall stays rejected per FS-003 §8: control walls abandon day-0 users while progressive beats protect the first save.

Archive §B: two concepts — progressive beats vs mirror instrument, save path identical.
Archive §C: tiers and EI-001 fidelity verified; hero AST-002 constant across concepts.
Archive §D: armed-Save plus inline-retry recovery prototyped with pointer equivalents.
Archive §E: G1 recommended; coaching hint retained as load-bearing element.

## §G. Approved Wireframe

Screen value sentence: Turn the onboarding promise into a real saved day-0 entry in one guided pass with no typing.
Primary meaning and action: Meaning — your first check-in is happening now, guided; action — pick a mood, refine, Save.
Minimum evidence visible now: Coached question, mood pad, progressive lane and tags, armed Save, quiet Back.
Supporting and deferred information: Coaching hint supports the first gesture then dismisses; note branch deferred to WF-005; streak detail deferred to WF-004 context.
Dominant information carrier: The guided instrument itself (pad first, lane second, tags third).
Grouping map and relationship type: Three groups — coached question, guided instrument, commit-plus-escape; relationship — beat sequence (decide, refine, confirm).
Container inventory with justification: Instrument rides bare `${surface.page}` with a `${surface.section}` lane band so the gesture surface reads continuous; or [Component: Primary Button §3.1] for Save.
Open-space role: Open space between beats paces the guidance so each decision arrives alone.
Overload / long-content strategy: No overload — beats reveal instead of stacking; tag row wraps, never scrolls under the home indicator.
Empty-state value and next action: No empty state — first-run instrument; next action is mood tap then Save.
Visual Hierarchy #1 → #4 (eye-priority order): #1 coached question plus pad → #2 intensity lane (on reveal) → #3 Save → #4 Back.
Content Zones Map (A/B/C/D): Zone A question plus pad; Zone B Save; Zone C AST-002 coaching-evidence band; Zone D Back (Action/Light with Zone C as Proof).
ASCII layout with component references:
```
+----------------------------------+
|  greeting + question             |
|  [AST-002 hint band §10.2]       |
|  +----------------------------+  |
|  | mood pad (8 anchors ≥44pt) |  |
|  +----------------------------+  |
|  [ intensity lane 56pt ]         |
|  [ tag chips 36/44pt ]           |
|                                  |
|  [ Save §3.1 52pt ]  [Back 44pt] |
+----------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Primary Button §3.1], [Component: Image §10.2], [Component: Tag / Chip §10.3].
Layout variants (≥1 for Medium/Dense): N/A — Light screen; progressive-beats default recorded, mirror variant kept as fallback note.
Meaning-group cap note: 3 groups (≤4 cap satisfied).
Thumb-zone note: Save pinned lower-middle in thumb reach; Back sits left-handed reachable as the fallback escape.
Link-color note: single app-wide action color `${action.primary}` used only for Save; mood anchors use the `${mood.scale}` fills with labels, never the action hue.
A11y notes: every tappable meets the 44pt touch target floor with 8pt spacing (_app-wide-patterns.md §1.8); anchors carry VoiceOver labels with adjustable-lane equivalents so assistive tech completes the identical task, and the transient coaching hint is duplicated in the pad's accessibility hint so the first gesture is coached by ear as well as by eye (_app-wide-patterns.md §1.1); text holds 4.5:1 with large/question text at 3:1 (_app-wide-patterns.md §1.3); Dynamic Type scales to 200% with wrapping rows (_app-wide-patterns.md §1.2); haptic tick pairs with a visual confirmation, never signal-by-vibration alone; Reduce Motion swaps reveal motion for cross-fade (_app-wide-patterns.md §1.4).
Entry/exit: entry — WF-024 Continue with goal and reminder-time answers; re-entry after save impossible; exit — save to WF-004 carrying the first-entry ID, Back to WF-024 with answers intact; back — pops to WF-024, no data loss.
Source cites: Source UC-011, Source EI-001, Owner F-026 (selection beats advance the companion logging functions alongside).
Touch-target row: touch target ladder — anchors ≥44pt, lane 56pt / thumb ≥44pt, chips 36pt by 44pt min-width, Save 52pt, Back 44pt min; nothing below 44pt.
