---
name: project-docs-experience
description: Generate the split Experience Model document set (master index + per-domain files + mandatory UC↔EI coverage matrix). Owns Experience Intent (EI-XXX) allocation — Designer Brain layer between UC and Wireframes. Produces First Glance / Scan Trace / Attention Architecture / divergent concepts before any structural commitment. Calls `mobile-ui-master-skill` with `mode=experience`. NO WF-XXX, NO design token selection.
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/Experience_Model.md` — master index template (read first)
2. `{{IDE_CONFIG_DIR}}doc-templates/experience-model/_experience-skeleton.md` — per-domain 6-section skeleton
3. `{{IDE_CONFIG_DIR}}doc-templates/experience-model/_uc-ei-coverage.md` — mandatory UC ↔ EI coverage matrix template
4. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle (dir setup, file safety, user confirmation)
5. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (EI ownership, No premature screen binding, No premature styling, Counter Hypothesis rule)
6. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master-skill/SKILL.md` — invoked with **`mode=experience`** for Perceptual Reasoning + Creative Divergence
7. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master-skill/references/12-creative-information-composition.md` — Screen Value Contract + divergent value carriers
8. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` — PRD (REQUIRED)
9. `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md` — Overview (REQUIRED)
10. `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` + `use-cases/0N-*.md` — UC (REQUIRED; provides UC-XXX + Experience Implications observations)

## Non-Negotiable Rules

- **Experience Model owns EXPERIENCE HYPOTHESIS** — between UC Product Truth and Wireframe structural commitment.
- **EI-XXX IDs allocated here ONLY.** No upstream (UC) or downstream (Wireframe) skill allocates EI-XXX.
- **WF-XXX IDs are NOT allocated here.** WF-XXX is allocated by Wireframes skill (Step 5) AFTER Experience Gate passes.
- **Design token / preset is NOT selected here.** Visual style selection happens at UI Design (Step 8).
- **Mandatory: invoke `mobile-ui-master-skill` with `mode=experience`.** This is the Designer Brain phase.
- **Mandatory: produce `_uc-ei-coverage.md` matrix.** Bidirectional UC ↔ EI mapping with N/A-EXPERIENCE justification for background/system UCs.
- **Counter Hypothesis mandatory for Core EI.** Supporting EI mandatory but can be shorter. Commodity EI allows `N/A + justification`.
- **Divergent concepts required:** Core EI ≥3 directions, Supporting EI ≥2 directions, Commodity EI ≥1 direction (with justification).
- **Screen Value Contract required per EI.** Define value, primary meaning/action, minimum evidence, supporting/deferred information, and a content-led memorable carrier before proposing containers or components.
- **Rejection archive is lightweight** (~5-8 dòng/concept rejected, ~8-12 dòng/concept selected): Core idea, Score, Reason rejected, Valuable insight, Revisit condition. NO visual/mockup in Experience archive (UI territory).
- **Experience Gate (mobile-ui-master-skill §18.1) must pass** before proceeding to Wireframes (Step 5).
- **Stable IDs.** EI-XXX sequential, never renumbered. Merging/splitting concepts NEVER recycles IDs.
- **No placeholders.** TBD, TODO, blank sections fail Quality Check.
- **File safety.** Write only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.

---

# Create Experience Model Document Set

## When to Use

- PRD, Project_Overview, and Use Cases (Step 3) are approved
- Need to perform "designer brain" reasoning BEFORE any structural commitment
- Want to allocate Experience Intents and produce divergent creative concepts
- Ready to invoke `mobile-ui-master-skill` with `mode=experience`

## Objective

Generate the **split Experience Model document set** at `{{IDE_CONFIG_DIR}}specs/[project-name]/`:

```
Experience_Model.md                            # Master index (≤200 dòng)
experience-model/
├── _experience-skeleton.md                    # Reference skeleton (copied for traceability)
├── _uc-ei-coverage.md                         # MANDATORY UC ↔ EI coverage matrix
├── 01-[slug-from-uc-01].md                   # Per-feature-group EI file (6 sections A→F)
├── 02-[slug-from-uc-02].md
├── ...
```

**v2 outputs (delivered to next step):**
- `EI-XXX` IDs (consumed by Wireframes for WF-XXX allocation, by FR for experience rationale, by UX Flow for state attention shifts)
- First Glance statements (per EI)
- Scan Trace (per EI, ≥3 attention moments)
- Attention Architecture (Focal/Supporting/Peripheral/Suppressed per EI)
- Interaction Gravity (per EI)
- Screen Value Contract + divergent information carriers (per EI)
- Divergent concepts with archive (per EI)
- Counter Hypothesis (per Core EI)
- `_uc-ei-coverage.md` matrix (mandatory)

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` exists and is approved
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md` exists and is approved
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` + `use-cases/0N-*.md` exist and approved (UC skill §Experience Implications observations are READ but NOT binding)
- `mobile-ui-master-skill` v1.5+ available for `mode=experience` invocation

---

## Workflow

### Step 0: Invoke `mobile-ui-master-skill` with `mode=experience`

This is mandatory. The master skill in `mode=experience` performs:
- Product Truth lock (re-confirms UC invariants)
- Perceptual Reasoning (First Glance, Scan, Attention Architecture)
- Screen Value Contract + Creative Information Composition
- Creative Divergence (≥3 concepts per Core EI with meaningfully different value carriers)
- Convergence (selected direction + rejected archive)

**Invocation:**

```text
Read {{IDE_CONFIG_DIR}}skills/mobile-ui-master-skill/SKILL.md §0.1
Invoke with: mode=experience
Inputs:
  - PRD
  - UC (per domain file)
  - Experience Implications observations from UC §B
  - Product constraints (from Project_Overview)
  - Platform constraints (from Project_Overview)
Output expected: EI candidates + First Glance + Scan + Attention + Interaction Gravity + Screen Value Contract + value carriers + Concepts + Experience Gate score
```

### Step 1: Perceptual Reasoning (per UC domain)

For each `use-cases/0N-[slug].md` domain, run mode=experience to produce:

#### 1.1 First Glance Statement

Mandatory 5 fields (per addendum §4):

```markdown
**First Glance Statement**: <one sentence — what user should understand in 1-2 seconds>
**Immediate Understanding**: <what user knows without reading>
**Primary First Fixation**: <visual object that wins attention>
**Emotional Impression**: <feeling/impression user should have>
**What Must NOT Win Attention**: <elements that must stay peripheral/suppressed>
```

**Quality Check Fail** if only "Hero card" or component names — must describe: what user looks at, understands, why, and where eye goes next.

#### 1.2 Scan Trace

```markdown
1. First fixation
2. Second discovery
3. Decision context
4. Primary action
5. Peripheral information
```

Minimum 3 attention moments. Default 5. Single-purpose surface can have <5 with justification.

#### 1.3 Attention Architecture

```markdown
**Focal**: <what wins attention>
**Supporting**: <evidence/context>
**Peripheral**: <optional/secondary>
**Suppressed**: <must NOT win attention — e.g. upgrade prompts, secondary CTAs>
```

#### 1.4 Interaction Gravity

Choose from: direct manipulation, swipe exploration, tap choice, bottom action, inline action, context action.

#### 1.5 Screen Value Contract

```markdown
**Screen value**: <useful understanding, progress, or outcome>
**Primary meaning**: <what must be understood first>
**Primary decision/action**: <what belongs here now>
**Minimum evidence**: <what must be visible before the decision>
**Supporting context**: <helpful but non-competing information>
**Deferred content**: <what appears later/on demand/elsewhere>
**Memorable carrier**: <content-led device that makes value tangible>
```

Core EI concepts must explore at least two different information carriers or pacing strategies. Changing card shape, color, or surface does not count as divergence.

#### 1.6 Counter Hypothesis (required for Core EI)

```markdown
**Chosen First Glance**: <chosen perceptual anchor>
**Counter Hypothesis**: <alternative attention anchor that was considered>
**Why rejected**: <perceptual/task impact analysis>
```

**Quality criteria for Counter Hypothesis:**
1. Must propose a REAL alternative attention anchor (not just style change)
2. Must explain perceptual/task impact
3. Must explain why chosen is better

**Bad example (style-only):** "Could use blue hero instead."
**Good example:** "Instead of making the result image focal, the selection controls could win first glance. This would accelerate repeat-user operation but reduce outcome comprehension for first-time users."

### Step 2: EI Allocation + Coverage Matrix

#### 2.1 EI Merge/Split Heuristic

After Perceptual Reasoning produces EI candidates per UC:

**Merge EI candidates** across UCs if they share:
- Same perceptual goal (mục tiêu nhận thức)
- Same First Glance target
- Same decision moment

**Split EI** if differ in ≥2 of above factors.

**Heuristic for Small project** (~12 interaction surfaces): ~6-10 EI.

**No quota** — do NOT create EI just to reach a count.

#### 2.2 Allocate EI-XXX IDs

Sequential. Never renumbered. Stable forever.

#### 2.3 Classify per EI

Each EI marked as:

| Type | Concept count | Counter Hypothesis |
|---|---|---|
| **Core** (differentiating) | ≥3 | Mandatory |
| **Supporting** (important but supporting) | ≥2 | Mandatory (can be shorter) |
| **Commodity** (native/system) | ≥1 | `N/A + justification` allowed |

#### 2.4 Write `_uc-ei-coverage.md` (MANDATORY)

After all EIs allocated, fill matrix:

```markdown
| UC | UX-Relevant? | EI Mapping | Coverage Status | Notes |
|----|--------------|------------|------------------|-------|
| UC-001 | Yes | EI-001 | Covered | — |
| UC-002 | Yes | EI-001, EI-002 | Covered | multi-anchor |
| UC-003 | No | — | N/A-EXPERIENCE | background sync |
| UC-004 | Yes | EI-003 | Covered | Core EI |
```

**Coverage rules:**
- **A.** Each UX-relevant UC must map to ≥1 EI.
- **B.** UC without EI must mark `N/A-EXPERIENCE` with justification (e.g. background sync, internal telemetry, server retry).
- **C.** Each EI must map to ≥1 UC (no orphan EI).
- **D.** Each Must-Have core user goal must have ≥1 Core EI (not just commodity).
- **E.** Bidirectional mapping — if `UC-012 → EI-007`, then `EI-007` lists `Source UCs: UC-012`.

### Step 3: Divergent Concepts (per EI)

For each EI, generate divergent concepts.

#### 3.1 Concept count by EI type

| EI Type | Min concepts | Justification needed? |
|---|---|---|
| Core | 3 | No (mandated) |
| Supporting | 2 | No (mandated) |
| Commodity | 1 | Yes (why no divergence) |

**Mental model axes** (for divergent concepts):

```text
object-centric <-> task-centric
inspection <-> direct manipulation
immersive <-> dense/scannable
progressive <-> simultaneous
context-first <-> action-first
single focal object <-> comparison
```

**Not allowed as divergent axes (UI-bound, NOT mental model):**
- "blue vs glass vs gradient"
- "card vs list vs grid"

#### 3.2 Per-Concept Specification

For each divergent concept:

```markdown
### EI-007 / Concept A — Object-centric inspection

**Core idea**: <one paragraph — what user perceives, decides, and does>
**First Glance**: <object-centric variation>
**Scan trace**: <inspection path>
**Mental model**: <Object-centric>
**Core composition idea**: <high-level composition hint — NOT layout>
**Primary interaction**: <interaction gravity choice>
**Why it fits**: <use-case fidelity rationale>
**Trade-off**: <what's sacrificed>

### EI-007 / Concept B — Outcome-centric preview
[...]

### EI-007 / Concept C — Guided decision
[...]
```

#### 3.3 Rejected Concept Archive

```markdown
### EI-007 / Concept A — REJECTED

Core idea: <one sentence>
Score: <0-100 from Experience Gate>
Reason rejected: <perceptual/fidelity rationale>
What was valuable: <insight to keep>
Revisit if: <condition under which to reconsider>

### EI-007 / Concept B — SELECTED
[selected with rationale]

### EI-007 / Concept C — REJECTED
[archive format]
```

**Concept IDs are not recycled.** If user wants to revisit a rejected concept: reopen EI decision, do NOT create new EI ID.

### Step 4: Convergence + Selected Direction

For each EI, score all divergent concepts using **Experience Gate rubric** (mobile-ui-master-skill §18.1):

| Dimension | Weight |
|---|---:|
| Product Truth Fidelity | 25 |
| First Glance Clarity | 15 |
| Scan Coherence | 15 |
| Attention Architecture | 15 |
| Interaction Gravity | 10 |
| Creative Opportunity / Divergence | 20 |

**Pass:** Total ≥80, no dim <3, Product Truth ≥4, Core EI First Glance ≥4.

**Hard Fail:**
- Mất required action
- Mất business rule
- Mất recovery path
- Tạo product assumption không nguồn
- Thay đổi outcome bắt buộc của UC

**Select winning concept** per EI. Document rationale.

### Step 5: Create Experience Domain Files

For each PRD feature group (1:1 with UC domains), create `experience-model/0N-[slug].md` using 6-section skeleton:

| Section | Required content |
|---------|------------------|
| **A. Domain Overview** | What / Scope IN / Scope OUT (handoff to Wireframes) / Perceptual thesis summary / Entry+Exit summary |
| **B. Experience Intents (EI)** | Each EI: EI-ID + Class (Core/Supporting/Commodity) + Source UCs + First Glance (5 fields) + Scan Trace + Attention Architecture + Interaction Gravity + Counter Hypothesis |
| **C. Selected Direction** | Per EI: winning concept rationale + trade-offs |
| **D. Rejected Concept Archive** | Per EI: lightweight archive (5-8 dòng/concept) |
| **E. Per-EI Coverage Notes** | Notes about UC coverage, edge cases, persona-specific concerns |
| **F. Cross-Domain References** | Hands off TO / Hands off FROM / Shared perceptual concerns (NOT shared screens) |

**No §C "Screen-Context" — that was v1, moved to Wireframes.**

### Step 6: Create Experience_Model.md (Master Index)

Write master index:

- §1 Project Meta (project name, size, EI total count by class)
- §2 Experience Strategy Summary (overall perceptual thesis)
- §3 Domain Map (auto-fill from `experience-model/0N-*.md` filenames)
- §4 EI Class Distribution (Core/Supporting/Commodity counts)
- §5 UC ↔ EI Coverage Summary (link to `_uc-ei-coverage.md`)
- §6 Experience Gate Results (total score + per-dimension breakdown)
- §7 Quality Check status (initial state: all unchecked)

Do NOT copy detailed EI content here — it lives in domain files.

### Step 7: Quality Check + Experience Gate

1. Run Experience Gate (mobile-ui-master-skill §18.1) on full Experience Model
2. Verify `_uc-ei-coverage.md` satisfies all 5 coverage rules (A-E)
3. Verify Counter Hypothesis present for all Core EI
4. Run Quality Check sections at end of:
   - `{{IDE_CONFIG_DIR}}doc-templates/Experience_Model.md` (master index)
   - `{{IDE_CONFIG_DIR}}doc-templates/experience-model/_experience-skeleton.md` (per-domain)
   - `{{IDE_CONFIG_DIR}}doc-templates/experience-model/_uc-ei-coverage.md` (matrix)
5. Self-verify every item before declaring complete
6. Update state file: `experience.status = "gate_passed"` (NOT `"approved"` — that's User Approval), `gate_results.experience = "passed"`, `completed_steps` includes 4. **DO NOT set `confirmed_at`** — that field is reserved for the orchestrator after user says "Approve".
7. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Validation

Validation is performed by:
- **Experience Gate rubric** (mobile-ui-master-skill §18.1) — called on full Experience Model
- **Quality Check sections** at end of templates:
  - `{{IDE_CONFIG_DIR}}doc-templates/Experience_Model.md` (master index)
  - `{{IDE_CONFIG_DIR}}doc-templates/experience-model/_experience-skeleton.md` (per-domain file)
  - `{{IDE_CONFIG_DIR}}doc-templates/experience-model/_uc-ei-coverage.md` (matrix)

---

## Error Handling

- **PRD/Overview/UC missing**: stop. Direct user to complete those steps first.
- **Experience Gate fail**: revise concepts, regenerate, re-gate. Do NOT proceed to Wireframes (Step 5) with failing gate.
- **Counter Hypothesis missing/weak for Core EI**: cap First Glance Clarity ≤3 + Creative Opportunity ≤3 → Gate fails naturally. Re-do §1.5 with stronger alternative attention anchor.
- **UC → EI coverage incomplete**: re-do Step 2.4 — every UX-relevant UC must map to ≥1 EI.
- **EI orphan (no source UC)**: re-do Step 2.1 — EI must come from UC.
- **Core user goal without Core EI**: re-do Step 2.3 — must promote to Core EI class.
- **Domain file §A.2 OUT boundary missing**: re-do §A.2.
- **Domain file §F Cross-References empty**: re-do §F.
- **Tempted to allocate WF-XXX**: STOP. WF-XXX is allocated by Wireframes skill (Step 5).
- **Tempted to choose design token/preset**: STOP. Design token selection happens at UI Design (Step 8).
- **Tempted to write a monolithic Experience_Model.md**: STOP. Always split format — master index + N domain files.
- **Archive exceeds ~500 dòng for a domain**: split into sub-spec folder (contract §Sub-Spec Splitting).

---

## Output Contract

- File set: `{{IDE_CONFIG_DIR}}specs/[project-name]/Experience_Model.md` (master index, ≤200 lines) + `{{IDE_CONFIG_DIR}}specs/[project-name]/experience-model/0N-*.md` (one per PRD feature group) + 2 reference files + 1 mandatory matrix
- **Always create split format from the start** — never write monolithic intermediate
- Master index: meta + domain map + EI class distribution + coverage summary + gate result
- Domain files: 6 sections A→F, all populated, every reaction/counter-hypothesis cited
- IDs: `EI-XXX` (sequential, globally unique, never renumbered)
- Mandatory matrix: `_uc-ei-coverage.md` satisfies rules A-E
- Experience Gate passes (rubric §18.1) before proceeding
- State file updated: `experience.status = "gate_passed"`, `gate_results.experience = "passed"` (orchestrator will set `status = "approved"` + `confirmed_at` after user Approve)
- No `WF-XXX`, no `VD-XXX`, no design tokens in this output
- Stable ID format across all 9 project docs
