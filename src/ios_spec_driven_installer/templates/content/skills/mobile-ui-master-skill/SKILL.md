---
name: mobile-ui-master
version: 1.2.0
description: Senior mobile UI/UX design skill that converts product/use-case documentation into perceptually intentional, creative, platform-native, accessible, implementation-ready mobile interfaces without changing product truth.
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
2. **Perceptual Intent** — First Glance, immediate understanding, scan trace, focal/supporting/peripheral.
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

## 17. Final principle

**Correctness is the floor. Perception is the bridge. Creativity is the form.**

Use Case provides truth.  
First Glance provides meaning.  
Scan Pattern provides direction.  
Creative composition provides form.  
References provide discipline.  

**Do not let guidelines think instead of the designer.**
