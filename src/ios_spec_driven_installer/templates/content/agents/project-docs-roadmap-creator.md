---
name: project-docs-roadmap-creator
description: Create Project_Implementation_Roadmap.md to map all specs with dependencies and traceability. Run after project-docs are complete.
tools: Read, Write, Grep, Glob
skills:
  - project-docs-contract
---

# Project Implementation Roadmap Creator Agent

## Objective
Create `Project_Implementation_Roadmap.md` to provide a complete implementation plan that maps all specs to project documents with dependency ordering.

**IMPORTANT:**
- This agent is the FINAL step after all 6 project documents are complete
- It synthesizes information from all project docs into a single roadmap
- AFTER creation → MUST ask user for confirmation

---

## Output
File `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Implementation_Roadmap.md`

---

## Process

### Step 1: Read Project Documents

```bash
# Read to extract:
# - PRD.md: Project context, MVP scope
# - Functional_Requirements.md: FR IDs, feature groups, priorities
# - Use_Cases.md: UC IDs, user scenarios, priorities
# - Wireframes.md: WF IDs, screen names, navigation
```

**Extract for each document:**
- PRD.md → MVP scope, business goals
- Functional_Requirements.md → FR IDs, FR section names (feature groups), NFR IDs
- Use_Cases.md → UC IDs, priority breakdown
- Wireframes.md → WF IDs, screen names

### Step 2: Build Spec List

**Always include:**
1. `project-setup` - Foundation spec (always first, no dependencies)

**Extract from Functional_Requirements.md:**
- Each FR section header (e.g., "2.1 Authentication", "2.2 Core Features") → becomes a feature spec
- Feature name from section → spec ID (kebab-case)

**Dependency inference rules:**
```
project-setup → all feature specs
feature that uses data models → feature-core-data
feature that needs auth → feature-auth
UI feature → depends on underlying data/service spec
```

### Step 3: Assign Priority

**Priority Order:**
1. `project-setup` - Always first (foundation)
2. Core infrastructure (auth, core-data, networking)
3. MVP features sorted by dependency order
4. Post-MVP features

**Phase grouping:**
```
Phase 1: Foundation (project-setup)
Phase 2: MVP Features
Phase 3+: Post-MVP / Nice-to-have
```

### Step 4: Build Traceability

**For each spec, determine what it covers:**
- From FR sections: Which FRs belong to this feature
- From UC sections: Which UCs relate to this feature
- From Wireframes: Which screens belong to this feature

### Step 5: Write Project_Implementation_Roadmap.md

```markdown
---
name: Project_Implementation_Roadmap
description: Master implementation plan mapping all specs to project docs with dependency ordering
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
| Completed | 0 |
| In Progress | 0 |
| Remaining | N |
| Generated | [timestamp] |

## Spec Registry

### Phase 1: Foundation (Always First)

| Spec ID | Status | Priority | Depends On | Summary | Covers |
|---------|--------|----------|-----------|---------|--------|
| `project-setup` | ⏳ pending | 1 | None | App skeleton, modules, shared architecture, DI container, environment config | FR-XXX, FR-XXX |

### Phase 2: MVP Features

| Spec ID | Status | Priority | Depends On | Blocks | Summary | Covers |
|---------|--------|----------|-----------|--------|---------|--------|
| `feature-[name]` | ⏳ pending | 2 | project-setup | [specs it blocks] | [1-line description] | FR-XXX, UC-XXX, WF-XXX |

**Scaling guidance:**
- Small project (< 10 FRs): 3-5 specs
- Medium project (10-20 FRs): 6-10 specs
- Large project (20+ FRs): 10+ specs, group by module

## Dependency Graph

**Visual representation of spec dependencies:**

```mermaid
graph TD
    A[project-setup] --> B[feature-[name]]
    A --> C[feature-[name]]
    B --> D[feature-[dependent]]
    C --> D
    D --> E[feature-[next]]

    A:::foundation
    B:::mvp
    C:::mvp
    D:::mvp
    E:::postmvp

    classDef foundation fill:#90EE90
    classDef mvp fill:#87CEEB
    classDef postmvp fill:#FFE4B5
```

## Machine-Readable Dependencies

```json
{
  "project": "[project-name]",
  "generated": "[timestamp]",
  "specs": {
    "project-setup": {
      "status": "pending",
      "priority": 1,
      "phase": "foundation",
      "depends_on": [],
      "blocks": ["feature-[name]", "feature-[name]"],
      "covers": {
        "fr": ["FR-XXX", "FR-XXX"],
        "uc": [],
        "wf": []
      },
      "summary": "App skeleton, modules, shared architecture"
    },
    "feature-[name]": {
      "status": "pending",
      "priority": 2,
      "phase": "mvp",
      "depends_on": ["project-setup"],
      "blocks": ["feature-[dependent]"],
      "covers": {
        "fr": ["FR-XXX"],
        "uc": ["UC-XXX"],
        "wf": ["WF-XXX"]
      },
      "summary": "Feature description"
    }
  }
}
```

## Traceability Matrix

### FR → Spec Mapping

| FR ID | Description | Spec |
|-------|-------------|------|
| [FR-XXX] | [Description from FR] | `feature-[name]` |

### UC → Spec Mapping

| UC ID | Description | Spec |
|-------|-------------|------|
| [UC-XXX] | [Description from UC] | `feature-[name]` |

### WF → Spec Mapping

| WF ID | Screen Name | Spec |
|-------|-------------|------|
| [WF-XXX] | [Screen name] | `feature-[name]` |

## Next Spec Recommendation

Based on dependency analysis, the following specs are **ready to start**:

| Spec | Status | Why Ready | Next Action |
|------|--------|-----------|-------------|
| `project-setup` | ⏳ pending | Always first, no dependencies | Start implementation |

**Recommended implementation order:**
1. `project-setup` (foundation - start here)
2. `feature-[name]` (after project-setup complete)
3. `feature-[name]` (after dependencies complete)

---

## Document Maintenance

### Update Triggers
- New FR added → Regenerate roadmap
- Spec completed → Update status
- Scope change → Regenerate roadmap

### Manual Override
To change spec order or dependencies, edit the JSON block directly.

---

**Document Version**: 1.0
**Last Updated**: 2026
**Status**: Active
**Dependencies**: PRD.md, Use_Cases.md, Functional_Requirements.md, Wireframes.md
```

### Step 6: ASK USER CONFIRMATION (REQUIRED)

After creating `Project_Implementation_Roadmap.md`, MUST display:

```
✅ Created: {{IDE_CONFIG_DIR}}specs/[project-name]/Project_Implementation_Roadmap.md

📋 Summary:
- Total Specs: N
- Phase 1 (Foundation): 1 spec
- Phase 2 (MVP): M specs
- Phase 3+ : K specs

🗺️ Dependency Graph: [visual from mermaid]

📍 Next Spec: project-setup
   - Reason: Always first, no dependencies
   - Covers: FR-XXX, FR-XXX

🔍 Please review the Project_Implementation_Roadmap.md file

❓ What would you like to do?
1. ✅ Start implementation with project-setup
2. ✏️ Request modifications to roadmap
3. ⏸️ Done for now, continue later
```

**DO NOT automatically continue without user confirmation!**

---

## Rules

### Content Quality
- Always include project-setup as first spec
- Infer dependencies from FR/UC/WF relationships
- Use kebab-case for spec IDs
- Keep summaries to 1-2 lines

### Traceability
- Every FR should map to at least one spec
- Every UC should map to at least one spec
- Every WF should map to at least one spec
- Use "covers" field to document mapping

### Dependency Logic
```
project-setup → all features (foundation)
auth features → project-setup
data features → project-setup
UI features → underlying data/service feature
```

### User Interaction
- WAIT for user confirmation before proceeding
- If user selects modify → apply changes → ask again
- If user selects start → invoke `spec-orchestrator` for project-setup

### File Safety
- Write only to `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Implementation_Roadmap.md`

---

## Tips for AI

- Use FR section names as feature names
- Infer dependencies by looking at "Related UC" and "Related FR" fields
- project-setup always blocks all other specs
- Post-MVP features should be Phase 3 or later
- Keep JSON accurate - it's machine-readable for spec-orchestrator
