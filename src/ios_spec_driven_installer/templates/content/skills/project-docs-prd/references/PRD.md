# [Project Name] - Product Requirements Document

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
> Differentiation states value/capability gaps only — no visual treatment prescriptions (colors, tones, layouts); visual differentiation belongs to Design Direction §§1–3.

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

### Product Truth

This table is the binding Product Truth.

| Feature Group | UCs | Goal Flows (GF-XXX) | ACs trace to |
|---------------|-----|---------------------|--------------|
| [group name] | [`UC-001`, `UC-002`, `UC-003`] | [GF-XXX: goal progression Entry → understand → choose → verify → confirm → success, UC-refs only, no WF refs] | [FR-XXX, filled at Step 6] |

> **List every `UC-XXX` explicitly — never a range.** `UC-001 to UC-008` states ten IDs are hidden behind two, so no downstream stage can trace to `UC-002`…`UC-007` and the machine gate can only check the two endpoints. A range is how a UC gets dropped at Stage 4 with nothing noticing.

- **AC traceability**: every UC acceptance criterion (EARS WHEN/IF/THEN) carries forward verbatim to FR; orphan ACs fail review.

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

### 7.1 Platform
- **Target**: iOS
- **Minimum Version**: iOS 16.0
- **Devices**: iPhone (primary), iPad (optimized)
- **Orientation**: Portrait (primary)

### 7.2 Architecture
- **UI Framework**: SwiftUI
- **Architecture Pattern**: MVVM
- **Dependency Injection**: [TBD]
- **Navigation**: [ONE concrete model + rationale — do not leave options open. Stage 3 runs an anti-default-pattern rule against a tab-bar start: if the model fixed here differs from that default, Stage 3 must go through a `PDR-` rather than change it silently.]

### 7.2.1 Architecture Direction (lives in Overview.md)

Key architectural decisions (≥ 3, each with rationale + trade-off) live in the standalone `Overview.md` (§2 Architecture Direction) for `size = medium|large`; small projects skip `Overview.md` with user confirmation. This PRD keeps platform/backend/performance requirements (§7.1, §7.3–§7.6) here. If `Overview.md` contradicts §7, §7 wins.

### 7.3 Backend & Services
- **Backend**: [Firebase/Supabase/Custom API]
- **Authentication**: [Auth method]
- **Database**: [Database choice]
- **Storage**: [File storage solution]
- **Analytics**: [Analytics tool]
- **Crash Reporting**: [Crash tool]

### 7.4 AI & ML Architecture (if applicable)

**Model Selection**:
- **Primary Model**: [GPT-4 / Claude / Gemini / Local model]
- **Fallback Model**: [Backup option if primary fails]
- **Model Routing**: [How to choose between models]

**Integration Strategy**:
- **API Gateway**: [OpenAI / Anthropic / Custom proxy]
- **Context Management**: 
  - Max context window: [tokens]
  - Context compression strategy: [How to handle long conversations]
- **Prompt Engineering**:
  - System prompts: [Where stored, how versioned]
  - User prompt templates: [Standardized formats]
  - Few-shot examples: [If used]

**Performance & Cost**:
- **Latency Requirements**: 
  - Target response time: [< X seconds]
  - Streaming: [Yes/No]
- **Cost Estimates**:
  - Cost per request: [$X]
  - Monthly budget: [$X for Y requests]
  - Cost optimization: [Caching, prompt compression, etc.]

**Privacy & Security**:
- **Data Handling**: [On-device / Cloud / Hybrid]
- **User Data**: [What's sent to AI, what's kept local]
- **Compliance**: [GDPR / CCPA / COPPA considerations]

### 7.5 Third-Party Integrations
| Service | Purpose | Cost |
|---------|---------|------|
| [Service 1] | [Purpose] | [Free/Paid] |
| [Service 2] | [Purpose] | [Free/Paid] |

### 7.6 Performance Requirements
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
    Requirements & Design    :active, req, START_DATE, 2w
    Core Features Dev        :crit, dev, after req, 4w
    Testing & Polish         :test, after dev, 1w
    App Store Submission     :submit, after test, 1w
    section Post-MVP
    Phase 2 Features         :phase2, after submit, 6w
```

**Note**: Replace `START_DATE` with actual project start date (format: YYYY-MM-DD). Mermaid will calculate subsequent dates automatically.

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

**Format**: All claims must be backed by sources from January 2025 to current month 2026.

| Claim | Source Type | Source | URL | Date | Data Range |
|-------|-------------|--------|-----|------|------------|
| [Specific factual claim from PRD] | [Academic/News/App Store/Community/Company/Intelligence Platform] | [Publication/Platform name] | [Full URL] | [YYYY-MM-DD] | [2025-01 to 2026-XX] |
| ... | ... | ... | ... | ... | ... |
| **TOTAL UNIQUE SOURCES** | — | **[COUNT]** | — | — | **2025-01 to 2026-[CURRENT MONTH]** |

**Source Type Categories**:
- **Academic**: Research papers, industry reports, whitepapers
- **News**: Tech journalism, press releases, announcements
- **App Store**: Direct app store data (reviews, ratings, rankings)
- **Intelligence Platform**: Sensor Tower, AppMagic, Apptopia, AppTweak, data.ai (or articles citing them)
- **Community**: Reddit, Hacker News, Product Hunt, Discord, forums
- **Company**: Company blogs, investor reports, LinkedIn, Crunchbase

**Data Freshness Rules**:
- ✅ Valid: January 1, 2025 to current month 2026
- ❌ Exclude: Data from 2024 or earlier (unless marked "Historical Context")
- 📅 Format: Use YYYY-MM-DD for precision

**Example Rows**:
```markdown
| Digital Legacy market $25.6B in 2026 | Academic | Mordor Intelligence | https://www.mordorintelligence.com/... | 2026-03-15 | 2026 |
| Eternem has 50K+ downloads | App Store | Apple App Store | https://apps.apple.com/app/eternem/id6464096377 | 2026-05-14 | Current |
| Users complain about FutureMe paywall | Community | Reddit r/futureme | https://www.reddit.com/r/futureme/... | 2025-01-20 | 2025-01 |
| Sensor Tower estimates 1M+ downloads for TimeCapsules | Intelligence Platform | TechCrunch citing Sensor Tower | https://techcrunch.com/... | 2025-11-10 | 2025-Q4 |
```

---

## Delivery Summary
- Created file: specs/[project-name]/PRD.md
- Mode: Full
- Competitors analyzed: 5
- Sources reviewed: [X] (must be ≥28)
- Intelligence platforms accessed: [List with paywall status]
- Open assumptions: [X]
- Recommended next action: project-docs-workflow

---

## Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Structural (all 14 sections required)
- [ ] **[REQUIRED]** §1 Executive Summary — Problem Statement, Solution, Target Market (Primary Users, Market Size, Market Trend), Success Criteria (§Structural)
- [ ] **[REQUIRED]** §2 User Research — Target Users (Primary + Secondary personas with demographics/goals/pain points/tech savviness/motivation), Current State journey, Target State journey (both as Mermaid) (§Structural)
- [ ] **[REQUIRED]** §3 Competitive Analysis — Market Overview, Competitor Matrix (5 rows), Key Insights from Reviews (praises/complaints/missing), Our Differentiation (§Structural)
- [ ] **[REQUIRED]** §4 Product Vision & Goals — Vision Statement, Goals & KPIs table (User Acquisition, Engagement, Retention, Revenue, Satisfaction) (§Structural)
- [ ] **[REQUIRED]** §5 Features & Scope — MVP (P0) with user stories + ACs, Post-MVP (P1), Future (P2) with rationale (§Structural)
- [ ] **[REQUIRED]** §6 User Flows — Primary flow (Mermaid `graph TD`), Secondary flows list (§Structural)
- [ ] **[REQUIRED]** §7 Technical Specifications — Platform, Architecture, Backend & Services, AI/ML (if applicable), Third-Party Integrations, Performance Requirements, §7.2.1 pointer to `Overview.md` (medium/large only) (§Structural)
- [ ] **[REQUIRED]** §8 Screen Inventory — table with # | Screen Name | Description | Priority | Dependencies (minimum 12 screens for Small; ≥25 for Medium; ≥40 for Large, per state.size) (§Structural)
- [ ] **[REQUIRED]** §9 Business Model — Revenue Strategy, Pricing, Cost Structure, Break-even Analysis (§Structural)
- [ ] **[REQUIRED]** §10 Success Metrics & Analytics — Key Events to Track, Dashboards (Acquisition, Engagement, Retention, Revenue, Quality) (§Structural)
- [ ] **[REQUIRED]** §11 Risks & Mitigation — table with Risk | Probability | Impact | Mitigation (≥ 3 risks) (§Structural)
- [ ] **[REQUIRED]** §12 Out of Scope — explicit exclusion list with rationale (§Structural)
- [ ] **[REQUIRED]** §13 Timeline & Milestones — Gantt chart + Milestones table (§Structural)
- [ ] **[REQUIRED]** §14 Appendix — Research Sources, Glossary, Change Log (§Structural)

#### Evidence Table (verify counts by grep)
- [ ] **[REQUIRED]** Total unique sources: __ (≥ 28 for Medium; ≥ 35 for Large; ≥ 14 for Small) (§Evidence)
- [ ] **[REQUIRED]** Summary row present with exact format: `| **TOTAL UNIQUE SOURCES** | — | **[COUNT]** | — | — | **2025-01 to 2026-[CURRENT MONTH]** |` (§Evidence)
- [ ] **[REQUIRED]** All 6 columns in exact order: Claim | Source Type | Source | URL | Date | Data Range (§Evidence)
- [ ] **[REQUIRED]** Every source URL is a valid WebSearch/WebFetch result (no fabricated URLs — ask user for real URLs when missing) (§Evidence)
- [ ] **[REQUIRED]** No duplicate URLs (same source cited multiple times = counted once) (§Evidence)
- [ ] **[REQUIRED]** Source Type column uses ONLY: Academic, News, App Store, Intelligence Platform, Community, Company (§Evidence)

#### Competitor Matrix
- [ ] **[REQUIRED]** Exactly 5 competitors (rows) (§Competitor)
- [ ] **[REQUIRED]** All 9 columns present: App | Link | Downloads | Rating | Price | Revenue | Strengths | Weaknesses | Our Advantage (§Competitor)
- [ ] **[REQUIRED]** Every competitor has verified iOS App Store URL (format: `https://apps.apple.com/app/[name]/id[number]` — ask user when the real URL is unknown) (§Competitor)
- [ ] **[REQUIRED]** Every competitor row has all cells filled (no `—` except where genuinely unknown) (§Competitor)

#### Mobile-Specific Coverage (7 items in §7)
- [ ] **[REQUIRED]** Platform matrix (iOS minimum version, devices, orientation) (§Mobile)
- [ ] **[REQUIRED]** Performance targets numeric (launch time, API response) (§Mobile)
- [ ] **[REQUIRED]** Offline/sync strategy stated (Yes/No/Partial + approach) (§Mobile)
- [ ] **[REQUIRED]** Push notifications approach stated (§Mobile)
- [ ] **[REQUIRED]** Accessibility (VoiceOver, Dynamic Type) (§Mobile)
- [ ] **[REQUIRED]** Privacy baseline (data handling, compliance) (§Mobile)
- [ ] **[REQUIRED]** App release readiness (test plan, App Store submission checklist) (§Mobile)

#### Content Integrity
- [ ] **[REQUIRED]** No `[TBD]`, `[TODO]`, `[Description]`, `[App Name]`, `[Project Name]` placeholders anywhere (§Integrity)
- [ ] **[REQUIRED]** Written in English — prose, headings, table cells, checklist lines; quoted UI copy is the only exception and is marked as such (§Integrity)
- [ ] **[REQUIRED]** No vague wording: "fast", "user-friendly", "secure", "reliable" — must have measurable target (e.g., "< 2 seconds") (§Integrity)
- [ ] **[REQUIRED]** Every KPI cell has numeric target (not "improve X") (§Integrity)
- [ ] **[REQUIRED]** Every factual claim in PRD sections has a matching row in Evidence Table (§Integrity)

### Suggested checks (non-blocking)

- [ ] **[OPTIONAL]** Source dates recorded with lookup date (e.g., checked 2026-09) — no fixed date-range policing
- [ ] **[OPTIONAL]** 3 personas total (1 primary + 1 secondary + optional edge case)
- [ ] **[OPTIONAL]** Each User Story uses correct format: `As a [user], I want [action] so that [benefit]`
- [ ] **[OPTIONAL]** Risk table has likelihood + impact + mitigation in each row
- [ ] **[OPTIONAL]** Timeline Gantt uses valid syntax (dateFormat, section, task)
- [ ] **[OPTIONAL]** Glossary defines: DAU, MAU, MRR, ARPU, LTV at minimum
- [ ] **[OPTIONAL]** Change Log has version 1.0 entry

### Cross-Document (downstream consumers)
- [ ] **[REQUIRED]** Product Truth (§5, incl. feature groups + GF flows + AC traceability) is consumed directly — no intermediate (§Cross-Document)
- [ ] **[REQUIRED]** Product Truth (§5) lists **every** `UC-XXX` by ID — no `UC-001 to UC-008` ranges (§Cross-Document)
- [ ] **[REQUIRED]** Per-domain detail lives in §5 Product Truth (no separate per-domain files to maintain) (§Cross-Document)
- [ ] **[REQUIRED]** Screen Inventory from §8 seeds WF-XXX IDs (consumed at wireframe stage) (§Cross-Document)
- [ ] **[REQUIRED]** Competitor Matrix from §3 feeds differentiation context (consumed by Design Direction) (§Cross-Document)
- [ ] **[REQUIRED]** Functional Requirements (Step 6) will use `Overview.md` §2 architecture decisions to derive NFRs (§Cross-Document)
- [ ] **[REQUIRED]** Roadmap (Step 8) will reference PRD §5 for phase grouping (§Cross-Document)
