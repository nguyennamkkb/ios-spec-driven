# WF-015 Therapist PDF Preview — wireframe (mirrors `feature-screens/FS-015-therapist-pdf-preview.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Export & Sharing · **Owner FS**: `FS-015` · **Source UC**: `UC-009` · **Source EI**: `EI-006` · **Owner F**: `F-032`, `F-033`
- **Archetype**: Consumption · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the document page dominates; package line and share bar support. Wireframe interpretation: paper-first verification — read the proof, then hand it over.
- **Scan Trace**: 1. Focal (page) → 2. Supporting (package receipt) → 3. Decision (share vs edit-range vs done) → 4. Primary action (share) → 5. Peripheral (close).
- **Screen Value Contract**: primary value = verified handover; minimum evidence = full readable page pre-share; supporting = package receipt; deferred = share targets (OS-owned); carrier = document page.
- **Entry/Exit**: `WF-014` generate / `WF-011` letter-share in (param: package); share sheet on share; `WF-014` edit-range; host on done.

## §B. Divergent Composition Concepts

- **Concept-A / paper-first verification (chosen)**: full page, receipt line, share bar. Axes: composition document-first; hierarchy verify-before-share; carrier paper; mental model handover-desk.
- **Concept-B / share-first**: system sheet on arrival with preview behind a control. Axes: composition action-first; hierarchy speed-first; disclosure handover-led.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on hierarchy axis · neutral · EI fidelity (`EI-006` calm document, verified before leaving) · UC fidelity (`UC-009` one-page summary + on-device + share).
- Concept-B checked; fidelity risk: unverified ranges/notes leave the device (trust-contract breach — fails `EI-006` outright).
- Candidate selection input: Concept-A advances (winner; render/share interaction is state-light); B archived (trust failure).

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, render-then-share interaction).
- Function Visibility Matrix: `F-032` review = `IMMEDIATE` (page); `F-033` share = `CONTEXTUAL` (post-verification); edit-range = `SECONDARY`.
- State sequence: P0 render (brief) → P1 read + verify → P2 share (OS sheet) or edit-range back to `WF-014` (config intact).
- Task path: read (0 taps) → share (1 tap) / edit (1 tap). Pinch-zoom and rotor for reading (both single-pointer accessible; zoom controls provided — WCAG SC 2.5.1). Dead ends: none (dismissed sheets return silently, never as failure).
- Function placement: page always visible; share contextual; edit secondary.
- Risks: render failure on heavy ranges (mitigated: inline retry, config kept); share-target confusion (mitigated: OS owns targets).
- Navigation targets: `WF-014` (allocated; OS share sheet is external).

## §E. Prototype Comparison

- Concept-A: strengths = verification gates handover, trust preserved; weakness = none structural.
- Remove 30%: removing the package receipt regresses scope confidence — kept; removing edit-range regresses correction — kept.
- Power User: repeat shares skip re-verification visually (page persists) without skipping the gate structurally.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Apple HIG (share sheet for handover, preview before share) + WCAG SC 2.5.1 (zoom has controls + rotor, no gesture-only reading) + Doherty Threshold (render reserves progress state). No user override.

## §G. Approved Wireframes

- Screen value sentence: Read the proof, then hand it over — never the reverse.
- Primary meaning and action: Verify this page; share it or fix its scope.
- Minimum evidence visible now: full one-page summary, readable pre-share.
- Supporting and deferred information: package receipt supports; share targets deferred to the OS sheet.
- Dominant information carrier: document page.
- Grouping map and relationship type: handover stack — page (proof) above receipt (scope) above share (transfer); scope-confirms-proof-enables-transfer relationship.
- Container inventory with justification: the page uses a paper boundary (document-edge justification: the proof must read as an object that leaves the device); nothing else is containerized.
- Open-space role: page margins enforce document reading (not app browsing).
- Overload / long-content strategy: one page by contract (engine paginates at generation); AX5 zooms, never reflows the clinical layout.
- Empty-state value and next action: N/A (packages always exist on arrival; empty ranges rejected at configuration).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 page → #2 receipt → #3 share → #4 edit-range.
- Content Zones Map (A/B/C/D): A Hero Media (page) · B Key Info + CTA (receipt/share) · C Detailed Content (zoomed reading) · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | | document page| |  [Component:Paper Page]
  | package line     |  [Component:Text Block]
  | [ Share ] [Done] |  [Component:Primary §3.1 / Secondary §3.2]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1 · Secondary Button §3.2.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + zoomed-reading (zoom never traps content under chrome).
- 7 States: First Visit renders the package with full page; Returning re-renders same package identically; Error shows inline retry with receipt intact; Loading shows page render progress; Empty N/A (packages always exist); Success = shared / scope-fixed; Disabled N/A (share always available once rendered).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: page exposed via rotor with heading order, zoom controls provided (§1.1); Dynamic Type to 200% via zoom (§1.2); contrast 4.5:1 document text (§1.3); share 52pt thumb zone, done 44pt (§1.8).
- Entry / Exit points: `WF-014`/`WF-011` in; share/`WF-014`/host out (matches FS §2).
- Cross-references: Source UC `UC-009` · Source EI `EI-006` · Owner F `F-032`, `F-033` (FR cite back-filled at Stage 6).
- Touch-target row: share 52pt; done/edit 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: share in lower-middle thumb reach; page top for reading.
- Meaning-group cap: 3 groups (proof, scope, transfer), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on share only (transfer behavior); page/receipt never use it.
