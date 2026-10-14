# WF-013 Insights Empty — wireframe (mirrors `feature-screens/FS-013-insights-empty.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Insights & Correlations · **Owner FS**: `FS-013` · **Source UC**: `UC-007`, `UC-001` · **Source EI**: `EI-003` · **Owner F**: `F-027`, `F-028`, `F-029`
- **Archetype**: Action · **Density**: Light (3 zones used)
- **First Glance (structural)**: the exact progress count dominates; sealed preview and resume CTA support. Wireframe interpretation: honest-counter surface — number first, proof second, path third.
- **Scan Trace**: 1. Focal (count) → 2. Supporting (sealed preview) → 3. Decision (log now vs browse) → 4. Primary action (resume CTA) → 5. Peripheral (tabs).
- **Screen Value Contract**: primary value = trustworthy waiting; minimum evidence = exact count (never "almost there"); supporting = sealed proof; deferred = letters themselves; carrier = counter.
- **Entry/Exit**: tab Insights while <14 days in; `WF-011` vessel link in; `WF-005` log out; tabs out; tab root.

## §B. Divergent Composition Concepts

- **Concept-A / honest counter (chosen)**: big count, sealed preview strip, resume CTA. Axes: composition evidence-stack; hierarchy number-first; carrier count + sealed proof; mental model progress-ledger.
- **Concept-B / motivational interstitial**: quote hero with CTA, count small. Axes: composition affective-first; hierarchy encouragement-first; carrier editorial voice.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on carrier axis · neutral · EI fidelity (`EI-003`: reward protected by honest gating) · UC fidelity (`UC-007` 14-day rule exact; `UC-001` resume path).
- Concept-B checked; fidelity risk: platitudes disrespect logged effort and hide the rule (vagueness breeds distrust — weaker `EI-003`).
- Candidate selection input: Concept-A advances (winner; trivial interaction, single prototype for the countdown state); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, countdown-state interaction).
- Function Visibility Matrix: `F-027` progress = `IMMEDIATE` (count); `F-028` sealed preview = `CONTEXTUAL`; `F-029` resume = `CONTEXTUAL` (path once gap is felt).
- State sequence: P0 count + preview + CTA → P1 resume via `WF-005` → P2 count increments on return; unlock at 14 flips to `WF-011`.
- Task path: read count (0 taps) → tap CTA (1 tap). No gestures. Dead ends: none.
- Function placement: count always visible; preview contextual; CTA contextual-post-read.
- Risks: count staleness (mitigated: recompute on appearance); preview-tease frustration (mitigated: sealed honestly, dated).
- Navigation targets: `WF-005`, `WF-011` (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = exactness + sealed proof; weakness = none structural.
- Remove 30%: removing the preview regresses belief (count alone is a claim) — kept; removing motivational copy entirely improves honesty — adopted (no platitudes ship).
- Power User: N/A (transient pre-unlock surface).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (one path: log) + Gestalt common-fate (count + preview read as one progress object) + ethical-retention screen (no streak-anxiety copy, exact counts only). No user override.

## §G. Approved Wireframes

- Screen value sentence: Exactly how close, proven sealed, one path forward.
- Primary meaning and action: 9 of 14 — your letter is real; log to reach it.
- Minimum evidence visible now: exact progress count.
- Supporting and deferred information: sealed preview supports; letter content deferred to unlock.
- Dominant information carrier: counter + sealed strip.
- Grouping map and relationship type: ledger stack — count (position) above preview (proof) above CTA (path); proof-substantiates-position relationship.
- Container inventory with justification: no cards (count/proof/path read as one ledger; containers would stage-manage honesty).
- Open-space role: count isolation guarantees number-first reading.
- Overload / long-content strategy: fixed content, no-scroll; AX5 wraps without clipping.
- Empty-state value and next action: zero-day variant shows count zero with CTA hero (this surface IS the never-created answer); empty-state illustration `AST-001` shown beside the CTA.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 count → #2 sealed preview → #3 CTA → #4 tabs.
- Content Zones Map (A/B/C/D): A Context (count) · B Input + CTA (resume) · C Proof (sealed preview, narrative allowance) · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | 9 of 14 days     |  [Component:Text Block]
  | [sealed preview] |  [Component:Sealed Strip]
  | [ Log today    ] |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1.
- Layout variants (≥1 for Medium/Dense): Light ships one layout (identical landscape).
- 7 States: First Visit shows count + preview + CTA; Returning shows updated count (unlock flips to `WF-011`); Error N/A (compute retries silently, CTA never depends on count); Loading shows skeleton count (brief local compute); Empty = zero-day variant with CTA hero; Success = resume tap → `WF-005`; Disabled N/A (CTA always live).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: count announced with context ("9 of 14 days toward first letter"), preview marked sealed (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); CTA 52pt thumb zone (§1.8).
- Entry / Exit points: tab/`WF-011` in; `WF-005`/tabs out (matches FS §2).
- Cross-references: Source UC `UC-007`, `UC-001` · Source EI `EI-003` · Owner F `F-027`, `F-028`, `F-029` (FR cite back-filled at Stage 6).
- Touch-target row: CTA 52pt; preview non-interactive (no dead taps — clearly sealed) (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: CTA above tab bar in thumb reach; count top for reading.
- Meaning-group cap: 3 groups (position, proof, path), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on CTA only (commitment behavior); count/preview never use it.
