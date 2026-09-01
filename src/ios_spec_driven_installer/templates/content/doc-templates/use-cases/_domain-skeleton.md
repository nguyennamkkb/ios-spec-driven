# Domain File Skeleton

> **Reference template** — `project-docs-uc` generates one `use-cases/0N-[slug].md` per PRD feature group using this skeleton.
> Read first, then fill with project-specific Product Truth.
> Slug rule: feature group name → lowercase, hyphenated (e.g., "Authentication & Account" → `auth-account`).

---

## File naming convention

```text
use-cases/
├── 01-[slug-from-prd-§2.1].md
├── 02-[slug-from-prd-§2.2].md
├── ...
├── _actions-catalog.md          # canonical reactions vocabulary
└── _domain-skeleton.md           # reference only
```

**Important:** Use Case files do not allocate screens, navigation, layout, archetypes, content zones, visual styles, or `WF-XXX` IDs. Those decisions begin in Step 3 after Product Truth is approved.

## Domain file structure (6 sections A→F)

```markdown
# [NN] — [Domain Name]

> Part of: Use Cases (master: ../Use_Cases.md)
> Reactions vocabulary: ../use-cases/_actions-catalog.md
> Source PRD: §[X.X] | Owner: [PM name]

## A. Domain Overview
## B. Use Cases
## C. Goal Flows
## D. Sub-Flows & State Transitions
## E. Scenarios
## F. Cross-Domain References
```

---

# [NN] — [Domain Name]

> Part of: Use Cases (master: ../Use_Cases.md)
> Reactions vocabulary: `../use-cases/_actions-catalog.md`
> Source PRD: §[X.X] | Owner: [PM name]

## A. Domain Overview

### A.1 What this domain covers
[One paragraph: what this domain does, who uses it, and how it fits the product. Describe goals and behavior, not interface structure.]

### A.2 Scope boundary

**IN** (belongs here):
- [Specific product behaviors this domain owns]
- [Rules, outcomes, and states owned by this domain]

**OUT** (handoff to other domains):
- [Behavior outside this domain] → handoff to `02-[slug].md` UC-YYY
- [Behavior outside this domain] → handoff to `05-[slug].md` UC-ZZZ

### A.3 Primary actors
- [Persona 1 from PRD]
- [Persona 2 from PRD]

### A.4 Goal entry / exit summary
- **Entry condition:** [What must be true before a goal in this domain begins]
- **Success outcome:** [What becomes true when this domain's goal is complete]
- **Failure / recovery outcome:** [What remains true when the goal is interrupted or fails]

---

## B. Use Cases

### UC-XXX: [Use Case Name]

**As a** [persona from PRD]  
**I want** [goal or action]  
**So that** [user benefit / outcome]

**Priority**: High / Medium / Low  
**Complexity**: High / Medium / Low

**Preconditions:**
- [Condition 1]
- [Condition 2]

**Main Flow:**

| # | User Action / Intent | System Response | Observable Reaction (catalog cite) | Recovery |
|---|----------------------|-----------------|-------------------------------------|----------|
| 1 | [User action in goal language] | [System validates or changes state] | `[Reaction §X.Y]` or `—` | `[Recovery §5.X]` or `—` |
| 2 | [Next action] | [Expected response] | `[Reaction §X.Y]` or `—` | `[Recovery §5.X]` or `—` |
| 3 | [Next action] | [Expected postcondition] | `[Reaction §X.Y]` or `—` | `[Recovery §5.X]` or `—` |

**Business Rules:**
- **BR-XXX.1**: [Rule the system must enforce]
- **BR-XXX.2**: [Rule the system must enforce]

**Alternative Flows:**

#### AF-XXX.1: [Scenario name]
- **Trigger**: [Condition that activates this alternative]
- **System behavior**: [What the system must do]
- **Observable reaction**: `[Reaction §X.Y]` or `—`
- **Recovery**: `[Recovery §5.X]` or `—`
- **Postcondition**: [What remains true after recovery or graceful stop]

#### AF-XXX.2: [Scenario name]
- **Trigger**: [Condition]
- **System behavior**: [Required behavior]
- **Observable reaction**: `[Reaction §X.Y]` or `—`
- **Recovery**: `[Recovery §5.X]` or `—`
- **Postcondition**: [Result]

**Acceptance Criteria (EARS):**
- **AC-XXX.1**: WHEN [trigger] THEN [observable system behavior]
- **AC-XXX.2**: IF [condition] THEN [observable system behavior]
- **AC-XXX.3**: WHERE [state] THEN [observable system behavior]

**State Variations:**
- **First-time user:** [Behavior or context difference]
- **Returning user:** [Behavior or context difference]
- **Power user / edge case:** [Behavior or context difference]
- **Offline:** [Behavior, queued work, or explicit limitation]
- **Error:** [Failure behavior and recovery outcome]

**Experience Implications** (observations for `project-docs-experience` in Step 3A):
- [User may / likely / important-to-note observation derived from this UC's behavior]
- [Optional alternative perceptual or behavioral observation]

> These are non-binding observations. Do not propose screens, layouts, attention anchors, mental models, or visual styles here. Experience Model independently allocates `EI-XXX`.

---

### UC-YYY: [Next UC]
[Repeat the structure above.]

---

## C. Goal Flows

> Goal Flows describe goal progression without assuming a screen, layout, navigation model, or interaction metaphor. They reference UC IDs only.

### GF-XXX: [Goal Flow Name]

**Source UCs**: UC-XXX, UC-YYY  
**Entry condition**: [Goal-level starting condition]

**Sequence:**
1. **Entry** — [User reaches the starting condition]
2. **Understand** — [User understands the relevant situation or choice]
3. **Decide** — [User makes the goal-relevant decision]
4. **Act** — [User performs the required action]
5. **Verify** — [User or system verifies the result]
6. **Confirm** — [User confirms when confirmation is required]
7. **Success** — [Expected product outcome is preserved]

**Recovery:** [What the user can do after interruption, failure, or cancellation]

**References**: UC-XXX only; no screen or layout references.

---

### GF-YYY: [Next Goal Flow]
[Repeat structure.]

---

## D. Sub-Flows & State Transitions

> Sub-Flows capture reusable state transitions and micro-interactions in behavioral language. They are not owned by a screen and must remain expressible through multiple interface compositions.

### SF-XXX: [Sub-Flow Name]

**Source UC**: UC-XXX  
**Trigger**: [What starts this transition]  
**Purpose**: [What user or system problem this solves]

| Step | User action / event | System response | State transition | Observable reaction (catalog cite) |
|------|---------------------|-----------------|------------------|-------------------------------------|
| 1 | [Action or event] | [Response] | `[state A] → [state B]` | `[Reaction §X.Y]` or `—` |
| 2 | [Action or event] | [Response] | `[state B] → [state C]` | `[Reaction §X.Y]` or `—` |

**Interruption / cancellation:** [What remains true if the user stops midway]  
**Recovery:** `[Recovery §5.X]` or `—`

---

### SF-YYY: [Next Sub-Flow]
[Repeat structure.]

---

## E. Scenarios

### E.1 Happy Path

#### Scenario 1: UC-XXX — [Goal]
**Actor**: [persona]  
**Goal**: [what they want to achieve]

**Steps:**
1. [Goal-level step]
2. [Goal-level step]
3. [Goal-level step]

**Expected Outcome**: [UC postconditions are met]

---

### E.2 Edge Cases

#### Scenario 1: AF-XXX.1 — [Error or interruption]
**Actor**: [persona]  
**Context**: [condition from the alternative flow]

**Steps:**
1. [Steps leading to the condition]
2. [System behavior and catalog reaction]
3. [User recovery action]
4. [Resolution]

**Expected Outcome**: [Graceful handling and preserved truth]

---

### E.3 Persona-Based

#### Scenario 1: [Persona Name] — [Goal]
**Actor**: [persona type]  
**Goal**: [what this persona wants]

**Steps:**
1. [Persona-specific goal step]
2. [Using persona context]

**Expected Outcome**: [Persona achieves the goal]

---

## F. Cross-Domain References

> Cross-domain references describe goal and behavior handoffs only. Interface ownership is decided later by Concept Sprint and Wireframes.

### F.1 Hands off TO (this domain → other)
- After `UC-XXX` succeeds → user continues with `use-cases/02-[slug].md` UC-YYY
- After `UC-XXX` recovery → user may continue with `use-cases/05-[slug].md` UC-ZZZ

### F.2 Hands off FROM (other → this domain)
- After `use-cases/01-[slug].md` UC-XXX succeeds → this domain's UC-YYY can begin
- After `use-cases/03-[slug].md` UC-XXX succeeds → this domain's UC-YYY can begin

### F.3 Shared goals
- `UC-XXX` contributes to shared goal `[goal name]` with `use-cases/02-[slug].md`
- `GF-YYY` continues the goal started by `use-cases/01-[slug].md` GF-ZZZ

---

**Domain Version**: 2.3
**Last Updated**: 2026
**Owner**: [PM name]

---

## Quality Check

> Self-verify AFTER writing this domain file. Unchecked item = incomplete. The user reviews and approves before the next step.

### 🔴 MAJOR (must pass — blocks user review)

#### Structural (all 6 sections required)
- [ ] §A Domain Overview — What, Scope Boundary, Primary Actors, goal-level Entry/Exit
- [ ] §B Use Cases — each UC has As-a/I-want/So-that, Priority/Complexity, Preconditions, Main Flow, Business Rules where applicable, Alternative Flows or explicit `—`, EARS Acceptance Criteria, State Variations, and Experience Implications observations
- [ ] §C Goal Flows — each flow has Entry → Understand → Decide → Act → Verify → Confirm → Success, UC references only, and recovery
- [ ] §D Sub-Flows & State Transitions — state transitions are behavior-level and not bound to an interface location
- [ ] §E Scenarios — Happy Path per UC, Edge Cases per AF, and Persona-Based scenarios
- [ ] §F Cross-Domain References — Hands off TO, Hands off FROM, and Shared goals

#### Product Truth Coverage
- [ ] Every UC has a concrete user goal, system behavior, success outcome, and failure/recovery outcome
- [ ] Every PRD feature group yields ≥ 3 UC candidates before selection
- [ ] Every UC has ≥ 2 context variations across first-time, returning, power-user, offline, or error states
- [ ] Every acceptance criterion is concrete, observable, and testable
- [ ] Every Goal Flow and Sub-Flow can be implemented through more than one interface composition

#### IDs & Sequence
- [ ] UC-XXX, GF-XXX, and SF-XXX are sequential and globally unique
- [ ] AF-XXX.Y, AC-XXX.Y, and BR-XXX.Y use `.Y` notation correctly under their parent UC
- [ ] No screen, layout, navigation, visual-style, `WF-XXX`, `VD-XXX`, or `EI-XXX` decision is allocated here
- [ ] Once assigned, IDs never change (no renumbering when adding new items)

#### Reaction Citations (catalog discipline)
- [ ] Every Main Flow reaction has a catalog §X.Y citation or `—`
- [ ] Every Alternative Flow cites a catalog §X.Y reaction or `—`
- [ ] Every Sub-Flow cites relevant reaction entries or `—`
- [ ] NO invented reaction patterns (only base catalog or Extension Log entries)

### 🟡 MINOR (should pass — warn if fail)

- [ ] Every High-priority UC has a clear success outcome and recovery path
- [ ] Every UC has explicit Priority (High/Medium/Low) and Complexity (High/Medium/Low)
- [ ] Cross-domain handoffs name goals or UC-XXX, never interface artifacts
- [ ] Scenarios cover the highest-risk state variations

### Cross-Document (downstream)
- [ ] Functional Requirements (Step 4) carries forward ACs verbatim from §B
- [ ] Experience Model (Step 3A) consumes Experience Implications and independently allocates EI-XXX
- [ ] Concept Sprint / Wireframes (Step 3B–3F) consumes UC behavior and Goal Flows, then decides composition and allocates screen IDs after its gate
- [ ] UX Flows (Step 5) references approved Wireframes and UC behavior
- [ ] Roadmap (Step 6) uses UC-XXX references in spec `Covers`

---

## Per-UC reaction example

When the agent fills Main Flow / Alternative Flows, every observable reaction MUST cite the catalog:

```markdown
**Main Flow:**

| # | User Action / Intent | System Response | Observable Reaction | Recovery |
|---|----------------------|-----------------|---------------------|----------|
| 1 | User submits the request | System validates the input | [Inline Success §2.4] | — |
| 2 | — | System preserves the result | [Toast §2.1] | [Undo §5.1] |

**Alternative Flow:**

#### AF-007.1: Temporary service failure
- **Trigger**: service is unavailable
- **System behavior**: preserve entered data and stop the operation safely
- **Observable reaction**: [Banner §2.5]
- **Recovery**: [Retry button §5.2]
```

This pattern is enforced by the `## Quality Check` section above: every observable reaction must contain either a catalog §X.Y reference or `—`.
