# WF-005 Home Today — wireframe (mirrors `feature-screens/FS-005-home-today.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Logging Core · **Owner FS**: `FS-005` · **Source UC**: `UC-001`, `UC-006`, `UC-007` · **Source EI**: `EI-001` · **Owner F**: `F-008`, `F-011`, `F-012`
- **Archetype**: Action · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the mood stamp surface dominates; streak strip and insight teaser are subordinate. Wireframe interpretation: capture-first column — stamp at thumb height, confirmation below, curiosity last.
- **Scan Trace**: 1. Focal (anchors) → 2. Supporting (seal state / streak) → 3. Decision (enrich vs done) → 4. Primary action (stamp/seal) → 5. Peripheral (gear, tabs).
- **Screen Value Contract**: primary value = today's seal in seconds; minimum evidence = seal state (open/sealed); supporting = streak + teaser; deferred = history depth, settings; carrier = anchor row.
- **Entry/Exit**: tab Today in; tabs to `WF-008`/`WF-011`, gear to `WF-016`, enrich to `WF-006`; tab root (no back).

## §B. Divergent Composition Concepts

- **Concept-A / capture-first column (chosen)**: stamp surface top-of-thumb, streak strip beneath, teaser last. Axes: composition vertical stack; hierarchy single-focal (capture); pacing outcome-first (seal, then context); mental model object-centric (today's mood object).
- **Concept-B / reel-peek header**: mini month strip as the header with the stamp docked below it. Axes: composition context-first; hierarchy pattern-teases-capture; carrier timeline; pacing context-first (see the month, then fill today).
- **Concept-C / card-deck sections**: stamp, streak, teaser as three equal cards. Axes: composition card-deck; hierarchy flat; grouping container-led.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on hierarchy axis · neutral · EI fidelity (`EI-001` capture dominates its surface) · UC fidelity (`UC-001` 5s path; teaser preserves `UC-007` without competing).
- Concept-B checked; fidelity risk: header reel steals first glance from capture on the lowest-energy days (weaker `EI-001`).
- Concept-C checked; fidelity risk: equal cards flatten capture into one option among three (hierarchy failure per the one-primary rule).
- Candidate selection input: A and B advance (top 2); C archived (flat hierarchy).

## §D. Functional Prototype Sprint

- Candidates: Concept-A (column) and Concept-B (reel-peek).
- Function Visibility Matrix: `F-008` stamp = `IMMEDIATE` (daily, irreversible-light); `F-011` review sealed = `SECONDARY`; `F-012` open insight = `CONTEXTUAL` (post-seal curiosity). Teaser/gear/tabs chrome per FS matrix.
- State sequence: P0 unsealed (anchors live, teaser quiet) → P1 sealed (state flips, streak ticks, teaser eligible) → P2 enrich via `WF-006` or review via `WF-009`. Sealed state persists across sessions.
- Task path: A = 1 tap to seal; B = 1 tap (reel is non-interactive context). No gestures. Dead ends: none (sealed days offer review, never re-seal confusion).
- Function placement: stamp always visible; teaser contextual (appears with value); gear/tabs persistent chrome.
- Risks: A — teaser blindness over time (mitigated: teaser only renders with news); B — context cost on low-energy days (mitigated: peek collapses after seal).
- Navigation targets: `WF-006`, `WF-008`, `WF-009`, `WF-011`, `WF-016` (all allocated).

## §E. Prototype Comparison

- Concept-A: strengths = fastest seal, unambiguous hierarchy; weakness = pattern context one tap away (acceptable: strip links it).
- Concept-B: strengths = reel context always visible; weakness = capture competes on bad days.
- Remove 30%: removing the streak strip (A) regresses confirmation feedback cheaply kept — kept; removing teaser pre-seal (show post-seal only) improves focus with zero value cost — adopted.
- Power User: daily seal stays 1 tap in both; enrich path (`WF-006`) unburied in A via the enrich control beside the seal.
- Recommendation: Concept-A with post-seal-only teaser refinement.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A refined).** Evidence: rationale + Low-Fi (3) + prototypes (2) + matrices + stress tests. Laws: Fitts's law (stamp at thumb, large targets) + Hick's law (one primary action) + Cowan (3 meaning groups) + WCAG SC 2.5.5 (44pt controls) + Apple HIG (tab root behavior). No user override.

## §G. Approved Wireframes

- Screen value sentence: Today's seal in seconds, confirmation beneath, curiosity last.
- Primary meaning and action: Stamp how today feels.
- Minimum evidence visible now: seal state (open anchors or sealed confirmation).
- Supporting and deferred information: streak + post-seal teaser support; history depth and settings deferred to tabs/gear.
- Dominant information carrier: anchor row (capture object).
- Grouping map and relationship type: column — stamp (task) above streak (confirmation) above teaser (curiosity); task-earns-confirmation-earns-curiosity sequence.
- Container inventory with justification: no full cards (whitespace grouping justified: three ordered regions need no boundaries; a card around the stamp would shrink its targets).
- Open-space role: separation enforces capture-first reading; teaser whitespace quarantines curiosity pre-seal.
- Overload / long-content strategy: fixed 3-region column; AX5 stacks regions without horizontal scroll; teaser collapses when empty.
- Empty-state value and next action: day-zero variant lives on `WF-028` (this canvas never renders empty itself).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 stamp surface → #2 streak strip → #3 teaser → #4 chrome.
- Content Zones Map (A/B/C/D): A Context (day + seal state) · B Input + CTA (anchors/seal) · C — · D Navigation (tabs + gear).
- ASCII layout with component references:
  ```
  +------------------+
  | day + seal state |  [Component:Text Block]
  | [a][a][a][a]     |  [Component:Option Grid]
  | [a][a][a][a]     |
  | streak strip     |  [Component:Streak Row]
  | teaser row       |  [Component:List Row §7.1]
  | [ Tab Bar      ] |  [Component:Tab Bar §2]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Tab Bar §2 · List Row §7.1 (teaser row; stamp/streak are Day-Reel-native structures bound at UI application).
- Layout variants (≥1 for Medium/Dense): Medium ships compact (anchors 2×4) + AX5 (regions stack, teaser collapses when empty).
- 7 States: First Visit routes to `WF-028` (day-zero variant, not a state here); Returning shows seal state + streak + eligible teaser; Error shows inline retry on stamp with selections kept; Loading shows skeleton over stamp only with streak held; Empty N/A (defers to `WF-028`); Success = sealed confirmation with streak tick; Disabled = enrich/review controls disabled only when their targets are absent (stamp itself never disables).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: anchors labeled with action + state, rotor order stamp → streak → teaser → chrome (§1.1); Dynamic Type to 200% stacked, no clipping (§1.2); contrast 4.5:1 text, 3:1 selected ring, never color-alone (§1.3); seal 52pt thumb zone, anchors 44pt (§1.8).
- Entry / Exit points: tab/`WF-002`/`WF-004`/`WF-026`/widget in; `WF-006`/`WF-008`/`WF-009`/`WF-011`/`WF-016` out (matches FS §2).
- Cross-references: Source UC `UC-001`, `UC-006`, `UC-007` · Source EI `EI-001` · Owner F `F-008`, `F-011`, `F-012` (FR cite back-filled at Stage 6).
- Touch-target row: anchors 44pt; seal 52pt; streak frames 44pt; teaser row 44pt; gear 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: stamp + seal in lower-middle thumb reach; teaser above the tab bar; gear top with tab fallback (reachable without stretch).
- Meaning-group cap: 3 groups (task, confirmation, curiosity), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on seal + teaser (commitment/navigation behavior); streak/gear never use it.
