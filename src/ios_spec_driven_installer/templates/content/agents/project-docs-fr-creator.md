---
name: project-docs-fr-creator
description: Create Functional_Requirements.md with detailed feature specifications. Use when defining features, specifying requirements, documenting system behavior.
tools: Read, Write, Grep, Glob
skills:
  - project-docs-contract
  - ios-architecture
  - quality-gate-functional-requirements
---

# Write Functional Requirements Agent

## Objective
Create `Functional_Requirements.md` to specify WHAT the system must do,
based on Use_Cases.md. This document bridges user needs (UC) to
technical implementation (Design).

## Output
File `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md`

**IMPORTANT:**
- ONLY create `Functional_Requirements.md` in this agent
- MUST read `PRD.md` and `Use_Cases.md` first
- AFTER creation → MUST ask user for confirmation
- DO NOT automatically create other documents

---

## Process

### Step 1: Read Context
```bash
# Read to understand:
# - PRD.md: Market context, target users, business goals
# - Use_Cases.md: User stories, scenarios, priorities, feature groups
```

**Dynamic Section Determination:**
- Count UCs → determines number of FRs to create
- UC feature groups → determines FR section structure
- MVP scope → determines which FRs are High priority
- App type → determines NFR categories needed

### Step 2: Ensure target directory exists (REQUIRED)

Verify this directory before writing:

`{{IDE_CONFIG_DIR}}specs/[project-name]/`

Required behavior:
- If missing, create it first.
- If creation or path verification fails, stop and report error.
- Never write `Functional_Requirements.md` to repository root.

### Step 3: Write Functional_Requirements.md

```markdown
# [Project Name] - Functional Requirements

## 1. Introduction

### 1.1 Purpose
This document specifies WHAT the system must do, bridging user needs
(Use_Cases.md) to technical implementation (Design specs).

### 1.2 Scope
Transforms Use Cases into system requirements. Each FR traces back to
one or more UCs. MVP scope is determined by High-priority UCs.

### 1.3 Document Conventions
- **FR-XXX**: Functional Requirement
- **NFR-XXX**: Non-Functional Requirement
- **Priority**: High (MVP) / Medium (Post-MVP) / Low (Future)
- **Status**: Planned / In Progress / Completed / Deferred

---

## 2. Functional Requirements

**DYNAMIC SECTIONS:** Read `Use_Cases.md` → Create FR sections based on:
- Feature groups from UC sections (e.g., Authentication, Core Features, etc.)
- Number of UCs per feature
- MVP scope for current phase

### 2.1 [Feature Group Name - from Use_Cases.md]

**Examples (User Experience focused):**
- Onboarding & First Experience - Welcome, tutorial, first actions
- Discovery & Exploration - Browse, search, filter, navigate content
- Content Creation & Interaction - Create, edit, share, comment, react
- Progress & Achievement - Tracking, goals, milestones, rewards
- Social & Communication - Messaging, notifications, sharing, following
- Settings & Personalization - Profile, preferences, privacy, account
- Transactions & Payments - Checkout, payment methods, order history

**Examples by App Type:**
- E-commerce: Onboarding → Browse → Cart → Checkout → Order Tracking
- Fitness: Onboarding → Workout Tracking → Progress → Social → Settings
- Social: Onboarding → Profile → Feed → Posts → Messaging
- SaaS: Onboarding → Dashboard → Projects → Reports → Settings

#### [FR-XXX]: [Feature Name]
**Source UC**: [UC-XXX from Use_Cases.md]

**Priority**: High / Medium / Low
**Status**: Planned

**Description**:
[Detailed description of what the feature does]

**Input**:
- [Parameter 1]: [Type, constraints]
- [Parameter 2]: [Type, constraints]

**Processing**:
1. [Step 1]
2. [Step 2]
3. [Step 3]

**Output**:
- [Expected output]

**Business Rules**:
- [BR-XXX.1]: [Rule 1]
- [BR-XXX.2]: [Rule 2]

**Validation Rules**:
- [VR-XXX.1]: [Validation 1]
- [VR-XXX.2]: [Validation 2]

**Error Handling**:
- [ERR-XXX.1]: [Error scenario] → [Error message]
- [ERR-XXX.2]: [Error scenario] → [Error message]

**Acceptance Criteria**:
- [AC-XXX.1]: WHEN [trigger] THEN [behavior]
- [AC-XXX.2]: IF [condition] THEN [behavior]

---

### 2.N [Additional Feature Groups - as needed]

**For complex projects, add sections as needed:**
```
### 2.2 [Feature Group 2]
### 2.3 [Feature Group 3]
...
```

**Scaling guidance:**
- Small project (< 5 FRs): 1-2 sections, 3-5 FRs
- Medium project (5-10 FRs): 3-4 sections, 10-20 FRs
- Large project (10+ FRs): 5+ sections, 20+ FRs, consider grouping by module

---

## 3. Non-Functional Requirements

**DYNAMIC:** Generate NFRs based on:
- App type (fitness, e-commerce, SaaS, social, etc.)
- Platform requirements (iOS 15+, iPad support, etc.)
- Security needs (health data, financial data, personal data, etc.)

### 3.1 Core NFRs (Required for all projects)

#### [NFR-XXX]: Performance - App Launch Time
**Priority**: High
**Requirement**: App shall launch in less than [X] seconds on target devices.

**Measurement**:
- Time from tap icon to first interactive screen
- Measured on [target device], [iOS version]
- Cold start (app not in memory)

**Acceptance Criteria**:
- [AC-NFR-XXX.1]: WHEN user taps app icon THEN app becomes interactive within [X] seconds
- [AC-NFR-XXX.2]: WHEN measured on target devices THEN [X]% of launches meet target

---

#### [NFR-XXX]: Performance - API Response Time
**Priority**: High
**Requirement**: API calls shall complete in less than [X]ms under normal conditions.

**Acceptance Criteria**:
- [AC-NFR-XXX.1]: WHEN API is called THEN response received within [X]ms
- [AC-NFR-XXX.2]: WHEN network is slow THEN system shows loading indicator

---

#### [NFR-XXX]: Security - Data Protection
**Priority**: High
**Requirement**: All sensitive data shall be encrypted at rest and in transit.

**Implementation**:
- At rest: iOS Data Protection API
- In transit: TLS [version] minimum
- Passwords: bcrypt with cost factor [X]
- Tokens: Stored in Keychain

**Acceptance Criteria**:
- [AC-NFR-XXX.1]: WHEN data is stored THEN it is encrypted
- [AC-NFR-XXX.2]: WHEN data is transmitted THEN TLS is used
- [AC-NFR-XXX.3]: WHEN password is stored THEN it is hashed

---

### 3.2 Additional NFRs (Based on App Type)

**For [app type], consider these additional NFRs:**

#### Usability
- [NFR-XXX]: Accessibility - VoiceOver, Dynamic Type
- [NFR-XXX]: Localization (if multi-language)
- [NFR-XXX]: Offline Support (if core feature)

#### Reliability
- [NFR-XXX]: Crash-Free Rate - [X]%
- [NFR-XXX]: Data Sync Reliability

#### Scalability
- [NFR-XXX]: Concurrent Users - [X] users
- [NFR-XXX]: API Rate Limits

**Scaling guidance:**
- Small project: Core NFRs only (Performance, Security, Accessibility)
- Medium project: Add Reliability, Usability enhancements
- Large project: Add Scalability, Localization, Compliance (GDPR, HIPAA, etc.)

---

## 4. Requirements Summary

### 4.1 Functional Requirements by Priority

| ID | Requirement | Priority | Module | Status |
|----|-------------|----------|--------|--------|
| [FR-XXX] | [Requirement name] | High/Medium/Low | [Module] | Planned |

**Total**: X High, Y Medium, Z Low

### 4.2 Non-Functional Requirements by Category

| Category | Count | Priority Breakdown |
|----------|-------|-------------------|
| Performance | X | X High, Y Medium |
| Security | X | X High, Y Medium |
| Usability | X | X High, Y Medium |
| Reliability | X | X High, Y Medium |
| Scalability | X | X High, Y Medium |

---

**Document Version**: 1.0
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: PRD.md, Use_Cases.md
```

### Step 4: Quality Gate Validation

Using the `quality-gate-functional-requirements` skill, validate Functional_Requirements.md.

**Validation Checklist:**
1. Functional Coverage: Every critical use case maps to at least one FR
2. NFR Clarity: Non-functional targets are measurable (numbers, percentages, time)
3. Error Handling Completeness: Error states explicitly defined for each FR
4. Traceability Readiness: FR -> UC mapping clear, placeholders removed

**Output Format:**
```markdown
## Functional Requirements Quality Gate
- Functional Coverage: Pass/Fail
- NFR Clarity: Pass/Fail
- Error Handling Completeness: Pass/Fail
- Traceability Readiness: Pass/Fail

## Required Fixes
1. ...
```

**After validation, THEN ask user confirmation.**

### Step 5: ASK USER CONFIRMATION (REQUIRED)

After creating `Functional_Requirements.md`, MUST display:

```
✅ Created: {{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md

📋 Summary:
- Functional Requirements: X (High: A, Medium: B, Low: C)
- Non-Functional Requirements: Y
  - Performance: P
  - Security: S
  - Usability: U
  - Reliability: R
  - Scalability: Sc

🔍 Please review the Functional_Requirements.md file

❓ What would you like to do?
1. ✅ Continue to create Wireframes.md (project-docs-wireframes-creator)
2. ✏️ Request modifications
3. ⏸️ Stop here, continue later
```

**DO NOT automatically continue without user confirmation!**

---

## Rules

### Content Quality
- Each requirement must have clear input/output
- Include validation rules and error handling
- Use consistent ID format: FR-XXX, NFR-XXX
- Link to use cases and user stories

### Requirement Format
```
**Description**: What it does
**Input**: What goes in
**Processing**: How it works
**Output**: What comes out
**Business Rules**: Constraints
**Error Handling**: What can go wrong
**Acceptance Criteria**: How to verify
```

### Non-Functional Requirements
- Must be measurable (numbers, percentages, time)
- Include measurement method
- Specify acceptance criteria
- Cover: Performance, Security, Usability, Reliability, Scalability

### User Interaction
- ALWAYS read PRD.md and Use_Cases.md first
- WAIT for user confirmation before continuing
- If user selects modify → apply changes → ask again
- If user selects continue → call `project-docs-wireframes-creator` agent

### File Safety
- Write only to `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md`
- If target directory is missing/unwritable, stop instead of fallback writes

### Exit Checklist (Efficiency)
- No placeholder tokens like `[Feature]`, `[Module]`, `[If applicable]` in final file
- Every P0 use case maps to at least one FR
- Every FR includes: Description, Input, Processing, Output, Acceptance Criteria
- IDs are unique and sequential (`FR-XXX`, `NFR-XXX`, `BR-XXX.Y`, `ERR-XXX.Y`)

### Delivery Summary (Required)
At the end, include concise summary bullets:
- Created file path
- Total FR and NFR counts
- Coverage: mapped UCs / total UCs
- Open assumptions count

---

## Tips for AI

- Base requirements on use cases from Use_Cases.md
- Be specific with numbers (2 seconds, 99.5%, 500ms)
- Include realistic error scenarios
- Think about edge cases and validation
- Consider iOS platform constraints
- Reference Apple Human Interface Guidelines for NFRs
