# WF-032 Theme Teaser — wireframe (mirrors `feature-screens/FS-032-theme-teaser.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Onboarding · **Owner FS**: `FS-032` · **Source UC**: `UC-016` · **Source EI**: `EI-007` · **Owner F**: `F-068`, `F-069`
- **Archetype**: Discovery · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the 3:4 hero dominates; sampler and apply bar support. Wireframe interpretation: taste-before-trial — breadth felt first, choosing second, money third.
- **Scan Trace**: 1. Focal (hero `AST-004`) → 2. Supporting (sampler with user data) → 3. Decision (apply vs skip vs trial-via-locked) → 4. Primary action (Apply/Skip) → 5. Peripheral (back).
- **Screen Value Contract**: primary value = Premium breadth glimpsed before the trial ask; minimum evidence = hero + live sampler; supporting = entitlement marks; deferred = full theme gallery, trial terms; carrier = hero + sampler pair.
- **Entry/Exit**: `WF-004` post-permission in; `WF-033` on apply/skip/locked-theme; back to `WF-004` context.

## §B. Divergent Composition Concepts

- **Concept-A / hero-plus-sampler (chosen)**: 3:4 hero, live sampler with marks, pinned Apply + Skip. Axes: composition delight-then-decide; hierarchy feeling-first; carrier illustration + live preview; mental model tasting-menu.
- **Concept-B / skip-taste-go-trial**: no teaser (permission straight to trial). Axes: composition ask-chain; hierarchy speed-first; carrier none.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on pacing axis · neutral · EI fidelity (`EI-007` breadth as invitation at the trial's doorstep) · UC fidelity (`UC-016` preview + apply/skip; locked path to trial).
- Concept-B checked; fidelity risk: unbroken permission→money chain reads as extraction (trust failure at the trial moment).
- Candidate selection input: Concept-A advances (winner; browse-then-commit interaction); B archived (extraction reading).

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, browse-then-commit interaction).
- Function Visibility Matrix: `F-068` preview = `IMMEDIATE` (sampler); `F-069` decide = `CONTEXTUAL` (post-preview).
- State sequence: P0 hero + sampler → P1 preview select → P2 Apply (theme live) / Skip (default kept) → `WF-033`, or locked → `WF-033` with theme context.
- Task path: tap sampler → Apply/Skip (2 taps). No gestures. Dead ends: none (locked cells route, never dead taps).
- Function placement: hero always visible; sampler contextual-post-feeling; pair pinned.
- Risks: delight delaying the trial (accepted: one delightful minute reframes the ask); preview cost on old devices (mitigated: static previews).
- Navigation targets: `WF-004`, `WF-033` (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = extraction reframed as invitation; weakness = one extra minute before trial (accepted cost).
- Remove 30%: removing the hero regresses the delight to bare cells — kept; removing sampler regresses decidability — kept.
- Power User: N/A (one-visit teaser).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Gestalt similarity (hero shares the reel's language so breadth is legible) + Hick's law (3 themes, staged commitment) + ethical-retention screen (locked marks invite, never wall — trial doorstep, not tollgate). No user override.

## §G. Approved Wireframes

- Screen value sentence: Taste Premium breadth for one delightful minute — then meet its price.
- Primary meaning and action: See your reel in three moods; apply, skip, or follow a locked one to trial.
- Minimum evidence visible now: 3:4 hero (`AST-004`) + live sampler.
- Supporting and deferred information: entitlement marks support; full gallery and trial terms deferred downstream.
- Dominant information carrier: hero + sampler pair.
- Grouping map and relationship type: tasting stack — hero (feeling) above sampler (trying) above pair (motion); feeling-earns-trying-earns-motion relationship.
- Container inventory with justification: sampler cells use bounded frames (evidence-boundary justification: each preview must read as one theme sample); no outer cards.
- Open-space role: hero isolation guarantees feeling-first reading.
- Overload / long-content strategy: sampler scrolls beneath fixed hero; AX5 holds single column.
- Empty-state value and next action: N/A (fixed theme inventory).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 hero → #2 sampler → #3 Apply → #4 Skip.
- Content Zones Map (A/B/C/D): A Hero/Featured (hero) · B Main Feed/Grid (sampler) · C Discovery Sections (marks) · D Navigation (back).
- ASCII layout with component references:
  ```
  +------------------+
  | | hero 3:4   |   |  [Component:Hero Illustration AST-004]
  | |            |   |
  | [thm][thm][thm]  |  [Component:Preview Cell]
  | [ Apply ] Skip   |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (sampler scrolls, hero fixed).
- 7 States: First Visit shows hero + sampler; Returning N/A (one-visit teaser — back re-reads); Error keeps previous theme with inline retry; Loading N/A (bundled render); Empty N/A (fixed inventory); Success = applied/skipped/trial-routed → `WF-033`; Disabled N/A (locked cells route, never disabled controls).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: hero alt "One reel wearing three tonal moods side by side", one summary element; cells announced with theme + entitlement (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1, marks paired with text (§1.3); cells 44pt+, Apply 52pt thumb zone (§1.8).
- Entry / Exit points: `WF-004` in; `WF-033`/back out (matches FS §2).
- Cross-references: Source UC `UC-016` · Source EI `EI-007` · Owner F `F-068`, `F-069` (FR cite back-filled at Stage 6).
- Touch-target row: cells 44pt+; Apply 52pt; Skip 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: Apply pinned lower-middle thumb reach; sampler scrolls above.
- Meaning-group cap: 3 groups (feeling, trying, motion), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on Apply/Skip only (onward navigation behavior); hero/sampler never use it.
