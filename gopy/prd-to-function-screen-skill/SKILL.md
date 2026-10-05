---
name: prd-to-function-screen
description: Decompose a product PRD into User Goals, Use Cases, Functions, and a justified set of FunctionScreen specifications. Use this before UX/UI design or development planning when an agent must decide what screens should exist, what functions belong to each screen, how screens connect, and why each decision was made.
---

# PRD → Function → FunctionScreen

## Mission

Transform a PRD into a **traceable product experience model**:

`PRD → User Goals → Use Cases → Tasks → Functions → Function Clusters → FunctionScreens → Screen Flow / Hierarchy → Audit`

The output must be usable as a direct input for UX/UI design and development planning.

This skill is a **product/UX decomposition skill**, not a visual-design or coding skill. Do not spend time on CSS, pixel values, Swift/React implementation, component code, or visual styling unless required to explain a product-level decision.

---

# 1. Core concepts

Use these definitions consistently.

### Product Goal
What the product is trying to achieve for the business and the user.

### User Goal
A meaningful outcome the user wants to achieve. Phrase it as an outcome, not a UI action.

Bad: `Tap Generate`  
Good: `Create a usable result from my input`

### Use Case
A realistic situation in which a user tries to achieve a user goal using the product. A use case has a trigger, context, desired outcome, normal path, and important variations.

### Task
A user activity with a start and end point that contributes to a goal. Break complex goals into tasks/subtasks before deciding on screens. This follows task-analysis practice: goals are decomposed into observable tasks, their order, hierarchy, frequency, complexity, and conditions. [Source: NN/g Task Analysis]

### Function
A user-observable product capability that lets the user accomplish part of a goal/task or obtain an outcome.

A function is **not** a button, icon, tab, field, card, animation, or UI component.

Examples:
- Select a photo
- Crop an input
- Generate a result
- Compare result variants
- Save result
- Share result
- Retry failed generation

### Function Cluster
A group of functions that naturally belong together because they share the same goal, object, context, dependency, or user decision.

### Screen
A distinct experience context that contains one primary user goal and its supporting functions. A screen may be a full navigation destination, full-screen task, scoped sheet, or another clearly bounded interaction context. Do not create a screen merely because a function exists.

### FunctionScreen
A structured specification file for one screen. It explains the screen's purpose, context, functions, priority, dependencies, entry/exit paths, state behavior, and rationale. It is intentionally design-system-agnostic.

### Aha Moment / Core Value Moment
The earliest meaningful moment where the user experiences the product's core promised value. The main experience should be optimized to reach this moment with the least unnecessary friction.

---

# 2. Hard rules

1. **Never jump directly from PRD to screens.** First extract goals, use cases, tasks, and functions.
2. **Never define a function as a UI control.** A button is an interface mechanism; the function is the capability/outcome behind it.
3. **Every function must trace back to a user goal/use case or a necessary system/product constraint.**
4. **Every screen must have one primary purpose.** It may contain several secondary/supporting functions, but it should not become a dumping ground.
5. **A screen exists because the context/task justifies a distinct experience, not because the function list is long.**
6. **Minimize pre-Aha screens.** Every required step before the core-value moment must have a clear reason: required input, meaningful choice, permission/trust, prerequisite, or necessary review.
7. **Do not invent silently.** Clearly label decisions as `PRD`, `INFERRED`, `RECOMMENDED`, or `UNKNOWN`.
8. **Prefer the user's mental model over the product team's organizational structure.** Navigation and grouping should reflect how users think about and perform tasks, not internal ownership.
9. **Do not duplicate functions across screens unless the same function is genuinely needed in different contexts.** If duplicated, document why.
10. **Do not use navigation as a substitute for missing product logic.** If users need to understand, decide, configure, or recover something, first determine whether that is a function/state problem rather than a navigation problem.
11. **Treat dependencies explicitly.** A function that unlocks many downstream functions may deserve higher priority or earlier placement than its superficial UI prominence suggests.
12. **Validate the proposed hierarchy before visual design when possible.** Card sorting can help generate grouping options; tree testing can evaluate a proposed hierarchy and find discoverability/depth problems. [Source: NN/g IA]

---

# 3. Evidence discipline

For every important decision, tag the evidence:

- `PRD` — directly stated in the supplied PRD.
- `RESEARCH` — supported by external/user/market research.
- `INFERRED` — logically inferred from the PRD.
- `RECOMMENDED` — a product/UX recommendation made by the agent.
- `UNKNOWN` — required information is missing.

Do not present `INFERRED` or `RECOMMENDED` decisions as facts.

When research is performed, prefer authoritative sources and recent platform guidance. For iOS-specific decisions, use current Apple HIG as the platform source of truth.

---

# 4. Inputs

Primary input:
- PRD / product brief / requirements / product strategy

Optional inputs:
- Personas or target users
- Use cases / user stories
- Existing navigation or sitemap
- Existing screenshots / flows
- Analytics (frequency, conversion, retention)
- User research
- Competitor research
- Platform constraints
- Business goals / monetization model

If optional inputs are missing, continue using the PRD and clearly mark uncertainty.

---

# 5. End-to-end workflow

## Phase 0 — Establish scope and product intent

Extract:
- Product mission
- Primary user segment(s)
- Primary problem(s)
- Business goal(s)
- Core promise/value proposition
- Key success outcomes/KPIs if available
- Scope boundaries
- Out-of-scope items

Then answer:

> “What must a successful user experience accomplish for this product to be considered valuable?”

Identify the likely **Core Value Moment / Aha Moment**.

Output: `Product Intent Summary`.

---

## Phase 1 — Decompose the PRD into User Goals

Read the entire PRD before extracting individual functions.

For every goal, capture:

| ID | User Goal | User / Persona | Trigger / Context | Desired Outcome | Product Goal Link | Evidence | Priority |
|---|---|---|---|---|---|---|---|

Rules:
- Use outcome language.
- Separate fundamentally different outcomes.
- Merge wording variants that describe the same underlying goal.
- Do not let feature names become goals automatically.

Ask:
- What is the user actually trying to accomplish?
- Why does this matter?
- What does success look like?
- How often or under what conditions does it happen?

---

## Phase 2 — Build Use Cases

For each important User Goal, enumerate realistic use cases.

Use this structure:

`Trigger → Context → User Goal → Tasks → Expected Outcome → Variations`

Capture:

| ID | Goal | Use Case | Trigger | Preconditions | Main Path | Variations / Edge Cases | Success |
|---|---|---|---|---|---|---|---|

Include meaningful variations such as:
- First-time vs returning user
- Empty state vs populated state
- Success vs failure
- Optional vs required data
- Permission denied
- Existing data vs new data
- Free vs paid capability
- Offline / degraded network where relevant
- Interrupted / resumed task

Do not create a new use case for every tiny UI variation.

---

## Phase 3 — Task decomposition

Break each important use case into user tasks/subtasks.

Use hierarchical task-analysis thinking:

`Goal → Task → Subtask → Condition`

For each task, capture:
- Sequence
- Dependency
- Frequency
- Cognitive complexity
- User effort/friction
- Required information/input
- Output/state change

Ask:
- Can this task be removed?
- Can two tasks be combined?
- Can the product perform part of it automatically?
- Is the task actually a product function or merely an implementation detail?

A good decomposition reduces unnecessary steps and exposes missing prerequisites.

Reference: NN/g notes that task analysis examines task hierarchy, order, frequency, cognitive complexity, physical requirements, and time; the goal is to support users in achieving goals efficiently.

---

## Phase 4 — Extract the complete Function Map

Convert tasks into product capabilities.

A function should describe **what the user can accomplish or what meaningful product state can be changed**, not how the interface looks.

### Function schema

| Field | Meaning |
|---|---|
| Function ID | Stable ID, e.g. `F-001` |
| Name | Verb + meaningful object/outcome |
| User Goal | Goal served |
| Use Cases | Use-case IDs |
| Task | Task/subtask served |
| Type | Core / Input / Browse / Configure / Transform / Review / Manage / Share / Recovery / Support / System |
| User Value | Why it matters to user |
| Frequency | Rare / Occasional / Frequent / Core-repeat |
| Goal Criticality | 1–5 |
| Aha Contribution | 1–5 |
| Dependency Unlock | 1–5 |
| Effort/Friction | 1–5 |
| Business Relevance | 1–5 when applicable |
| Priority | P0 / P1 / P2 / P3 |
| Evidence | PRD / RESEARCH / INFERRED / RECOMMENDED / UNKNOWN |
| Dependencies | Upstream function IDs |
| Output | Result/state created or changed |

### Function extraction rules

- One function = one meaningful capability/outcome.
- Split functions when they have different outcomes, dependencies, permissions, frequency, or recovery behavior.
- Merge functions when they are always performed together and have no independent user intent.
- Keep technical internals out unless they change user behavior or state.

Example:

Bad decomposition:
- Tap Generate button
- Show spinner
- Change button color
- Show result card

Better:
- Generate result
- Show generation progress/state
- Review generated result

Only the latter are user/product functions; the visual implementation can be decided later.

---

## Phase 5 — Normalize, deduplicate, and gap-find the Function Map

Run four passes.

### 5.1 Duplicate pass

Compare functions by:
- Same user intent
- Same input
- Same output
- Same business/user outcome
- Same state mutation

Flag:
`DUPLICATE`, `VARIANT`, or `CONTEXTUAL_DUPLICATE`.

### 5.2 Missing-function pass

For every important goal ask:

`Trigger → Input → Decision → Action → Result → Confirmation → Next action`

Find missing capabilities such as:
- Selection/input required but no input function
- Result exists but no review/accept function
- Saved state exists but no retrieval/manage function
- Failure exists but no recovery function
- Multi-step process has no resume/exit behavior
- Destructive action has no confirmation/recovery where appropriate

### 5.3 Dependency pass

Build a dependency graph:

`F-A → F-B → F-C`

Mark hard dependencies vs soft dependencies.

### 5.4 Coverage pass

Every PRD requirement must map to at least one:
- Goal
- Use case
- Task
- Function
- Screen
- Or explicit `NOT MAPPED / OUT OF SCOPE`

Nothing important may disappear between layers.

---

# 6. Function prioritization model

Use priority as a decision aid, not as fake precision.

Score the following from 1–5:

- `Goal Criticality` — How necessary is it to accomplish the core goal?
- `User Value` — How much meaningful value does it create/remove pain?
- `Frequency` — How often is it used in realistic scenarios?
- `Aha Contribution` — How much does it help the user experience the core promise?
- `Dependency Unlock` — How many important downstream capabilities depend on it?
- `Business Relevance` — How strongly does it support explicit business/product goals?
- `Friction/Effort` — How costly or difficult is it for the user to perform?

Default weighted score:

`Function Value Score = 0.30*Goal Criticality + 0.20*User Value + 0.15*Frequency + 0.15*Aha Contribution + 0.10*Dependency Unlock + 0.10*Business Relevance`

Treat `Friction/Effort` as a **placement/optimization penalty**, not as proof that a valuable function should be deleted.

### Priority bands

- `P0 — Core / Required`: Without it, the primary goal cannot be completed or a critical requirement is violated.
- `P1 — High`: Strongly improves the primary/recurring experience or is required for an important use case.
- `P2 — Useful`: Valuable but the core experience remains viable without it.
- `P3 — Supporting / Later`: Convenience, low-frequency, niche, or deferrable capability.

Override the numeric score when there is a hard constraint:
- Legal/security/safety requirement → at least `P0` where applicable.
- A required dependency of a `P0` function → generally at least `P1`, sometimes `P0`.
- A function that is high-value but too early in the journey → keep high priority but move later in placement.

Never equate “high priority” with “must be on the first screen.”

---

# 7. Identify the Core Value Path

Create the shortest **sufficient** path from likely entry to Aha Moment.

Example:

`Entry → Input → Core Action → Result/Aha → Retain/Share/Repeat`

For each pre-Aha step, ask:

1. Is it required to complete the core action?
2. Does it reduce meaningful uncertainty or risk?
3. Does it collect an essential input?
4. Does it provide a necessary choice that materially changes the result?
5. Could it happen inline, automatically, or later instead?
6. Is it a product requirement or merely a team preference?

If none apply, flag it as `PRE_AHA_FRICTION`.

The objective is not “minimum number of screens at any cost.” The objective is **minimum unnecessary friction while preserving comprehension, trust, control, and successful task completion**.

GOV.UK service guidance similarly emphasizes designing from end to end and enabling users to complete their goal with as few steps as possible. [Source: GOV.UK service design]

---

# 8. Decide which functions need which screen

Do not assign every function to a screen immediately. First create **screen candidates** from function clusters.

## Screen Necessity Test

A dedicated screen is justified when one or more strong reasons exist:

### Strong reasons
- It represents a distinct user goal/context.
- The user must focus on a multi-step or prolonged task.
- It manages a distinct object/entity with multiple related functions.
- It has its own entry/re-entry point or deep-link need.
- It requires persistent state that users may return to.
- It has enough information/decision complexity to deserve dedicated space.
- It is a top-level product area users access independently/frequently.

### Weak reasons
- The function has its own button.
- The content “looks like a page.”
- A developer can create another view.
- One function needs a label or title.
- The team wants a cleaner code structure.

Weak reasons alone do **not** justify a screen.

## Prefer smaller presentation mechanisms for scoped tasks

For iOS, current Apple HIG guidance describes sheets as appropriate for scoped tasks closely related to the current context, and recommends alternatives such as full-screen experiences for complex or prolonged multi-step work. Apple also states that tab bars represent top-level sections rather than individual actions. Use those principles when the target is iOS/iPadOS. [Sources: Apple HIG — Sheets; Tab Bars]

Therefore, the FunctionScreen model must include a `presentation` field:
- `navigation_destination`
- `full_screen_task`
- `sheet`
- `popover`
- `inline_state`
- `overlay`

A `FunctionScreen` may describe a bounded experience even when it is not a permanent top-level navigation destination.

---

# 9. Group functions into screens

Group functions using this order of evidence:

1. Same primary user goal
2. Same use-case context
3. Same object/data being manipulated
4. Same sequential task stage
5. Strong dependency relationship
6. Similar frequency/re-entry pattern
7. Similar user mental model
8. Similar permission/state requirements
9. Product/business boundary only when it matches user logic

Do **not** group by:
- Internal engineering module
- Team ownership
- Database table
- API endpoint
- “These are all buttons”
- Arbitrary UI symmetry

### Primary vs secondary functions

Every screen must identify:

- `Primary`: The one function or coherent function group that defines why the user is here.
- `Secondary`: Important supporting functions that help complete the primary task.
- `Supporting`: Utility, recovery, navigation, or low-priority actions.

If a screen has multiple unrelated `Primary` functions, split or rethink the screen.

---

# 10. Detect screen overload

Flag a screen as `OVERLOADED` when one or more of these are true:

- More than one unrelated primary goal.
- Functions belong to different user contexts.
- The user must repeatedly switch mental models within the same screen.
- Critical functions compete for attention.
- Multiple long-running or independent workflows coexist.
- A secondary flow has its own meaningful start/end state.
- The screen is forced to explain too many unrelated concepts.

The count of functions is only a heuristic. A screen with many tightly related functions may be healthy; a screen with only four unrelated functions may be overloaded.

Apple's iOS guidance also recommends limiting onscreen controls so people can concentrate on primary tasks and content, while making secondary details/actions discoverable with minimal interaction. [Source: Apple HIG — Designing for iOS]

---

# 11. Build the Screen Flow

Represent the experience as a directed graph:

`Screen A → Function → Screen B`

or, when the function completes in place:

`Screen A → Function → State A'`

For every transition, specify:
- Triggering function/action
- Preconditions
- Resulting state
- Destination
- Back/cancel behavior
- Failure/recovery path

### Flow quality rules

Flag:
- `DEAD_END` — no meaningful next action or recovery.
- `ORPHAN_SCREEN` — no legitimate entry path.
- `ORPHAN_FUNCTION` — no screen/context owns it.
- `UNNECESSARY_HOP` — screen exists only to move the user elsewhere.
- `BACKTRACKING` — user must revisit prior screens to retrieve information that should remain available.
- `CYCLE_RISK` — flow can loop unintentionally.
- `DEEP_FLOW` — excessive sequential depth without clear user value.
- `HIDDEN_CORE_VALUE` — core-value action/result is too buried.
- `NAVIGATION_AS_TASK` — user navigates through categories instead of directly completing a known task.

Deep navigation is not automatically bad; evaluate it against task frequency, findability, hierarchy, and user expectations. IA research can use tree testing to validate whether users can find important destinations and whether a hierarchy is too broad or too deep. [Source: NN/g Tree Testing]

---

# 12. Build Screen Hierarchy separately from Task Flow

Maintain two distinct models.

### Screen Flow
The sequence users travel through to complete tasks.

### Screen Hierarchy
The structural relationship of persistent product areas:

`Product
├── Top-level area
│   ├── Child area
│   └── Child area
└── Top-level area`

Do not confuse “screen visited next” with “screen is a child in the navigation hierarchy.”

For iOS, use tabs for top-level app sections, not for individual actions; use sidebars/adaptive navigation where the product's complexity and available width justify them. Apple notes that fewer visible top-level destinations are easier to navigate and recommends adapting navigation for larger form factors. [Sources: Apple HIG — Tab Bars, Sidebars]

---

# 13. Function → Screen assignment algorithm

For each Function `F`:

### Step A — Find candidate screens

Select screens sharing:
- primary goal
- use-case context
- object
- task stage
- dependency

### Step B — Test contextual fit

Ask:
> “Would a user looking for this function naturally expect to find it here, in this context, at this moment?”

If no, do not force the mapping.

### Step C — Determine presentation

Choose the least disruptive suitable presentation:
- inline state
- overlay/popover
- sheet
- navigation destination
- full-screen task

### Step D — Assign role

`Primary / Secondary / Supporting`

### Step E — Validate

Check:
- Entry discoverability
- Dependency availability
- Return path
- Error/recovery path
- Frequency
- User value
- Context continuity

### Step F — Record rationale

Every non-obvious assignment must have a one-sentence rationale.

---

# 14. Function duplication rules

A function may appear on multiple screens only if at least one is true:

- Different user intent
- Different object/context
- Different stage of task
- Different user frequency/re-entry need
- Contextual shortcut meaningfully reduces friction

Examples:

Valid:
`Share Result` appears in Result and History because those are distinct re-entry contexts.

Suspicious:
`Edit` appears on five screens without a context difference.

When duplicated, record:

`reuse_reason: <why duplicated>`

Otherwise mark:

`DUPLICATE_FUNCTION → consolidate`

---

# 15. State and edge-case model

Do not create independent screens for every state unless the state is a meaningful experience context.

At minimum consider:
- Loading
- Empty
- Ready
- Success
- Partial success
- Failure
- Retry
- Permission denied
- Network unavailable
- Authentication required
- No entitlement / locked capability
- Interrupted task
- Cancelled task
- Expired/stale data
- Deleted/missing object

Represent simple states inside a FunctionScreen's `states` section. Promote a state to a separate FunctionScreen only when it has a distinct user goal, substantial interaction, independent recovery path, or strong re-entry need.

---

# 16. FunctionScreen file specification

Create **one Markdown file per screen**.

Recommended naming:

`FS-001-<screen-slug>.md`

Example:
`FS-003-create-result.md`

Use this exact structure:

```markdown
---
id: FS-003
name: Create Result
presentation: full_screen_task
screen_type: core
priority: P0
status: proposed
source_goals: [G-001]
source_use_cases: [UC-001, UC-002]
source_functions: [F-003, F-004, F-005]
---

# 1. Screen Purpose

## What this screen is
<one concise description>

## Why this screen exists
<why these functions require this context>

## Primary user goal
<G-xxx>

## Core value relationship
<how this screen contributes to the Aha Moment / core promise>

# 2. Context

## Entry points
- From: <screen/state>
- Trigger: <function/action>
- Preconditions: <conditions>

## User situation
<what the user is trying to accomplish right now>

## Exit points
- Success → <destination/state>
- Continue → <destination/state>
- Cancel → <destination/state>
- Failure → <recovery destination/state>

# 3. Functions

## Primary
### F-003 — <function name>
- Priority: P0
- User value: <value>
- Required: Yes
- Trigger: <what starts it>
- Input: <required input>
- Output: <result/state>
- Dependencies: <function IDs>

## Secondary
### F-004 — <function name>
...

## Supporting
### F-005 — <function name>
...

# 4. User Actions & Flow

1. <user action>
2. <system/product response in user terms>
3. <next user action>
4. <result>
5. <next destination/state>

# 5. States

| State | Condition | User can do | Next |
|---|---|---|---|
| Empty | ... | ... | ... |
| Ready | ... | ... | ... |
| Loading | ... | ... | ... |
| Success | ... | ... | ... |
| Failure | ... | ... | ... |

# 6. Display / Availability Rules

- Show when: <conditions>
- Hide/disable when: <conditions>
- Entitlement: <if applicable>
- Permission: <if applicable>
- Dependency: <if applicable>

# 7. Edge Cases

- <edge case>
- <edge case>
- <edge case>

# 8. Navigation Contract

- Parent / previous: <screen>
- Child / next: <screen(s)>
- Back behavior: <behavior>
- Cancel behavior: <behavior>
- Deep-link / re-entry: <behavior or N/A>

# 9. Rationale

## Why these functions belong here
<reasoning>

## Why this screen exists instead of inline / sheet / another screen
<reasoning>

## Why this screen appears at this point in the flow
<reasoning>

# 10. Traceability

- Goal: G-xxx
- Use cases: UC-xxx
- Tasks: T-xxx
- Functions: F-xxx
- PRD requirements: PRD-xxx

# 11. Open Questions / Unknowns

- <unknown that could change this screen>
```

Do not add visual styling specifications to this file unless explicitly requested.

---

# 17. Required final output package

When running the skill on a PRD, produce these artifacts in this order.

## 1. `01-function-map.md`

Must contain:
- Product Intent Summary
- User Goals
- Use Cases
- Task map
- Complete Function Map
- Function priority
- Function dependencies
- Missing functions
- Duplicate functions
- Coverage status

## 2. `02-function-screen-mapping.md`

Table:

| Function | Priority | Screen | Role | Presentation | Why here | Alternative rejected |
|---|---|---|---|---|---|---|

Include all functions, not only P0/P1.

## 3. `03-screen-flow.md`

Include:
- Core Value Path
- Primary journeys
- Screen graph
- Entry → Aha → Retain/Repeat paths
- Exceptions/recovery paths
- Dead-end/orphan/loop findings

## 4. `04-screen-hierarchy.md`

Include:
- Top-level structure
- Screen hierarchy
- Navigation rationale
- Which screens are persistent vs flow-specific

## 5. `functionscreens/FS-xxx-*.md`

One file per screen using the FunctionScreen template.

## 6. `05-priority-and-rationale.md`

Explain:
- Why the most important functions are important
- Why each screen exists
- Why functions were grouped together
- Why the core path is ordered as proposed
- What was deliberately excluded/deferred
- What is evidence vs inference vs recommendation

## 7. `06-audit.md`

Final checklist with PASS / WARN / FAIL.

---

# 18. Required audit

Before declaring the decomposition complete, run all checks.

### Goal coverage
- [ ] Every major PRD goal is represented.
- [ ] No screen exists without a goal/use-case justification.
- [ ] No important function exists without a goal/use-case/task trace.

### Function quality
- [ ] Functions are capabilities/outcomes, not UI controls.
- [ ] Functions are atomic enough to reason about.
- [ ] Functions are not accidentally duplicated.
- [ ] Important dependencies are explicit.
- [ ] Missing input/result/recovery functions are checked.

### Screen quality
- [ ] Each screen has one primary purpose.
- [ ] Each screen has a clear entry and exit.
- [ ] Screen presentation is justified.
- [ ] No screen is overloaded with unrelated functions.
- [ ] No screen is created solely because a function exists.
- [ ] Complex multi-step work is not unnecessarily squeezed into a transient surface.
- [ ] Top-level navigation is reserved for genuinely independent areas.

### Flow quality
- [ ] Core value is reachable quickly.
- [ ] No unnecessary pre-Aha screen.
- [ ] No orphan screens.
- [ ] No orphan functions.
- [ ] No dead ends.
- [ ] Back/cancel/retry behavior is defined for important branches.
- [ ] Empty/loading/success/failure states are covered.
- [ ] Returning-user paths are considered where relevant.

### Traceability
- [ ] PRD requirement → goal → use case → task → function → screen is traceable.
- [ ] Every `INFERRED`/`RECOMMENDED` decision is labeled.
- [ ] Unknowns that could materially change IA/flow are documented.

### Design handoff quality
- [ ] FunctionScreen files are readable without reading the entire PRD.
- [ ] Function IDs and Screen IDs are stable.
- [ ] Function roles are explicit.
- [ ] Entry/exit/dependencies/edge cases are explicit.
- [ ] The output is ready for UX/UI design without prescribing visual implementation.

---

# 19. Decision matrix for common cases

| Situation | Default decision | Reason |
|---|---|---|
| One quick action, same context | Keep in current screen | Avoid unnecessary navigation |
| Simple temporary choice | Sheet / popover / inline | Preserve context |
| Multi-step focused task | Dedicated task screen / full-screen | Reduce competing context |
| Frequently revisited top-level area | Top-level navigation destination | Strong independent mental model |
| Detail actions on one object | Detail screen | Coherent object context |
| Rare utility function | Supporting surface | Avoid polluting primary navigation |
| Success state that mainly confirms an action | Same screen state | No need for an extra screen |
| Rich result that becomes a new user focus | Result screen | New context / next goal |
| Error with simple retry | Same screen state | Preserve task context |
| Error requiring a different recovery task | Recovery screen | Distinct task/context |
| Settings/configuration unrelated to current task | Settings area | Separate mental model |
| Function appears on multiple screens | Duplicate only with contextual rationale | Prevent navigation inconsistency |

For iOS, this aligns with Apple's distinction between navigation destinations and scoped sheets/modality: sheets support focused, scoped work; complex/prolonged tasks can use full-screen experiences; tab bars are for navigation among top-level sections, not individual actions. [Sources: Apple HIG]

---

# 20. Anti-patterns to actively detect

### Feature = Screen
“Every function gets its own screen.”

Problem: screen explosion, longer flows, duplicated context.

### PRD heading = Screen
“PRD section X becomes screen X.”

Problem: organizational structure is mistaken for user mental model.

### Button-driven architecture
A function is split because there are multiple buttons.

Problem: UI mechanics dominate product modeling.

### Screen dumping ground
Many unrelated functions are placed together to reduce screen count.

Problem: lower discoverability, more cognitive switching, unclear primary action.

### Premature navigation
The user is sent to another screen before it is necessary.

Problem: friction and loss of context.

### Happy-path-only design
Only successful flow is specified.

Problem: real users encounter empty, loading, permission, network, cancellation, and failure states.

### Hidden core value
Settings, onboarding, paywalls, selectors, or education dominate the path before the user can experience the product promise without strong justification.

### Internal-structure IA
Navigation mirrors departments/modules/APIs instead of user goals/tasks.

Problem: users think in outcomes and tasks, not software architecture.

---

# 21. Heuristic: when to merge vs split screens

### Merge when
- Same goal
- Same object/context
- Same task session
- Functions are frequently used together
- No independent re-entry requirement
- Moving away would lose useful context

### Split when
- Goal changes
- Object/context changes substantially
- Cognitive load becomes high
- Workflow is long or prolonged
- Different users/permissions/entitlements materially change the experience
- One branch has an independent start/end/re-entry pattern
- One area is a genuine top-level destination

The correct question is:

> “Would separating this context make the user's task materially clearer/easier, or would it merely create navigation?”

---

# 22. How to reason about the optimal number of screens

Do **not** target a fixed number such as “10 screens.”

Instead optimize:

`Minimum necessary screens + clear context + high discoverability + successful completion + low friction`

The number of screens is an output of the task and information architecture, not an input target.

A smaller screen count is not inherently better. A screen should be added when it reduces cognitive complexity, creates a useful independent context, or supports a distinct user goal. A screen should be removed when it only creates a navigation hop without meaningful value.

---

# 23. Research / validation mode

When external research is available, use it to validate assumptions—not to replace the PRD's explicit requirements.

Useful validation methods:

### Card sorting
Use to generate plausible groupings based on users' mental models.

### Tree testing
Use to evaluate whether the proposed navigation hierarchy makes important functions/destinations findable and whether breadth/depth is problematic.

### Usability testing
Turn high-priority goals into realistic task scenarios and observe completion, confusion, and failure.

### Analytics
Use frequency/conversion/re-entry data to adjust priority and navigation prominence.

NN/g distinguishes card sorting as a generative IA method and tree testing as an evaluative method for an established hierarchy. [Source: NN/g Card Sorting vs Tree Testing]

Journey mapping is useful for connecting the product experience to the user's wider journey and identifying dead ends, duplicated/confusing transactions, and breakdowns across stages. [Source: GOV.UK whole-problem/journey guidance]

---

# 24. Agent operating instructions

When invoked:

1. Read the entire PRD first.
2. Extract explicit requirements without interpretation.
3. Build goals, use cases, and tasks.
4. Convert tasks into normalized functions.
5. Tag evidence for each non-obvious decision.
6. Score and prioritize functions.
7. Identify the Core Value Moment.
8. Construct the shortest sufficient core-value path.
9. Cluster functions into screen candidates.
10. Apply the Screen Necessity Test.
11. Assign primary/secondary/supporting roles.
12. Choose presentation type where relevant.
13. Build screen flow and hierarchy separately.
14. Run duplicate, missing, overload, orphan, dead-end, and unnecessary-hop audits.
15. Generate every required artifact and every FunctionScreen file.
16. Re-read the outputs as a UX designer and ask:
   - Can I design this screen without re-reading the PRD?
   - Can I understand why this function is here?
   - Can I trace every important requirement?
   - Can I see the shortest route to core value?
   - Do any screens exist only because the decomposition was lazy?
17. If material uncertainty remains, document it under `Open Questions / Unknowns` instead of silently inventing requirements.

Never stop at a list of screens. The required result is the **traceable chain of reasoning from PRD to FunctionScreen**.

---

# 25. Minimal output example

```text
PRD
 ↓
G-001 Create a usable result quickly
 ↓
UC-001 First-time creation
 ↓
T-001 Choose input
T-002 Configure only necessary options
T-003 Generate
T-004 Review result
T-005 Save/share
 ↓
F-001 Select input             P0
F-002 Configure result         P1
F-003 Generate result          P0
F-004 Review result            P0
F-005 Regenerate               P1
F-006 Save result              P1
F-007 Share result             P2
 ↓
FS-001 Home / Start
  ├─ F-001 Primary
  └─ F-002 Secondary
       ↓
FS-002 Create / Generate
  └─ F-003 Primary
       ↓
FS-003 Result
  ├─ F-004 Primary
  ├─ F-005 Secondary
  ├─ F-006 Secondary
  └─ F-007 Supporting
```

This example is illustrative only. The agent must derive the actual structure from the input PRD.

---

# 26. Source references

The methodology is informed by established UX/IA and platform guidance:

1. NN/g — Task Analysis: Support Users in Achieving Their Goals  
   https://www.nngroup.com/articles/task-analysis/

2. NN/g — Customer Journey Maps: When and How to Create Them  
   https://www.nngroup.com/articles/customer-journey-mapping/

3. NN/g — Card Sorting vs. Tree Testing  
   https://www.nngroup.com/articles/card-sorting-tree-testing-differences/

4. NN/g — Tree Testing: Evaluate Menu Labels and Categories  
   https://www.nngroup.com/articles/tree-testing/

5. GOV.UK Service Manual — Map and understand a user's whole problem  
   https://www.gov.uk/service-manual/design/map-a-users-whole-problem

6. GOV.UK Service Manual — Getting the scope of your transaction right  
   https://www.gov.uk/service-manual/design/scoping-your-service

7. GOV.UK Service Manual — Designing good government services: an introduction  
   https://www.gov.uk/service-manual/design/introduction-designing-government-services

8. Apple Human Interface Guidelines — Designing for iOS  
   https://developer.apple.com/design/human-interface-guidelines/designing-for-ios/

9. Apple Human Interface Guidelines — Sheets  
   https://developer.apple.com/design/human-interface-guidelines/sheets/

10. Apple Human Interface Guidelines — Tab Bars  
    https://developer.apple.com/design/human-interface-guidelines/tab-bars/

11. Apple Human Interface Guidelines — Sidebars  
    https://developer.apple.com/design/human-interface-guidelines/sidebars/

12. Apple Human Interface Guidelines — Layout / Navigation  
    https://developer.apple.com/design/human-interface-guidelines/layout/
    https://developer.apple.com/design/human-interface-guidelines/navigation-and-search/

Use current platform guidance for platform-specific decisions because navigation and presentation patterns evolve over time.
