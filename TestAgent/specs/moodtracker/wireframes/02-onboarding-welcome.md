**Design System**: VD-001 (derive) — Archetype: Action, Density: Light (Zone C as Proof allowed: the speed-proof hero band).

# WF-002 — Onboarding Welcome (OB-1)

**Screen**: `WF-002`

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-002 | FS-002 | UC-011 | EI-005 | F-024 | Action |

First Glance restate: the 3-second promise plus its frozen proof wins the first second — a newcomer must grasp that check-in costs seconds and see the mechanism before facing any decision. Get Started follows comprehension as the single next step; Skip waits quietly as a valid fast path. Nothing about permissions or price appears here, per EI-005 value-before-ask.

Scan Trace mapping: promise headline (fixation) → speed-proof hero band AST-001 (verification) → cost line naming the short guided path (expectation) → Get Started in the thumb zone (commit) → Skip as quiet text (escape).

Screen Value Contract restate: promise plus hero plus Get Started plus Skip all visible without scrolling; the hero's three frozen frames name F-024 as value proof — a reader who sees mood → intensity → saved needs no account, permission, or testimonial to believe the habit costs seconds.

## §B. Divergent Composition Concepts

- Concept W1 — Editorial proof stack: headline, hero band, cost line, and actions in one vertical editorial column; Get Started full-width above quiet Skip. Structural axes: composition single-column editorial; disclosure immediate proof then contextual action; navigation linear forward with text escape; mental model read-then-accept in place (proof and commit share one reading flow). informed-by: visual-research/b3-guided-checkin/ANALYSIS.md (row guided_04 — editorial value proof then capability ask, value-before-permission ordering). differs-by: proof strategy (frozen mechanism frames vs illustrated value scene).
- Concept W2 — Proof plus docked action bar: identical proof column but the action pair pinned to a bottom dock above the home indicator, separated from the proof by open space so starting reads as accepting verified value. Structural axes: composition proof-then-dock split; disclosure same tiers with stronger spatial separation; navigation same linear path with a harder-to-miss commit; mental model verify-then-transact (reading ends, a distinct commit act begins). informed-by: visual-research/b1-thumb-instrument/ANALYSIS.md (row instrument_05 — single-question editorial with quiet secondary, one decision per viewport). differs-by: commitment pacing (docked commit vs inline flow commit).

## §C. Low-Fi Structural Evidence

Substance check: W1 vs W2 differ on composition (inline vs docked commit) and commitment pacing, not reskin — both keep the FS-002 §8 tiers (promise IMMEDIATE, Get Started CONTEXTUAL, Skip SECONDARY) and both reject the social-proof anchor neutrally (no ratings or quotes in either). EI-UC fidelity: both hold EI-005 (no permission or paywall element present) and UC-011 chain-head behavior (Skip exits to WF-005 with defaults; Get Started advances to WF-022).

Hero slot: AST-001 (role evidence, aspect 4:3, see wireframes/_asset-registry.md) — three frozen check-in frames as mechanism proof in Zone C, present in both concepts at identical size so the comparison tests layout, not art.

## §D. Functional Prototype Sprint

Function Visibility Matrix (from FS-002 §8):

| Element | Visibility | Prototype expression |
|---------|------------|----------------------|
| Promise headline + speed-proof hero | IMMEDIATE | `${type.headline}` promise plus AST-001 band on `${surface.page}` |
| Get Started | CONTEXTUAL | `${action.primary}` full-width button, 52pt height, thumb zone |
| Skip | SECONDARY | quiet text action, 44pt min touch target |

State sequence: P0 First Visit proof read → Get Started → WF-022; P1 convinced reader → Skip → WF-005 empty-day with defaults, no permission asked; P2 Returning deep-link arrival is impossible (flag; links land on WF-005) so the prototype guards the chain-head invariant.

Task path: read promise (non-interactive) → scan hero frames (non-interactive, tap does nothing) → tap Get Started (tap only; no swipe, no long-press, so no single-pointer equivalent owed beyond the tap itself) → WF-022. Recovery path: Skip is the escape, not an error — no failure state exists since advance is local; accidental Skip is recoverable by completing onboarding-equivalent setup later from WF-005 chrome.

Risks: hero mistaken for tappable carousel (mitigated — no page indicator, no chevrons, decorative framing); Skip competing with Get Started (mitigated — text treatment, single app-wide action color reserved for Get Started); small-phone scroll pressure (mitigated — docked actions clear the home indicator; no-scroll acceptance); largest-text growth (mitigated — at 200% the proof column may scroll while the dock stays pinned, so the commit never leaves the thumb zone).

§D navigation targets: WF-022 (Value Reel via Get Started), WF-005 (Today via Skip). No other WF id is named as a target.

## §E. Prototype Comparison + State Matrix

Per-candidate critique: W1 reads as one calm argument and keeps proof and action adjacent, but on short phones the inline Skip can drift toward the home indicator. W2 guarantees thumb-zone commit on every phone and makes acceptance-of-value physically distinct from reading, at the cost of a dock chrome the Light screen otherwise avoids.

Remove 30% result: removing the cost line would leave the guided path ahead unnamed and raise abandonment at WF-022 — the honest cost line stays as load-bearing copy.

Power User result: power users Skip — W2's docked Skip with equal dignity serves them fastest without punishing first-timers, so W2 wins the power-user read.

Comparison + recommendation: W2 recommended — docked commit plus quiet Skip satisfies the 5-second comprehension budget and the no-scroll acceptance on the smallest phone, while W1's editorial adjacency survives inside W2's proof column.

7-state table:

| State | Expression on WF-002 |
|-------|----------------------|
| First Visit | promise + hero + actions, no-scroll (resting state) |
| Returning | impossible by flag — deep links land on WF-005 instead |
| Loading | N/A — static copy renders with the gate, nothing fetches |
| Empty | N/A — narrative screen has no data surface |
| Success | advance to WF-022 (Get Started) or WF-005 with defaults (Skip) |
| Error | N/A — local advance cannot fail |
| Disabled | N/A — nothing requested here |

touch target row: Get Started 52pt height full-width (exceeds the 44pt floor); Skip 44pt min; headline and hero non-interactive. Touch-target ladder per _app-wide-patterns.md §1.8: every tappable ≥44pt with 8pt separation.

Layout variant: Light density — single variant required: docked-action (W2) as default; editorial-inline (W1) as the short-phone fallback record. No Medium/Dense obligation.

## §F. UX Direction Gate

Decision: Approve Concept W2 (proof plus docked action bar) — cite Fitts (large full-width commit in the lower-middle thumb reach minimizes acquisition time for the single decisive tap), Hick (one primary action plus one quiet escape keeps decision time at floor for novelty-loaded first-runners), and WCAG (44pt floors plus a non-color distinction between Get Started and Skip so the escape never competes by hue alone). The social-proof anchor stays rejected per FS-002 §8: verification converts better than endorsement at entry.

Archive §B: two concepts — editorial stack vs docked action bar, proof identical.
Archive §C: tiers and EI-005 fidelity verified; hero AST-001 constant across concepts.
Archive §D: local-advance path with Skip escape prototyped; no-scroll acceptance held.
Archive §E: W2 recommended; cost line retained as load-bearing copy.

## §G. Approved Wireframe

Screen value sentence: Believe the 3-second check-in before granting anything, then start or skip with equal dignity.
Primary meaning and action: Meaning — this habit costs seconds and stays private on-device; action — Get Started, or Skip to Today.
Minimum evidence visible now: Promise headline, AST-001 three-frame proof band, cost line, Get Started, Skip — all without scrolling.
Supporting and deferred information: Privacy line supports the promise inline; Value Reel depth, goal, reminder-time, paywall — all deferred to WF-022 and beyond.
Dominant information carrier: Editorial copy plus the evidence hero band (proof first, then the shape of what follows).
Grouping map and relationship type: Two groups — proof block (headline + hero + cost) and action dock (Get Started + Skip); relationship — sequential acceptance (read, then commit or escape).
Container inventory with justification: No card container — bare `${surface.page}` with `${surface.section}` proof band keeps one glance unbroken; or [Component: Primary Button §3.1] for Get Started.
Open-space role: Open space between proof and dock separates verification from commitment so starting feels like accepting proven value.
Overload / long-content strategy: No overload — Light screen, no scroll at reference size; Dynamic Type growth wraps copy, never truncates.
Empty-state value and next action: No empty state — narrative screen; next action is Get Started or Skip.
Visual Hierarchy #1 → #4 (eye-priority order): #1 promise headline → #2 AST-001 proof band → #3 Get Started → #4 Skip.
Content Zones Map (A/B/C/D): Zone A promise headline; Zone B Get Started dock; Zone C AST-001 proof band; Zone D Skip + privacy line (Action/Light with Zone C as Proof).
ASCII layout with component references:
```
+----------------------------------+
|  promise headline ${type.headline}|
|  privacy line ${text.secondary}  |
|  +----------------------------+  |
|  | AST-001 proof band (4:3)   |  |
|  | [Image §10.2]              |  |
|  +----------------------------+  |
|  cost line ${text.secondary}     |
|                                  |
|  [ Get Started §3.1 52pt ]       |
|  [ Skip (text, 44pt min) ]       |
+----------------------------------+
```
Component list citing _common-components.md §X.Y: [Component: Primary Button §3.1], [Component: Image §10.2].
Layout variants (≥1 for Medium/Dense): N/A — Light screen; default docked-action variant recorded, editorial-inline kept as fallback note.
Meaning-group cap note: 2 groups (≤4 cap satisfied).
Thumb-zone note: Get Started sits lower-middle in thumb reach; Skip as text fallback needs no reachability aid.
Link-color note: single app-wide action color `${action.primary}` used only for Get Started; Skip is `${text.secondary}` text, never the action hue.
A11y notes: every tappable meets the 44pt touch target floor with 8pt spacing (_app-wide-patterns.md §1.8); body text holds 4.5:1 and large headline 3:1 (_app-wide-patterns.md §1.3); Dynamic Type scales to 200% with wrapping, no clipping (_app-wide-patterns.md §1.2); hero marked informative with alt text, VoiceOver order headline → hero → actions (_app-wide-patterns.md §1.1); Reduce Motion swaps any transition for cross-fade (_app-wide-patterns.md §1.4).
Entry/exit: entry — WF-001 first-run route, chain head, no re-entry after completion; exit — Get Started to WF-022, Skip to WF-005 empty-day with defaults; back — none (system back backgrounds).
Source cites: Source UC-011, Source EI-005, Owner F-024 (Skip advances the companion fast-path function alongside).
Touch-target row: touch target ladder — Get Started 52pt, Skip 44pt min, hero/headline non-interactive; no element below 44pt.
