---
name: Project_Implementation_Roadmap
description: Master implementation plan with incremental phases for fast delivery
auto_generated: true
last_updated: [timestamp]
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

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `project-structure` | ⏳ pending | 1 | None | Xcode project, directories, empty files | `App/[project]App.swift`, `App/ContentView.swift` | `App.body`, `ContentView` | N/A |

### Phase 2: Shared Foundations

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `shared-foundations` | ⏳ pending | 2 | project-structure | Empty module shells, shared utilities | `Core/Extensions/*.swift`, `Core/Utilities/*.swift` | Extensions, helpers | FR-XXX (replace with actual FR IDs) |

### Phase 3: [Feature A] Models & API

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `feature-a-models` | ⏳ pending | 3 | project-structure, shared-foundations | Data models and entities | `Features/Auth/Models/User.swift`, `Features/Auth/Models/Session.swift` | `User` struct, `Session` struct, `isValid()` | FR-001, FR-002, UC-001 |
| `feature-a-api` | ⏳ pending | 3 | project-structure, shared-foundations, feature-a-models | API layer and network | `Features/Auth/API/AuthAPI.swift` | `login()`, `logout()`, `refreshToken()` | FR-003, FR-004, UC-001 |

### Phase 4: [Feature A] UI

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `feature-a-login-ui` | ⏳ pending | 4 | project-structure, shared-foundations, feature-a-models, feature-a-api | Login screen and bindings | `Features/Auth/ViewModels/LoginViewModel.swift`, `Features/Auth/Views/LoginView.swift` | `LoginViewModel`, `LoginView`, `LoginForm`, `validateEmail()`, `login()` | FR-005, UC-001, WF-001 |

### Phase 5: [Feature B]

| Spec ID | Status | Priority | Depends On | Summary | Files Created | Key Functions / Components | Covers (FR, UC, WF) |
|---------|--------|----------|-----------|---------|---------------|---------------------------|---------------------|
| `feature-b-home-ui` | ⏳ pending | 5 | project-structure, shared-foundations, feature-a-models | Home screen | `Features/Home/Views/HomeView.swift` | `HomeView`, `ProductCard`, `SearchBar` | WF-002, UC-002 |

## File Breakdown

### Phase 1: Project Structure

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `[project-name].xcodeproj` | project | — | N/A |
| `App/[project-name]App.swift` | entry | `App.body` | N/A |
| `App/ContentView.swift` | entry | `ContentView` | N/A |

### Phase 3: [Feature A] Models & API

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Features/Auth/Models/User.swift` | model | `User` struct (Codable) | FR-001, UC-001 |
| `Features/Auth/Models/Session.swift` | model | `Session` struct, `isValid()` | FR-002, UC-001 |
| `Features/Auth/API/AuthAPI.swift` | service | `login()`, `logout()`, `refreshToken()` | FR-003, FR-004, UC-001 |

### Phase 4: [Feature A] UI

| File Path | Type | Key Functions / Components | Covers |
|-----------|------|---------------------------|--------|
| `Features/Auth/ViewModels/LoginViewModel.swift` | viewmodel | `LoginViewModel` (ObservableObject), `validateEmail()`, `login()` | FR-005, UC-001 |
| `Features/Auth/Views/LoginView.swift` | view | `LoginView`, `LoginForm`, `LoginButton` | FR-005, UC-001, WF-001 |
| `Features/Auth/Views/HomeView.swift` | view | `HomeView`, `ProductCard`, `SearchBar` | WF-002, UC-002 |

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
      "files": [
        {"path": "App/[project-name]App.swift", "functions": ["App.body"], "covers": {"fr": [], "uc": []}},
        {"path": "App/ContentView.swift", "functions": ["ContentView"], "covers": {"fr": [], "uc": []}}
      ],
      "summary": "Xcode project, directories, empty placeholder files"
    },
    "feature-a-models": {
      "status": "pending",
      "priority": 3,
      "phase": 3,
      "depends_on": ["project-structure", "shared-foundations"],
      "blocks": ["feature-a-login-ui"],
      "covers": {"fr": ["FR-001", "FR-002"], "uc": ["UC-1"], "wf": ["WF-1"]},
      "files": [
        {"path": "Features/Auth/Models/User.swift", "functions": ["User"], "covers": {"fr": ["FR-001"], "uc": ["UC-001"]}},
        {"path": "Features/Auth/Models/Session.swift", "functions": ["Session", "isValid()"], "covers": {"fr": ["FR-002"], "uc": ["UC-001"]}}
      ],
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

### FR → Spec → File Mapping

| FR ID | Description | Phase | Spec | File |
|-------|-------------|-------|------|------|
| FR-001 | User login | 3 | `feature-a-models` | `Features/Auth/Models/User.swift` |
| FR-002 | Session management | 3 | `feature-a-models` | `Features/Auth/Models/Session.swift` |
| FR-003 | Login API | 3 | `feature-a-api` | `Features/Auth/API/AuthAPI.swift` |
| FR-004 | Logout API | 3 | `feature-a-api` | `Features/Auth/API/AuthAPI.swift` |
| FR-005 | Login screen | 4 | `feature-a-login-ui` | `Features/Auth/Views/LoginView.swift` |

### UC → Spec → Screen Mapping

| UC ID | Description | Phase | Spec | Screen (WF) | File |
|-------|-------------|-------|------|-------------|------|
| UC-001 | User authenticates | 3, 4 | `feature-a-models`, `feature-a-api`, `feature-a-login-ui` | WF-001 (Login) | `Features/Auth/Views/LoginView.swift` |
| UC-002 | User views home | 5 | `feature-b-home-ui` | WF-002 (Home) | `Features/Home/Views/HomeView.swift` |

### WF → Spec → Component Mapping

| WF ID | Screen Name | Archetype | Phase | Spec | Components |
|-------|-------------|-----------|-------|------|------------|
| WF-001 | Login | Action | 4 | `feature-a-login-ui` | LoginView, LoginForm, LoginButton |
| WF-002 | Home | Discovery | 5 | `feature-b-home-ui` | HomeView, ProductCard, SearchBar |

## GAP Analysis

### Uncovered Items

| Type | ID | Description | Reason | Action |
|------|----|-------------|--------|--------|
| — | — | No uncovered items | — | — |

**Rule:** GAP list must be empty before implementation starts. Zero uncovered items.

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
**Last Updated**: [timestamp]
**Status**: Active
**Dependencies**: PRD.md, Use_Cases.md, Functional_Requirements.md, Wireframes.md