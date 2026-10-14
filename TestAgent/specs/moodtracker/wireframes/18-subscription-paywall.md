# WF-018 Subscription Paywall — wireframe (mirrors `feature-screens/FS-018-subscription-paywall.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: (system) — value-moment offer, comparison surface
- **Owner FS**: `FS-018` · **Source UC**: `UC-015` · **Source EI**: `EI-007` · **Owner F**: `F-038`, `F-039`, `F-040`
- **Archetype**: Action (narrative — Zone C as Proof permitted) · **Density**: Medium (4 zones used)
- **First Glance (structural)**: the plan comparison table dominates; recap, purchase bar, and close support. Wireframe interpretation: comparison-first offer — the table is the page, commitment follows understanding.
- **Scan Trace**: 1. Focal (comparison table, free column first) → 2. Supporting (recap line) → 3. Decision (plan vs restore vs close) → 4. Primary action (subscribe) → 5. Peripheral (terms, management link).
- **Screen Value Contract**: primary value = an honest decision; minimum evidence = complete free-vs-Premium table with trial terms adjacent; supporting = recap ("why now"); deferred = management (App Store); carrier = comparison table.
- **Entry/Exit**: `WF-011` locked-letter / `WF-014` PDF-lock / `WF-016` row / `WF-021` locked-theme in; `WF-019` on purchase/restore; close returns to trigger context.

## §B. Divergent Composition Concepts

- **Concept-A / comparison-first table (chosen)**: recap line, full table with free column, purchase + restore bar. Axes: composition evidence-table; hierarchy compare-before-commit; carrier table; mental model fair-quote.
- **Concept-B / single-plan hero**: annual plan huge with countdown timer, details behind a control. Axes: composition urgency-hero; hierarchy price-first; carrier promotion.
- **Concept-C / benefit carousel**: swipable benefit cards with subscribe pinned. Axes: composition carousel; hierarchy persuasion-first; carrier claims.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on hierarchy axis · neutral · EI fidelity (`EI-007` comparison at curiosity moment, no preselected trap) · UC fidelity (`UC-015` monthly/annual/trial/lifetime/restore/manage all placed).
- Concept-B checked; fidelity risk: hidden alternatives + false urgency = bait-and-switch reviews punish (ethics failure).
- Concept-C checked; fidelity risk: claims without the table hide the free tier's honesty (weaker trust conversion).
- Candidate selection input: A and B advance (top 2 — revenue surface deserves the duel); C archived (claims without evidence).

## §D. Functional Prototype Sprint

- Candidates: Concept-A (table) and Concept-B (hero).
- Function Visibility Matrix: `F-038` compare = `IMMEDIATE` (the table); `F-039` purchase = `CONTEXTUAL` (post-comparison); `F-040` restore = `SECONDARY` (beside subscribe, never hidden).
- State sequence: P0 recap + table (no preselection) → P1 plan select (details expand inline) → P2 subscribe (OS flow) → `WF-019`, or restore → receipt check → `WF-019`, or close → trigger context.
- Task path: read table (0 taps) → select → subscribe (2 taps); restore (1 tap). No gestures. Dead ends: none (cancelled purchases return silently; failed restores guide, never error-tone).
- Function placement: table always visible; subscribe contextual; restore persistent beside it.
- Risks: A — table length on small screens (mitigated: free column first, scroll within table region); B — urgency timer distrust (mitigated: none found — reason B loses).
- Navigation targets: `WF-019`, `WF-011`, `WF-014`, `WF-016`, `WF-021` (all allocated).

## §E. Prototype Comparison

- Concept-A: strengths = honest comparison, free column converts trust; weakness = longer read (acceptable: money deserves reading).
- Concept-B: strengths = fast commit for decided users; weakness = urgency + hidden alternatives destroy category trust.
- Remove 30%: removing the recap line regresses "why now" context — kept; removing per-plan detail rows (keep tier rows only) sharpens comparison — adopted.
- Power User: returning subscribers manage via App Store link (1 tap, never re-purchase confused).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (3) + prototypes (2) + matrices + stress tests. Laws: Hick's law (4 plans + restore, details progressive) + ethical-retention screen (no false-hierarchy/urgency — timer banned) + Gestalt similarity (free vs Premium columns consistently coded with labels, never color-alone) + WCAG SC 3.3.4 (purchase is reversible via App Store terms stated). No user override.

## §G. Approved Wireframes

- Screen value sentence: The whole deal on one table, committable once understood.
- Primary meaning and action: Compare free against Premium; subscribe, restore, or leave guilt-free.
- Minimum evidence visible now: complete comparison table with the free column first.
- Supporting and deferred information: recap + terms support; plan management deferred to the App Store link.
- Dominant information carrier: comparison table.
- Grouping map and relationship type: offer stack — recap (why-now) above table (what) above purchase bar (commit); understanding-precedes-commitment relationship.
- Container inventory with justification: table rows use dividers (comparison grouping justified: rows must align across columns; cards would break column scanning).
- Open-space role: table whitespace lets columns scan; recap separation frames the trigger context.
- Overload / long-content strategy: table region scrolls; recap + purchase bar fixed; AX5 holds column alignment.
- Empty-state value and next action: N/A (free column always renders from bundle; offers never data-empty).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 table → #2 recap → #3 subscribe/restore → #4 close.
- Content Zones Map (A/B/C/D): A Context (recap) · B Input + CTA (plan select/subscribe) · C Proof (free column, narrative allowance) · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | recap line       |  [Component:Text Block]
  | free | premium   |  [Component:Compare Table]
  | [Subscribe]      |  [Component:Primary Button §3.1]
  | restore   close  |  [Component:Text Row]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (columns hold, region scrolls).
- 7 States: First Visit shows table with no preselection (trap-free by construction); Returning shows same table (offers rarely change); Error keeps free column with retry rows for prices; Loading shows skeleton price rows with free column immediate; Empty N/A (free column always renders); Success = purchase/restore → `WF-019`; Disabled = offline purchase/restore disabled with reason stated (comparison stays readable).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: table announced row-by-row with plan + price + terms; no preselected focus (§1.1); Dynamic Type to 200% with column hold (§1.2); contrast 4.5:1, columns labeled not color-coded (§1.3); plan rows 52pt, subscribe 52pt thumb zone, restore 44pt (§1.8).
- Entry / Exit points: `WF-011`/`WF-014`/`WF-016`/`WF-021` in; `WF-019`/close out (matches FS §2).
- Cross-references: Source UC `UC-015` · Source EI `EI-007` · Owner F `F-038`, `F-039`, `F-040` (FR cite back-filled at Stage 6).
- Touch-target row: plan rows 52pt; subscribe 52pt; restore/close 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: subscribe pinned lower-middle thumb reach; restore beside it (recovery never hidden).
- Meaning-group cap: 3 groups (why-now, what, commit), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on subscribe only (commitment behavior); restore/close use secondary/text treatments.
