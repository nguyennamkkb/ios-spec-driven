# WF-003 Onboarding First Check-In — wireframe (mirrors `feature-screens/FS-003-onboarding-first-check-in.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Onboarding · **Owner FS**: `FS-003` · **Source UC**: `UC-011`, `UC-001`, `UC-002` · **Source EI**: `EI-001`, `EI-004` · **Owner F**: `F-004`, `F-005`
- **Archetype**: Action · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the mood anchors dominate; intensity/tags and seal are subordinate. Wireframe interpretation: single-question card stack — one decision surface at a time, seal pinned.
- **Scan Trace**: 1. Focal (anchors) → 2. Supporting (selected-state feedback) → 3. Decision (seal vs revise) → 4. Primary action (seal) → 5. Peripheral (back/revise).
- **Screen Value Contract**: primary value = the demo IS the first entry; minimum evidence = tappable anchors with instant feedback; supporting = intensity/tags progression; deferred = permissions, reminders; carrier = question card.
- **Entry/Exit**: `WF-002` Begin in; `WF-004` on seal out; back revises within the card flow.

## §B. Divergent Composition Concepts

- **Concept-A / progressive cards (chosen)**: mood card → intensity+tags card → seal; one question per card. Axes: disclosure progressive; hierarchy single-focal; pacing outcome-first (mood sealed fast, enrichment follows); mental model guided.
- **Concept-B / single canvas enrichment**: anchors, intensity, tags all visible with a pinned seal. Axes: disclosure simultaneous; hierarchy flatter; interaction direct-manipulation (everything adjustable without paging).
- **Concept-C / conversational turn**: companion-style turn-taking with typed encouragement lines between cards. Axes: mental model dialogue; carrier editorial voice; pacing progressive with affective padding.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on disclosure axis · neutral · EI fidelity (`EI-001` capture dominates; `EI-004` value before ask — seal precedes permission) · UC fidelity (`UC-001` ≤5s path intact; `UC-011` 3-card flow within budget).
- Concept-B checked; fidelity risk: simultaneous choices triple first-run load (weaker `UC-001`).
- Concept-C checked; fidelity risk: encouragement lines add reading time to the 5s budget (weaker `UC-001`).
- Candidate selection input: A and B advance (top 2); C archived (budget risk).

## §D. Functional Prototype Sprint

- Candidates: Concept-A (progressive) and Concept-B (canvas).
- Function Visibility Matrix: `F-004` capture = `IMMEDIATE` (anchors); `F-005` seal = `CONTEXTUAL` (after mood); revise/back = `SECONDARY`. Frequency: anchors high (daily), seal high, revise low.
- State sequence: P0 question card (anchors live) → P1 intensity+tags (A) or same-canvas enrichment (B) → P2 seal confirmation → `WF-004`. Progress preserved across cards (A); nothing to preserve (B).
- Task path: A = tap anchor → tap intensity/tags → tap seal (3 taps); B = tap anchor → adjust → tap seal (2–3 taps). No gestures (tap-only; no single-pointer equivalent needed). Dead ends: none (seal disabled until mood chosen, with anchor pulse guidance).
- Function placement: A discloses progressively; B keeps all visible. Risks: A — paging hides enrichment (mitigated: seal summary names picks); B — overload on small screens (mitigated: AX5 scroll contract).
- Navigation targets: `WF-004` (allocated).

## §E. Prototype Comparison

- Concept-A: strengths = protects the 5s budget, lowest mis-tap rate; weakness = enrichment hidden until card 2 (summary line compensates).
- Concept-B: strengths = fewer steps for expressive users; weakness = first-run overload, weaker `UC-001` margin.
- Remove 30%: removing per-anchor labels (emoji-only anchors) regresses VoiceOver clarity — rejected; removing the separate intensity card (merge into mood card, A→B hybrid) keeps budget and reduces paging — adopted as the gate refinement: intensity inline under anchors, tags on card 2.
- Power User: returning users skip this screen entirely (one-visit); no burial risk.
- Recommendation: Concept-A with the inline-intensity refinement.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A refined).** Evidence: rationale + Low-Fi (3) + prototypes (2) + matrices + stress tests. Laws: Hick's law (one question per card cuts decision time) + Fitts's law (seal pinned in thumb reach) + Doherty Threshold (seal path under 400ms-perceived steps with instant feedback) + WCAG SC 2.5.5 (44pt anchors). No user override.

## §G. Approved Wireframes

- Screen value sentence: The demo is the first entry — answer once, sealed.
- Primary meaning and action: How are you right now; seal it.
- Minimum evidence visible now: 8 tappable anchors with instant selected feedback.
- Supporting and deferred information: intensity inline + tags card support; permissions and reminders deferred past seal.
- Dominant information carrier: question card with anchors.
- Grouping map and relationship type: card stack — question (context) above anchors (choice), intensity inline (qualifier), seal pinned (commitment); qualifierdepends-on-choice relationship.
- Container inventory with justification: one card container (the question boundary justifies focus; separates the decision from chrome) + pinned seal bar (commitment boundary). No nested cards.
- Open-space role: card isolation enforces one-question-at-a-time reading.
- Overload / long-content strategy: 2 cards max; tags wrap within card 2; AX5 scrolls card 2 only (card 1 never scrolls).
- Empty-state value and next action: N/A (option sets are fixed inventory).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 anchors → #2 intensity inline → #3 seal → #4 revise/back.
- Content Zones Map (A/B/C/D): A Context (question) · B Input + CTA (anchors/seal) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | question line    |  [Component:Text Block]
  | [a][a][a][a]     |  [Component:Option Grid]
  | [a][a][a][a]     |
  | intensity 1-5    |  [Component:Segmented Control]
  | [ Seal         ] |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1 · Tag/Chip §10.3 (tags card 2).
- Layout variants (≥1 for Medium/Dense): Medium ships a compact variant (anchors 2 rows of 4) and an AX5 variant (anchors stack, card 2 scrolls).
- 7 States: First Visit shows question card with all anchors unselected; Returning N/A (one-visit screen); Error shows inline retry on seal with selections kept; Loading N/A (bundled options); Empty N/A (fixed inventory); Success = seal confirmation → `WF-004`; Disabled = seal disabled until mood chosen (with anchor-pulse guidance, not silent).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: anchors expose action labels + selected state (§1.1); Dynamic Type to 200% with card-2 scroll, no clipping (§1.2); contrast 4.5:1 options, 3:1 selected ring (§1.3); seal 52pt in thumb reach, anchors 44pt (§1.8).
- Entry / Exit points: `WF-002` in; `WF-004` out (matches FS §2).
- Cross-references: Source UC `UC-011`, `UC-001`, `UC-002` · Source EI `EI-001`, `EI-004` · Owner F `F-004`, `F-005` (FR cite back-filled at Stage 6).
- Touch-target row: anchors 44pt; intensity steps 44pt; seal 52pt; gaps 8pt+ (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: seal pinned lower-middle thumb reach; anchors centered within thumb arc.
- Meaning-group cap: 3 groups (question, choice, commitment), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color used only on seal (commitment behavior); anchors use selection cues, never link color.
