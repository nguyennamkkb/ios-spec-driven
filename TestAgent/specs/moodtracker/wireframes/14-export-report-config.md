# WF-014 Export Report Config — wireframe (mirrors `feature-screens/FS-014-export-report-config.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Export & Sharing · **Owner FS**: `FS-014` · **Source UC**: `UC-009` · **Source EI**: `EI-006` · **Owner F**: `F-030`, `F-031`
- **Archetype**: Action · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the format choice dominates; range/content and generate support. Wireframe interpretation: decision-first configuration — kind first, scope second, commitment last.
- **Scan Trace**: 1. Focal (format options) → 2. Supporting (range + flags) → 3. Decision (generate vs cancel) → 4. Primary action (generate) → 5. Peripheral (back).
- **Screen Value Contract**: primary value = the right document scoped before it exists; minimum evidence = format consequence lines; supporting = range/flags; deferred = the document itself; carrier = format choice.
- **Entry/Exit**: `WF-008`/`WF-011`/`WF-017` in (param: intent/range); `WF-015` on generate; back with session-kept config.

## §B. Divergent Composition Concepts

- **Concept-A / decision-first stack (chosen)**: format → range/flags → generate with trust line. Axes: composition decision-sequence; hierarchy kind-first; disclosure progressive (options depend on format); mental model document-design.
- **Concept-B / one-tap smart export**: single generate with expandable advanced options. Axes: composition instant-first; hierarchy action-first; disclosure deferred (advanced hidden).

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on disclosure axis · neutral · EI fidelity (`EI-006`: calm document begins with calm scoping) · UC fidelity (`UC-009` format/range/content + Premium PDF gate + on-device generation).
- Concept-B checked; fidelity risk: hidden options leak wrong ranges/notes (privacy consent invisible — weaker `UC-009` + `EI-005`-adjacent trust).
- Candidate selection input: Concept-A advances (winner; range/flag interaction is state-heavy enough for a single prototype); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, configuration-state interaction).
- Function Visibility Matrix: `F-030` configure = `IMMEDIATE` (format); range/flags = `CONTEXTUAL` (scope after kind); `F-031` generate = `CONTEXTUAL` (commitment once valid).
- State sequence: P0 format choice → P1 range/flags (validated live) → P2 generate (progress + cancel) → `WF-015` with package.
- Task path: tap format → set range/flags → tap generate (3–5 taps). No gestures. Dead ends: none (invalid ranges disable generate with inline correction, never silent).
- Function placement: format always visible; scope contextual; generate pinned.
- Risks: entitlement confusion (mitigated: free CSV/JSON paths stated beside PDF lock); range-invalid dead feeling (mitigated: correction names the fix).
- Navigation targets: `WF-015`, `WF-018` (entitlement path) (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = consent-visible scoping, honest entitlement; weakness = none structural.
- Remove 30%: removing per-format consequence lines regresses informed choice — kept; removing the trust line regresses on-device confidence — kept (both load-bearing).
- Power User: repeat exports reuse session-kept config (1 tap to regenerate).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (3 formats, consequence-labeled) + Doherty Threshold (generation reserves progress + cancel state) + WCAG SC 3.3.1 (range errors identified inline with correction). No user override.

## §G. Approved Wireframes

- Screen value sentence: The right proof, scoped before it exists.
- Primary meaning and action: Choose what the document is, bound it, generate it here.
- Minimum evidence visible now: format options with consequence lines.
- Supporting and deferred information: range/flags + trust line support; the document deferred to preview.
- Dominant information carrier: format choice.
- Grouping map and relationship type: decision stack — kind (format) above scope (range/flags) above commitment (generate); scope-depends-on-kind relationship.
- Container inventory with justification: no cards (decision sequence reads as one flow; format options use dividers, not containers, to avoid choice-fragmentation).
- Open-space role: separation stages scoping (kind → scope → commit).
- Overload / long-content strategy: scope region scrolls on compact; format + generate fixed; AX5 holds single column.
- Empty-state value and next action: N/A (zero-seal routing never arrives here; entry surfaces own that CTA).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 format → #2 range/flags → #3 generate → #4 back.
- Content Zones Map (A/B/C/D): A Context (export intent) · B Input + CTA (format/scope/generate) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | format options   |  [Component:Radio Group §9.3]
  | range + flags    |  [Component:List Row §7.1]
  | on-device note   |  [Component:Text Block]
  | [ Generate     ] |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Radio §9.3 (format) · List Row §7.1 (range/flags) · Primary Button §3.1 · Inline Error §8.3 (range correction).
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (scope scrolls, format + generate fixed).
- 7 States: First Visit shows defaults (PDF/30d/sleep-on/notes-off); Returning restores session config; Error shows inline retry with config kept; Loading shows generation progress with cancel; Empty N/A (never arrives seal-less); Success = package → `WF-015`; Disabled = generate disabled until range valid (explained inline, never silent).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: format group labeled with consequences, errors announced (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1, errors paired with text (§1.3); options 48pt, generate 52pt thumb zone (§1.8).
- Entry / Exit points: `WF-008`/`WF-011`/`WF-017` in; `WF-015`/back out (matches FS §2).
- Cross-references: Source UC `UC-009` · Source EI `EI-006` · Owner F `F-030`, `F-031` (FR cite back-filled at Stage 6).
- Touch-target row: options 48pt; toggles 44pt; generate 52pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: generate pinned lower-middle thumb reach; format top for reading.
- Meaning-group cap: 3 groups (kind, scope, commitment), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on generate only (commitment behavior); options use selection cues, never link color.
