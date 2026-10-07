# [Feature Name] - Technical Design

## 1. Overview
- Goals
- In-scope / out-of-scope
- **AC Coverage Summary:** List ALL AC-XXX.Y IDs from requirements.md that this design addresses

## 2. Architecture
- Runtime boundaries
- Module responsibilities
- Data flow (Mermaid optional)

## 3. Components and Interfaces
- Views / ViewModels / Services / Repositories
- Public interfaces and contracts
- File plan by component

## 4. Data Models and Contracts
- Entities, DTOs, mapping rules
- Validation constraints

## 5. Error Handling
- Failure modes
- User-visible behavior
- Recovery and retry rules

## 6. Testing Strategy
- Unit tests by component
- Integration test boundaries
- Property-based tests mapped to requirements (see Correctness Properties)
- Build/test checkpoints for each phase

## 7. Feature Breakdown (iOS-first)

**Section Numbering Convention:** Use `7.1`, `7.2`, `7.3` for features. These numbers become **Design Ref** in tasks.

### 7.1 Feature: [Feature Name]
- **ACs Implemented:** [list ACs from requirements - e.g., AC-001.1, AC-001.2]
- **Source:** [FR-XXX, UC-XXX from requirements Source field]
- Wireframe or visual structure
- States: Loading, Empty, Error, Success
- Actions: load, refresh, select, navigate
- Files:
  - `Features/[Name]/Views/[Name]View.swift`
  - `Features/[Name]/ViewModels/[Name]ViewModel.swift`

### 7.2 Feature: [Feature Name]
- **ACs Implemented:** [list ACs from requirements - e.g., AC-002.1, AC-002.2]
- **Source:** [FR-XXX, UC-XXX from requirements Source field]
- States and actions
- Files

<!-- DYNAMIC: Add more feature sections as needed. -->

## 8. Navigation and Integration
- Flow diagram
- Navigation table (from -> to -> trigger -> data)
- Cross-feature data synchronization rules

## 9. Correctness Properties
**IMPORTANT:** Each property MUST reference an AC from requirements.

| Property | Type | Validates AC | Statement |
|---|---|---|---|
| P1 | Invariant | [AC-XXX.Y from requirements] | [testable statement] |
| P2 | Round-trip | [AC-XXX.Y from requirements] | [testable statement] |

<!-- DYNAMIC: Add more properties as needed. -->