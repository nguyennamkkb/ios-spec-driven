# [App Name] - Project Implementation Roadmap

**Version**: 1.0  
**Date**: [Current Date]  
**Author**: AI Research Agent

---

## Overview

| Property | Value |
|----------|-------|
| Project | [project-name] |
| Total Specs | [N] |
| Total Phases | [M] |
| Target Duration | [estimate] |
| Generated | [timestamp] |

## Project Structure

### Directories
```
[App/]
[Core/]
[Features/]
  [Feature-A/]
  [Feature-B/]
```

### Files
| Path | Type |
|------|------|
| [App/main.swift] | [entry] |

## Phase Timeline

| Phase | Specs | Duration | Entry Criteria | Deliverables | Exit Criteria |
|-------|-------|---------|----------------|--------------|--------------|
| Phase 1: Project Structure | project-structure | [days] | [criteria] | [deliverables] | [exit criteria] |
| Phase 2: Shared Foundations | shared-foundations | [days] | [criteria] | [deliverables] | [exit criteria] |
| Phase 3: [Feature A] | feature-[a] | [days] | [criteria] | [deliverables] | [exit criteria] |
| Phase 4: [Feature B] | feature-[b] | [days] | [criteria] | [deliverables] | [exit criteria] |
| ... | ... | ... | ... | ... | ... |

## Feature→Screen Mapping

| Feature Spec | Screens (WF) | Archetype | Source UC Section |
|-------------|--------------|-----------|-------------------|
| feature-[a] | WF-XXX ([Name]), WF-XXX ([Name]) | [archetype] | [UC section] |
| feature-[b] | WF-XXX ([Name]), WF-XXX ([Name]) | [archetype] | [UC section] |

## Spec Registry

### Phase 1: Project Structure

| Spec ID | Status | Priority | Depends On | Summary | Screens (WF) | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|--------------|---------------|---------------------------|---------------------|
| `project-structure` | [status] | [N] | None | [summary] | N/A | [files] | [classes] | N/A |

### Phase 2: Shared Foundations

| Spec ID | Status | Priority | Depends On | Summary | Screens (WF) | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|--------------|---------------|---------------------------|---------------------|
| `shared-foundations` | [status] | [N] | project-structure | [summary] | N/A | [files] | [classes] | N/A |

### Phase [N]: [Feature A]

| Spec ID | Status | Priority | Depends On | Summary | Screens (WF) | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|--------------|---------------|---------------------------|---------------------|
| `feature-[a]` | [status] | [N] | project-structure, shared-foundations | [summary] | WF-XXX ([Name]), WF-XXX ([Name]) | [model.swift], [service.swift], [viewmodel.swift], [views/*.swift] | [classes] | FR-XXX–FR-XXX, UC-XXX, WF-XXX |

### Phase [N+1]: [Feature B]

| Spec ID | Status | Priority | Depends On | Summary | Screens (WF) | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|--------------|---------------|---------------------------|---------------------|
| `feature-[b]` | [status] | [N] | project-structure, shared-foundations, feature-[a] | [summary] | WF-XXX ([Name]), WF-XXX ([Name]) | [model.swift], [service.swift], [viewmodel.swift], [views/*.swift] | [classes] | FR-XXX–FR-XXX, UC-XXX, WF-XXX |

## File Breakdown

### Phase 1: Project Structure

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| [file] | [type] | [classes] | N/A |

### Phase 2: Shared Foundations

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| [file] | [type] | [classes] | N/A |

### Phase [N]: [Feature A]

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| [model.swift] | model | [struct] | FR-XXX, UC-XXX |
| [service.swift] | service | [class], [method] | FR-XXX |
| [viewmodel.swift] | viewmodel | [class] | FR-XXX |
| [view.swift] | view | [View], [Component] | FR-XXX, UC-XXX, WF-XXX |
| [view2.swift] | view | [View], [Component] | FR-XXX, UC-XXX, WF-XXX |

## Screen→File Breakdown

### Phase [N]: [Feature A] (WF-XXX: [Name], WF-XXX: [Name])

| Screen (WF) | File Path | Key Functions / Components | Covers |
|-------------|-----------|---------------------------|--------|
| WF-XXX | [view.swift] | [View], [Component] | FR-XXX |
| WF-XXX | [viewmodel.swift] | [ViewModel] | FR-XXX |
| WF-XXX | [view2.swift] | [View2] | FR-XXX |

## Machine-Readable Dependencies

```json
{
  "project": "[project-name]",
  "generated": "[timestamp]",
  "phases": [
    {
      "phase": 1,
      "name": "project-structure",
      "duration_days": [N],
      "specs": ["project-structure"]
    },
    {
      "phase": 2,
      "name": "shared-foundations",
      "duration_days": [N],
      "specs": ["shared-foundations"]
    },
    {
      "phase": 3,
      "name": "feature-[a]",
      "duration_days": [N],
      "specs": ["feature-[a]"]
    }
  ],
  "specs": {
    "project-structure": {
      "status": "pending",
      "priority": 1,
      "phase": 1,
      "depends_on": [],
      "blocks": ["shared-foundations", "feature-[a]"],
      "covers": {"fr": [], "uc": [], "wf": []},
      "files": [
        {"path": "[file]", "functions": ["[class]"], "covers": {"fr": [], "uc": []}}
      ],
      "summary": "[summary]",
      "screens": []
    },
    "feature-[a]": {
      "status": "pending",
      "priority": [N],
      "phase": 3,
      "depends_on": ["project-structure", "shared-foundations"],
      "blocks": ["feature-[b]"],
      "covers": {"fr": ["FR-XXX"], "uc": ["UC-XXX"], "wf": ["WF-XXX"]},
      "files": [
        {"path": "[model.swift]", "functions": ["[Model]"], "covers": {"fr": ["FR-XXX"], "uc": ["UC-XXX"]}},
        {"path": "[service.swift]", "functions": ["[Service]"], "covers": {"fr": ["FR-XXX"]}},
        {"path": "[view.swift]", "functions": ["[View]", "[Component]"], "covers": {"fr": ["FR-XXX"], "uc": ["UC-XXX"], "wf": ["WF-XXX"]}}
      ],
      "summary": "[summary]",
      "screens": ["WF-XXX", "WF-XXX"]
    }
  }
}
```

## Dependency Graph

```mermaid
graph LR
    A[project-structure] --> B[shared-foundations]
    B --> C[feature-[a]]
    C --> D[feature-[b]]
    D --> E[...]
```

## Traceability Matrix

### FR → Spec → File Mapping

| FR ID | Description | Phase | Spec | File |
|-------|-------------|-------|------|------|
| FR-XXX | [description] | [N] | `feature-[a]` | [file] |
| FR-XXX | [description] | [N] | `feature-[a]` | [file] |
| FR-XXX | [description] | [N+1] | `feature-[b]` | [file] |

### UC → Spec → Screen Mapping

| UC ID | Description | Phase | Spec | Screen (WF) | File |
|-------|-------------|-------|------|-------------|------|
| UC-XXX | [description] | [N] | `feature-[a]` | WF-XXX ([Name]) | [file] |
| UC-XXX | [description] | [N+1] | `feature-[b]` | WF-XXX ([Name]) | [file] |

### WF → Spec → Component Mapping

| WF ID | Screen Name | Archetype | Phase | Spec | Components |
|-------|-------------|-----------|-------|------|------------|
| WF-XXX | [Name] | [archetype] | [N] | `feature-[a]` | [components] |
| WF-XXX | [Name] | [archetype] | [N] | `feature-[a]` | [components] |
| WF-XXX | [Name] | [archetype] | [N+1] | `feature-[b]` | [components] |

## GAP Analysis

| Type | ID | Description | Reason | Action |
|------|----|-------------|--------|--------|
| [type] | [ID] | [description] | [reason] | [action] |

## Next Spec Recommendation

| Phase | Spec | Status | Why Ready | Duration |
|-------|------|--------|-----------|----------|
| [N] | [spec] | [status] | [reason] | [days] |
| [N] | [spec] | [status] | [reason] | [days] |
| [N] | [spec] | [status] | [reason] | [days] |

**Recommended implementation order:**
1. [first spec]
2. [next spec]
3. [continue...]

---

**Document Version**: 2.1
**Last Updated**: [timestamp]
**Status**: Active
**Dependencies**: PRD.md, Use_Cases.md, Functional_Requirements.md, Wireframes.md
