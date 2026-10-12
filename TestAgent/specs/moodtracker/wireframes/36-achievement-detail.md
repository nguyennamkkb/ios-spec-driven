# Wireframe — WF-036 Achievement Detail

**Screen**: `WF-036`
**Owner FS**: `FS-036` Achievement Detail | **Source UC**: UC-028 | **Source EI**: EI-005 | **Owner F**: F-049 | **Archetype**: Consumption | **Importance**: Supporting | **Density**: Light | **Group**: g9

## §A. Domain + Sources

Domain scope: G9 Motivation System — single-badge reading surface: honored hero with title and date, criteria or progress-to-unlock evidence, share and return moves.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-036 | Achievement Detail | FS-036 | UC-028 | EI-005 | F-049 | Consumption | IMMEDIATE: badge hero section; CONTEXTUAL: criteria section; SECONDARY: actions section |

**Selected direction First Glance (from Design_Direction)**: streak and progress persist as ambient proof and never alarm.
**Wireframe structural interpretation**: the earned object dominates as honor, not pressure; criteria explain beneath; share and return follow last; locked badges show progress-to-unlock with share quietly disabled.

**EI-005 Scan Trace**: 1. Focal (badge hero) → 2. Supporting (title plus date) → 3. Decision (share or return) → 4. Primary action (share tap or back) → 5. Peripheral (progress-to-unlock for locked).
**Wireframe compositional mapping**: Zone A carries the hero object; Zone B carries key info plus the share move; Zone C carries detailed criteria content.

**Screen Value Contract**: primary value is honoring one badge with its story; minimum evidence is hero disc, title, and date or progress; supporting information is criteria lines; deferred information is the full wall on WF-035. Dominant carrier is the hero object with evidence below.

Entry: from WF-035 via badge cell with badge param; from the celebration surface via view-details control with badge param. Exit: back returns to WF-035 with states refreshed; share opens the system surface.

## §B. Divergent Composition Concepts

Concept A — Honor-first detail (composition: hero disc plus title plus date, then criteria lines, then share plus return; interaction: read then act; hierarchy: object first, evidence second, moves last; disclosure: progress-to-unlock inline for locked; navigation: drill from WF-035; mental model: object-centric honor). Share enables for unlocked only.

Concept B — Effort-first driver (composition: progress-to-unlock meter hero above a compact badge line, criteria as checklist, share beside the meter; hierarchy: remaining effort first; disclosure: earned history collapsed; navigation: same drill; mental model: outcome-centric next-goal). Differs from A on hierarchy (meter first vs hero first), tone (drive vs honor), and earned-badge reading (checklist vs celebration).

## §C. Low-Fi Structural Evidence

Concept A check: distinct on honor hierarchy; neutral; EI-005 fidelity holds (earned reads as honor, locked as calm progress); UC-028 fidelity holds (hero, criteria, date, share, return placed). Pass.

Concept B check: structurally distinct (meter hero); neutral; EI-005 fidelity fails (effort-first pressures; earned badges read as finished chores); UC fidelity holds but tone contradicts the never-alarm thesis. Pass with fidelity failure recorded.

Candidate selection input: prototype Concept A; Concept B loses because pressure framing punishes both earned and locked states, which this detail exists to avoid.

## §D. Functional Prototype Sprint

Prototype: FS-036 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here unlocked-versus-locked duality plus disabled-share gating plus celebration-entry make the reading path state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| View achievement detail (F-049) hero | IMMEDIATE | high | high | hero zone | the honored object answers the screen |
| Criteria or progress evidence | CONTEXTUAL | high | medium | beneath hero | explains how the badge was or will be earned |
| Share badge | SECONDARY | low | medium | actions zone | after-reading move for unlocked only |
| Return to wall (supporting F-048) | SECONDARY | medium | medium | actions zone | closes the reading loop |

State Sequence: P0 entry with badge param → P1 Loading (skeletons over hero and criteria) → P2 Success content (hero plus criteria or progress plus actions) → P3 share tap on unlocked with [Progress Inline §2.7] → P4 system share surface opens with the badge image plus [Toast §2.1]. Locked path shows progress-to-unlock with share disabled. Load failure shows the retry card with [Recovery §5.2 Retry button]; unresolvable identifiers route to Error, never to blank.

Task Path: read path is zero taps; share path is 1 tap; return path is 1 tap or system back. All steps are single-pointer taps; no gesture-only step.

Function Placement + Disclosure Model: hero stays visible; criteria stay contextual; share and return stay secondary; progress-to-unlock appears for locked only; wall browsing defers to WF-035.

Risks: share-on-locked confusion (mitigated by disabled state with reason); celebration-to-detail context loss (mitigated by landing with the earned badge heroed); image-render delay (mitigated by inline progress on share).

## §E. Prototype Comparison

Concept A critique: strengths are honor-first reading with calm locked progress; weakness is lower motivational push, correct for this thesis. Concept B critique: strengths are drive toward next goals; weaknesses are pressure tone and chore-framed earned badges.

Remove 30% stress test: removed the progress ring visual (kept progress as a text line) and the back-to-wall text button (chrome back covers return); hero plus criteria plus share remain. Result: honor intact; redundant return chrome deferred.

Power User stress test: repeat badge visits are read-only with zero cost; share stays one tap; return preserves wall filter and position. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Earned tone | honor | finished chore |
| Locked tone | calm progress | deficit pressure |
| Share reachability | 1 tap | 1 tap |

Recommendation: Concept A wins; allocated as WF-036.

Seven-state coverage: First Visit shows the hero with a one-line orientation; Returning reloads the badge record fresh; Error shows the retry card; Loading shows hero plus criteria skeletons; Empty never applies structurally (unresolvable identifiers route to Error); Success is the honored hero plus evidence; Disabled covers share-on-locked with reason.

## §F. UX Direction Gate

Decision: Approve Concept A as WF-036. Evidence complete: rationale plus Low-Fi (§C) plus prototype sequence (§D) plus matrix plus Remove 30% plus Power User (§E). Laws cited: Gestalt similarity (unlocked versus locked treatments consistent); Hick's law (one share, one return); Cowan cap (3 groups); Fitts's law (share and return 44pt minimum); WCAG touch and contrast floors; Apple HIG detail-reading order. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-036 honors one badge with its title, date, and criteria, offering share for unlocked and calm progress for locked.
Primary meaning and action: the badge story is the meaning; share (or return) is the action.
Minimum evidence visible now: hero disc, title, unlocked date or progress line.
Supporting and deferred information: supporting is criteria lines; deferred is the full wall on WF-035.
Dominant information carrier: hero object with evidence below.
Grouping map and relationship type: hero groups disc with title and date by common region; criteria group by similarity as evidence; share groups with return by proximity as after-reading moves.
Container inventory with justification: one container for the hero honor (semantic boundary of the object) plus one for criteria (evidence boundary); actions unboxed as moves, justified because moves must not read as content.
Open-space role: space between hero and criteria marks honor-versus-evidence; space before actions marks reading-versus-acting.
Overload / long-content strategy: Light density fits without scroll at default size; long criteria scroll with actions reachable; large text wraps without overlap.
Empty-state value and next action: no structural empty state; unresolvable identifiers route to Error with Retry and return.
Visual Hierarchy #1 → #4 (eye-priority order): #1 badge hero disc; #2 title plus date line; #3 criteria or progress line; #4 share plus return controls.
Content Zones Map (A/B/C/D): Consumption archetype — Zone A Hero object (disc plus title); Zone B Key Info plus CTA (date plus share); Zone C Detailed Content (criteria); Zone D not required by this archetype.
ASCII layout with component references: top bar [Component:navBar §1]; hero disc with title [Component:badge §8.6]; date or progress line; criteria lines; share control [Component:btnSecondary §3.2]; return control; skeletons [Component:skeleton §12.4].
Component list citing _common-components.md §X.Y: navBar §1, badge §8.6, btnSecondary §3.2, skeleton §12.4, progressInline §8.7, toast §8.1.
Layout variants (≥1 for Medium/Dense): Light density ships one variant plus a large-text variant where the hero scales and criteria wrap with actions still reachable.
State matrix (7 states): First Visit — hero plus orientation; Returning — fresh record; Error — retry card; Loading — hero plus criteria skeletons; Empty — none structurally (stated); Success — honored hero plus evidence; Disabled — share-on-locked with reason.
Touch-target row: share and return 44pt minimum each; hero read-only with adjacent 44pt controls as minima; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: share sits in the reachable band beneath criteria; return beside it; no top-only critical control.
Meaning-group cap: 3 groups (hero, criteria, actions) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on share and retry with identical behavior, never decorative.
a11y notes: hero carries a label announcing badge name and state per _app-wide-patterns.md §1.1; Dynamic Type to 200% with scaling hero per §1.2; text contrast 4.5:1 and graphic contrast 3:1 per §1.3; all controls at 44pt minimum per §1.8.
Entry / Exit points: entry from WF-035 and the celebration surface; exit to WF-035 on return, to the system surface on share.
Cross-references: Source UC UC-028; Source EI EI-005; Owner F F-049.
