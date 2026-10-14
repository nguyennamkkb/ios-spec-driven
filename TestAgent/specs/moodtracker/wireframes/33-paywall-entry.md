# WF-033 Paywall Entry — wireframe (mirrors `feature-screens/FS-033-paywall-entry.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Subscription & Paywall · **Owner FS**: `FS-033` · **Source UC**: `UC-015` · **Source EI**: `EI-007` · **Owner F**: `F-070`, `F-071`
- **Archetype**: Action · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the compact comparison dominates; recap and trial bar support. Wireframe interpretation: dignity-first offer — escapability proven before the start button, decline given equal dignity.
- **Scan Trace**: 1. Focal (comparison with trial terms) → 2. Supporting (recap line) → 3. Decision (start vs decline vs restore) → 4. Primary action (start) → 5. Peripheral (terms detail, close-equivalent decline).
- **Screen Value Contract**: primary value = a trial decision made without pressure; minimum evidence = compact free-vs-trial table with cancel-anytime terms; supporting = recap ("why now"); deferred = management (App Store); carrier = comparison.
- **Entry/Exit**: `WF-032` apply/skip/locked-theme in (param: theme context); `WF-034` on start/decline/restore; back to `WF-032`.

## §B. Divergent Composition Concepts

- **Concept-A / dignified comparison (chosen)**: recap, compact table with trial terms, start + decline + restore bar. Axes: composition evidence-table compressed; hierarchy compare-before-commit; carrier table; mental model fair-quote (onboarding edition).
- **Concept-B / trap takeover**: start-only fullscreen with hidden close. Axes: composition urgency; hierarchy action-only; carrier promotion.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on dignity axis · neutral · EI fidelity (`EI-007` comparison at staged curiosity — 7 screens of proof precede it) · UC fidelity (`UC-015` trial/restore/decline with the override's skippable condition).
- Concept-B checked; fidelity risk: trap trials convert revenue and destroy trust/ratings (violates the override's own skippable condition — ethics failure).
- Candidate selection input: Concept-A advances (winner; offer-state interaction); B archived (trap).

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, offer-state interaction).
- Function Visibility Matrix: `F-070` start = `CONTEXTUAL` (post-comparison); `F-071` decline = `SECONDARY` (dignified parity); restore = `SECONDARY` (beside decline).
- State sequence: P0 recap + table + bar → P1 start (OS flow) → `WF-034` trial, or decline → `WF-034` free, or restore → receipt check → `WF-034` premium.
- Task path: read (0 taps) → start/decline/restore (1 tap). No gestures. Dead ends: none (cancelled purchases resolve to decline silently).
- Function placement: table always visible; bar contextual; decline persistent.
- Risks: day-zero ask backlash (accepted override risk, mitigated: escapability-first ordering + dignified decline + no re-ask); offline ambiguity (mitigated: comparison readable, actions disabled with reason).
- Navigation targets: `WF-032`, `WF-034` (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = override conditions honored (skippable, staged, escapable); weakness = residual day-zero ask risk (accepted, monitored via trial-start/decline ratio).
- Remove 30%: removing the recap regresses "why now" — kept; removing restore strands prior buyers — kept beside decline.
- Power User: N/A (one-visit offer).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A) with recorded override.** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (3 outcomes, escapability first) + ethical-retention screen (no trap, no guilt copy, no re-ask — the override's conditions) + Gestalt similarity (trial terms share the table's language, never footnoted) + WCAG SC 3.3.4 (purchase reversible via stated App Store terms). USER OVERRIDE 2026-10-14 (trial entry accepted): Selected = trial-at-onboarding-end; Reason = conversion timing test with full value proof preceding; Known trade-offs = day-zero ask may depress trial starts vs the day-14 moment and risks review backlash; mitigation = escapability-first, dignified decline, zero re-ask.

## §G. Approved Wireframes

- Screen value sentence: The trial offered once, escapably, declinably — never again unasked.
- Primary meaning and action: Start 7 free days, decline free forever, or restore what you bought.
- Minimum evidence visible now: compact comparison with cancel-anytime terms.
- Supporting and deferred information: recap supports; management deferred to the App Store link.
- Dominant information carrier: comparison.
- Grouping map and relationship type: offer stack — recap (why-now) above table (what) above bar (commit-or-decline); understanding-precedes-commitment-or-decline relationship.
- Container inventory with justification: table rows use dividers (comparison grouping justified: trial terms must align with rows, never footnote away).
- Open-space role: table whitespace lets the escapability row read first.
- Overload / long-content strategy: fixed compact content, no-scroll on reference phones; AX5 holds without clipping.
- Empty-state value and next action: N/A (fixed offer inventory).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 table → #2 recap → #3 start → #4 decline/restore.
- Content Zones Map (A/B/C/D): A Context (recap) · B Input + CTA (start/decline/restore) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | recap line       |  [Component:Text Block]
  | free | trial     |  [Component:Compare Table]
  | cancel-anytime   |  [Component:Text Block]
  | [Start trial]    |  [Component:Primary Button §3.1]
  | decline restore  |  [Component:Text Row]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (single column held).
- 7 States: First Visit shows full offer with no preselection; Returning N/A (one-visit offer — never re-asked); Error explains inline with decline beside retry; Loading shows purchase shimmer (OS-owned); Empty N/A (fixed inventory); Success = trial/decline/restore → `WF-034`; Disabled = offline actions disabled with reason (comparison stays readable).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: table announced row-by-row with terms; no preselected focus (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); start 52pt thumb zone, decline/restore 44pt (§1.8).
- Entry / Exit points: `WF-032` in; `WF-034`/back out (matches FS §2).
- Cross-references: Source UC `UC-015` · Source EI `EI-007` · Owner F `F-070`, `F-071` (FR cite back-filled at Stage 6).
- Touch-target row: start 52pt; decline/restore 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: start pinned lower-middle thumb reach; decline beside it (dignity within reach).
- Meaning-group cap: 3 groups (why-now, what, commit-or-decline), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on start only (commitment behavior); decline/restore use secondary/text treatments.
