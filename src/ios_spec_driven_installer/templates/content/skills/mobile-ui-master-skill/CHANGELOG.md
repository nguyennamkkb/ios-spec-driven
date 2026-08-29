# Changelog

## 1.6.0 — Functional Prototype Evidence Review

- Extended `mode=review` with target `prototype`; no new master mode was added.
- Added a non-weighted Functional Prototype Evidence Check for state progression, function visibility/disclosure, task completion/recovery, neutrality, and manifest coverage.
- Kept winner selection and the weighted UX Direction Gate in Step 5; review cannot allocate `WF-XXX` or reclassify function placement.

## 1.5.0 — Creative Information Composition and Screen Value Density

- Added `references/12-creative-information-composition.md` with two reusable capabilities: Screen Value Contract and information-density balancing.
- Added container justification and anti-boxing rules so cards/surfaces follow semantic or interaction boundaries instead of becoming the default layout language.
- Added explicit handling for under-filled normal screens, true empty states, overloaded screens, purposeful whitespace, and progressive disclosure.
- Integrated the protocol into `mode=experience`, `mode=ui`, Low-Fi evidence review, and High-Fi Review Gate.
- Added hard failures for boxed composition that obscures value and value-density failures that hide meaning, evidence, recovery, or the primary decision.

## 1.4.0 — Review Gate for Pencil MCP Integration (Project Docs Workflow v2.1)

- Added **§0.4 `mode=review` — Visual Reality Reviewer** (NEW third mode):
  - Input is target-specific and selective: Low-Fi uses matching EI/UC/concept rationale; High-Fi uses matching WF/UI/VD plus relevant upstream sections and Pencil evidence
  - Review visual fidelity against EI + WF + UI Blueprint + VD
  - Must NOT: allocate EI/WF/FR, silently redesign, change VD without approval
  - 12 review questions (First Glance, Scan, hierarchy, CTA timing, etc.)
  - Loop-back rules per finding type
- Added **§18.3 Review Gate rubric** (100 points, NEW):
  - Product / Behavior Fidelity 15, Perceptual Fidelity 25, Structural Fidelity to WF 15, Visual Hierarchy & Readability 15, Accessibility Reality Check 10, Platform Fit 5, State Clarity 5, Design-System Fidelity 5, Adaptive / Responsive Fidelity 5
  - Pass: Total ≥80, no dim <3, Product/Behavior ≥4, Perceptual ≥4, Structural ≥4, Accessibility ≥4
  - 7 Hard Fail conditions: First Glance inverted, primary action hidden, required state undistinguishable, Pencil changes product behavior, Pencil changes structural decision (unapproved), critical content clipped/overlap, accessibility blocks core task
  - Severity levels: BLOCKER / HIGH / MEDIUM / LOW with specific format
- Added **§19 v2.1 references** for `mode=review` — explicit must-load reference list
- Added **§18.4 Low-Fi Evidence Gate** so pre-WF renders can be validated without impossible UI/WF/FR prerequisites or falsely completing High-Fi review state
- **Backward compatible with v1.3.0**: v2 invocation uses 3 explicit modes (experience/ui/review). v1.2 invocation (no mode flag) still works.

## 1.3.0 — Explicit Invocation Modes for Project Docs Workflow v2

- Added **§0 Invocation Contract** defining two explicit modes:
  - `mode=experience` — Designer Brain: PRD + UC → EI + divergent concepts before structural commitment.
  - `mode=ui` — Design Critic + UI Realization: EI + WF + FR + UX Flow → implementation-ready UI without overwriting the perceptual thesis.
- Each mode now declares **strict Input / Runs / Must NOT / Output** boundaries so the skill cannot overstep its role in the v2 pipeline.
- Added **§18 Mode-specific Quality Gates**:
  - **Experience Gate** rubric (100đ): Product Truth Fidelity (25), First Glance Clarity (15), Scan Coherence (15), Attention Architecture (15), Interaction Gravity (10), Creative Opportunity / Divergence (20). Pass ≥80, no dim <3, Product Truth ≥4, Core EI First Glance ≥4. Hard Fail on lost required action / business rule / recovery path / invented product behavior / changed UC outcome.
  - **UI Gate** rubric (100đ): Product/Behavior Fidelity (20), Perceptual Fidelity (20), Visual Hierarchy & Readability (15), Accessibility (15), Platform Fit (10), Design-System Coherence (10), Adaptive + State Completeness (5), Motion Appropriateness (5). Pass ≥80, no dim <3, Product/Behavior ≥4, Perceptual ≥4, A11y ≥4. Hard Fail on Attention inversion / Decision undiscoverable / Suppressed→focal / State attention contradicts EI.
- Added **§19 Cross-mode references** — explicit do-not-load list for `mode=experience` and mandatory-load list for `mode=ui`.
- **Backward compatible with v1.2.0**: the existing single-flow workflow (Phase A–L) is preserved and tagged with mode membership. v1.2 invocation (no mode flag) defaults to the full single-flow behavior; v2 invocation uses explicit modes.

## 1.2.0 — Perceptual Reasoning

- Added `references/00-perceptual-reasoning.md` as the mandatory bridge between use-case understanding and UI composition.
- Rebuilt the master workflow around `Use Case Truth -> First Glance -> Scan/Attention -> Creative Divergence -> Convergence -> UI Realization -> Critique`.
- Added explicit **First Glance**, **Scan Trace**, **Attention Architecture**, **Interaction Gravity**, **Visual Rhythm**, and state-sensitive attention reasoning.
- Changed the philosophy of references from layout-generating manuals to **critic frameworks** that challenge an already-reasoned design direction.
- Preserved business, accessibility, safety, and mandatory native constraints as non-negotiable throughout generation.
- Reworked `10-creative-direction-protocol.md` so creativity differs by attention path, mental model, composition, and interaction rather than cosmetic variants.
- Reframed screen topology/pattern logic in `02-mobile-screen-architecture.md` as diagnostic/realization vocabulary rather than a screen-category lookup table.
- Updated screen spec, UI review, and smoke-test templates with First Glance, Scan Trace, perceptual fidelity, state attention shifts, and reference-as-critic behavior.
- Added explicit instruction that named patterns such as F/Z, hero-detail, grid, and card stacks are descriptive vocabulary, never automatic answers.

## 1.1.0

- Converted references `01`–`11` into operational decision manuals for agents.
- Expanded `02-mobile-screen-architecture.md` with screen-composition algorithm, topology decisions, CTA placement, scroll ownership, and adaptive composition.
- Expanded `05-mobile-first-platform-guidelines.md` with product invariants vs native overrides, platform mapping procedure, gesture decisions, and large-screen adaptation.
- Expanded `06-scalable-design-system.md` with reuse decision tree, component contract, pattern/component boundary, state matrix, and governance rules.
- Added MUST/MUST NOT rules, anti-patterns, validation checklists, and expected-output contracts across references.
