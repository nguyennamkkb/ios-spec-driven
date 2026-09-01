---
name: project-docs-uc
description: Generate the split Use Cases document set (master index + per-domain files). UC owns Product Truth + behavioral truth ONLY — does NOT prescribe layout, screens, or visual style. Reads PRD feature groups, writes Goal Flows (UC-only references), produces UC-XXX IDs. Hands off to Experience Model (Step 3A) for EI-XXX allocation.
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md` — master index template (read first)
2. `{{IDE_CONFIG_DIR}}doc-templates/use-cases/_actions-catalog.md` — canonical reactions vocabulary
3. `{{IDE_CONFIG_DIR}}doc-templates/use-cases/_domain-skeleton.md` — domain file skeleton (6 sections A→F in v2, no §C Screen-Context)
4. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle (dir setup, file safety, user confirmation)
5. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (v2 EI ownership, No premature screen binding rule)
6. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` — PRD (REQUIRED; stop if missing; includes §7.2.1 architecture decisions + Product Overview section)

## Non-Negotiable Rules

- **Use Case defines WHAT must remain true. It does NOT prescribe HOW the interface looks.** (Core v2 principle.)
- **Execute Step 0 first.** Creative Decomposition is mandatory. Skip it and the output will be flat and generic.
- **Feature explosion minimum.** Each PRD feature must explode into ≥3 UC candidates. No exceptions.
- **Read PRD first.** No UC creation without PRD context.
- **Slug rule.** Domain file = `use-cases/0N-[slug].md` where slug is the PRD feature-group name lowercased + hyphenated (`Authentication & Account` → `01-auth-account.md`).
- **Reaction citation.** Every user-facing reaction in any UC must cite `_actions-catalog.md §X.Y`. Never invent a new pattern; extend the catalog explicitly if needed.
- **Domain isolation.** One domain file owns one feature group end-to-end (UCs + Goal Flows + Scenarios). Cross-domain content goes to each domain's §F Cross-Domain References.
- **No placeholders.** `[Feature]`, `[Description]`, TBD fail the Quality Check.
- **Stable IDs.** UC-XXX, AF-XXX.Y, AC-XXX.Y, GF-XXX (Goal Flow, v2) — sequential, never renumbered.
- **Every MVP feature gets at least one UC.** Check against PRD scope.
- **EARS notation for ACs.** WHEN/IF/THEN wording, concrete and testable.
- **NO WF-XXX allocation.** WF-XXX IDs are NOT assigned in UC. They are allocated in Wireframes skill (Step 3F) AFTER Experience Model and the Concept Sprint.
- **NO design token/preset selection.** UC must not reference visual styles.
- **NO screen composition.** UC must not contain Content Zones, layouts, or screen archetype as binding decisions.
- **Goal Flow references UC-XXX only.** Goal Flow uses Goal-Flow syntax (Entry → understand → choose → verify → confirm → success), NOT WF references.
- **Cross-domain references are explicit.** Every domain file §F declares hands-off TO / hands-off FROM / shared goals.
- **Optional UC → Experience Implications observations.** UC may record perceptual/behavioral observations as `Experience Implications:` for Experience Model (Step 3A). Observations are NOT mental model hints, NOT screen hints, NOT attention anchors. Experience Model independently allocates EI-XXX via `_uc-ei-coverage.md` matrix.
- **File safety.** Write only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.

---

# Create Use Cases Document Set

## When to Use

- PRD is approved (including its Product Overview section for medium/large)
- Need to define user behaviors and acceptance criteria before Experience Model
- Want to specify WHAT must remain true before any designer reasoning or screen allocation

## Objective

Generate the **split Use Cases document set** at `{{IDE_CONFIG_DIR}}specs/[project-name]/`:

```
Use_Cases.md                              # Master index (≤200 dòng)
use-cases/
├── _actions-catalog.md                   # Canonical reactions vocabulary (copied from template, never overwritten)
├── _domain-skeleton.md                   # Reference skeleton (copied for traceability)
├── 01-[slug-from-prd-§2.1].md           # Per-feature-group domain file (v2: 6 sections A→F)
├── 02-[slug-from-prd-§2.2].md
├── ...
```

**v2 outputs (delivered to next step):**
- UC-XXX IDs (consumed by Experience Model for EI allocation, by FR for behavioral derivation, by UX Flow for state behavior)
- AC-XXX.Y IDs (carried forward verbatim to FR)
- AF-XXX.Y IDs (alternative flow IDs)
- GF-XXX IDs (Goal Flow IDs — NEW in v2, replaces TF-XXX for UC-level flows)
- BR-XXX.Y IDs (business rules)
- Optional: `Experience Implications:` observations per UC (not binding, NOT mental model / screen / attention hints)

Source of truth is `PRD.md`. UC owns product behavior, NOT screens or layout.

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` exists and is approved (including its Product Overview section for medium/large)
- `mobile-ui-master` NOT loaded at this step (it loads at Experience Foundations for `mode=experience`)

---

## Workflow

### Step 0: Creative Decomposition (MANDATORY — do not skip)

Before writing any UC, perform creative thinking. This step transforms PRD features into rich, engaging use cases. NEVER skip this step.

#### 0.1 Feature Explosion

For each feature in PRD §5, read the feature name and description, then ask:

1. **Sub-feature breakdown**: What smaller, standalone actions does this feature contain?
2. **Frequency analysis**: Which actions does the user do daily? Weekly? Once ever?
3. **Relationship discovery**: Which sub-actions naturally lead to other sub-actions?
4. **Hidden value**: What secondary value does this feature provide beyond its stated purpose?

**Rule**: A single PRD feature must explode into ≥3 UC candidates. If a PRD feature yields only 1 UC, push yourself.

#### 0.2 Context Storming

For each UC candidate from 0.1, write context variations:

```
UC-XXX: [Use Case Name]
  First-time user: [...]
  Returning user: [...]
  Power user / Edge case: [...]
```

**Rule**: Each UC must have ≥2 context variations.

#### 0.3 Repetition Audit

Identify actions that SHOULD appear in multiple places. Check against this audit:

| Action Category | Should appear at least | Why |
|-----------------|----------------------|-----|
| Share / Export | 3+ locations | Different entry points = different user intent |
| Save / Bookmark | 2+ locations | Quick save + manage later |
| Delete / Remove | 2+ locations | Inline + batch management |
| Upgrade / Subscribe | 3+ locations | Different moments of value realization |
| Invite / Refer | 2+ locations | Social + settings + after success moment |
| Search / Filter | 3+ locations | Global + context-specific + advanced |
| Feedback / Rating | 2+ locations | After positive experience + settings |

For every action in your app that maps to one of these categories, if it appears only once, find at least one more natural placement.

#### 0.4 EI Candidate Enumeration (v2 NEW — replaces Screen Architecture Canvas)

For each UC, list **Candidate Experience Intents** (not WF-XXX, not screens):

```
UC-XXX → Experience Implications:
  - EI-candidate: <one-line description of perceptual/attention hypothesis>
  - EI-candidate: <alternative perceptual angle if relevant>
```

**Rule**: This is a HINT for Experience Model (Step 3A), NOT an allocation. Experience Model will:
- Deduplicate overlapping candidates across UCs
- Merge candidates that share the same attention target
- Allocate final `EI-XXX` IDs

Do NOT assign `EI-XXX` here. Do NOT propose screen count, layout topology, or visual style here.

### Step 1: Read Context

Read `PRD.md` (including its Product Overview section and §7.2.1). Extract:

- **Persona count** — drives persona-based scenarios
- **Feature groups** (from PRD §5) — drives domain file count
- **MVP scope** — drives Must-Have vs Should-Have vs Nice-to-Have
- **Business rules, validation, recovery behavior** — drives §B AC and BR

If PRD.md does not exist, **stop and report the gap**. Never fabricate context.

### Step 2: Create Directory Structure

Create the split directory:

```bash
mkdir -p {{IDE_CONFIG_DIR}}specs/[project-name]/use-cases
```

### Step 3: Seed Canonical Files

Copy the two reference files from the template (idempotent — skip if already exists):

```bash
# Copy reactions catalog (do not overwrite — PMs may have extended it)
cp -n {{IDE_CONFIG_DIR}}doc-templates/use-cases/_actions-catalog.md \
      {{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/_actions-catalog.md

# Copy reference skeleton (always copy — read-only reference for the agent)
cp {{IDE_CONFIG_DIR}}doc-templates/use-cases/_domain-skeleton.md \
   {{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/_domain-skeleton.md
```

**v2 change:** No more `_screen-uc-coverage.md` here — that cross-cutting concern moves to Experience Model's `_uc-ei-coverage.md` matrix (Step 3A).

If `_actions-catalog.md` already exists in the project (the PM extended it), do NOT overwrite — the canonical is the version that lives in the project.

### Step 4: Generate Domain Files (one per PRD feature group)

For each PRD feature group (in PRD order):

#### 4.1 Determine file path

```
slug = lowercase(feature_group_name).replace(" & ", "-").replace(" ", "-")
file_path = use-cases/{counter:02d}-{slug}.md
```

Examples:
- "Authentication & Account" → `01-auth-account.md`
- "Browse & Discovery" → `02-browse-discovery.md`
- "Cart & Checkout" → `03-cart-checkout.md`

#### 4.2 Generate the file using the 6-section skeleton (v2 — §C removed)

Read `use-cases/_domain-skeleton.md` for the canonical structure. Every domain file MUST contain:

| Section | Required content |
|---------|------------------|
| **A. Domain Overview** | What / Scope IN / Scope OUT (handoff to which file) / Primary actors / Entry+Exit summary |
| **B. Use Cases** | Each UC: UC-ID + As-a/I-want/So-that + Priority/Complexity + Preconditions + Main Flow table (7 cols, reaction cites) + Alternative Flows (each as subsection, cites catalog) + Acceptance Criteria (EARS) + State Implications (domain state, NOT screen state) + **Experience Implications** (v2 NEW — observations for Experience Model, NOT mental model hints) |
| **C. Goal Flows** | GF-XXX tables: Entry → understand → decide → verify → confirm → success. UC-XXX references ONLY. NO WF-XXX. NO screen references. |
| **D. Sub-Flows & Micro-Interactions** | SF-XXX tables for state transitions (NOT screen-bound); cite catalog §3 haptic + §4 visual + §5 recovery |
| **E. Scenarios** | Happy path (per UC) + Edge cases (per AF) + Persona-based |
| **F. Cross-Domain References** | Hands off TO / Hands off FROM / Shared goals (NOT shared screens in v2) |

**v2 change from v1:** Old §C (Screen-Context Use Cases) REMOVED. Old §D (Task Flows) → §C (Goal Flows, UC-only). Section count goes 7 → 6.

#### 4.3 Reaction citation format

Every reaction in Main Flow / Alternative Flows / Goal Flows / Sub-Flows MUST cite the catalog:

```
| Step | User Action | System Response | Component | Haptic (§3) | Visual (§4) | Recovery (§5) |
|------|-------------|-----------------|-----------|-------------|--------------|----------------|
| 1    | Tap "Add"   | Validate + push | BtnPrimary | §3.4 Success | §4.1 Spring | — |
| 2    | —           | Show confirm    | —          | —            | —            | §5.1 Undo     |
```

Alternative flow example:

```markdown
#### AF-007.1: Out of stock
- **Trigger**: SKU not in inventory
- **System response**: Block add, show explanation
- **UI reaction**: `[Alert §1.1]` + `[Haptic §3.3 Heavy]`
- **Recovery**: `§5.2 Retry` / `§5.3 Fallback` (notify when back)
```

#### 4.4 Scope boundary (mandatory)

In every domain file §A.2:

```markdown
### A.2 Scope boundary

**IN** (belongs here):
- [specific behaviors this domain owns]

**OUT** (handoff to other domains):
- ... → handoff to `02-[slug].md` UC-XXX
- ... → handoff to `05-[slug].md` UC-XXX
```

#### 4.5 Goal Flow format (v2 NEW — replaces Task Flow)

```markdown
### GF-003: Goal Flow — Compare styles and choose

**Source UC**: UC-007
**Entry**: User has ≥2 styles to compare
**Sequence**:
1. (Entry) User is presented with ≥2 distinct options
2. User understands available choices (no UI hint — perceptual reasoning happens in Experience Model)
3. User inspects meaningful differences between options
4. User chooses one option
5. User verifies selected choice before commit
6. User confirms selection
7. (Success) Choice is preserved; user advances to next step
**Recovery**: any failure point → user can return to step 2 (understand)
**References**: UC-007 only (NO WF-XXX, NO screen refs)
```

**Goal Flow rules:**
- Only references `UC-XXX` (NOT WF-XXX, NOT screen names).
- Describes the user's GOAL progression in language that doesn't presume layout.
- Each step should be expressible in many different UI compositions (the design space stays open).

#### 4.6 Experience Implications (v2 NEW — observations per UC)

In §B for each UC, add **observations** about how the user might perceive or experience this behavior. These are NOT mental model hints, NOT screen hints, NOT design system hints — only behavioral/perceptual observations that the Experience Model (Step 4) may use when allocating EI-XXX independently.

```markdown
#### UC-007: Compare styles and choose
...
**Experience Implications** (observations for Experience Model):

- User may not understand style terminology without visual examples.
- Visual differentiation matters more than textual labels in this context.
- Selection must feel reversible to encourage exploration.
- User should retain context of original state while exploring alternatives.

[Experience Model independently allocates EI-XXX from these observations and UC behavior.
Do NOT propose mental models, screen compositions, or attention hypotheses here —
that is Experience Model's exclusive authority.]
```

**Rules:**
- Use observation language ("may", "likely", "important to note"), NOT prescription ("must show", "should focus on").
- Do NOT name mental models (Object-centric / Outcome-centric / etc. — that's Experience Model territory).
- Do NOT propose screens, layouts, or attention anchors.
- Do NOT suggest design system or visual style choices.
- Each implication should be derivable from UC behavior alone, not from assumed UI.

This hint is consumed but NOT validated by UC skill. Experience Model (Step 4) is the only authority on EI allocation.

#### 4.7 Cross-domain references (mandatory)

In every domain file §F:

```markdown
## F. Cross-Domain References

### F.1 Hands off TO (this domain → other)
- After UC-XXX completes → user enters `use-cases/02-[slug].md` (UC-YYY)

### F.2 Hands off FROM (other → this domain)
- After `use-cases/01-[slug].md` UC-XXX → user enters this domain's UC-XXX

### F.3 Shared goals
- UC-XXX is shared with `use-cases/03-[slug].md` (both reference the same goal)
```

**v2 change:** "Shared screens" (v1) → "Shared goals" (v2). Screens are not yet decided at this step.

### Step 5: Write Use_Cases.md as Master Index

Overwrite `Use_Cases.md` with the template content, filling:

- §1 Project Meta (from PRD + auto-count of UCs / domains / Goal Flows)
- §2 Creative Decomposition Summary (compact view of Step 0 results)
- §3 Domain Map (auto-fill from `use-cases/0N-*.md` filenames)
- §4 Use Case Priorities (Must-Have / Should-Have / Nice-to-Have aggregate from each domain file)
- §5 Goal Flow Index (GF-XXX → which UC, which domain file)
- §6 Quality Check status (initial state: all unchecked)

**v2 change:** No screen-UC coverage section in master index (moved to Experience Model).

Do NOT copy detailed UC content here — it lives in domain files.

### Step 6: Quality Check and Confirmation

1. **Run Quality Check sections** at end of:
   - `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md` (master index)
   - `{{IDE_CONFIG_DIR}}doc-templates/use-cases/_domain-skeleton.md` (per-domain file)
   Self-verify every item before declaring complete.
2. Fix any items that fail the check
3. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Validation

Validation is performed by the `## Quality Check` section at end of these templates:
- `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md` (master index)
- `{{IDE_CONFIG_DIR}}doc-templates/use-cases/_domain-skeleton.md` (per-domain file)

Read and self-verify every item in both before declaring the document set complete.

---

## Error Handling

- **PRD missing**: stop. Direct user to complete PRD first.
- **UC with <2 context variations**: re-do Step 0.2 Context Storming for that UC.
- **Reaction not traceable to catalog**: either extend `_actions-catalog.md` (with explicit justification in §Catalog Extension Log) or rewrite the reaction to match an existing §X.Y.
- **Domain file §A.2 OUT boundary missing**: re-do §A.2 — every domain must declare what it hands off.
- **Domain file §F Cross-References empty**: re-do §F — handoffs are mandatory.
- **UC references WF-XXX**: STOP. UC must not reference WF-XXX. Remove WF reference; UC owns Goal Flow only.
- **UC contains Content Zones / layout / screen archetype as binding decision**: STOP. Replace with goal-language descriptions; defer to Experience Model + Wireframes.
- **UC allocates EI-XXX**: STOP. EI-XXX is allocated by Experience Model (Step 4), not UC.
- **UC chooses design token/preset**: STOP. Design token selection happens at UI Design (Step 8).
- **Tempted to write a single Use_Cases.md**: STOP. Always write the split format from the start — master index + N domain files. Never produce a monolithic intermediate.
- **Quality gate failure**: revise, re-run gate.

---

## Output Contract

- File set: `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` (master index, ≤200 lines) + `{{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/0N-*.md` (one per PRD feature group) + 2 reference files (`_actions-catalog.md`, `_domain-skeleton.md`)
- **Always create split format from the start** — never write a monolithic Use_Cases.md intermediate
- Master index: no detailed UC content, only meta + domain map + priorities + Goal Flow index
- Domain files: 6 sections A→F (v2), all populated, every reaction cited
- IDs: UC-XXX, AF-XXX.Y, AC-XXX.Y, GF-XXX (Goal Flow, v2 NEW), SF-XXX — sequential, globally unique, never renumbered
- **No WF-XXX IDs in UC output** (allocated later by Wireframes skill)
- **No VD-XXX IDs in UC output** (allocated later by UI Design skill)
- **No EI-XXX IDs in UC output** (allocated later by Experience Model skill)
- Stable ID format across all 9+ project docs
- Every reaction cites `_actions-catalog.md §X.Y` (auditable vocabulary)
- Experience Implications observations per UC are passed to Experience Model (non-binding observations, NOT mental model / screen / attention hints)
