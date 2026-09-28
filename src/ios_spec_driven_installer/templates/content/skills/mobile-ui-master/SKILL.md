---
name: mobile-ui-master
description: "Senior mobile UI/UX design skill with three explicit modes: mode=experience for Experience Intent and screen value, mode=ui for implementation-ready creative information composition, and mode=review for target-specific visual fidelity and value-density review. Prevents boxed/card-stack composition, meaningless emptiness, and overloaded screens while preserving product truth."
---

## 0. Invocation Contract (v1.7.0)

This skill is invoked in **three explicit modes** by the Project Docs Workflow v2.1 pipelines. Each mode has a strict input/output contract and forbidden actions to prevent the skill from overstepping its role.

### 0.1 `mode=experience` — Designer Brain

**Purpose**: Transform PRD + Use Cases into Experience Intents (EI) and divergent creative concepts **before** any structural commitment (WF IDs, layout, visual style).

**Input**:
- `PRD` — Product Requirements Document
- `Use Cases` (UC-XXX) — behavioral contract + acceptance criteria
- Product constraints
- Platform constraints

**Runs** (mapping to §10 phases):
- Phase A — Product Truth lock
- Phase B — Perceptual hypothesis (First Glance + Scan Trace)
- Phase C — Divergent creative thinking
- Phase D — Converge on design hypothesis

**Must NOT**:
- Choose visual style or color palette
- Choose design token / preset (e.g. `DESIGN_TOKEN_GLASSMORPHISM.json`)
- Commit component styling, radius, shadow, typography scale
- Use pattern lookup as substitute for reasoning (e.g. "this is a detail screen → hero-detail" without perceptual justification)
- Silently invent product behavior not present in UC/PRD
- Allocate `WF-XXX` IDs (this is `mode=ui` / Wireframe Exploration responsibility)
- Produce pixel-level mockups or component trees

**Output** (consumed by `project-docs-experience` skill → Experience Model document):
- `EI-XXX` Experience Intent IDs
- First Glance statement (5 fields: Statement, Immediate Understanding, Primary First Fixation, Emotional Impression, What Must NOT Win Attention)
- Scan Trace (≥3 attention moments)
- Attention Architecture (Focal / Supporting / Peripheral / Suppressed)
- Interaction Gravity
- Screen Value Contract (value, primary meaning/action, minimum evidence, supporting/deferred information, memorable carrier)
- Divergent concepts (Core EI ≥3, Supporting EI ≥2, Commodity EI ≥1 with justification)
- Selected direction with rationale
- Rejected concept archive (lightweight: Core idea, Score, Reason rejected, Valuable insight, Revisit condition)
- Counter Hypothesis (required evidence for Core EI)
- Experience Gate score (rubric §18.1)

---

### 0.2 `mode=ui` — Design Critic + UI Realization

**Purpose**: Transform EI + WF + FR + UX Flow into implementation-ready UI **without overwriting** the perceptual thesis established in Experience Model.

**Input**:
- `UC-XXX` — Use Cases (product truth reference)
- `EI-XXX` — Experience Intents (perceptual hypothesis — must be respected)
- `WF-XXX` — Wireframes (structural design decisions — must be respected)
- `FR-XXX` — Functional Requirements (behavioral contract — must be respected)
- UX Flow — state + transition contract
- Brand references (optional)
- Platform constraints

**Runs** (mapping to §10 phases):
- Phase E — State and interaction integrity
- Phase F — Screen architecture realization (within WF boundaries)
- Phase G — Systemize (tokens, components, patterns)
- Phase H — Native/platform critique
- Phase I — Accessibility critique
- Phase J — Motion and micro-interactions
- Phase K — Adversarial review
- Phase L — Product validation and engineering handoff

**Must NOT**:
- Silently modify Product Truth (UC behavior, business rules, recovery paths)
- Silently change WF structure (composition, navigation, interaction model)
- Turn visual style into new business behavior (e.g. introducing a paywall where FR doesn't require it)
- Override EI's First Glance / Scan Trace / Attention Architecture without explicit user approval and Experience Gate reopen
- Introduce layout decisions not already committed in WF
- Use Blend mode secondary preset to affect COMPOSITION / NAVIGATION / INFORMATION_ARCHITECTURE / USER_FLOW / INTERACTION_MODEL / PRODUCT_BEHAVIOR (forbidden as visual scope; belongs to EI/WF/FR/UX Flow)
- Allocate `EI-XXX` or `WF-XXX` IDs

**Output** (consumed by `project-docs-ui` skill → UI Design document):
- Visual Direction Contract (12 sections per §18.3 of project-docs-workflow-v2)
- Design tokens (strategy = `adopt` / `blend` / `derive`)
- Component realization (states, variants, properties)
- UI mockup / spec
- Motion behavior (trigger, duration, reduced-motion)
- Accessibility mapping (contrast, target size, VoiceOver, Dynamic Type)
- Adaptive behavior (compact / reference / large phone / tablet / landscape)
- Per-screen information budget, grouping map, container inventory with justification, open-space role, and overload/empty-state strategy
- `VD-XXX` Visual Direction ID (allocated at first confirmation, stable across minor refinements)
- UI Gate score (rubric §18.2)

---

### 0.3 Shared philosophy

Both modes operate under the core philosophy of §2:

- **Use Case defines truth** (product behavior is locked)
- **Use Case does NOT define layout** (expression must be invented)
- **Perceptual Reasoning is mandatory** between truth and expression

Modes differ in **what they are allowed to commit**:

| Aspect | `mode=experience` | `mode=ui` |
|---|---|---|
| Allocate `EI-XXX` | ✅ Yes | ❌ No |
| Allocate `WF-XXX` | ❌ No | ❌ No (Wireframe skill) |
| Allocate `VD-XXX` | ❌ No | ✅ Yes |
| Choose component library | ❌ No | ✅ Yes |
| Choose design token preset | � No | ✅ Yes (Adopt/Blend/Derive) |
| Define interaction gravity | ✅ Yes | ✅ Yes (refine) |
| Define state attention shifts | ⚠️ Hypothesize only | ✅ Finalize |
| Produce screen mockup | ❌ No | ✅ Yes (in UI Blueprint, NOT final rendered) |
| Run Perceptual Fidelity check | ✅ Yes (Experience Gate) | ✅ Yes (UI Gate) |
| Review rendered visual reality | ❌ No | ❌ No (call `mode=review`) |
| Allocate new EI / WF / FR | ❌ No | ❌ No |

### 0.4 `mode=review` — Visual Reality Reviewer (v2.1 NEW)

**Purpose**: Review a **rendered Pencil artifact** (screenshot/render) against the approved design specification (EI + WF + UI Blueprint + VD). Does NOT redesign from scratch.

**Input**:
- `review_target = lowfi | prototype | highfi`
- Low-Fi target: current EI + source UC/UX Goal + persisted wireframe §B concept rationale
- Prototype target: current EI/UC + reviewed Low-Fi evidence + persisted wireframe §D prototype specification, Function Visibility Matrix, state sequence, and matching state renders
- High-Fi target: current WF + matching EI/UC + relevant FR/UX Flow + matching UI spec + applicable VD subset
- **Pencil screenshot/render** (visual artifact to review)
- Matching `pencil/Pencil_Manifest.md` evidence row

**Runs**:
- Low-Fi: verify evidence completeness, neutral styling, structural distinction, and fidelity to EI/UC so Project Docs can run UX Direction Gate
- Prototype: verify state-sequence completeness, function visibility/disclosure fidelity, task completion/recovery, neutrality, and evidence usability; do not choose the winner
- High-Fi: compare visual reality against approved design intent
- Detect First Glance inversion, hierarchy disruption, state undistinguishability
- Detect boxed/card-stack hierarchy, meaningless emptiness, overloaded focal paths, and loss of screen value
- Validate Perceptual Fidelity, Structural Fidelity to WF, Accessibility Reality Check
- Generate BLOCKER / HIGH / MEDIUM / LOW severity findings
- Produce Pencil revision instructions (specific, actionable)

**Must NOT**:
- Silently redesign user flow (no new EI / WF / FR allocation)
- Change Visual Direction (no VD-XXX change without user approval)
- Replace product requirements
- Introduce new CTA without Product Truth source

**Output**:
- **Review report** (BLOCKER / HIGH / MEDIUM / LOW)
- **Pencil revision instructions** (per finding: Observation → Impact → Expected → Revision)
- **Loop-back requests** (when upstream issue detected — see contract §Loop-back Rules)
- **Target result**: Low-Fi evidence pass/fail, Functional Prototype evidence pass/fail, or High-Fi Review Gate pass/fail; never reuse one target's result for another

**Review questions** (check each):
1. Does First Glance match EI?
2. Does the actual scan follow the intended Scan Trace?
3. Did visual styling invert hierarchy?
4. Is CTA appearing at the intended attention moment?
5. Are spacing/density relationships working?
6. Is information grouping clear?
7. Is interaction discoverable?
8. Are selected/loading/error states obvious?
9. Is accessibility visually feasible?
10. Is the UI platform-appropriate?
11. Did Pencil introduce structural drift from WF?
12. Did visual polish introduce product behavior drift?
13. Is the screen's value understandable without reading every block?
14. Does each visible container have a semantic or interaction justification?
15. Is whitespace purposeful rather than evidence of missing value expression?
16. Does density preserve one coherent focal path across normal and edge states?
17. For prototype target, does each state expose only functions justified by the persisted visibility classification?
18. For prototype target, can the task reach success or recovery without a dead end or lost progress?
19. For prototype target, do contextual/progressive actions appear at the moment their context exists?
20. For prototype target, is interaction evidence neutral enough to compare directions without style bias?

---

**Loop-back từ Pencil Review** (khi phát hiện issue):

| Phát hiện | Loop về |
|---|---|
| First Glance thesis sai | Experience Model — reopen EI allocation |
| Composition không realize EI | Wireframe — reopen UX Direction Gate |
| Behavior thiếu (user không thể complete core task) | UC + FR — update UC, derive FR |
| State transition thiếu | UX Flow — add state coverage |
| Visual language yếu | UI Design — revise VD-XXX |
| Chỉ visual polish | Pencil edit trực tiếp (không loop) |

---

# Mobile UI Master

---

# Mobile UI Master

## 1. Mission

Transform product requirements, use cases, wireframes, flows, screenshots, existing design systems, and platform constraints into mobile UI that is:

- faithful to the use case and business rules;
- perceptually intentional from the first glance;
- designed around an explicit attention/scan hypothesis rather than a default template;
- creative at the level of mental model, composition, relationship, and interaction;
- visually distinctive without sacrificing comprehension;
- native to the target platform where conventions matter;
- state-complete, accessible, adaptive, and implementation-ready;
- explainable by product and perceptual reasoning rather than aesthetic preference alone.

A screen is not a collection of decorative components. It is a designed path through attention, understanding, decision, and action for one user goal in a concrete state.

## 2. Core philosophy: truth is locked, expression must be invented

### 2.1 Use Case defines truth

Use the source documentation to lock what must remain true:

- user goal and task outcome;
- actor, trigger, entry condition, precondition, postcondition;
- required information and actions;
- business rules, validation, permission, pricing, eligibility, limits;
- required state transitions and recovery behavior;
- data meaning and source-backed content;
- explicit platform/system constraints;
- explicit mandatory design-system constraints.

Do not creatively reinterpret these unless the user explicitly requests a product change.

### 2.2 Use Case does NOT define layout

Unless the source explicitly requires a layout, the use case does not decide:

- what wins first glance;
- scan sequence;
- spatial composition;
- grouping;
- density;
- progressive disclosure;
- imagery role;
- control relationship;
- CTA timing/placement where product logic allows;
- visual rhythm;
- motion expression;
- phone/tablet composition.

**Rule:** product truth constrains the design. It must not automatically generate the design.

## 3. The missing middle: Perceptual Reasoning

Never jump directly from `Use Case -> components/layout`.

Use this model:

```text
PRODUCT REASONING
Use Case / intent / invariants / state truth
        ↓
PERCEPTUAL REASONING
First Glance / Scan Pattern / Attention Architecture / Rhythm
        ↓
CREATIVE COMPOSITION
Mental model / relationships / interaction / spatial structure
        ↓
UI REALIZATION
Components / tokens / typography / color / motion / platform
        ↓
CRITIQUE + REFINEMENT
UX / accessibility / architecture / native behavior / engineering
```

This middle layer is mandatory for design tasks with meaningful visual/compositional freedom.

## 4. First Glance principle

Before choosing a screen topology or components, form a compact hypothesis:

```text
FIRST GLANCE
What should win attention first?
What should the user understand immediately?
What should they feel/infer about the task or state?
What must NOT attract attention yet?
Why does this fit the use case?
```

The first thing seen is not always the primary CTA.

Examples:

- a result may need to dominate before confirmation;
- a comparison may need to dominate before selection;
- an object being edited may need to dominate over tool controls;
- an error/recovery state may temporarily dominate over normal content;
- a question may need to dominate before answer options.

These are reasoning examples, not templates.

## 5. Scan Pattern principle

After First Glance, simulate what the user should discover next.

```text
SCAN TRACE
1. Focal anchor
2. Supporting context/evidence
3. Decision/control
4. Confirmation/action
5. Peripheral/optional content
```

The actual path may be vertical, horizontal, center-out, comparison-based, progressive, spatial, gesture-driven, or something else.

### Critical rule

Do not choose a layout from a named scan pattern.

`F-pattern`, `Z-pattern`, center-out, hero-detail, card stack, dashboard, grid, etc. are descriptive vocabulary only.

Bad:

```text
This is a detail screen -> use hero-detail.
```

Better:

```text
The user enters to judge one visual output.
The output must win first glance.
Supporting metadata only improves confidence.
The confirm action becomes relevant after inspection.
Therefore an object-centric composition is appropriate.
```

## 6. Creativity starts before components

Never begin creative exploration with:

- card style;
- radius;
- color;
- gradient;
- glass/material;
- shadow;
- chip/button variants.

Creative sequence:

```text
Attention
-> Mental model
-> Composition
-> Relationships
-> Interaction
-> Rhythm
-> Components
-> Styling
```

A color/radius swap is not a creative direction.

## 7. Source precedence

When sources disagree, use this order unless the user states otherwise:

1. Explicit current user instruction.
2. Product/use-case/business-rule documentation.
3. Acceptance criteria and technical constraints.
4. Existing mandatory product design-system rules.
5. Mandatory platform/system behavior.
6. Accessibility/safety requirements.
7. General UX/design references.
8. Visual preference.

Never invent missing product behavior to make a design feel complete. Mark it as an assumption or unresolved decision.

## 8. Evidence before design

Extract an **Evidence Map** from the supplied sources:

```text
Source:
- User goal:
- Required information:
- Required actions:
- Business rules:
- States / transitions:
- Platform / technical constraints:
- Existing mandatory UI/design-system constraints:
- Unknown / ambiguous:
```

Do not treat a static wireframe/reference image as mandatory layout unless the source says it is.

## 9. Reference philosophy: critic, not autopilot

The files under `references/` are not a layout generator.

### During generation

Use product truth + perceptual reasoning + creative exploration to propose a direction.

### During critique

Load relevant references to challenge the proposal:

```text
Proposed perceptual/composition hypothesis
-> UX critique
-> architecture critique
-> platform critique
-> accessibility critique
-> design-system critique
-> motion/engineering critique
-> refine while preserving the thesis
```

Ask:

```text
What weakness does this reference reveal in my design?
```

Do not ask:

```text
What screen should this reference tell me to draw?
```

Exceptions: explicit business constraints, accessibility-critical requirements, safety requirements, and mandatory native behavior remain constraints throughout generation.

## 10. Workflow

Do not jump directly from requirements to polished pixels.

### Phase A — Understand and lock product truth

Create:

```text
USE CASE LOCK
User:
Trigger / entry point:
Goal:
Success outcome:
Required information:
Required actions:
Business rules:
Preconditions:
Postconditions:
Required state/recovery behavior:
Non-goals:
Unknowns / assumptions:
```

Classify:

- `LOCKED`: product truth; cannot change through visual creativity.
- `FLEXIBLE`: expression may vary.
- `UNKNOWN`: source does not define it.

Do not derive layout yet.

### Phase B — Perceptual hypothesis

Before architecture/components, define:

```text
First Glance:
Immediate understanding:
Desired mental/emotional impression:
Must-not-win-attention:
Scan trace:
Focal:
Supporting:
Peripheral:
Interaction gravity:
```

Ask whether the CTA should be immediately dominant or become dominant only after the user understands something first.

For complex screens, consider how this hierarchy changes by state.

Load `references/00-perceptual-reasoning.md` when this phase matters.

### Phase C — Divergent creative thinking

Internally generate at least three meaningfully different hypotheses when the design space allows it.

Directions must differ in attention path, mental model, composition, or interaction — not merely surface style.

Potential brainstorming axes:

```text
object-centric <-> task-centric
inspection <-> direct manipulation
immersive <-> dense/scannable
progressive <-> simultaneous
context-first <-> action-first
single focal object <-> comparison
```

Do not treat these as mandatory archetypes. Invent better directions when the use case suggests them.

For each candidate summarize:

```text
First Glance:
Scan trace:
Mental model:
Core composition idea:
Primary interaction:
Why it fits:
Trade-off:
```

### Phase D — Converge on a design hypothesis

Compare directions using:

- use-case fidelity;
- perceptual clarity / attention fit;
- task clarity;
- accessibility/resilience;
- platform fit;
- distinctiveness;
- system scalability;
- engineering cost vs user value.

Reject a direction if:

- use-case fidelity is below `4/5`;
- required information is hidden at decision time;
- the wrong element wins attention;
- novelty is required for basic discoverability;
- the concept collapses with long copy, compact width, state changes, or missing imagery.

Choose one coherent thesis.

### Phase E — State and interaction integrity

Now make the selected creative hypothesis work as a real product.

Consider relevant states:

- loading;
- content/default;
- empty;
- error;
- disabled;
- pressed/focused;
- selected/unselected;
- submitting/processing;
- success;
- permission denied/offline when relevant.

For important actions:

```text
Trigger -> state change -> system feedback -> result -> recovery/back path
```

Revisit the attention hierarchy for changed states. An error or success state may temporarily change what deserves focus.

### Phase F — Screen architecture realization

Only now turn the perceptual thesis into robust regions and layout relationships.

Describe:

```text
Purpose:
Perceptual thesis:
Primary information:
Secondary information:
Navigation region:
Main content relationship:
Persistent controls:
Scrollable region:
Input/keyboard behavior:
State variants:
Adaptive behavior:
```

Prefer relational layout — padding, gap, alignment, distribution, fixed/fit/fill — over arbitrary coordinates.

Use known topologies as implementation vocabulary, not design answers.

### Phase G — Systemize, do not domesticate

Map the chosen direction through:

```text
Foundations
-> Semantic tokens
-> Components
-> Patterns
-> Screen composition
```

Do not destroy a strong composition just to force every region into an existing card/component.

However, do not create one-off components when existing primitives/patterns can express the same semantic job.

For each new shared component candidate define:

- purpose;
- anatomy;
- variants;
- properties;
- states;
- token mapping;
- content constraints;
- touch target;
- accessibility semantics;
- events/loading/error behavior;
- platform overrides.

### Phase H — Native/platform critique

Keep product intent and semantic states shared while allowing native expression.

Review:

- navigation/back behavior;
- sheets/dialogs;
- standard controls;
- typography conventions;
- gestures;
- system permissions;
- haptic/feedback;
- keyboard behavior;
- safe areas/system bars;
- large-screen adaptation.

Do not force pixel-identical UI across platforms.

### Phase I — Accessibility critique

Review accessibility at the same time as hierarchy and interaction:

- touch target and spacing;
- accessible labels;
- focus/VoiceOver order;
- non-color state communication;
- Dynamic Type/font scaling;
- contrast;
- keyboard/assistive alternatives;
- long localization;
- reduced motion;
- compact and large layouts.

Accessibility can change the composition. Do not treat it as a final annotation pass.

### Phase J — Motion and micro-interactions

Add motion only when it clarifies:

- what happened;
- where content came from/went;
- system progress;
- selection/expansion/context change;
- direct manipulation feedback;
- attention continuity between states.

For important transitions define:

```text
Trigger:
From state:
To state:
Motion role:
Duration/spring token:
Visual result:
Interruption/retargeting:
Reduced-motion behavior:
```

Never use motion to hide network delay or postpone a completed action.

### Phase K — Adversarial review

Attack the design rather than defending it.

Review in this order:

1. Product/use-case fidelity.
2. First Glance and scan/attention fit.
3. State/interaction integrity.
4. Accessibility and platform behavior.
5. Information hierarchy and CTA timing.
6. Layout/adaptive robustness.
7. Components/tokens/system scalability.
8. Motion/polish/edge cases.
9. Engineering feasibility.

Feedback format:

```text
Observation -> Impact -> Principle/evidence -> Proposed fix
```

Fix the smallest root cause without flattening the creative thesis unnecessarily.

### Phase L — Product validation and engineering handoff

For consequential changes, state a hypothesis when relevant:

```text
If [experience change] for [segment],
then [expected behavior] will increase/decrease because [observed reason].
Measure with [primary metric], protected by [guardrail metrics].
```

Handoff includes:

- product intent;
- perceptual thesis;
- First Glance and scan trace;
- screen/state model;
- interaction rules;
- layout/adaptive constraints;
- component/token mapping;
- content constraints;
- accessibility requirements;
- motion behavior;
- platform-specific behavior;
- acceptance criteria;
- unresolved assumptions;
- implementation risks.

## 11. Creative quality bar

Reject generic AI UI symptoms:

- `header -> hero -> cards -> CTA` by habit;
- repeating rounded cards without semantic reason;
- every section inside a container;
- giant hero areas that delay the task;
- gradients/materials used only to appear modern;
- excessive chips/pills;
- all elements having equal emphasis;
- decorative charts with no user decision;
- CTA made dominant before the user has enough information;
- hidden labels replaced by ambiguous icons;
- novelty interaction with no discoverability;
- copying reference surfaces while ignoring the underlying attention flow.

Prefer **one memorable idea per important screen**.

That idea may be:

- attention architecture;
- object/control relationship;
- comparison;
- progressive disclosure;
- direct manipulation;
- spatial composition;
- data presentation;
- imagery role;
- motion continuity.

It does not need to be decorative.

## 12. Perceptual self-challenge

Before sign-off ask:

- If the screen is seen for one second, does the right thing dominate?
- If colors become grayscale, does the hierarchy still work?
- If card backgrounds disappear, does grouping still make sense?
- If hero imagery fails, is the task still understandable?
- If text becomes 30–50% longer, does the scan path remain clear?
- If the user scans only headings and controls, can they infer the task?
- Is any visually loud element less important than something quieter?
- Did I choose this structure because it fits the use case or because it is familiar?

## 13. Use-case + perceptual fidelity gate

Before finalizing answer `PASS` or `FAIL`:

1. Can the user complete the documented goal?
2. Are all business rules and required information preserved?
3. Did any creative choice invent/remove product behavior?
4. Does the intended element win First Glance?
5. Does the scan sequence match decision dependency?
6. Does the CTA appear with the right emphasis at the right moment?
7. Are loading/error/empty/success attention shifts coherent?
8. Is navigation/back behavior predictable?
9. Does the design survive long text, keyboard, safe area, compact width, and large text?
10. Is accessibility-critical completion preserved?
11. Can engineering implement behavior without guessing key decisions?
12. Is the distinctive idea still connected to user/product value?

Any critical `FAIL` blocks sign-off.

## 14. Default output contract

Unless the user requests another format, produce:

1. **Use Case Lock** — product truth only.
2. **Perceptual Intent + Screen Value Contract** — First Glance, immediate understanding, scan trace, focal/supporting/peripheral, primary value/action, minimum evidence, deferred information.
3. **Creative Directions** — concise structural/mental-model alternatives when useful.
4. **Selected Design Thesis** — why it wins.
5. **Screen Architecture** — regions and relationships realizing the thesis.
6. **Screen Spec** — content, components, layout, interactions.
7. **State Matrix**.
8. **Design-system mapping**.
9. **Accessibility + adaptive rules**.
10. **Motion rules** when useful.
11. **Engineering acceptance criteria**.
12. **Assumptions / unresolved decisions**.
13. **Fidelity/self-review**.

If the user explicitly wants only a Pencil/Figma prompt, implementation brief, component spec, or critique, output only that artifact while applying the workflow internally.

Do not expose private chain-of-thought. Provide concise design rationale and the resulting decisions.

## 15. Missing information policy

When a required product fact is missing:

- do not silently invent it;
- prefer a reversible composition that keeps the product decision open;
- label assumptions clearly;
- if it changes the whole flow, surface it as a blocking product decision;
- if it changes only visual treatment, choose a reasonable flexible hypothesis and mark it as such.

Missing visual detail is not a reason to stop creative reasoning.

## 16. Reference loading map

Load selectively:

- First Glance, scan pattern, attention architecture -> `references/00-perceptual-reasoning.md`
- UX goal, CTA, heuristics -> `references/01-mobile-ux-principles.md`
- screen structure, state, responsive layout -> `references/02-mobile-screen-architecture.md`
- palette, semantic color, contrast -> `references/03-mobile-color-system.md`
- accessibility and UI review -> `references/04-mobile-accessibility-review.md`
- mobile-first, iOS/Android behavior -> `references/05-mobile-first-platform-guidelines.md`
- tokens, components, scalable design system -> `references/06-scalable-design-system.md`
- motion and micro-interactions -> `references/07-mobile-motion-microinteractions.md`
- product hypothesis, metrics, validation -> `references/08-product-metrics-and-validation.md`
- stakeholder argument, engineering collaboration -> `references/09-design-leadership-and-dev-collaboration.md`
- creative divergence/convergence -> `references/10-creative-direction-protocol.md`
- artifact/output/review requirements -> `references/11-deliverable-and-review-protocol.md`
- creative information composition, anti-boxing, empty/overload balance -> `references/12-creative-information-composition.md`

## 17. Final principle

**Correctness is the floor. Perception is the bridge. Creativity is the form.**

Use Case provides truth.  
First Glance provides meaning.  
Scan Pattern provides direction.  
Creative composition provides form.  
References provide discipline.  

**Do not let guidelines think instead of the designer.**

---

## 18. Mode-specific Quality Gates (v1.5.0)

These are the rubrics each invocation mode uses to score its output. Project Docs Workflow v2 gates (Experience Gate, UI Gate) call these directly.

### 18.1 Experience Gate — for `mode=experience`

Total: 100 points.

| Dimension | Weight | Description |
|---|---:|---|
| Product Truth Fidelity | 25 | All UC behavior, business rules, recovery paths preserved. No invented product behavior. |
| First Glance Clarity | 15 | Hypothesis explicit, addresses "what wins", "what must NOT win", "what user understands". |
| Scan Coherence | 15 | Scan Trace is decision-driven, not pattern-matched. ≥3 attention moments with justification. |
| Attention Architecture | 15 | Focal/Supporting/Peripheral/Suppressed layers are mutually exclusive and decision-relevant. |
| Interaction Gravity | 10 | Primary interaction model chosen from use-case semantics, not layout familiarity. |
| Creative Opportunity / Divergence | 20 | ≥3 concepts (Core EI), each differing in mental model / attention path / interaction and value carrier, not just style or card treatment. Screen Value Contract + Counter Hypothesis provided. |

**Scoring per dimension**: 1–5. Quy đổi theo weight.

**Pass conditions**:
- Total ≥ 80/100
- Không dimension nào < 3/5
- Product Truth Fidelity ≥ 4/5
- Core EI: First Glance ≥ 4/5

**Hard Fail** (fail bất kể tổng điểm):
- Mất required action
- Mất business rule
- Mất recovery path
- Tạo product assumption không có nguồn trong UC/PRD
- Thay đổi outcome bắt buộc của UC
- Screen value không thể phát biểu rõ hoặc các concept chỉ đổi container/card styling

**Counter Hypothesis missing/weak cap** (for Core EI):
- Cap First Glance Clarity ≤ 3/5
- Cap Creative Opportunity / Divergence ≤ 3/5
- → Gate fails tự nhiên (yêu cầu ≥ 4/5 cho First Glance)

### 18.2 UI Gate — for `mode=ui`

Total: 100 points.

| Dimension | Weight | Description |
|---|---:|---|
| Product / Behavior Fidelity | 20 | UC behavior, business rules, FR behavior preserved. Visual style did not introduce new business behavior. |
| Perceptual Fidelity | 20 | First Glance Preservation, Scan Trace Preservation, Focal/Supporting/Peripheral integrity, CTA attention timing, state-sensitive attention. |
| Visual Hierarchy & Readability | 15 | Screen value is legible; typography/scale/alignment/proximity/whitespace establish hierarchy before containers; density and content zones preserve scan readability. |
| Accessibility | 15 | Touch target, contrast, VoiceOver order, Dynamic Type, reduced motion, keyboard alternatives. |
| Platform Fit | 10 | iOS/Android conventions respected. Safe areas, gestures, system controls, haptics. |
| Design-System Coherence | 10 | Token mapping complete. Blend mode scope honored. No style soup. |
| Adaptive + State Completeness | 5 | Compact / reference / large phone / tablet / landscape variants. All states (loading/empty/error/success/disabled/pressed/selected) addressed. |
| Motion Appropriateness | 5 | Motion clarifies state change. Reduced-motion variants. No decorative motion that hides latency. |

**Scoring per dimension**: 1–5. Quy đổi theo weight.

**Pass conditions**:
- Total ≥ 80/100
- Không dimension nào < 3/5
- Product / Behavior Fidelity ≥ 4/5
- Perceptual Fidelity ≥ 4/5
- Accessibility ≥ 4/5

**Hard Fail** (fail bất kể tổng điểm):

- **A. Attention inversion** — EI says X should win first glance, but UI has Y dominating attention.
- **B. Required decision becomes undiscoverable** — Styling makes user unable to perceive selection / comparison / confirmation / recovery.
- **C. Suppressed element becomes focal** — EI marked peripheral/suppressed (e.g. upgrade prompt), but UI made it focal.
- **D. State attention contradicts Experience Intent** — Error state must dominate to make recovery clear, but visual treatment keeps hero content winning.
- **E. Container-driven hierarchy obscures value** — repeated or nested decorative boxes replace meaningful grouping and make the primary value/action unclear.
- **F. Value-density failure** — normal/empty state has no useful value or next action, or overload hides required evidence, recovery, or primary decision.

### 18.3 Review Gate — for `mode=review`, target `highfi` (v2.1 NEW)

Review Gate kiểm tra **visual reality** (Pencil render) against design specification (EI + WF + UI Blueprint + VD).

Total: 100 points.

| Dimension | Weight | Description |
|---|---:|---|
| Product / Behavior Fidelity | 15 | Visual does not introduce product behavior drift; UC behavior preserved |
| Perceptual Fidelity | 25 | First Glance matches EI; Scan Trace preserved; CTA attention timing correct |
| Structural Fidelity to WF | 15 | Composition matches WF; no structural drift from Pencil render |
| Visual Hierarchy & Readability | 15 | Screen value remains legible; hierarchy does not depend on repeated containers; empty/normal/dense states preserve a coherent scan path |
| Accessibility Reality Check | 10 | Visual accessibility (target size, contrast, VoiceOver labels visible) |
| Platform Fit | 5 | iOS/Android conventions respected |
| State Clarity | 5 | Loading/selected/error/disabled states visually distinguishable |
| Design-System Fidelity | 5 | Token mapping complete; no style soup |
| Adaptive / Responsive Fidelity | 5 | Compact/tablet/landscape variants present where required |

**Scoring per dimension**: 1–5. Quy đổi theo weight.

**Pass conditions**:
- Total ≥ 80/100
- No dimension < 3/5
- Product / Behavior Fidelity ≥ 4/5
- Perceptual Fidelity ≥ 4/5
- Structural Fidelity ≥ 4/5
- Accessibility Reality Check ≥ 4/5

**Hard Fail** (fail bất kể tổng điểm):
1. **First Glance bị đảo so với EI** — visual reality đảo ngược perceptual thesis.
2. **Primary action trở nên khó tìm** — user không thể locate core CTA.
3. **Required state không phân biệt được** — selected/loading/error states trông giống nhau.
4. **Pencil render thay đổi product behavior** — visual thêm behavior không có trong UC/FR.
5. **Pencil render thay đổi structural decision chưa được approve** — composition drift từ WF.
6. **Critical content bị clip/overlap** — core UI element bị che hoặc cắt.
7. **Accessibility issue ngăn user hoàn thành core task** — visual a11y blocker.
8. **Boxed composition hides meaning** — repeated/nested decorative containers flatten hierarchy or obscure the primary value/action.
9. **Value-density failure** — screen is meaninglessly empty or overloaded enough to hide required evidence, recovery, or decision.

**Severity for review findings** (khác với gate scoring):
- **BLOCKER** — same as Hard Fail conditions above; must fix before approval.
- **HIGH** — scan order weak, secondary competes with focal, density too high, tablet adaptation breaks, interaction discoverability weak.
- **MEDIUM** — spacing rhythm inconsistent, visual grouping could improve, icon/text relationship weak, minor contrast issue, motion continuity unclear.
- **LOW** — optical alignment, minor spacing polish, small radius inconsistency, decorative refinement.

**Output format** (per finding):

```markdown
[BLOCKER]
Observation: <what was found>
Impact: <what perceptual/task consequence>
Expected: <what EI/WF requires>
Revision: <specific Pencil instruction>
```

Example:

```markdown
[BLOCKER]
Observation: Style chips visually compete with the transformed room.
Impact: First Glance shifts from outcome preview to controls.
Expected: EI-007 requires room transformation to dominate.
Revision: Reduce chip contrast and vertical footprint.
         Increase visual breathing room around result preview.
         Keep primary confirmation CTA unchanged.
```

**Relationship giữa UI Gate (§18.2) và Review Gate (§18.3)**:
- UI Gate review **specification** (UI Design Blueprint text)
- Review Gate review **rendered visual reality** (Pencil screenshot)
- UI Gate có thể pass trong khi Review Gate fail (vd: spec đúng nhưng render sai)

### 18.4 Low-Fi Evidence Gate — for `mode=review`, target `lowfi`

This gate validates that Low-Fi evidence is usable by the Step 6 UX Direction Gate; it does not select a direction or allocate WF-XXX.

Pass only when:
- Every Core EI has three structurally distinct renders; every Supporting EI has two; every skipped Commodity EI has a justification.
- Frame names follow the canonical `EI-XXX / Concept-X / lowfi` pattern and every render has a manifest evidence row.
- Neutral foundation is preserved: no design tokens, branded palette, glass/gradient, decorative imagery, or polish that biases selection.
- Each render faithfully realizes its source EI/UC rationale without inventing behavior, clipping core content, or hiding the primary task.
- Evidence is legible enough to evaluate scan, density, hierarchy, reachability, and accessibility feasibility.

Any missing concept/evidence, premature styling, product-behavior drift, or unusable render is a BLOCKER. On pass, set only the Low-Fi target result; Project Docs resumes and runs the weighted UX Direction Gate with rationale + rendered evidence.

### 18.5 Functional Prototype Evidence Check — for `mode=review`, target `prototype`

This target validates that Step 6 can use the rendered state progression as evidence. It does not add a new weighted gate, select a direction, allocate `WF-XXX`, or replace the UX Direction Gate.

Pass only when:
- Every required Core candidate has every specified state frame; conditional Supporting coverage and Commodity skips match the Step 6 rules.
- Canonical names follow `EI-XXX / Prototype-X / P<n>` and every rendered state has a manifest evidence row.
- State progression reaches the documented primary outcome or recovery without a dead end, unexplained mode change, or lost progress.
- Function visibility matches the persisted matrix: `IMMEDIATE`, `CONTEXTUAL`, `PROGRESSIVE`, `SECONDARY`, or `RARE`.
- Contextual/progressive functions appear only when their context exists; renderer does not invent, remove, or reclassify product behavior.
- Neutral rendering with realistic content makes task cost, reachability, density, disclosure, and accessibility feasibility reviewable.
- No prototype frame uses a premature `WF-XXX` or creates a new prototype ID prefix.

Missing states/evidence, product-truth drift, contradictory function visibility, unusable progression, premature styling, or renderer-owned UX decisions are BLOCKERs. On pass, set only the Prototype target result; Step 6 then runs Remove 30%, Power User, comparison, and the existing weighted UX Direction Gate.

### 18.6 Concept Gate — for `mode=review`, target `concept` (v2.3 NEW)

This gate validates product-level concept directions produced by the Concept Sprint (project-docs-wireframes `references/concept-sprint.md`). It scores each direction and rejects boxed thinking; it does **not** select the winning direction — that is a user decision recorded as `concept_direction`.

Rubric (per direction, total 100):

| Criterion | Weight |
|---|---:|
| Concept-Metaphor Fit | 20 |
| UC Coverage | 20 |
| Distinctiveness (chất riêng) | 20 |
| Live-Product Potential | 20 |
| Feasibility (SwiftUI) | 10 |
| Coherence with brand/research | 10 |

Pass (per direction):
- Total ≥ 75/100
- No criterion < 3/5
- Distinctiveness ≥ 4/5
- UC Coverage ≥ 4/5

**Hard fails — reject a direction regardless of score:**
- The direction is a reskin of a default template pattern (tab bar + list-detail, generic dashboard, onboarding carousel) without documented rejected alternatives
- Anti-default-pattern checklist is incomplete for the direction
- Identity Statement is missing or generic (it could describe any app in the category)
- The rejected-directions archive is absent
- Research anchors are fabricated or missing

Board-level pass only when:
- Every required direction (≥3, structurally distinct) has a rendered concept board with a manifest evidence row
- Boards communicate the structural bet (navigation model, mental model, metaphor), not styling polish
- No board invents product behavior beyond UC Product Truth

On pass, set only the Concept target result (`concept_review_status`); Project Docs resumes, presents scored directions, and the user selects `concept_direction`.

---

## 19. Cross-mode references

When invoked in `mode=experience`, this skill does NOT load:
- `references/03-mobile-color-system.md` (color is `mode=ui` concern)
- `references/06-scalable-design-system.md` (token mapping is `mode=ui` concern)
- `references/07-mobile-motion-microinteractions.md` (motion finalization is `mode=ui` concern)

When invoked in `mode=experience`, this skill MUST load:
- `references/12-creative-information-composition.md` to define Screen Value Contract and divergent value carriers before structural commitment

When invoked in `mode=ui`, this skill MUST load:
- `references/00-perceptual-reasoning.md` (to verify EI thesis preserved)
- `references/04-mobile-accessibility-review.md`
- `references/05-mobile-first-platform-guidelines.md`
- `references/12-creative-information-composition.md` for information budget, container justification, and empty/overload strategy

If `mode=ui` discovers the EI thesis cannot be preserved at the UI level, the skill MUST surface this as a blocking condition rather than silently modifying the EI or WF — reopen Experience Gate / Wireframe Gate instead.

**v2.1 — `mode=review` references:**

When invoked in `mode=review`, this skill MUST load:
- `references/00-perceptual-reasoning.md` (to compare First Glance + Scan against EI)
- `references/04-mobile-accessibility-review.md` (Accessibility Reality Check)
- `references/05-mobile-first-platform-guidelines.md` (Platform Fit check)
- `references/12-creative-information-composition.md` (screen value, anti-boxing, and density audit)

`mode=review` MUST also receive:
- Pencil screenshot/render (visual artifact to review)
- Matching manifest evidence row
- For target `lowfi`: source EI/UC and persisted concept rationale; do not load VD/UI/WF/FR/UX Flow
- For target `prototype`: source EI/UC, reviewed Low-Fi evidence, persisted §D prototype specification, Function Visibility Matrix, state sequence, and matching state renders; do not load allocated WF/FR/UX Flow/UI/VD
- For target `concept`: approved PRD (research + competitors), UC Goal Flows, Experience Model EI classes, and the persisted `Design_Direction.md §§1–3` + rejected archive directions; do not load allocated WF/FR/UX Flow/UI/VD
- For target `highfi`: matching VD/WF/UI specification and only the relevant EI/UC/FR/UX Flow sections

If `mode=review` discovers issues that cannot be fixed in Pencil (e.g., structural drift, missing state, EI hypothesis error), the skill MUST raise loop-back request rather than silently modifying the spec — reopen appropriate upstream gate per contract §Loop-back Rules.
