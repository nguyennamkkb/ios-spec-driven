# [App Name] - Product Requirements Document

**Version**: 1.0  
**Date**: [Current Date]  
**Author**: AI Research Agent

---

## 1. Executive Summary

### Problem Statement
[Clear problem description based on user input]

### Solution
[How this app solves the problem]

### Target Market
- **Primary Users**: [From discovery]
- **Market Size**: [From research]
- **Market Trend**: [Growing/Stable/Declining]

### Success Criteria
[From user's success metrics]

---

## 2. User Research

### Target Users
**Primary Persona**: [Name]
- **Demographics**: [Age, job, location from user input]
- **Goals**: [What they want to achieve]
- **Pain Points**: [Current problems]
- **Tech Savviness**: [Beginner/Intermediate/Expert]
- **Motivation**: [Why they'd use this app]

**Secondary Persona** (if applicable): [Name]
- [Similar structure]

### User Journey (Current State)
```mermaid
graph LR
    A[User has problem] --> B[Current solution]
    B --> C[Pain points]
    C --> D[Desired outcome]
```

### User Journey (With Our App)
```mermaid
graph LR
    A[User opens app] --> B[Core action]
    B --> C[Value delivered]
    C --> D[Success state]
```

---

## 3. Competitive Analysis

### Market Overview
[Summary of market research findings]

### Competitor Matrix

| App | Link | Downloads | Rating | Price | Revenue | Strengths | Weaknesses | Our Advantage |
|-----|------|-----------|--------|-------|---------|-----------|------------|---------------|
| [App 1] | [App Store URL] | [#] | [★] | [$] | [$] | [List] | [List] | [How we're better] |
| [App 2] | [App Store URL] | [#] | [★] | [$] | [$] | [List] | [List] | [How we're better] |
| [App 3] | [App Store URL] | [#] | [★] | [$] | [$] | [List] | [List] | [How we're better] |
| [App 4] | [App Store URL] | [#] | [★] | [$] | [$] | [List] | [List] | [How we're better] |
| [App 5] | [App Store URL] | [#] | [★] | [$] | [$] | [List] | [List] | [How we're better] |

### Key Insights from Competitor Reviews
- **Common Complaints**: [What users hate]
- **Most Loved Features**: [What users love]
- **Missing Features**: [Gaps we can fill]

### Our Differentiation
1. [Key differentiator 1]
2. [Key differentiator 2]
3. [Key differentiator 3]

---

## 4. Product Vision & Goals

### Vision Statement
[One sentence: What this app will become]

### Goals & KPIs

| Goal | KPI | Target (3 months) | Target (6 months) | Measurement |
|------|-----|-------------------|-------------------|-------------|
| User Acquisition | Downloads | [#] | [#] | App Store |
| Engagement | DAU/MAU | [%] | [%] | Analytics |
| Retention | D7 Retention | [%] | [%] | Analytics |
| Revenue | MRR | [$] | [$] | Payment System |
| Satisfaction | App Rating | [★] | [★] | App Store |

---

## 5. Features & Scope

### MVP Scope (Phase 1) - [Estimated: 4-6 weeks]

**Core Features** (Must Have - P0):

| # | Feature | User Story | Acceptance Criteria | Priority |
|---|---------|------------|---------------------|----------|
| 1 | [Feature] | As a [user], I want [action] so that [benefit] | - [ ] Criteria 1<br>- [ ] Criteria 2 | P0 |
| 2 | [Feature] | As a [user], I want [action] so that [benefit] | - [ ] Criteria 1<br>- [ ] Criteria 2 | P0 |
| 3 | [Feature] | As a [user], I want [action] so that [benefit] | - [ ] Criteria 1<br>- [ ] Criteria 2 | P0 |

**Supporting Features** (Should Have - P1):

| # | Feature | User Story | Acceptance Criteria | Priority |
|---|---------|------------|---------------------|----------|
| 4 | [Feature] | As a [user], I want [action] so that [benefit] | - [ ] Criteria 1 | P1 |
| 5 | [Feature] | As a [user], I want [action] so that [benefit] | - [ ] Criteria 1 | P1 |

### Post-MVP (Phase 2) - [Estimated: 6-8 weeks]

| # | Feature | Description | Priority | Rationale |
|---|---------|-------------|----------|-----------|
| 1 | [Feature] | [Description] | P2 | [Why later] |
| 2 | [Feature] | [Description] | P2 | [Why later] |

### Future Considerations (Phase 3+)

- [Feature idea 1]
- [Feature idea 2]
- [Feature idea 3]

---

## 6. User Flows

### Primary Flow: [Core Action]

```mermaid
graph TD
    A[Launch App] --> B{First Time?}
    B -->|Yes| C[Onboarding]
    B -->|No| D[Home Screen]
    C --> D
    D --> E[Core Action]
    E --> F[Result/Feedback]
    F --> G{Success?}
    G -->|Yes| H[Success State]
    G -->|No| I[Error Handling]
    I --> E
```

### Secondary Flows
- [Flow 2 name]: [Brief description]
- [Flow 3 name]: [Brief description]

---

## 7. Technical Specifications

### Platform
- **Target**: iOS
- **Minimum Version**: iOS 16.0
- **Devices**: iPhone (primary), iPad (optimized)
- **Orientation**: Portrait (primary)

### Architecture
- **UI Framework**: SwiftUI
- **Architecture Pattern**: MVVM
- **Dependency Injection**: [TBD]
- **Navigation**: [NavigationStack/TabView]

### Backend & Services
- **Backend**: [Firebase/Supabase/Custom API]
- **Authentication**: [Auth method]
- **Database**: [Database choice]
- **Storage**: [File storage solution]
- **Analytics**: [Analytics tool]
- **Crash Reporting**: [Crash tool]

### Third-Party Integrations
| Service | Purpose | Cost |
|---------|---------|------|
| [Service 1] | [Purpose] | [Free/Paid] |
| [Service 2] | [Purpose] | [Free/Paid] |

### Performance Requirements
- **Launch Time**: < 2 seconds
- **API Response**: < 1 second
- **Offline Support**: [Yes/No/Partial]
- **Data Sync**: [Real-time/Periodic]

---

## 8. Screen Inventory

| # | Screen Name | Description | Priority | Dependencies |
|---|-------------|-------------|----------|--------------|
| 1 | Splash | App launch screen | P0 | None |
| 2 | Onboarding | First-time user flow | P0 | None |
| 3 | Home | Main screen | P0 | Auth |
| 4 | [Screen] | [Description] | P0 | [Deps] |
| 5 | [Screen] | [Description] | P1 | [Deps] |

---

## 9. Business Model

### Revenue Strategy
**Primary**: [Subscription/Ads/One-time/Freemium]

**Pricing** (if applicable):
- Free Tier: [Features]
- Premium Tier: $[X]/month - [Features]
- Annual: $[Y]/year (save [%])

### Cost Structure
| Item | Monthly Cost | Notes |
|------|--------------|-------|
| Backend Hosting | $[X] | [Service] |
| 3rd Party APIs | $[X] | [Services] |
| App Store Fee | $99/year | Apple Developer |
| **Total** | **$[X]** | |

### Break-even Analysis
- **Users needed**: [#] paying users
- **Timeline**: [X] months to break-even

---

## 10. Success Metrics & Analytics

### Key Events to Track
| Event | Trigger | Purpose |
|-------|---------|---------|
| app_launched | App opens | DAU tracking |
| [core_action] | User does main action | Engagement |
| [conversion] | User converts | Revenue |
| error_occurred | Any error | Quality |

### Dashboards
1. **Acquisition**: Downloads, sources, cost per install
2. **Engagement**: DAU, session length, feature usage
3. **Retention**: D1, D7, D30 retention cohorts
4. **Revenue**: MRR, ARPU, LTV
5. **Quality**: Crash rate, error rate, performance

---

## 11. Risks & Mitigation

| Risk | Probability | Impact | Mitigation Strategy |
|------|-------------|--------|---------------------|
| [Risk 1] | High/Med/Low | High/Med/Low | [How to handle] |
| [Risk 2] | High/Med/Low | High/Med/Low | [How to handle] |
| [Risk 3] | High/Med/Low | High/Med/Low | [How to handle] |

---

## 12. Out of Scope

**Explicitly NOT included in MVP**:
- [Feature/Platform]
- [Feature/Platform]
- [Feature/Platform]

**Rationale**: [Why these are excluded]

---

## 13. Timeline & Milestones

```mermaid
gantt
    title Development Timeline
    dateFormat  YYYY-MM-DD
    section MVP
    Requirements & Design    :2026-01-01, 2w
    Core Features Dev        :2026-01-15, 4w
    Testing & Polish         :2026-02-12, 1w
    App Store Submission     :2026-02-19, 1w
    section Post-MVP
    Phase 2 Features         :2026-03-01, 6w
```

### Milestones
| Milestone | Date | Deliverables |
|-----------|------|--------------|
| PRD Complete | [Date] | This document |
| Design Complete | [Date] | Figma designs |
| MVP Dev Complete | [Date] | Testable app |
| App Store Launch | [Date] | Public release |
| Phase 2 Complete | [Date] | Enhanced features |

---

## 14. Appendix

### Research Sources
- [Link to competitor analysis]
- [Link to market research]
- [Link to user research]

### Glossary
- **DAU**: Daily Active Users
- **MAU**: Monthly Active Users
- **MRR**: Monthly Recurring Revenue
- **ARPU**: Average Revenue Per User
- **LTV**: Lifetime Value

### Change Log
| Version | Date | Changes | Author |
|---------|------|---------|--------|
| 1.0 | [Date] | Initial PRD | AI Agent |

---

## Evidence Table

| Claim | Source URL | Date | Confidence (High/Med/Low) |
|-------|------------|------|----------------------------|
| ... | ... | ... | ... |

## Delivery Summary
- Created file: {{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md
- Mode: Full
- Competitors analyzed: N
- Sources reviewed: N
- Open assumptions: N
- Recommended next action: project-docs-orchestrator