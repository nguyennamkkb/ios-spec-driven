# [Project Name] - Use Cases

## 1. Introduction

### 1.1 Purpose
This document describes how users interact with [Project Name] in real-world scenarios, including screen-level intent and cross-screen task flows that directly drive wireframe design.

### 1.2 Scope
Covers all primary and secondary use cases for MVP and post-MVP features. Each UC is mapped to screens and task flows to ensure wireframe completeness.

### 1.3 Document Conventions
- **UC-XXX**: Use Case (sequential: UC-001, UC-002)
- **AF-XXX.Y**: Alternative Flow (AF-001.1, AF-001.2)
- **AC-XXX.Y**: Acceptance Criterion (EARS notation: WHEN/IF/THEN)
- **WF-XXX**: Wireframe Screen (cross-references to Wireframes.md)
- **TF-XXX**: Task Flow (sequential: TF-001, TF-002)

---

## 2. User Stories by Feature Group

**DYNAMIC SECTIONS:** Read `PRD.md` → Create sections based on:
- Feature groups defined in overview
- User personas defined in overview
- MVP scope for current phase
- Screen inventory from PRD §8

### 2.1 [Feature Group Name - from PRD.md]

**Examples for different project types:**
- E-commerce: Authentication, Product Browsing, Search, Cart, Checkout, Payment, Profile, Admin
- SaaS: Dashboard, User Management, Projects, Reports, Settings, Billing
- Social: Authentication, Profile, Feed, Posts, Messaging, Notifications
- Fitness: Authentication, Workout Tracking, Progress, Social, Settings

#### [UC-XXX]: [Use Case Name]
**As a** [user type from PRD.md personas]  
**I want** [action]  
**So that** [benefit]

**Priority**: High / Medium / Low  
**Complexity**: High / Medium / Low

**Preconditions**:
- [List conditions that must be true before this UC]

**Main Flow**:
1. [Step 1 - User action]
2. [Step 2 - System response]
3. [Step 3 - User action]

**Alternative Flows**:
- **[AF-XXX.1]**: [Error scenario]
  - [How system handles it]
- **[AF-XXX.2]**: [Alternative scenario]
  - [System behavior]

**Postconditions**:
- [Expected state after completion]

**Acceptance Criteria**:
- **[AC-XXX.1]**: WHEN [trigger] THEN [behavior]
- **[AC-XXX.2]**: IF [condition] THEN [behavior]

**Screens Involved**: [WF-XXX, WF-XXX — list all screens this UC touches]  
**Primary Screen**: [WF-XXX — the screen where the main action happens]  
**Entry Point**: [How user reaches this UC — screen name or trigger]  
**Exit Point**: [Where user goes after completing this UC]

---

### 2.N [Additional Feature Groups - as needed]

**For complex projects, add sections as needed:**
```
### 2.2 [Feature Group 2]
### 2.3 [Feature Group 3]
...
```

**Scaling guidance:**
- Small project (< 5 core features): 1-2 sections, 3-5 UCs
- Medium project (5-10 features): 3-4 sections, 10-20 UCs
- Large project (10+ features): 5+ sections, 20+ UCs, consider breaking into multiple docs

---

## 3. Use Case to Screen Mapping

### 3.1 UC → Screen Matrix

**PURPOSE:** Every UC must trace to at least one screen. Every Wireframe screen must cover at least one UC. This matrix bridges user needs (UC) to UI design (WF).

| UC ID | UC Name | Screens Involved | Primary Screen | Entry | Exit |
|-------|---------|-------------------|---------------|-------|------|
| UC-001 | [Browse products] | WF-004, WF-005 | WF-004 | Splash | WF-005 |
| UC-002 | [Search] | WF-006, WF-004 | WF-006 | Home, Tab bar | WF-005 |
| UC-003 | [Add to cart] | WF-005, WF-008 | WF-005 | WF-005 | WF-008 |
| UC-008 | [Checkout] | WF-009, WF-010, WF-011 | WF-009 | WF-008 | WF-011 |

**Rules:**
- Every UC must map to at least 1 screen in the **Primary Screen** column
- Primary Screen = the screen where the user performs the main action of this UC
- Screens Involved = all screens the user passes through in this UC's flow
- Entry = where the user comes from (screen name or trigger like "push notification", "deep link")
- Exit = where the user goes after completing the UC

### 3.2 Screen → UC Coverage

**PURPOSE:** Verify no orphan screens exist. Every screen in Wireframes must serve at least one UC.

| Screen | UCs Covered | Primary UC | Secondary UCs | Screen Purpose |
|--------|------------|------------|---------------|----------------|
| WF-004 Home | UC-001, UC-002, UC-005 | UC-001 | UC-002, UC-005 | Discovery hub |
| WF-005 Product Detail | UC-001, UC-003 | UC-001 | UC-003 | Product information |
| WF-008 Cart | UC-003, UC-007 | UC-007 | UC-003 | Purchase management |
| WF-009 Checkout | UC-008 | UC-008 | — | Payment flow |

**Rules:**
- Every screen must cover at least 1 UC (orphans fail quality gate)
- Primary UC = the main UC this screen exists to serve
- Screen Purpose = one-line description of why this screen exists for users

---

## 4. Screen-Context Use Cases

**PURPOSE:** Define what users want WHEN they are ON a specific screen. This drives wireframe layout — primary actions become the screen's CTA, secondary actions become supporting UI elements.

**DYNAMIC SECTIONS:** Generate one subsection per screen from PRD Screen Inventory (§8) and UC→Screen Mapping (§3).

### 4.1 Home Screen (WF-004)

**Source UCs**: UC-001 (Browse products), UC-002 (Search), UC-005 (View recommendations)

**User Intent**: "I want to see what's relevant to me and quickly find what I need"

**Primary Action**:
- Browse content feed (CTA implicit — feed is the default view)

**Secondary Actions**:
- Search for specific item (search bar)
- Check notifications (notification icon)
- Access profile (profile avatar)
- View cart (cart icon with badge)
- Pull to refresh content

**Entry Points**:
- Splash screen (after login)
- Tab bar tap (from any tab)
- Push notification tap (deep link to specific content)

**Exit Points**:
- Product detail (tap item in feed)
- Search results (tap search bar)
- Cart (tap cart icon)
- Profile (tap profile)

**State Variations**:
- **First visit**: Show onboarding hints + empty feed prompt
- **Returning**: Show personalized feed with cached content
- **Offline**: Show cached feed with "last updated" banner
- **Error**: Show error message with retry button

---

### 4.N [Additional Screen-Context Use Cases]

**Generate one subsection per screen. Examples by app type:**

**E-commerce screens:**
- 4.1 Home (discovery, browsing)
- 4.2 Product Detail (evaluation, add to cart)
- 4.3 Search / Filter (finding specific items)
- 4.4 Cart (review, modify, proceed)
- 4.5 Checkout (shipping, payment)
- 4.6 Profile (orders, settings)

**SaaS screens:**
- 4.1 Dashboard (overview, quick actions)
- 4.2 Project List (browse, manage)
- 4.3 Project Detail (editing, collaboration)
- 4.4 Reports (viewing, exporting)
- 4.5 Settings (configuration, billing)

**Social screens:**
- 4.1 Feed (consume content, interact)
- 4.2 Profile (manage identity, view stats)
- 4.3 Create Post (compose, publish)
- 4.4 Messaging (conversations, notifications)
- 4.5 Explore (discover, search)

**Scaling guidance:**
- Small project (< 5 screens): Cover every screen
- Medium project (5-10 screens): Cover every screen, group similar secondary screens
- Large project (10+ screens): Cover every screen, prioritize complex screens with multiple UCs

---

## 5. Task Flows

**PURPOSE:** Map how users accomplish specific goals across screens. Each task flow traces a complete user journey from trigger to outcome, referencing specific screens (WF-XXX) and use cases (UC-XXX).

**DYNAMIC SECTIONS:** Generate one subsection per important user task. Prioritize MVP High-priority UCs.

### 5.1 [TF-XXX]: [Task Name — e.g., "Purchase a Product"]

**Trigger**: [What starts this flow — e.g., "User taps 'Add to Cart' on product detail"]
**Referenced UCs**: [UC-003, UC-008, UC-009]
**Referenced Screens**: [WF-005, WF-008, WF-009, WF-010, WF-011]

| Step | Screen | User Action | System Response | Decision Point |
|------|--------|-------------|-----------------|----------------|
| 1 | WF-005 [Product Detail] | Tap "Add to Cart" | Validate stock → Add item → Update cart badge | Stock OK? → Step 2 / Out of stock → Show error |
| 2 | WF-008 [Cart] | Review items | Show cart with item list and total | Continue? → Step 3 / Edit → Stay |
| 3 | WF-009 [Checkout] | Enter shipping info | Validate address | Valid? → Step 4 / Invalid → Highlight errors |
| 4 | WF-010 [Payment] | Confirm payment | Process payment | Success? → Step 5 / Fail → Error recovery |
| 5 | WF-011 [Confirmation] | View receipt | Show order summary | Done → Return to Home |

**Recovery Paths**:
- Payment failed → Retry / Change payment method / Cancel → Return to Cart (WF-008)
- Address validation failed → Highlight fields → Re-enter → Continue to Payment
- Cart empty → Show empty state → Suggest browsing → Return to Home (WF-004)

**Alternative Paths**:
- Apply promo code → Add discount → Recalculate total → Continue checkout
- Save for later → Move item to wishlist → Return to Cart

---

### 5.2 [TF-XXX]: [Login / Onboarding]

**Trigger**: [First app launch or expired session]
**Referenced UCs**: [UC-010, UC-011]

| Step | Screen | User Action | System Response | Decision Point |
|------|--------|-------------|-----------------|----------------|
| 1 | WF-001 [Splash] | Open app | Check auth state | Logged in? → Home / New user? → Onboarding |
| 2 | WF-002 [Onboarding] | Swipe through intro | Show feature highlights | Complete? → Step 3 / Skip? → Step 4 |
| 3 | WF-002 [Onboarding — Auth] | Tap "Get Started" | Show login options | Choose method? → Step 4 |
| 4 | WF-003 [IAP / Auth] | Authenticate | Verify credentials | Success? → Home / Fail? → Retry |

**Recovery Paths**:
- Auth failed → Show error → Retry / Forgot password / Try different method
- Network error → Show offline message → Cache credentials → Retry when online

---

### 5.N [Additional Task Flows]

**Generate task flows for major user tasks. Examples by app type:**

**E-commerce:** Purchase product, Search & filter, Manage cart, Track order, Return item
**SaaS:** Create project, Generate report, Invite collaborator, Export data, Manage billing
**Social:** Create post, Follow user, Send message, Manage notifications, Edit profile

**Scaling guidance:**
- Small project: 3-5 task flows (core MVP flows only)
- Medium project: 5-8 task flows (core + secondary flows)
- Large project: 8+ task flows (all major flows, group by user type)

**Task Flow Rules:**
- Every High-priority UC must be covered by at least one task flow
- Each step must reference a specific screen (WF-XXX)
- Every decision point must have a recovery path
- Task flows reference UC IDs — do not redefine behaviors already in §2

---

## 6. Scenarios

**DYNAMIC:** Generate scenarios based on actual UCs created in Section 2.

### 6.1 Happy Path Scenarios

**Generate one scenario per major UC:**

#### Scenario [N]: [UC-XXX] Happy Path
**Actor**: [From UC definition]  
**Goal**: [From UC definition]

**Steps**:
1. [Step 1 from UC main flow]
2. [Step 2 from UC main flow]
3. [Continue through all steps]

**Expected Outcome**: [UC postconditions achieved]

---

### 6.2 Edge Case Scenarios

**Generate based on alternative flows defined in UCs:**

#### Scenario [N]: [AF-XXX.1] - [Error Name]
**Actor**: [From UC]  
**Context**: [Error condition from alternative flow]

**Steps**:
1. [Steps leading to error]
2. [System error response]
3. [User recovery action]
4. [Resolution]

**Expected Outcome**: [Graceful handling as defined in AF]

---

### 6.3 Persona-Based Scenarios

**Generate based on personas from PRD.md:**

#### Scenario [N]: [Persona Name] - [Goal]
**Actor**: [Persona type]  
**Goal**: [What this persona wants to achieve]

**Steps**:
1. [Persona-specific steps]
2. [Using persona's context]

**Expected Outcome**: [Persona achieves goal]

---

**Scaling guidance:**
- Small project: 3-5 total scenarios
- Medium project: 8-12 scenarios covering major paths
- Large project: 15+ scenarios, group by persona or feature area

---

## 7. Use Case Priorities

### 7.1 Must-Have (MVP)
| ID | Use Case | Priority | Complexity | Effort | Primary Screen |
|----|----------|----------|------------|--------|----------------|
| UC-001 | [Use case name from PRD.md] | High | Medium | X days | WF-XXX |
| UC-002 | [Use case name] | High | Medium | X days | WF-XXX |

### 7.2 Should-Have (Post-MVP)
| ID | Use Case | Priority | Complexity | Effort | Primary Screen |
|----|----------|----------|------------|--------|----------------|
| UC-006 | [Feature name] | Medium | Medium | X days | WF-XXX |

### 7.3 Nice-to-Have (Future)
| ID | Use Case | Priority | Complexity | Effort | Primary Screen |
|----|----------|----------|------------|--------|----------------|
| UC-010 | [Feature name] | Low | Low | X days | WF-XXX |

---

## 8. User Journey Map

**DYNAMIC:** Generate journeys based on personas and UCs from PRD.md.

```
Persona 1 Journey:
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Entry     │ -> │   Action    │ -> │   Action    │ -> │   Exit      │
│  ([UC-XXX]) │    │  ([UC-XXX]) │    │  ([UC-XXX]) │    │   State     │
│   WF-XXX    │    │   WF-XXX    │    │   WF-XXX    │    │   WF-XXX    │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘

Persona 2 Journey:
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Entry     │ -> │   Action    │ -> │   Action    │ -> │   Exit      │
│  ([UC-XXX]) │    │  ([UC-XXX]) │    │  ([UC-XXX]) │    │   State     │
│   WF-XXX    │    │   WF-XXX    │    │   WF-XXX    │    │   WF-XXX    │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

**Scaling guidance:**
- Small project (< 3 personas): 2-3 journey diagrams
- Medium project (3-5 personas): 4-6 journey diagrams
- Large project (5+ personas): Group personas by role, create journey per group

**Journey mapping rules:**
1. Start from persona's entry point (app open, notification tap, etc.)
2. Map key actions through major UCs
3. End at meaningful exit state (goal achieved, transaction complete, etc.)
4. Include loop backs for recurring actions (daily usage patterns)
5. Reference WF-XXX screen IDs alongside UC-XXX use case IDs

---

## 9. Screen-Intent Summary

**PURPOSE:** Quick-reference table showing what every screen must support. Wireframe designers use this as the primary input.

| Screen (WF-ID) | Screen Name | User Intent | Primary Action | Secondary Actions | Key UCs |
|----------------|-------------|-------------|----------------|-------------------|---------|
| WF-001 | Splash | "Launch app quickly" | Wait for initialization | — | System |
| WF-002 | Onboarding | "Learn what this app does" | Complete onboarding | Skip, sign up | UC-010 |
| WF-004 | Home | "See what's relevant" | Browse feed | Search, notifications, cart, profile | UC-001, UC-002 |
| WF-005 | Product Detail | "Decide if I want this" | Add to cart | Save, share, review | UC-001, UC-003 |
| WF-008 | Cart | "Review and proceed" | Proceed to checkout | Edit quantity, remove item | UC-007, UC-003 |
| WF-009 | Checkout | "Complete my purchase" | Confirm order | Edit address, apply promo | UC-008 |

**Rules:**
- Every screen from Wireframes must appear in this table
- Primary Action = the one thing users must be able to do on this screen (1 per screen)
- Secondary Actions = additional actions available (1-5 per screen)
- User Intent = first-person statement of why the user is on this screen
- Key UCs = which UCs from §2 are served by this screen

---

**Document Version**: 1.0
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: PRD.md