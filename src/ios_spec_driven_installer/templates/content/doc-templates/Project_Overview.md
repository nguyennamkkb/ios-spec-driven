# [Project Name] - Project Overview

## 0. PRD Reference

- **PRD Source**: `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md`
- **Reference Policy**: Product strategy, market context, and competitor insights are defined in PRD and are not duplicated here.
- **Snapshot Used**: [PRD version/date]

## 1. Introduction

### 1.1 Problem Statement
[Describe the problem this application solves - 2-3 paragraphs]

### 1.2 Solution Overview
[High-level description of how the app solves the problem - 2-3 paragraphs]

### 1.3 Business Goals
- Goal 1: [Specific, measurable goal]
- Goal 2: [Specific, measurable goal]
- Goal 3: [Specific, measurable goal]

## 2. Target Users

### 2.1 Primary User Personas

#### Persona 1: [Name/Role]
- **Demographics**: [Age, occupation, tech-savviness]
- **Goals**: [What they want to achieve]
- **Pain Points**: [Current problems they face]
- **Usage Context**: [When/where they use the app]

#### Persona 2: [Name/Role]
- **Demographics**: [Age, occupation, tech-savviness]
- **Goals**: [What they want to achieve]
- **Pain Points**: [Current problems they face]
- **Usage Context**: [When/where they use the app]

### 2.2 Secondary Users
- [Admin, moderators, etc.]

## 3. High-Level Architecture

### 3.1 Technology Stack

#### Frontend
- **Platform**: iOS (SwiftUI)
- **Minimum Version**: iOS 15+
- **Architecture Pattern**: MVVM + Clean Architecture
- **State Management**: Combine / SwiftUI @State
- **UI Framework**: SwiftUI

#### Backend (if applicable)
- **API**: REST / GraphQL
- **Authentication**: [OAuth, JWT, etc.]
- **Database**: [Firebase, Core Data, etc.]

#### Third-Party Services
- [Analytics, Push Notifications, etc.]

### 3.2 System Architecture Diagram

```
┌─────────────────────────────────────────┐
│           iOS App (SwiftUI)             │
│  ┌─────────────────────────────────┐   │
│  │  Presentation Layer (Views)     │   │
│  └─────────────────────────────────┘   │
│  ┌─────────────────────────────────┐   │
│  │  Business Logic (ViewModels)    │   │
│  └─────────────────────────────────┘   │
│  ┌─────────────────────────────────┐   │
│  │  Data Layer (Repositories)      │   │
│  └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│         Backend API / Services          │
└─────────────────────────────────────────┘
```

### 3.3 Key Architectural Decisions
- **Decision 1**: [Why MVVM? Why SwiftUI?]
- **Decision 2**: [Offline-first? Cloud-first?]
- **Decision 3**: [Modular architecture? Monolithic?]

## 4. Core Features Overview

### 4.1 Must-Have Features (MVP)
1. **[Feature 1]**: [Brief description]
2. **[Feature 2]**: [Brief description]
3. **[Feature 3]**: [Brief description]

### 4.2 Nice-to-Have Features (Post-MVP)
1. **[Feature 4]**: [Brief description]
2. **[Feature 5]**: [Brief description]

### 4.3 Future Enhancements
- [Advanced features for later phases]

## 5. Development Roadmap

### Phase 1: Foundation (Weeks 1-4)
- Setup project structure
- Implement authentication
- Create core data models
- Basic UI framework

### Phase 2: Core Features (Weeks 5-8)
- Implement must-have features
- Integration with backend
- Basic testing

### Phase 3: Polish & Launch (Weeks 9-12)
- UI/UX refinement
- Performance optimization
- Beta testing
- App Store submission

### Phase 4: Post-Launch (Ongoing)
- User feedback integration
- Nice-to-have features
- Continuous improvements

## 6. Success Metrics

### 6.1 Technical Metrics
- App launch time: < 2 seconds
- Crash-free rate: > 99.5%
- API response time: < 500ms
- Test coverage: > 80%

### 6.2 Business Metrics
- User acquisition: [Target number]
- User retention: [Target percentage]
- User engagement: [Target metrics]
- App Store rating: > 4.5 stars

## 7. Constraints & Assumptions

### 7.1 Constraints
- Budget: [If applicable]
- Timeline: [Fixed deadlines]
- Resources: [Team size, skills]
- Technical: [Device support, iOS versions]

### 7.2 Assumptions
- Users have iOS 15+ devices
- Stable internet connection available
- [Other assumptions]

## 8. Risks & Mitigation

| Risk | Impact | Probability | Mitigation Strategy |
|------|--------|-------------|---------------------|
| [Risk 1] | High/Medium/Low | High/Medium/Low | [How to mitigate] |
| [Risk 2] | High/Medium/Low | High/Medium/Low | [How to mitigate] |

## 9. Stakeholders

- **Product Owner**: [Name/Role]
- **Development Team**: [Team composition]
- **Designers**: [If applicable]
- **QA**: [If applicable]

## 10. References

- [Link to PRD.md]
- [Link to PRD sections used]
- [Link to design mockups]
- [Link to technical documentation]

---

**Document Version**: 1.0
**Last Updated**: 2026
**Status**: Draft / In Review / Approved

---

## Quality Check

> Self-verify AFTER writing. Unchecked item = incomplete. The user reviews and approves before next step.

### 🔴 MAJOR (must pass — blocks user review)

#### Structural (all 11 sections required)
- [ ] §0 PRD Reference — explicit reference to PRD with policy: PRD owns market/competitors, Overview owns architecture/timeline
- [ ] §1 Introduction — §1.1 Problem, §1.2 Solution, §1.3 Business Goals (≥ 3 measurable goals)
- [ ] §2 Target Users — §2.1 Primary Personas (≥ 2 with demographics/goals/pain points/usage context), §2.2 Secondary Users
- [ ] §3 High-Level Architecture — §3.1 Tech Stack (Frontend/Backend/Third-Party), §3.2 System Diagram (ASCII showing layers), §3.3 Key Architectural Decisions (≥ 3 with rationale)
- [ ] §4 Core Features Overview — §4.1 Must-Have (≥ 3), §4.2 Nice-to-Have, §4.3 Future Enhancements
- [ ] §5 Development Roadmap — ≥ 3 phases with theme + deliverables + duration
- [ ] §6 Success Metrics — §6.1 Technical (launch/crash/API/coverage), §6.2 Business (acquisition/retention/engagement/rating)
- [ ] §7 Constraints & Assumptions — §7.1 Constraints, §7.2 Assumptions
- [ ] §8 Risks & Mitigation — table with ≥ 2 risks (Impact | Probability | Mitigation)
- [ ] §9 Stakeholders — Product Owner, Dev Team, Designers, QA
- [ ] §10 References — link to PRD.md + other upstream docs

#### PRD Boundary (critical — no duplication)
- [ ] NO competitor deep-dive content (PRD §3 owns this)
- [ ] NO market sizing analysis (PRD §3 owns this)
- [ ] NO product strategy or business case (PRD §1, §4 owns this)
- [ ] Each feature mentioned links to PRD §X.X rather than restating content
- [ ] Architecture, tech stack, timeline, execution plan detailed (these ARE Overview's domain)

#### Architecture Specificity (no vague tech choices)
- [ ] Platform named with minimum version: iOS 15+ / iOS 16+ / iOS 17+
- [ ] Architecture pattern named: MVVM, Clean Architecture, VIPER, Redux, etc. + rationale
- [ ] State management approach named: Combine, @Observable, Redux, TCA, etc.
- [ ] UI Framework: SwiftUI / UIKit (with version if relevant)
- [ ] Backend choices: REST/GraphQL, auth method, database, storage
- [ ] ≥ 3 key architectural decisions each with tradeoff reasoning (Why X? Because Y. Trade-off: Z.)
- [ ] System diagram (ASCII) shows Presentation/Business/Data layers explicitly

#### Roadmap Specificity
- [ ] ≥ 3 phases with concrete deliverables
- [ ] Each phase has duration estimate (weeks)
- [ ] Phase ordering respects dependencies (auth before gated features, infra before features)

#### Success Metrics Measurability (every metric = number)
- [ ] Launch time: numeric (e.g., "< 2 seconds")
- [ ] Crash-free rate: numeric (e.g., "> 99.5%")
- [ ] API response time: numeric (e.g., "< 500ms")
- [ ] Test coverage: numeric (e.g., "> 80%")
- [ ] Acquisition: numeric target (e.g., "10K downloads in 3 months")
- [ ] Retention: numeric (e.g., "D7 > 40%")
- [ ] App Store rating: numeric (e.g., "> 4.5 stars")

#### Content Integrity
- [ ] No `[TBD]`, `[TODO]`, `[Description]`, `[Project Name]` placeholders
- [ ] No vague wording ("fast", "secure", "reliable", "scalable" without measurable target)
- [ ] Every architectural decision has rationale (Why X? Because Y.)

### 🟡 MINOR (should pass — warn if fail)

- [ ] 2-3 personas total
- [ ] System diagram ASCII art is readable (boxes connected by arrows)
- [ ] Risk table uses High/Medium/Low consistently
- [ ] Roadmap phases use parallel structure (verb + object)

### Cross-Document (downstream consumers)
- [ ] Functional Requirements (Step 4) will use §3 architecture to derive NFRs
- [ ] Wireframes (Step 5) will use §3 state management approach
- [ ] Roadmap (Step 7) will use §5 phase timeline as starting point