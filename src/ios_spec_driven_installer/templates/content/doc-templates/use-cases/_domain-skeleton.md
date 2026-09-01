# Domain File Skeleton

> **Reference template** — `project-docs-uc` agent generates one `use-cases/0N-[slug].md` per PRD feature group using this skeleton.
> Read first, then fill with project-specific content.
> Slug rule: feature group name → lowercase, hyphenated (e.g., "Authentication & Account" → `auth-account`).

---

## File naming convention

```
use-cases/
├── 01-[slug-from-prd-§2.1].md
├── 02-[slug-from-prd-§2.2].md
├── ...
├── _actions-catalog.md          # canonical, never overwritten
└── _screen-uc-coverage.md       # auto-updated by orchestrator
```

---

## Domain file structure (7 sections A→G)

```markdown
# [NN] — [Domain Name]

> Part of: Use Cases (master: ../Use_Cases.md)
> Reactions vocabulary: ../use-cases/_actions-catalog.md
> Source PRD: §[X.X] | Screens owned: WF-XXX → WF-YYY | Owner: [PM name]

## A. Domain Overview

### A.1 What this domain covers
[1 paragraph: what this domain does, who uses it, how it fits the app]

### A.2 Scope boundary

**IN** (belongs here):
- ...

**OUT** (handoff to other domains):
- ... → handoff to `02-[slug].md`
- ... → handoff to `05-[slug].md`

### A.3 Primary actors
- [Persona 1 from PRD]
- [Persona 2 from PRD]

### A.4 Entry / Exit summary
- Entry: [where users come from when entering this domain]
- Exit: [where users go when leaving this domain]

---

## B. Use Cases

### UC-XXX: [Use Case Name]
**As a** [persona from PRD]  
**I want** [action]  
**So that** [benefit]

**Priority**: High / Medium / Low  
**Complexity**: High / Medium / Low

**Preconditions:**
- [Condition 1]
- [Condition 2]

**Main Flow:**

| # | User Action | System Response | Component | Haptic (§3) | Visual (§4) | Sound | Recovery (§5) |
|---|-------------|------------------|-----------|-------------|--------------|-------|----------------|
| 1 | Tap "..." | Validate + push next | BtnPrimary | §3.4 Success | §4.1 Spring | — | — |
| 2 | ... | ... | ... | ... | ... | ... | ... |
| 3 | ... | ... | ... | ... | ... | ... | ... |

**Alternative Flows:**

#### AF-XXX.1: [Scenario name]
- **Trigger**: [condition that activates this AF]
- **System response**: [what system does]
- **UI reaction**: [cite catalog, e.g., `[Alert §1.1]` + `[Haptic §3.3 Heavy]`]
- **Recovery**: [cite catalog, e.g., `[Retry button §5.2]`]

#### AF-XXX.2: [Scenario name]
- ...

**Acceptance Criteria (EARS):**
- **AC-XXX.1**: WHEN [trigger] THEN [behavior]
- **AC-XXX.2**: IF [condition] THEN [behavior]
- **AC-XXX.3**: WHERE [state] THEN [behavior]

**State Variations:**
- **First-time user**: [empty state, walkthrough, different CTA]
- **Returning user**: [cached data, shortcuts, personalized]
- **Power user / Edge case**: [advanced gestures, error recovery, bulk actions]
- **Offline**: [cached content, queue for sync, banner]
- **Error**: [error illustration, recovery CTA]

**Wireframe Implications:**
- [Layout hint 1 for Wireframes agent]
- [Layout hint 2]
- [Component reuse hint]

**Screens Involved**: WF-XXX, WF-XXX  
**Primary Screen**: WF-XXX  
**Entry Point**: [screen name or trigger]  
**Exit Point**: [next screen]

---

### UC-XXX: [Next UC]
[Repeat the structure above]

---

## C. Screen-Context Use Cases

> One subsection per screen owned by this domain. Each screen section lists its Archetype, Density, Intent, Actions by layer, Content Zones, Entry/Exit, State Variations.

### C.1 [Screen Name] (WF-XXX)

**Screen Archetype**: Discovery / Action / Consumption / Management / Social  
**Interaction Density**: Dense (6+ zones) / Medium (3-5) / Light (1-2)  
**Source UCs**: UC-XXX, UC-XXX

**User Intent**: "[First-person statement: why am I on this screen?]"

**Primary Action**:
- [The ONE main thing the user does here]

**Secondary Actions by Layer:**
- **Layer 2 — Contextual**: [actions related to current content]
- **Layer 3 — Discovery**: [actions leading to new content]
- **Layer 4 — Personal**: [actions related to user identity/preferences]

**Content Zones:**
- **Zone A (Hero)**: [primary content, visual-first]
- **Zone B (Engagement)**: [primary CTA + key interaction]
- **Zone C (Discovery)**: [secondary content, recommendations]
- **Zone D (Utility)**: [navigation, search, filter, settings]

**Entry Points:**
- [From which screens / triggers user arrives]

**Exit Points:**
- [Where user goes from here]

**State Variations with Context:**

| State | Context | Layout / Behavior Difference |
|-------|---------|------------------------------|
| First Visit | No data, new user | Onboarding hints, empty state CTA |
| Returning | Has data, familiar | Full content, optimized for speed |
| Power User | Heavy usage | Gestures, quick actions, advanced filter |
| Offline | Network issue | Cached content, recovery path |
| Error | API failure | Error illustration + retry CTA |

---

### C.2 [Next Screen] (WF-XXX)
[Repeat structure]

---

## D. Task Flows

> Domain-local task flows. Cross-domain flows are linked from each domain's Section G.

### TF-XXX: [Task Name]
**Trigger**: [what starts this flow]  
**Referenced UCs**: UC-XXX, UC-XXX  
**Referenced Screens**: WF-XXX, WF-XXX

| Step | Screen | User Action | System Response | Decision Point |
|------|--------|-------------|------------------|----------------|
| 1 | WF-XXX | [action] | [response] | [condition? → next / alt] |
| 2 | WF-XXX | [action] | [response] | [condition? → next / alt] |

**Recovery Paths:**
- [Error/scenario 1] → [Recovery action §5.X] → [Result screen WF-XXX]
- [Error/scenario 2] → ...

**Alternative Paths:**
- [Alternative 1] → [Sequence] → [Outcome]
- [Alternative 2] → ...

---

### TF-XXX: [Next Task Flow]
[Repeat structure]

---

## E. Sub-Flows & Micro-Interactions

> Within-screen micro-interactions. Required for every screen with Density ≥ Medium.

### SF-XXX: [Sub-Flow Name]
**Parent Screen**: WF-XXX  
**Source UC**: UC-XXX  
**Trigger**: [what starts this sub-flow]  
**Purpose**: [what user problem this solves]

| Step | Component | User Action | System Response | Micro-State | Haptic (§3) | Visual (§4) |
|------|-----------|-------------|------------------|-------------|--------------|--------------|
| 1 | [name] | [action] | [response] | [state] | [cite] | [cite] |
| 2 | [name] | [action] | [response] | [state] | [cite] | [cite] |
| 3 | [name] | [action] | [response] | [state] | [cite] | [cite] |

**Visual Transition**: [describe in 1-2 sentences: spring expand 0.3s damping 0.7 / crossfade / slide]  
**Recovery**: [what if user cancels / interrupts / errors — cite §5.X]

---

### SF-XXX: [Next Sub-Flow]
[Repeat structure]

---

## F. Scenarios

### F.1 Happy Path

#### Scenario N: UC-XXX Happy Path
**Actor**: [persona]  
**Goal**: [what they want to achieve]

**Steps:**
1. [Step 1]
2. [Step 2]
3. ...

**Expected Outcome**: [UC postconditions met]

---

### F.2 Edge Cases

#### Scenario N: AF-XXX.1 — [Error Name]
**Actor**: [persona]  
**Context**: [error condition from AF]

**Steps:**
1. [Steps leading to error]
2. [System error response — cite catalog]
3. [User recovery action]
4. [Resolution]

**Expected Outcome**: [graceful handling]

---

### F.3 Persona-Based

#### Scenario N: [Persona Name] — [Goal]
**Actor**: [persona type]  
**Goal**: [what this persona wants]

**Steps:**
1. [Persona-specific steps]
2. [Using persona context]

**Expected Outcome**: [persona achieves goal]

---

## G. Cross-Domain References

> This section makes handoffs to other domain files explicit. Cross-domain flows do NOT live here — they live in `_screen-uc-coverage.md`. This section just declares in/out.

### G.1 Hands off TO (this domain → other)
- After `UC-XXX` completes → user lands on `use-cases/02-[slug].md` (UC-YYY)
- After `UC-XXX` error → user retries via `use-cases/05-[slug].md` (UC-YYY)

### G.2 Hands off FROM (other → this domain)
- After `use-cases/01-[slug].md` UC-XXX → user enters this domain's UC-XXX
- After `use-cases/03-[slug].md` UC-XXX → user enters this domain's UC-XXX

### G.3 Shared screens (this domain owns WF-XXX, other domains reference)
- WF-XXX [screen name] — also referenced by `use-cases/02-[slug].md`

---

**Domain Version**: 1.0
**Last Updated**: 2026
**Owner**: [PM name]

---

## Quality Check

> Self-verify AFTER writing this domain file. Unchecked item = incomplete. The user reviews and approves before next step.

### 🔴 MAJOR (must pass — blocks user review)

#### Structural (all 7 sections required)
- [ ] §A Domain Overview — A.1 What (1 paragraph), A.2 Scope Boundary (IN/OUT with handoff targets), A.3 Primary Actors (from PRD personas), A.4 Entry/Exit summary
- [ ] §B Use Cases — each UC has ALL of: As-a/I-want/So-that, Priority/Complexity, Preconditions, Main Flow table (7 cols with reaction cites), Alternative Flows (each as subsection with reaction cite), Acceptance Criteria (EARS notation: WHEN/IF/THEN/WHERE), State Variations (≥ 2 contexts), Wireframe Implications, Screens Involved, Primary Screen, Entry Point, Exit Point
- [ ] §C Screen-Context Use Cases — every owned screen has: Archetype, Density, Source UCs, User Intent (1st person), Primary Action (exactly 1), 4 Action Layers (Primary + Contextual + Discovery + Personal — declared even if empty), Content Zones (A/B/C/D), Entry/Exit, State Variations with Context (≥ 3 states)
- [ ] §D Task Flows — TF-XXX tables with: Trigger, Referenced UCs, Referenced Screens, decision points, Recovery Paths (with reaction cites)
- [ ] §E Sub-Flows & Micro-Interactions — SF-XXX for every Medium/Dense screen with: Parent Screen, Source UC, Trigger, Purpose, Component + Haptic (§3) + Visual (§4), Visual Transition, Recovery
- [ ] §F Scenarios — F.1 Happy Path (per UC), F.2 Edge Cases (per AF), F.3 Persona-Based
- [ ] §G Cross-Domain References — G.1 Hands off TO, G.2 Hands off FROM, G.3 Shared screens (all 3 subsections present)

#### Counts (verify by grep)
- [ ] Total UCs in this domain file: __ (≥ 3 for any PRD feature group)
- [ ] Total AFs (Alternative Flows): __
- [ ] Total ACs (EARS notation: WHEN/IF/THEN/WHERE): __
- [ ] Total TFs (Task Flows): __
- [ ] Total SFs (Sub-Flows): __ (≥ 1 per Medium/Dense screen)
- [ ] Total screens owned (WF-XXX): __

#### IDs & Sequence
- [ ] UC-XXX sequential within this file (no gaps)
- [ ] AF-XXX.Y, AC-XXX.Y use `.Y` notation correctly (sub of parent UC)
- [ ] TF-XXX, SF-XXX sequential
- [ ] WF-XXX IDs unique across all domain files (no reuse)
- [ ] Once assigned, IDs never change (no renumbering when adding new)

#### Reaction Citations (catalog discipline)
- [ ] Every Main Flow row has Haptic (§3), Visual (§4), Recovery (§5) citations OR `—` (not applicable)
- [ ] Every Alternative Flow cites ≥ 1 reaction from `_actions-catalog.md §X.Y`
- [ ] Every Sub-Flow cites §3 Haptic + §4 Visual + §5 Recovery
- [ ] NO invented reaction patterns (only base catalog or Extension Log entries)
- [ ] NO cross-catalog citations (UC only cites `_actions-catalog.md`)

#### UC ↔ Screen Mapping
- [ ] Every UC has `Screens Involved` + `Primary Screen` + `Entry Point` + `Exit Point` fields
- [ ] Every screen has ≥ 1 UC (no orphan screens)
- [ ] Every UC has ≥ 1 screen (no orphan UCs)

### 🟡 MINOR (should pass — warn if fail)

- [ ] Every UC has ≥ 2 context variations (first-time, returning, power-user, offline, error)
- [ ] Every High-priority UC has ≥ 1 TF-XXX
- [ ] Every Medium/Dense screen has ≥ 1 SF-XXX
- [ ] Every UC has explicit Priority (High/Medium/Low) and Complexity (H/M/L)

### Cross-Document (downstream)
- [ ] Slug 1:1 with PRD feature-group order (matches `Use_Cases.md` §3 Domain Map)
- [ ] Future `functional-requirements/0N-[slug].md` will use the same slug
- [ ] Wireframes (Step 3F) will use WF-XXX IDs assigned here in §C (binding contract)
- [ ] Roadmap (Step 6) will reference UC-XXX in spec `Covers` field

---

## Per-UC reaction example (showing catalog citation)

When the agent fills Main Flow / AFs, every reaction MUST cite the catalog:

```markdown
**Main Flow:**

| # | User Action | System Response | Component | Haptic (§3) | Visual (§4) | Recovery (§5) |
|---|-------------|------------------|-----------|-------------|--------------|----------------|
| 1 | Tap "Add to cart" | Validate stock + animate badge | BtnPrimary | §3.4 Success | §4.1 Spring | — |
| 2 | — | Show confirmation | — | — | — | §5.1 Undo (5s) |

**Alternative Flows:**

#### AF-007.1: Out of stock
- **Trigger**: SKU not in inventory
- **System response**: Block add, show explanation
- **UI reaction**: `[Alert §1.1]` + `[Haptic §3.3 Heavy]`
- **Recovery**: §5.2 Retry / §5.3 Fallback (notify when back)
```

This pattern is enforced by the `## Quality Check` section at end of this template: every reaction cell must contain either a §X.Y reference or `—` (not applicable).