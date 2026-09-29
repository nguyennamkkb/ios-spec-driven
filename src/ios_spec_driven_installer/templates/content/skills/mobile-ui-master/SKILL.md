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
- Rejected concept archive (lightweight: Core idea, Decision, Reason rejected, Valuable insight, Revisit condition)
- Counter Hypothesis (required evidence for Core EI)
- Experience review outcome (no rubric)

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
- Override EI's First Glance / Scan Trace / Attention Architecture without explicit user approval and a recorded rationale revision
- Introduce layout decisions not already committed in WF
- Use Blend mode secondary preset to affect COMPOSITION / NAVIGATION / INFORMATION_ARCHITECTURE / USER_FLOW / INTERACTION_MODEL / PRODUCT_BEHAVIOR (forbidden as visual scope; belongs to EI/WF/FR/UX Flow)
- Allocate `EI-XXX` or `WF-XXX` IDs

**Output** (consumed by `project-docs-ui` skill → UI Design document):
- Visual Direction Contract (12 sections per `ui-design/_visual-direction-contract.md`)
- Design tokens (strategy = `adopt` / `blend` / `derive`)
- Component realization (states, variants, properties)
- UI mockup / spec
- Motion behavior (trigger, duration, reduced-motion)
- Accessibility mapping (contrast, target size, VoiceOver, Dynamic Type)
- Adaptive behavior (compact / reference / large phone / tablet / landscape)
- Per-screen information budget, grouping map, container inventory with justification, open-space role, and overload/empty-state strategy
- `VD-XXX` Visual Direction ID (allocated at first confirmation, stable across minor refinements)
- UI review outcome (VD-annex checklist, no rubric)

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
