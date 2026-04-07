---
name: project-docs-roadmap-creator
description: Create Project_Implementation_Roadmap.md to map all specs with dependencies and traceability. Run after project-docs are complete.
tools: Read, Write, Grep, Glob
skills:
  - project-docs-contract
---

# Project Implementation Roadmap Creator Agent

## Objective

Create `Project_Implementation_Roadmap.md` that maps ALL specs to project documents with dependency ordering. Generate **small, achievable phases** that deliver results incrementally.

**IMPORTANT:**
- This agent is the FINAL step after all 6 project documents are complete
- It synthesizes information from all project docs into a single roadmap
- Phase scope must be small enough to complete in 1-3 days max
- Minimum 10 phases required for proper incremental delivery
- AFTER creation → MUST ask user for confirmation

---

## Output

File `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Implementation_Roadmap.md`

---

## Core Principles

### 1. project-setup = Structure ONLY (No Code)

**project-setup MUST only create:**
- Xcode project/solution structure (.xcodeproj, .xcworkspace)
- Directory hierarchy (App/, Features/, Shared/, Resources/, etc.)
- Empty placeholder files for modules/services/components
- Package.swift or Podfile/Podfile.lock structure
- Scheme configurations
- Gitignore, .gitattributes
- Entitlements files (empty)
- Info.plist stubs

**project-setup MUST NOT include:**
- Any actual model code
- Any service implementations
- Any UI code
- Any business logic

**Rationale:** Project structure is the only true "foundation" that all other features depend on. Code implementation belongs in feature specs.

### 2. Sub-Spec Splitting Rule

**If an FR section has MORE than 5 requirements, split into multiple specs.**

```
Bad:   feature-auth (20 requirements)  ← 1 oversized spec
Good:  feature-auth-models (3 reqs)
       feature-auth-login-ui (4 reqs)
       feature-auth-login-api (3 reqs)
       feature-auth-mfa (5 reqs)
       feature-auth-logout (2 reqs)
```

**Splitting criteria by type:**
| Type | Split threshold | Sub-spec naming pattern |
|------|-----------------|------------------------|
| Models/Entities | >3 per FR | `feature-{name}-models` |
| UI/Screens | >2 per FR | `feature-{name}-{screen}` |
| API/Network | >3 per FR | `feature-{name}-api` |
| Services/Business Logic | >4 per FR | `feature-{name}-service` |

### 3. Minimum 10 Phases

**Target phase count:**
| Project Size | FR Count | Min Phases | Target Spec Count |
|--------------|----------|------------|-------------------|
| Small | <10 | 8-10 | 8-15 |
| Medium | 10-20 | 10-15 | 15-25 |
| Large | 20+ | 15-20+ | 25-40+ |

**Phase naming convention:**
```
Phase 1:  project-structure
Phase 2:  shared-foundations
Phase 3:  {first-high-priority-feature}
Phase 4:  {second-high-priority-feature}
...
Phase N:  {remaining features}
```

**Phase scope rule:** Each phase should complete in 1-3 days max.

---

## Process

### Step 1: Read Project Documents

```bash
# Read to extract:
# - PRD.md: MVP scope, business goals
# - Functional_Requirements.md: FR IDs, requirement counts per section
# - Use_Cases.md: UC IDs, priority breakdown
# - Wireframes.md: WF IDs, screen counts
```

**Extract for each FR section:**
- FR ID and section name
- Count of requirements in section
- Whether split is needed (>5 = split)
- Suggested sub-spec names if split

### Step 2: Build Spec List with Splitting

**Always start with:**
1. `project-structure` - directory and file creation ONLY

**Then extract from Functional_Requirements.md:**

For each FR section header (e.g., "2.1 Authentication"):
1. Count requirements in section
2. If count <= 5 → create single spec `feature-{name}`
3. If count > 5 → split into sub-specs using type-based splitting

**Sub-spec naming:**
```
feature-auth
├── feature-auth-models      # data models, entities
├── feature-auth-login-ui    # login screen + logic
├── feature-auth-login-api   # API layer
└── feature-auth-mfa        # MFA feature
```

### Step 3: Apply Dependency Analysis

**Dependency rules (in order of specificity):**

1. **Structure dependency:** `project-structure` blocks ALL specs
2. **Module dependency:** If feature-A uses data models from feature-B → feature-A depends on feature-B-models
3. **API dependency:** UI specs depend on their corresponding -api spec
4. **Shared dependency:** Any spec using shared services depends on `shared-foundations`
5. **UI dependency:** UI specs depend on their corresponding -models or -api spec
6. **Cross-feature dependency:** Explicit "Related FR" or "Related UC" fields in FR doc

**Build adjacency list:**
```python
dependencies = {
    "project-structure": [],
    "shared-foundations": ["project-structure"],
    "feature-auth-models": ["project-structure", "shared-foundations"],
    "feature-auth-api": ["project-structure", "shared-foundations", "feature-auth-models"],
    "feature-auth-login-ui": ["project-structure", "shared-foundations", "feature-auth-models", "feature-auth-api"],
    "feature-auth": ["project-structure", "shared-foundations", "feature-auth-models", "feature-auth-api"],
    # ... continue for all specs
}
```

### Step 4: Topological Sort for Ordering

**Algorithm:**

```python
def topological_sort(specs, dependencies):
    # 1. Calculate in-degree for each spec
    in_degree = {spec: 0 for spec in specs}
    for spec, deps in dependencies.items():
        for dep in deps:
            in_degree[spec] += 1
    
    # 2. Start with specs that have no dependencies
    queue = [spec for spec in specs if in_degree[spec] == 0]
    result = []
    
    while queue:
        # Sort queue by phase priority (project-structure first, then alphabetically)
        queue.sort(key=lambda s: (0 if s == "project-structure" else 1, s))
        current = queue.pop(0)
        result.append(current)
        
        # Reduce in-degree for dependents
        for spec, deps in dependencies.items():
            if current in deps:
                in_degree[spec] -= 1
                if in_degree[spec] == 0:
                    queue.append(spec)
    
    return result
```

**Group into phases:**
- Assign phase numbers based on "distance" from project-structure
- Phase 1: project-structure
- Phase 2: shared-foundations (and other 0-dependency specs)
- Phase 3+: remaining specs sorted by dependency depth

### Step 5: Assign Phase Numbers

**Phase assignment rules:**

1. `project-structure` = Phase 1 (always)
2. `shared-foundations` = Phase 2 (if exists)
3. Other specs with same dependency depth = same phase (max 3 specs per phase)
4. If >3 specs at same depth → split into multiple phases

**Phase scope constraint:** Maximum 3 specs per phase for manageability.

### Step 6: Write Project_Implementation_Roadmap.md

```markdown
---
name: Project_Implementation_Roadmap
description: Master implementation plan with incremental phases for fast delivery
auto_generated: true
last_updated: 2026
project: [project-name]
---

# Project Implementation Roadmap

## Overview

| Property | Value |
|----------|-------|
| Project | [project-name] |
| Total Specs | N |
| Total Phases | M |
| Target Duration | [estimate] |
| Generated | [timestamp] |

## Phase Timeline

| Phase | Specs | Duration | Completion Criteria |
|-------|-------|---------|---------------------|
| Phase 1: project-structure | project-structure | 1 day | All directories and files created, Xcode project opens |
| Phase 2: shared-foundations | shared-foundations | 2 days | Empty shell modules exist, project builds |
| Phase 3: feature-[A] | feature-A-models, feature-A-api | 2-3 days | Models and API layer complete, tests pass |
| Phase 4: feature-[B] | feature-B-ui, feature-B-service | 2-3 days | UI and business logic complete |
| ... | ... | ... | ... |

## Spec Registry

### Phase 1: Project Structure

| Spec ID | Status | Priority | Depends On | Summary | Covers |
|---------|--------|----------|-----------|---------|--------|
| `project-structure` | ⏳ pending | 1 | None | Xcode project, directories, empty files | N/A |

### Phase 2: Shared Foundations

| Spec ID | Status | Priority | Depends On | Summary | Covers |
|---------|--------|----------|-----------|---------|--------|
| `shared-foundations` | ⏳ pending | 2 | project-structure | Empty module shells, shared utilities | FR-X.X |

### Phase 3: [Feature A] Models & API

| Spec ID | Status | Priority | Depends On | Summary | Covers |
|---------|--------|----------|-----------|---------|--------|
| `feature-a-models` | ⏳ pending | 3 | project-structure, shared-foundations | Data models and entities | FR-2.1.1, FR-2.1.2 |
| `feature-a-api` | ⏳ pending | 3 | project-structure, shared-foundations, feature-a-models | API layer and network | FR-2.1.3, FR-2.1.4 |

### Phase 4: [Feature A] UI

| Spec ID | Status | Priority | Depends On | Summary | Covers |
|---------|--------|----------|-----------|---------|--------|
| `feature-a-login-ui` | ⏳ pending | 4 | project-structure, shared-foundations, feature-a-models, feature-a-api | Login screen and bindings | FR-2.1.5 |

### Phase 5: [Feature B]

...

## Machine-Readable Dependencies

```json
{
  "project": "[project-name]",
  "generated": "[timestamp]",
  "phases": [
    {
      "phase": 1,
      "name": "project-structure",
      "duration_days": 1,
      "specs": ["project-structure"]
    },
    {
      "phase": 2,
      "name": "shared-foundations",
      "duration_days": 2,
      "specs": ["shared-foundations"]
    },
    {
      "phase": 3,
      "name": "feature-a-data",
      "duration_days": 2,
      "specs": ["feature-a-models", "feature-a-api"]
    }
  ],
  "specs": {
    "project-structure": {
      "status": "pending",
      "priority": 1,
      "phase": 1,
      "depends_on": [],
      "blocks": ["shared-foundations", "feature-a-models", "feature-a-api"],
      "covers": {"fr": [], "uc": [], "wf": []},
      "summary": "Xcode project, directories, empty placeholder files"
    },
    "feature-a-models": {
      "status": "pending",
      "priority": 3,
      "phase": 3,
      "depends_on": ["project-structure", "shared-foundations"],
      "blocks": ["feature-a-login-ui"],
      "covers": {"fr": ["FR-2.1.1", "FR-2.1.2"], "uc": ["UC-1"], "wf": ["WF-1"]},
      "summary": "User and Session data models"
    }
  }
}
```

## Dependency Graph

```mermaid
graph LR
    A[project-structure] --> B[shared-foundations]
    B --> C[feature-a-models]
    C --> D[feature-a-api]
    D --> E[feature-a-login-ui]
    
    style A fill:#90EE90
    style B fill:#87CEEB
    style C fill:#87CEEB
    style D fill:#FFE4B5
    style E fill:#FFE4B5
```

## Traceability Matrix

### FR → Spec Mapping

| FR ID | Description | Phase | Spec |
|-------|-------------|-------|------|
| FR-2.1.1 | User login | 3 | `feature-a-models` |
| FR-2.1.2 | Session management | 3 | `feature-a-models` |
| FR-2.1.3 | Login API | 3 | `feature-a-api` |
| FR-2.1.4 | Logout API | 3 | `feature-a-api` |
| FR-2.1.5 | Login screen | 4 | `feature-a-login-ui` |

### UC → Spec Mapping

| UC ID | Description | Phase | Spec |
|-------|-------------|-------|------|
| UC-1 | User authenticates | 3 | `feature-a-models`, `feature-a-api` |
| UC-2 | User views profile | 4 | `feature-a-profile-ui` |

### WF → Spec Mapping

| WF ID | Screen Name | Phase | Spec |
|-------|-------------|-------|------|
| WF-1 | Login | 4 | `feature-a-login-ui` |
| WF-2 | Home | 5 | `feature-b-home-ui` |

## Next Spec Recommendation

Based on dependency analysis:

| Phase | Spec | Status | Why Ready | Duration |
|-------|------|--------|-----------|----------|
| 1 | `project-structure` | ⏳ pending | Always first, no dependencies | 1 day |
| 2 | `shared-foundations` | ⏳ pending | Blocks all other specs | 2 days |

**Recommended implementation order:**
1. `project-structure` (foundation - start here)
2. `shared-foundations` (after structure complete)
3. `feature-a-models` + `feature-a-api` (after foundations complete)
4. `feature-a-login-ui` (after models+api complete)
5. Continue by phase order...

---

## Document Maintenance

### Update Triggers
- New FR added → Regenerate roadmap
- Spec completed → Update status
- Scope change → Regenerate roadmap

### Manual Override
To change spec order or dependencies, edit the JSON block directly.

---

**Document Version**: 2.0
**Last Updated**: 2026
**Status**: Active
**Dependencies**: PRD.md, Use_Cases.md, Functional_Requirements.md, Wireframes.md
```

### Step 7: ASK USER CONFIRMATION (REQUIRED)

After creating `Project_Implementation_Roadmap.md`, MUST display:

```
✅ Created: {{IDE_CONFIG_DIR}}specs/[project-name]/Project_Implementation_Roadmap.md

📋 Summary:
- Total Specs: N
- Total Phases: M (minimum 10 target)
- Phase 1: project-structure (1 spec, ~1 day)
- Phase 2: shared-foundations (1 spec, ~2 days)
- Phase 3: feature-A data layer (2 specs, ~2-3 days)
- Phase 4: feature-A UI (1 spec, ~2 days)
- ...

🗺️ Dependency Graph: [visual from mermaid]

📍 Next Spec: project-structure
   - Duration: ~1 day
   - Deliverable: Xcode project opens successfully

🔍 Please review the Project_Implementation_Roadmap.md file

❓ What would you like to do?
1. ✅ Start implementation with project-structure
2. ✏️ Request modifications to roadmap
3. ⏸️ Done for now, continue later
```

**DO NOT automatically continue without user confirmation!**

---

## Rules

### project-setup Scope (CRITICAL)
- MUST create only directories, files, and Xcode project structure
- MUST NOT include any code implementation
- Empty placeholder files ARE allowed and encouraged
- Purpose: establish where code will live, not the code itself

### Sub-Spec Splitting (MANDATORY)
- If FR section has >5 requirements → MUST split
- Split by type: models, API, UI, service
- Each sub-spec should have 2-5 requirements
- Sub-specs must be independently testable

### Phase Scope
- Maximum 3 specs per phase
- Each phase should complete in 1-3 days
- Phase delivers visible progress (project builds, screen shows, etc.)

### Dependency Analysis
- Use actual FR/UC relationships from documents
- Parse "Related" fields in FR sections
- Infer dependencies from Wireframe screen relationships
- Do NOT assume specs exist that aren't defined

### Traceability
- Every FR must map to at least one spec
- Every UC must map to at least one spec
- Every WF must map to at least one spec
- Use "covers" field to document mapping

### Topological Sort
- Implement actual sorting algorithm (see Step 4)
- Do NOT rely on FR section order as proxy for dependencies
- Group by dependency depth, not alphabetically

### User Interaction
- WAIT for user confirmation before proceeding
- If user selects modify → apply changes → ask again
- If user selects start → invoke `spec-orchestrator` for project-structure first

### File Safety
- Write only to `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Implementation_Roadmap.md`

---

## Tips for AI

- project-setup is directories and empty files ONLY
- Split early and often - smaller specs are easier to complete
- Target 10+ phases for medium projects
- Each phase should have a clear "done" criteria
- Use dependency depth to assign phase numbers
- "Shared foundations" should be small - just module shells
- Keep phases small enough that you feel progress every 2-3 days
