# Wireframe — WF-034 Streak View

**Screen**: `WF-034`
**Owner FS**: `FS-034` Streak View | **Source UC**: UC-015, UC-018 | **Source EI**: EI-001, EI-005 | **Owner F**: F-027 | **Archetype**: Discovery | **Importance**: Supporting | **Density**: Medium | **Group**: g4

## §A. Domain + Sources

Domain scope: G4 Habits and Streaks — streak proof surface: headline current numeral with today state, supporting counters, and the companion Live Activity control.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-034 | Streak View | FS-034 | UC-015, UC-018 | EI-001, EI-005 | F-027 | Discovery | IMMEDIATE: headline section; CONTEXTUAL: counters section; SECONDARY: Live Activity section |

**Selected direction First Glance (from Design_Direction)**: the headline numeral dominates as calm ambient proof that never alarms.
**Wireframe structural interpretation**: one oversized streak numeral wins first glance with a quiet today-state line; best, total, and perfect-week counters sit beneath as evidence; the system-surface control closes as secondary chrome; broken streaks read in calm secondary wording.

**EI-001 plus EI-005 Scan Trace**: 1. Focal (headline numeral) → 2. Supporting (today state plus counters) → 3. Decision (log today or enable Live Activity) → 4. Primary action (log-today control or enable flip) → 5. Peripheral (range options).
**Wireframe compositional mapping**: Zone A carries the hero numeral; Zone B carries engagement (counters plus today action); Zone C carries discovery (Live Activity surface); Zone D carries utility navigation.

**Screen Value Contract**: primary value is streak proof in one numeral; minimum evidence is the current count plus today state; supporting information is best, total, and perfect weeks; deferred information is per-habit grids on WF-026 and WF-027. Dominant carrier is the hero numeral object.

Entry: from WF-014 Stats Dashboard via streak card; from Home via hero streak control; from the Live Activity via tap. Exit: system back to origin; the screen writes nothing except the Live Activity toggle.

## §B. Divergent Composition Concepts

Concept A — Numeral-hero proof (composition: hero numeral first, counters second, Live Activity third; interaction: pull-to-refresh plus range options plus enable flip; hierarchy: single dominant numeral; disclosure: counters contextual, system surface secondary; navigation: drill from WF-014 or Home; mental model: outcome-centric proof). Zero-day state shows the numeral at zero with a log-today next action.

Concept B — Dashboard-tile grid (composition: four equal tiles (current, best, total, perfect weeks) above a Live Activity card; hierarchy: comparison across equals; disclosure: all counters immediate; navigation: same origin; mental model: object-centric dashboard). Differs from A on hierarchy (four equals vs one hero), carrier (tile grid vs numeral object), and tone risk (broken streak reads as failure across tiles).

## §C. Low-Fi Structural Evidence

Concept A check: distinct on single-hero hierarchy; neutral; EI-001 plus EI-005 fidelity holds (dominant numeral, calm secondary wording for breaks); UC-015 plus UC-018 fidelity holds (counters plus Live Activity placed). Pass.

Concept B check: structurally distinct (tile grid vs hero); neutral; EI-005 fidelity weak (equal tiles split attention and frame breaks as deficit); UC fidelity holds but tone fails the never-alarm thesis. Pass with fidelity failure recorded.

Candidate selection input: prototype Concept A; Concept B loses because dashboard-first attention hides the single verdict and punishes broken streaks, violating EI-005.

## §D. Functional Prototype Sprint

Prototype: FS-034 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here pull-to-refresh plus range recompute plus capability-gated Live Activity plus zero-day guidance make the proof path state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| View streak counters (F-027) headline | IMMEDIATE | high | high | hero zone | the single verdict EI-001 demands |
| Counters evidence (best, total, perfect weeks) | CONTEXTUAL | medium | high | evidence row | proof beneath the headline |
| Observe Live Activity streak (supporting F-028) | SECONDARY | low | medium | system section | companion surface after the streak is understood |
| Change range | PROGRESSIVE | low | medium | header control | recomputes counters for the chosen window |

State Sequence: P0 entry from WF-014, Home, or Live Activity tap → P1 Loading (skeletons over numeral and counters) → P2 Success content (numeral plus today state plus counters plus Live Activity row) → P3 pull-to-refresh recomputes with [Haptic §3.1 Light] → P4 range change recomputes → P5 enable flip registers the system surface plus [Toast §2.1] and [Haptic §3.4 Success]. Load failure shows the retry card with [Recovery §5.2 Retry button]; unsupported devices show the row disabled with reason.

Task Path: read path is zero taps (proof on appear); refresh path is pull or range tap; enable path is 1 flip. Live Activity toggle is a single-pointer switch; pull-to-refresh pairs with an explicit refresh control (single-pointer equivalent per WCAG SC 2.5.1). No dead ends.

Function Placement + Disclosure Model: hero stays visible; counters stay contextual; Live Activity stays secondary; range stays progressive; no separate screen needed.

Risks: zero-day blankness (mitigated by zero numeral plus log-today action); break-shame tone (mitigated by calm secondary wording, no alarm styling); capability confusion (mitigated by inline unsupported reason).

## §E. Prototype Comparison

Concept A critique: strengths are instant verdict with calm break wording; weakness is lower information density, correct for proof. Concept B critique: strengths are rich comparison; weaknesses are split attention and deficit framing of breaks.

Remove 30% stress test: removed the perfect-weeks tile and the range control from first glance (range moves to a single compact row); numeral plus best plus total plus Live Activity remain. Result: proof intact; window comparison deferred without losing the verdict.

Power User stress test: daily streak check is zero taps on appear; refresh is one pull; enable-once Live Activity needs no repeat visits. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Verdict glance | 1 numeral | 4 competing numbers |
| Break tone | calm proof | deficit framing |
| Zero-day value | numeral plus action | tiles at zero |

Recommendation: Concept A wins; allocated as WF-034.

Seven-state coverage: First Visit shows the numeral with a one-line orientation; Returning restores the last range; Error shows the retry card; Loading shows numeral plus counter skeletons; Empty shows zero numeral with log-today action (never blank); Success is the proof surface; Disabled covers unsupported Live Activity with reason.

## §F. UX Direction Gate

Decision: Approve Concept A as WF-034. Evidence complete: rationale plus Low-Fi (§C) plus prototype sequence (§D) plus matrix plus Remove 30% plus Power User (§E). Laws cited: Gestalt figure-ground (one hero numeral against quiet evidence); Cowan cap (3 groups: hero, counters, system); Hick's law (one today action, one enable); Doherty Threshold (refresh reserves skeleton state); WCAG touch and contrast floors; Apple HIG hero-type guidance. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-034 proves the current streak as one calm numeral with supporting counters and an optional Live Activity surface.
Primary meaning and action: streak proof is the meaning; logging today (or enabling the surface) is the action.
Minimum evidence visible now: headline numeral, today-state line, best and total counters.
Supporting and deferred information: supporting is perfect weeks and the Live Activity row; deferred is per-habit grids on WF-026 and WF-027.
Dominant information carrier: hero numeral object with evidence row.
Grouping map and relationship type: hero groups numeral with today state by common region; counters group by similarity as one evidence row; Live Activity separates by distance as system chrome; range attaches to the header by connectedness.
Container inventory with justification: one container for the hero proof (semantic boundary of the verdict) plus one row container for counters (evidence boundary); Live Activity is a plain row, justified because system chrome must not read as proof content.
Open-space role: generous space around the numeral isolates the verdict; space before the system row marks proof-versus-chrome.
Overload / long-content strategy: Medium density fits without scroll at default size; large text wraps counters to two rows; Dynamic Type growth expands the hero without clipping.
Empty-state value and next action: zero logged days show the numeral at zero with a log-today next action; the screen never renders blank.
Visual Hierarchy #1 → #4 (eye-priority order): #1 headline streak numeral; #2 today-state line; #3 counters row; #4 Live Activity section.
Content Zones Map (A/B/C/D): Discovery archetype — Zone A Hero (numeral); Zone B Engagement (counters plus today action); Zone C Discovery (Live Activity surface); Zone D Utility (navigation).
ASCII layout with component references: top bar [Component:navBar §1]; hero numeral with today line; counters row [Component:badge §8.6]; log-today control [Component:btnSecondary §3.2] when relevant; Live Activity row [Component:listRow §7.1] with switch [Component:switch §9.1]; range control [Component:pageIndicator §11.2]; skeletons [Component:skeleton §12.4].
Component list citing _common-components.md §X.Y: navBar §1, badge §8.6, btnSecondary §3.2, listRow §7.1, switch §9.1, pageIndicator §11.2, skeleton §12.4.
Layout variants (≥1 for Medium/Dense): compact 375pt stacks hero above a two-row counter wrap; regular width keeps one evidence row; Dynamic Type 200% grows the hero numeral with counters wrapping and no truncation.
State matrix (7 states): First Visit — numeral plus orientation; Returning — last range kept; Error — retry card; Loading — numeral plus counter skeletons; Empty — zero numeral plus log-today action; Success — proof surface; Disabled — unsupported Live Activity with reason.
Touch-target row: log-today control 44pt minimum; enable switch 44pt; range control 44pt; numeral read-only with adjacent 44pt controls as section minima; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: log-today action sits in the reachable band under the hero; enable switch rides the row for thumb reach; no top-only critical control.
Meaning-group cap: 3 groups (hero, counters, system) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on the log-today action and retry with identical behavior, never decorative.
a11y notes: VoiceOver order numeral → today state → counters → Live Activity per _app-wide-patterns.md §1.1; Dynamic Type to 200% with fluid hero per §1.2; numeral contrast 3:1 and body contrast 4.5:1 per §1.3; all controls at 44pt minimum per §1.8.
Entry / Exit points: entry from WF-014, Home, and the Live Activity tap; exit by system back.
Cross-references: Source UC UC-015, UC-018; Source EI EI-001, EI-005; Owner F F-027.
