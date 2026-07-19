---
name: project-docs-uc
description: Generate the split Use Cases document set (master index + per-domain files). Use when defining user interactions, writing user stories, mapping UCs to screens, decomposing user actions with reactions (alert/toast/haptic/dialog/confirm). Reads PRD feature groups and writes one file per feature group.
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md` — master index template (read first)
2. `{{IDE_CONFIG_DIR}}doc-templates/use-cases/_actions-catalog.md` — canonical reactions vocabulary
3. `{{IDE_CONFIG_DIR}}doc-templates/use-cases/_domain-skeleton.md` — 7-section domain file skeleton
4. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle (dir setup, file safety, user confirmation)
5. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract
6. `{{IDE_CONFIG_DIR}}skills/project-docs-quality-gates/SKILL.md` — Quality gate skill
7. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` — PRD (REQUIRED; stop if missing)
8. `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md` — Overview (REQUIRED; provides personas, scope)

## Non-Negotiable Rules

- **Execute Step 0 first.** Creative Decomposition is mandatory. Skip it and the output will be flat and generic.
- **Feature explosion minimum.** Each PRD feature must explode into ≥3 UC candidates. No exceptions.
- **Read PRD first.** No UC creation without PRD context.
- **Slug rule.** Domain file = `use-cases/0N-[slug].md` where slug is the PRD feature-group name lowercased + hyphenated (`Authentication & Account` → `01-auth-account.md`).
- **Reaction citation.** Every user-facing reaction in any UC must cite `_actions-catalog.md §X.Y`. Never invent a new pattern; extend the catalog explicitly if needed.
- **Domain isolation.** One domain file owns one feature group end-to-end (UCs + screens + flows + sub-flows + scenarios). Cross-domain content goes to `_screen-uc-coverage.md` matrices + each domain's §G Cross-Domain References.
- **No placeholders.** `[Feature]`, `[Description]`, TBD fail the quality gate.
- **Stable IDs.** UC-XXX, AF-XXX.Y, AC-XXX.Y, TF-XXX, SF-XXX — sequential, never renumbered.
- **Every MVP feature gets at least one UC.** Check against PRD scope.
- **EARS notation for ACs.** WHEN/IF/THEN wording, concrete and testable.
- **Every UC maps to at least one screen.** Orphan UCs fail quality gate.
- **Every screen covers at least one UC.** Orphan screens fail quality gate.
- **Every screen must have an Archetype.** Discovery / Action / Consumption / Management / Social.
- **Every screen must have 4 Action Layers.** Primary + Contextual + Discovery + Personal — even if some layers are empty, the thinking must be done.
- **Every screen must have ≥3 State Variations with Context.** First Visit + Returning + Error minimum.
- **Task flows reference specific WF-XXX and UC-XXX IDs.** No vague "user goes somewhere" language.
- **Dense/Medium screens must have sub-flows.** At least 1 sub-flow per screen with Interaction Density ≥ Medium.
- **WF-XXX IDs are binding contracts.** IDs assigned in §0.4 Screen Architecture Canvas are fixed. Wireframes.md MUST use these IDs verbatim — no renumbering, no skipping, no reuse across the whole project.
- **Cross-domain references are explicit.** Every domain file §G declares hands-off TO / hands-off FROM / shared screens.
- **File safety.** Write only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.

---

# Create Use Cases Document Set

## When to Use

- PRD and Project_Overview are approved
- Need to define user interactions before wireframes
- Need to map UCs to screens (the bridge to wireframe design)

## Objective

Generate the **split Use Cases document set** at `{{IDE_CONFIG_DIR}}specs/[project-name]/`:

```
Use_Cases.md                              # Master index (≤200 dòng)
use-cases/
├── _actions-catalog.md                   # Canonical reactions vocabulary (copied from template, never overwritten)
├── _screen-uc-coverage.md                # Cross-cutting matrices
├── _domain-skeleton.md                   # Reference (copied for traceability)
├── 01-[slug-from-prd-§2.1].md           # Per-feature-group domain file
├── 02-[slug-from-prd-§2.2].md
├── ...
```

Source of truth is `PRD.md`. Screen inventory comes from PRD §8.

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` exists and is approved
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md` exists and is approved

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

#### 0.4 Screen Architecture Canvas

Sketch the full screen hierarchy. Assign WF-XXX IDs.

**Rules:**
- 3-5 tab-level sections (from PRD's main feature groups)
- Modals, sheets, alerts are FIRST-CLASS screens with their own WF-XXX IDs
- Max depth: 3 levels (Tab → Section → Detail)
- Mandatory system screens: WF-001 Splash, WF-002 Onboarding, WF-003 IAP/Paywall

**Minimum screen count by project size:**
- Small (<5 features): ≥12 screens
- Medium (5-10 features): ≥25 screens
- Large (10+ features): ≥40 screens

WF-XXX IDs assigned here are **contractually binding** for Wireframes.md.

### Step 1: Read Context

Read `PRD.md` and `Project_Overview.md`. Extract:

- **Persona count** — drives persona-based scenarios
- **Feature groups** (from PRD §5) — drives domain file count
- **MVP scope** — drives Must-Have vs Should-Have vs Nice-to-Have
- **Screen Inventory (PRD §8)** — drives §3 mapping and §4 screen-context

If PRD.md does not exist, **stop and report the gap**. Never fabricate context.

### Step 2: Create Directory Structure

Create the split directory:

```bash
mkdir -p {{IDE_CONFIG_DIR}}specs/[project-name]/use-cases
```

### Step 3: Seed Canonical Files

Copy the three reference files from the template (idempotent — skip if already exists):

```bash
# Copy reactions catalog (do not overwrite — PMs may have extended it)
cp -n {{IDE_CONFIG_DIR}}doc-templates/use-cases/_actions-catalog.md \
      {{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/_actions-catalog.md

# Copy reference skeleton (always copy — read-only reference for the agent)
cp {{IDE_CONFIG_DIR}}doc-templates/use-cases/_domain-skeleton.md \
   {{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/_domain-skeleton.md

# Copy screen-UC coverage skeleton (will be filled after domain files)
cp {{IDE_CONFIG_DIR}}doc-templates/use-cases/_screen-uc-coverage.md \
   {{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/_screen-uc-coverage.md
```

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

#### 4.2 Generate the file using the 7-section skeleton

Read `use-cases/_domain-skeleton.md` for the canonical structure. Every domain file MUST contain:

| Section | Required content |
|---------|------------------|
| **A. Domain Overview** | What / Scope IN / Scope OUT (handoff to which file) / Primary actors / Entry+Exit summary |
| **B. Use Cases** | Each UC: As-a/I-want/So-that + Priority/Complexity + Preconditions + Main Flow table (7 cols, reaction cites) + Alternative Flows (each as subsection, cites catalog) + Acceptance Criteria (EARS) + State Variations + Wireframe Implications |
| **C. Screen-Context Use Cases** | One subsection per screen owned: Archetype + Density + Source UCs + User Intent + Primary Action + 3 layers secondary + Content Zones A-D + Entry/Exit + State Variations table |
| **D. Task Flows** | TF-XXX tables with recovery paths + alternative paths |
| **E. Sub-Flows & Micro-Interactions** | SF-XXX tables for every Medium/Dense screen; cite §3 haptic + §4 visual + §5 recovery |
| **F. Scenarios** | Happy path (per UC) + Edge cases (per AF) + Persona-based |
| **G. Cross-Domain References** | Hands off TO / Hands off FROM / Shared screens |

#### 4.3 Reaction citation format

Every reaction in Main Flow / Alternative Flows / Sub-Flows MUST cite the catalog:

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

#### 4.5 Cross-domain references (mandatory)

In every domain file §G:

```markdown
## G. Cross-Domain References

### G.1 Hands off TO (this domain → other)
- After UC-XXX completes → user lands on `use-cases/02-[slug].md` (UC-YYY)

### G.2 Hands off FROM (other → this domain)
- After `use-cases/01-[slug].md` UC-XXX → user enters this domain's UC-XXX

### G.3 Shared screens
- WF-XXX [name] — also referenced by `use-cases/02-[slug].md`
```

### Step 5: Aggregate Cross-Cutting Matrices

After all domain files exist, fill `_screen-uc-coverage.md`:

#### §1 UC → Screen Matrix
For each UC across all domain files, one row.

#### §2 Screen → UC Coverage
For each WF-XXX screen across all domain files, one row. Verify no orphan screens.

#### §3 Screen-Intent Summary
For each screen, fill Archetype + Density + User Intent + Primary Action + Key UCs.

#### §4 Use Case Priorities
Aggregate from each domain file's UC Priority fields into Must-Have / Should-Have / Nice-to-Have tables, preserving UC ID + Domain File reference.

### Step 6: Rewrite Use_Cases.md as Master Index

Overwrite `Use_Cases.md` with the template content, filling:

- §1 Project Meta (from PRD + auto-count of UCs / screens / domains)
- §3 Domain Map (auto-fill from `use-cases/0N-*.md` filenames)
- §2 Creative Decomposition Summary (compact view, summary tables)
- §5 Quality Gates status (initial state: all unchecked)

Do NOT copy detailed UC content here — it lives in domain files.

### Step 7: Quality Gate and Confirmation

1. **Run validator (deterministic)**:
   ```bash
   python3 scripts/validate_project_docs.py all {{IDE_CONFIG_DIR}}specs/[project-name] [--size small|medium|large]
   python3 scripts/validate_project_docs.py check catalog-discipline --doc-set uc {{IDE_CONFIG_DIR}}specs/[project-name]
   ```
   Hard fail on any critical fail. Major fails warn.
2. Invoke `project-docs-quality-gates` with gate `gate-uc`
3. Fix any issues raised (deterministic + LLM-judged)
4. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Quality Gates

| Gate | Skill | Pass Criteria |
|------|-------|---------------|
| `gate-uc` | `project-docs-quality-gates` | Master index exists + every domain file has §A→§G + every reaction cites catalog §X.Y + every UC maps to ≥1 screen + every screen covers ≥1 UC + WF-XXX IDs globally unique + total UCs ≥ 3 × PRD features |

**Specific checks the agent must run before declaring complete:**

- [ ] `Use_Cases.md` is ≤200 lines (master index, not a dump)
- [ ] `use-cases/_actions-catalog.md` exists and unchanged from template (or PM-extended)
- [ ] `use-cases/_screen-uc-coverage.md` matrices populated, no empty rows
- [ ] Every `use-cases/0N-*.md` has sections A, B, C, D, E, F, G all populated
- [ ] Every §B UC's Main Flow table has at least one reaction citing §X.Y
- [ ] Every §B Alternative Flow subsection cites ≥1 reaction from catalog
- [ ] Every §E Sub-Flow has Component + Haptic (§3) + Visual (§4) + Recovery (§5) cites
- [ ] No domain file contains invented reaction patterns (would fail the §X.Y citation gate)
- [ ] Every domain file §A.2 declares IN and OUT scope
- [ ] Every domain file §G declares all 3 sub-sections (TO / FROM / shared)
- [ ] Total UC count across all domain files ≥ 3 × PRD feature count
- [ ] Every High-priority UC has ≥1 TF-XXX in its domain file
- [ ] Every Medium/Dense screen has ≥1 SF-XXX in its domain file

---

## Error Handling

- **PRD missing**: stop. Direct user to complete PRD first.
- **Below minimum screen count (12/25/40)**: re-do Step 0.1 Feature Explosion.
- **UC with <2 context variations**: re-do Step 0.2 Context Storming for that UC.
- **Screen with missing archetype or action layers**: re-do §C for that screen.
- **Reaction not traceable to catalog**: either extend `_actions-catalog.md` (with explicit justification in §Catalog Extension Log) or rewrite the reaction to match an existing §X.Y.
- **Domain file §A.2 OUT boundary missing**: re-do §A.2 — every domain must declare what it hands off.
- **Domain file §G Cross-References empty**: re-do §G — handoffs are mandatory.
- **WF-XXX ID reused across domain files**: STOP. WF IDs are globally unique. Renumber the conflicting screen.
- **Tempted to write a single Use_Cases.md**: STOP. Always write the split format from the start — master index + N domain files. Never produce a monolithic intermediate.
- **Quality gate failure**: revise, re-run gate.

---

## Output Contract

- File set: `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` (master index, ≤200 lines) + `{{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/0N-*.md` (one per PRD feature group) + 2 cross-cutting files
- **Always create split format from the start** — never write a monolithic Use_Cases.md intermediate
- Master index: no detailed UC content, only meta + domain map + reading order
- Domain files: 7 sections A→G, all populated, every reaction cited
- IDs: UC-XXX, AF-XXX.Y, AC-XXX.Y, WF-XXX, TF-XXX, SF-XXX (sequential, globally unique, never renumbered)
- Min screens: 12 (small), 25 (medium), 40 (large)
- Stable ID format across all 7+ project docs
- Every reaction cites `_actions-catalog.md §X.Y` (auditable vocabulary)