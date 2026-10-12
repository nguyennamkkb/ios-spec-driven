# Wireframe — WF-039 Export Center

**Screen**: `WF-039`
**Owner FS**: `FS-039` Export Center | **Source UC**: UC-024 | **Source EI**: EI-004 | **Owner F**: F-042 | **Archetype**: Management | **Importance**: Supporting | **Density**: Medium | **Group**: g7

## §A. Domain + Sources

Domain scope: G7 History and Export — therapy-ready output console: verdict summary of scope, format choice across image, document, and data, range control, and the generate commit.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-039 | Export Center | FS-039 | UC-024 | EI-004 | F-042 | Management | IMMEDIATE: generate section; CONTEXTUAL: summary section; SECONDARY: format section |

**Selected direction First Glance (from Design_Direction)**: insight cards read verdict-first — headline verdict dominates, evidence sits below.
**Wireframe structural interpretation**: the verdict line stating what the export contains leads; format options shape beneath; the range row plus generate control close as the single commit; empty ranges disable generation with guidance instead of failing late.

**EI-004 Scan Trace**: 1. Focal (verdict summary) → 2. Supporting (entry count plus range) → 3. Decision (format choice) → 4. Primary action (generate tap) → 5. Peripheral (photo-inclusion option).
**Wireframe compositional mapping**: Zone B carries the actionable list (summary plus formats plus generate); Zone D carries navigation plus the range control.

**Screen Value Contract**: primary value is a shareable file produced in one commit; minimum evidence is the verdict summary plus generate; supporting information is format options and range; deferred information is timeline browsing on WF-010. Dominant carrier is the verdict-led console flow.

Entry: from the More tab via export row; from WF-010 Timeline via export control with month param; from WF-014 Stats Dashboard via share control with range param. Exit: completed export opens the system share surface; cancel returns with options unchanged.

## §B. Divergent Composition Concepts

Concept A — Verdict-led console (composition: verdict summary first, format options second, range plus generate last; interaction: option taps plus generate commit with cancellable progress; hierarchy: scope confirmation first, shape second, commit last; disclosure: photo option secondary inside the document choice; navigation: pushed from More, WF-010, or WF-014; mental model: outcome-centric file production). Empty ranges disable generate with guidance.

Concept B — Format-first studio (composition: three large format cards hero above scope summary, generate beneath; hierarchy: output shape first, scope second; disclosure: range behind a picker row; navigation: same origins; mental model: object-centric output gallery). Differs from A on hierarchy (shape first vs scope first), carrier (format cards vs verdict line), and failure timing (empty range fails late after format affection vs scope confirmed first).

## §C. Low-Fi Structural Evidence

Concept A check: distinct on verdict order; neutral; EI-004 fidelity holds (verdict line above evidence); UC-024 fidelity holds (image, document, data, range, generate placed). Pass.

Concept B check: structurally distinct (format hero); neutral; EI-004 fidelity fails (shape wins over the verdict); UC fidelity weakens (therapy documents risk empty-range failure after format commitment). Pass with fidelity failure recorded.

Candidate selection input: prototype Concept A; Concept B loses because shape-first commitment confirms scope last, letting empty ranges fail late where Concept A never fails.

## §D. Functional Prototype Sprint

Prototype: FS-039 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here range-dependent enablement plus three renderer paths plus cancellable generation make the commit path state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| Share chart image (F-042) generate | IMMEDIATE | medium | high | confirm zone | the single commit producing the file |
| Export document-data file (supporting F-043) | IMMEDIATE-shared | low | high | same commit | document and data share the generate control |
| Verdict summary scope | CONTEXTUAL | high | high | above formats | confirms what the file will contain |
| Format options | SECONDARY | medium | high | middle section | shapes output after scope is confirmed |
| Change export range | PROGRESSIVE | low | medium | range row | re-derives scope on demand |

State Sequence: P0 entry with optional month or range param → P1 Loading (skeleton over summary while the count derives; options render immediately) → P2 Success content (summary plus formats plus range plus generate) → P3 format tap with [Haptic §3.0 Selection] → P4 range change re-derives summary instantly → P5 generate tap with [Progress Inline §2.7] and cancellable state → P6 system share surface opens plus [Toast §2.1] and [Haptic §3.4 Success]. Empty range disables generate with guidance; render failure keeps options with [Recovery §5.2 Retry button].

Task Path: confirm scope → pick format → tap generate (3 steps); range change optional; cancel abandons option changes. All steps are single-pointer taps; no gesture-only step.

Function Placement + Disclosure Model: summary stays visible; formats stay secondary; range stays progressive; generate stays anchored; timeline browsing defers to WF-010.

Risks: empty-range late failure (mitigated by disabled generate plus guidance); long render impatience (mitigated by cancellable progress); photo-weight surprise (mitigated by inclusion defaulting to off with a plain choice).

## §E. Prototype Comparison

Concept A critique: strengths are scope-first commitment with no late failure; weakness is a quieter format presentation, correct for a console. Concept B critique: strengths are output-shape delight; weaknesses are late empty-range failure and verdict demotion.

Remove 30% stress test: removed the photo-inclusion row from first glance (kept inside the document choice) and the per-format description lines (kept as bare option labels); summary plus formats plus range plus generate remain. Result: production intact; option prose deferred without losing choice.

Power User stress test: repeat monthly exports keep the last range and format so regeneration is one tap; no re-picking per month; cancel never destroys the finished file. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Scope confirmed | first | last |
| Empty-range failure | never (disabled) | late |
| Taps to file | 2–3 | 3–4 |

Recommendation: Concept A wins; allocated as WF-039.

Seven-state coverage: First Visit shows the console with a one-line orientation; Returning restores last range and format; Error keeps options with inline error and Retry; Loading shows the summary skeleton; Empty never renders blank (empty range disables generate with guidance, options stay visible); Success is the share surface plus toast; Disabled covers empty-range gating with reason.

## §F. UX Direction Gate

Decision: Approve Concept A as WF-039. Evidence complete: rationale plus Low-Fi (§C) plus prototype sequence (§D) plus matrix plus Remove 30% plus Power User (§E). Laws cited: Gestalt common region (summary plus count as one scope object); Hick's law (three formats, one generate); Cowan cap (3 groups); Fitts's law (format options 44pt, generate 52pt in thumb band); Doherty Threshold (generation reserves cancellable progress state); WCAG touch and contrast floors; Apple HIG console minima. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-039 produces a shareable image, therapy document, or data file from a confirmed range through one verdict-led commit.
Primary meaning and action: confirmed scope is the meaning; the generate control is the action.
Minimum evidence visible now: verdict summary with entry count and range plus the generate control.
Supporting and deferred information: supporting is format options and the photo choice; deferred is timeline browsing on WF-010.
Dominant information carrier: verdict-led console flow.
Grouping map and relationship type: summary groups verdict with count and range by common region; formats group by similarity as one choice set; range attaches to generate by connectedness as the commit unit.
Container inventory with justification: one container for the format choice set (semantic boundary of output shape) plus no container for the summary (framing verdict text); generate unboxed and anchored as the commit.
Open-space role: space between summary and formats marks scope-versus-shape; space above generate isolates production.
Overload / long-content strategy: Medium density fits without scroll at default size; large text wraps the verdict and options with generate still anchored.
Empty-state value and next action: empty ranges disable generation with pick-another guidance; options stay visible so the screen never blanks.
Visual Hierarchy #1 → #4 (eye-priority order): #1 verdict summary; #2 generate control; #3 format options; #4 range row.
Content Zones Map (A/B/C/D): Management archetype — Zone B Actionable List (summary plus formats plus generate); Zone D Navigation plus range bar; Zone A and Zone C not required by this archetype.
ASCII layout with component references: top bar [Component:navBar §1]; verdict summary lines; format options [Component:radio §9.3]; range row [Component:listRow §7.1]; photo choice [Component:checkbox §9.2]; generate control [Component:btnPrimary §3.1]; inline progress [Component:progressInline §8.7]; summary skeleton [Component:skeleton §12.4].
Component list citing _common-components.md §X.Y: navBar §1, radio §9.3, listRow §7.1, checkbox §9.2, btnPrimary §3.1, progressInline §8.7, skeleton §12.4.
Layout variants (≥1 for Medium/Dense): compact 375pt stacks summary above formats with generate anchored; regular width keeps the same column with wider options; Dynamic Type 200% wraps verdict and options with generate still reachable.
State matrix (7 states): First Visit — console plus orientation; Returning — last range and format kept; Error — options intact with inline error and Retry; Loading — summary skeleton; Empty — empty-range guidance with disabled generate; Success — share surface plus toast; Disabled — empty-range gating with reason.
Touch-target row: format options 44pt minimum; range row 44pt; generate 52pt; summary read-only with adjacent 44pt controls as minima; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: generate in the lower-middle thumb band; formats center-screen for thumb reach; no top-only critical control.
Meaning-group cap: 3 groups (summary, formats, generate) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on generate and retry with identical behavior, never decorative.
a11y notes: summary exposed as one assertive element with count per _app-wide-patterns.md §1.1; Dynamic Type to 200% with anchored generate per §1.2; text contrast 4.5:1 and control contrast 3:1 per §1.3; all controls at 44pt minimum per §1.8.
Entry / Exit points: entry from the More tab, WF-010, and WF-014; exit to the system share surface on success, back otherwise.
Cross-references: Source UC UC-024; Source EI EI-004; Owner F F-042.
