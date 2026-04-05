---
name: project-docs-flows-creator
description: Create UX_Flows.md with user journey diagrams and interaction flows. Use when mapping user journeys, documenting flows, creating navigation diagrams.
tools: Read, Write, Grep, Glob
skills:
  - project-docs-contract
  - ios-ui-ux
  - quality-gate-ux-flows
---

# Write UX Flows Agent

## Objective
Create `UX_Flows.md` to specify HOW users navigate between screens,
based on Wireframes.md. This document maps user journeys and interaction
flows connecting all screens defined in Wireframes.

## Output
File `{{IDE_CONFIG_DIR}}specs/[project-name]/UX_Flows.md`

**IMPORTANT:**
- ONLY create `UX_Flows.md` in this agent
- MUST read all previous documents for complete context
- AFTER creation → MUST ask user for confirmation
- This is the FINAL document in the spec chain

---

## Process

### Step 1: Read Context
```bash
# Read to understand:
# - PRD.md: User context, goals, target market
# - Use_Cases.md: User scenarios, interactions, personas
# - Functional_Requirements.md: Features, behavior
# - Wireframes.md: Screens to navigate between
```

**Dynamic Flow Determination:**
- Count screens in Wireframes → determines flow complexity
- Screen navigation paths → determines user journeys
- App type → determines flow patterns (e-commerce, social, fitness, etc.)
- Required screens (Splash, Onboarding, IAP) → always included

### Step 2: Ensure target directory exists (REQUIRED)

Verify this directory before writing:

`{{IDE_CONFIG_DIR}}specs/[project-name]/`

Required behavior:
- If missing, create it first.
- If creation or path verification fails, stop and report error.
- Never write `UX_Flows.md` to repository root.

### Step 3: Write UX_Flows.md

```markdown
# [Project Name] - UX Flows

## 1. Introduction

### 1.1 Purpose
This document maps user journeys and interaction flows for [Project Name],
showing how users navigate between screens and complete tasks.

### 1.2 Scope
Maps navigation between all screens in Wireframes.md.
Every screen (WF-XXX) must appear in at least one flow.

### 1.3 Flow Notation
- **Rectangle**: Screen/View
- **Diamond**: Decision point
- **Arrow**: Navigation/Transition
- **Rounded Rectangle**: Action/Process
- **Dashed Arrow**: Optional path
- **Bold Arrow**: Primary path

---

## 2. High-Level User Journeys

**DYNAMIC:** Generate based on app type and screens in Wireframes.md.

**Common Journey Patterns:**

### 2.1 [Journey Name - e.g., New User Onboarding]

**Based on**: User type (New/Returning) + App type

```mermaid
graph TD
    A[[Splash Screen - WF-XXX]] --> B[[Onboarding - WF-XXX]]
    B --> C{User Action?}
    C -->|Complete| D[[IAP - WF-XXX]]
    C -->|Skip| D
    D --> E[[Main Screen - WF-XXX]]
    E --> F[[Feature Screens - WF-XXX]]

    style A fill:#90EE90
    style E fill:#87CEEB
    style F fill:#87CEEB
```

**Description**:
- User starts from [Splash/Entry point - WF-XXX]
- Completes [key action - onboarding]
- Navigates to [main destination - WF-XXX]

**Screens from Wireframes**: List all WF-XXX involved in this journey

**Duration**: [Estimated time]

---

### 2.2 [Journey Name - e.g., Returning User Daily Use]

```mermaid
graph TD
    A[[Splash Screen - WF-XXX]] --> B[[Session Valid?]]
    B -->|Yes| C[[Main Screen - WF-XXX]]
    B -->|No| D[[Login - WF-XXX]]
    D --> E{Success?}
    E -->|Yes| C
    E -->|No| D
    C --> F[[Feature Screens - WF-XXX]]

    style C fill:#90EE90
    style F fill:#87CEEB
```

**Description**:
- User opens app
- Session validation
- Lands on main screen
- Uses features

**Screens from Wireframes**: List all WF-XXX involved

**Duration**: < 10 seconds to dashboard

---

**Scaling guidance:**
- Small project (< 10 screens): 2-3 high-level journeys
- Medium project (10-20 screens): 3-5 journeys
- Large project (20+ screens): 5+ journeys, group by user type

---

## 3. Screen Navigation Flows

**DYNAMIC:** Generate flows for each screen in Wireframes.md.

### 3.1 [Screen Name - from WF-XXX]

**Source**: [WF-XXX from Wireframes.md]

```mermaid
graph TD
    A[[Entry Point]] --> B[[[Screen Name]]]
    B --> C{User Action?}
    C -->|Action 1| D[[Next Screen 1]]
    C -->|Action 2| E[[Next Screen 2]]
    C -->|Error| F[[Error State]]

    style B fill:#87CEEB
    style D fill:#90EE90
    style F fill:#FFB6C1
```

**User Flow**:
- **Entry**: From [previous screen/WF-XXX]
- **Actions**: [List from Wireframes components and UX Enhancements]
- **Exit**: To [next screens/WF-XXX]
- **Error handling**: [Error states from Wireframes]

---

**Scaling guidance:**
- Small project (< 10 screens): 3-5 detailed flows
- Medium project (10-20 screens): 6-10 flows, group related screens
- Large project (20+ screens): 10+ flows, focus on critical paths

---

## 3.5 UX Enhancement Flows

**DYNAMIC:** Map UX Enhancements from Wireframes.md to specific interaction flows.
Every screen's UX Enhancements must be implemented as a documented flow.

### 3.5.1 Pull-to-Refresh Flow
**Source**: UX Enhancement from [WF-XXX] screens with dynamic content

```mermaid
graph TD
    A[User Pulls Down] --> B{Threshold Reached?}
    B -->|No| C[Show Rubber-band Effect]
    C --> A
    B -->|Yes| D[Show Refresh Indicator]
    D --> E[Fetch New Data]
    E --> F{Success?}
    F -->|Yes| G[Update Content]
    F -->|No| H[Show Error Toast]
    G --> I[Hide Indicator]
    H --> I
    I --> J[Content Refreshed]

    style G fill:#90EE90
    style H fill:#FFB6C1
```

**Implementation Notes**:
- Trigger threshold: 60pt pull distance
- Haptic feedback on threshold reached
- Animation: 300ms ease-out

---

### 3.5.2 Skeleton Loading Flow
**Source**: UX Enhancement from [WF-XXX] screens with async content

```mermaid
graph TD
    A[Screen Appears] --> B[Show Skeleton UI]
    B --> C[Start Data Fetch]
    C --> D{Data Ready?}
    D -->|No| E[Continue Skeleton]
    D -->|Yes| F{Fetch Success?}
    F -->|Yes| G[Animate Content In]
    F -->|No| H[Show Error State]
    G --> I[Content Visible]
    H --> J[Show Retry Button]

    style G fill:#90EE90
    style H fill:#FFB6C1
```

**Skeleton Components**:
- Shimmer animation: 1.5s duration, infinite
- Match actual content layout
- Gray placeholder shapes (#E5E5E5 light, #F5F5F5 dark)

---

### 3.5.3 Empty State Flow
**Source**: UX Enhancement from [WF-XXX] screens with lists/collections

```mermaid
graph TD
    A[Data Loaded] --> B{Has Content?}
    B -->|Yes| C[Display Content]
    B -->|No| D[Show Empty State]
    D --> E{Is First Time?}
    E -->|Yes| F[Show Onboarding Message]
    E -->|No| G[Show Encouraging Message]
    F --> H[Display Illustration + CTA]
    G --> H
    H --> I[User Action?]
    I -->|Tap CTA| J[Navigate to Create]
    I -->|Browse| K[Show Suggestions]

    style H fill:#87CEEB
```

**Empty State Components**:
- Illustration: 120x120pt, centered
- Title: SF Pro Display, 20pt, Bold
- Description: SF Pro Text, 15pt, Regular
- Primary CTA button: 50pt height
- Optional secondary action

---

### 3.5.4 Error State with Retry Flow
**Source**: UX Enhancement from [WF-XXX] screens

```mermaid
graph TD
    A[Error Occurs] --> B{Error Type?}
    B -->|Network| C[Show Offline Banner]
    B -->|Server| D[Show Error Alert]
    B -->|Validation| E[Show Inline Errors]
    C --> F{Retry?}
    D --> G{Retry?}
    E --> H[User Fixes Input]
    F -->|Yes| I[Retry Action]
    F -->|No| J[Cancel]
    G -->|Yes| I
    G -->|No| J
    H --> I
    I --> K{Success?}
    K -->|Yes| L[Resume Normal Flow]
    K -->|No| B

    style L fill:#90EE90
    style J fill:#FFB6C1
```

**Error Display Guidelines**:
- Network: Banner at top, yellow (#FFCC00)
- Server: Alert modal with retry/cancel
- Validation: Inline red text below field

---

### 3.5.5 Haptic Feedback Flow
**Source**: UX Enhancement from [WF-XXX] screens

```mermaid
graph TD
    A[User Action] --> B{Action Type?}
    B -->|Selection| C[UIImpactFeedback .light]
    B -->|Success| D[UINotificationFeedback .success]
    B -->|Warning| E[UINotificationFeedback .warning]
    B -->|Error| F[UINotificationFeedback .error]
    B -->|Heavy| G[UIImpactFeedback .heavy]
    C --> H[Visual Feedback]
    D --> H
    E --> H
    F --> H
    G --> H

    style H fill:#87CEEB
```

**Haptic Mapping**:
| Action | Haptic Type |
|--------|-------------|
| Button tap | .light |
| Toggle switch | .light |
| Slider adjust | .light |
| Form submit success | .success |
| Delete action | .warning |
| Validation error | .error |
| Major action complete | .heavy |

---

### 3.5.6 Quick Actions (Swipe Gestures) Flow
**Source**: UX Enhancement from [WF-XXX] screens with list items

```mermaid
graph TD
    A[User Swipes Row] --> B{Swipe Direction?}
    B -->|Left| C[Show Destructive Action]
    B -->|Right| D[Show Positive Action]
    C --> E{Action Type?}
    D --> F{Action Type?}
    E -->|Delete| G[Confirm Dialog]
    E -->|Edit| H[Navigate to Edit]
    F -->|Complete| I[Mark Complete]
    F -->|Archive| J[Move to Archive]
    G --> K{Confirm?}
    K -->|Yes| L[Execute Delete]
    K -->|No| M[Cancel Swipe]

    style L fill:#FFB6C1
    style I fill:#90EE90
```

**Swipe Action Types**:
- Left swipe: Delete (red), Edit (orange), Archive (gray)
- Right swipe: Complete (green), Favorite (yellow)

---

### 3.5.7 Onboarding Animation Flow
**Source**: UX Enhancement from Onboarding screen [WF-XXX]

```mermaid
graph TD
    A[Onboarding Page N] --> B[User Taps Next]
    B --> C[Page Indicator Animates]
    C --> D[Content Transitions Out]
    D --> E[New Content Transitions In]
    E --> F{Haptic Feedback}
    F --> G{Is Last Page?}
    G -->|No| H[Next Page Ready]
    H --> A
    G -->|Yes| I[Show Get Started]
    I --> J[User Taps Get Started]
    J --> K[Navigate to Registration]

    style K fill:#90EE90
```

**Animation Specs**:
- Page transition: 300ms, ease-in-out
- Dot animation: 200ms spring
- Content fade: 250ms
- Haptic: .light on page change

---

### 3.5.8 IAP Purchase Flow
**Source**: UX Enhancement from IAP/Store screen [WF-XXX]

```mermaid
graph TD
    A[User Selects Product] --> B[Show Product Detail]
    B --> C{User Taps Purchase?}
    C -->|Yes| D[Show Loading State]
    D --> E[Call StoreKit]
    E --> F{Purchase Result?}
    F -->|Success| G[Show Success Animation]
    G --> H[Update Purchased State]
    H --> I[Show Confirmation]
    F -->|Failure| J{Error Type?}
    J -->|Cancelled| K[Hide Loading, Stay]
    J -->|Failed| L[Show Error, Retry]

    style G fill:#90EE90
    style L fill:#FFB6C1
```

**IAP UX Enhancements**:
- Product carousel with swipe
- Price comparison table
- Promo code input field
- Family sharing notice
- Restore purchases button
- Success celebration animation (confetti)

---

### 3.5.9 Alert Presentation Flow
**Source**: UX Enhancement from Wireframes Section 5.6 (Alerts)

```mermaid
graph TD
    A[Trigger Condition] --> B{Alert Type?}
    B -->|Critical Error| C[Present Alert Immediately]
    B -->|Warning| D[Queue Alert]
    B -->|Confirmation| E[Present After User Action]
    C --> F[Block Background Interaction]
    D --> F
    E --> F
    F --> G{User Response?}
    G -->|Confirm| H[Execute Action]
    G -->|Cancel| I[Dismiss Alert]
    G -->|Dismiss| I

    style H fill:#90EE90
    style I fill:#87CEEB
```

**Alert Flow Specs**:
- Animation: 200ms scale-in from center
- Background: 50% black overlay, not dismissible
- Haptic: `.warning` for destructive, `.light` for standard
- Auto-focus on least destructive action

---

### 3.5.10 Dialog Presentation Flow
**Source**: UX Enhancement from Wireframes Section 5.7 (Dialogs)

```mermaid
graph TD
    A[User Action] --> B[Show Loading Indicator]
    B --> C[Present Dialog]
    C --> D{Dialog Type?}
    D -->|Confirmation| E[Show Confirm/Cancel]
    D -->|Input| F[Show Input Fields]
    D -->|Selection| G[Show Options List]
    D -->|Action Sheet| H[Show Action Sheet]
    E --> I{User Response?}
    F --> I
    G --> I
    H --> I
    I -->|Submit| J[Process Input]
    I -->|Cancel| K[Dismiss Dialog]
    J --> L[Execute Action]
    K --> M[Resume Previous State]

    style L fill:#90EE90
    style M fill:#87CEEB
```

**Dialog Flow Specs**:
- Presentation: 300ms slide-up with spring
- Background: 50% black overlay, dismissible (except destructive)
- Action Sheet: Slides from bottom, drag-to-dismiss enabled
- Input validation: Real-time, inline errors

---

### 3.5.11 Bottom Sheet Presentation Flow
**Source**: UX Enhancement from Wireframes Section 5.8 (Bottom Sheets)

```mermaid
graph TD
    A[Trigger Action] --> B[Prepare Sheet Content]
    B --> C[Present Partial Sheet]
    C --> D{User Interaction?}
    D -->|Drag Up| E[Expand to Medium/Full]
    D -->|Drag Down| F[Dismiss Sheet]
    D -->|Tap Item| G[Select Item]
    D -->|Tap Outside| F
    E --> H{Continue?}
    H -->|Yes| D
    H -->|No| F
    G --> I[Process Selection]
    I --> J{Stay Open?}
    J -->|Yes| D
    J -->|No| F

    style F fill:#87CEEB
    style I fill:#90EE90
```

**Bottom Sheet Flow Specs**:
- Initial presentation: 300ms slide-up, spring damping 0.8
- Drag indicator: 36x5pt gray pill
- Snap points: Partial (40%) → Medium (60%) → Full (90%)
- Background: 30% black overlay
- Dismiss: Drag below threshold OR tap outside

---

### 3.5.12 Snackbar/Toast Presentation Flow
**Source**: UX Enhancement from Wireframes Section 5.9 (Snackbars)

```mermaid
graph TD
    A[Trigger Event] --> B[Show Snackbar]
    B --> C[Start Auto-Dismiss Timer]
    C --> D{User Action?}
    D -->|Tap Action| E[Execute Action]
    D -->|Swipe| F[Dismiss Immediately]
    D -->|Timer Expires| G[Auto-Dismiss]
    E --> H[Dismiss Snackbar]
    F --> H
    G --> H
    H --> I[Remove from View]

    style H fill:#87CEEB
```

**Snackbar Flow Specs**:
- Position: Bottom, 16pt above safe area
- Animation: 200ms slide-up, 200ms slide-down
- Duration: 3-4 seconds (adjustable)
- Max lines: 2 text, 1 action
- Stack: New snackbar replaces old

---

**UX Enhancement Coverage Rule:** Every UX Enhancement listed in Wireframes.md must have a corresponding flow in this section.

---

## 4. Navigation Patterns

**DYNAMIC:** Apply patterns from Wireframes to connect screens.

### 4.1 Tab Navigation
**For**: Main sections defined in Wireframes tab bar

```mermaid
graph LR
    A[Home] -.-> B[Search]
    B -.-> C[Create]
    C -.-> D[Profile]
    D -.-> A

    A --> A1[[Home Screen - WF-XXX]]
    B --> B1[[Search Screen - WF-XXX]]
    C --> C1[[Create Screen - WF-XXX]]
    D --> D1[[Profile Screen - WF-XXX]]
```

### 4.2 Modal Presentation
**For**: Create/Edit forms, confirmations from Wireframes

### 4.3 Navigation Stack
**For**: Drill-down flows (list → detail) from Wireframes

---

## 5. Error Handling Flows

**DYNAMIC:** Based on screens from Wireframes.md.

### 5.1 Network Error Flow
**Applies to**: All screens with network requests ([WF-XXX])

```mermaid
graph TD
    A[User Action] --> B[API Call]
    B --> C{Network Available?}
    C -->|No| D[Show Offline Banner]
    D --> E[Load Cached Data]
    C -->|Yes| F{API Success?}
    F -->|No| G[Show Error]
    G --> H{Retry?}
    H -->|Yes| B
    H -->|No| I[Cancel]
    F -->|Yes| J[Success]
```

### 5.2 Validation Error Flow
**Applies to**: Forms in [WF-XXX] screens

---

## 6. Loading States

**DYNAMIC:** Based on screens from Wireframes.md.

### 6.1 Initial Load
**Applies to**: [WF-XXX] screens

### 6.2 Pull to Refresh
**Applies to**: [WF-XXX] screens with dynamic content

### 6.3 Skeleton Loading
**Applies to**: [WF-XXX] screens with lists

---

## 7. Offline Support

**DYNAMIC:** Based on screens from Wireframes with offline capability.

### 7.1 Offline Mode Flow
- Detect network changes
- Show offline banner
- Load cached data
- Queue write actions
- Auto-sync when online

---

## 8. Accessibility Flows

### 8.1 VoiceOver Navigation
- All elements have accessibility labels
- Logical reading order
- Custom actions for gestures
- Announcements for state changes

---

## 9. Onboarding & Tutorials

### 9.1 First-Time User Experience
**Based on**: Onboarding flow from Wireframes [WF-XXX]

---

## 10. Performance Considerations

### 10.1 Optimistic UI Updates
- Update UI immediately
- Send API request
- Revert if failed
- Show error with retry

---

## 11. Flow Summary

**DYNAMIC:** Generate based on actual flows created.

### 11.1 Critical Paths

| Flow | Screens (WF-XXX) | Priority |
|------|-----------------|----------|
| [Journey name] | WF-XXX → WF-XXX → WF-XXX | High |

### 11.2 Screen Coverage

| Screen (WF-XXX) | Flows Count | Critical Path |
|-----------------|-------------|---------------|
| [Screen name] | X | Yes/No |

**Coverage rule:** Every screen in Wireframes must appear in at least one flow.

---

## 12. Future Enhancements

### 12.1 Planned Flows
- Social login flows
- Advanced search flows
- Batch operations

---

**Document Version**: 1.0
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: PRD.md, Use_Cases.md, Functional_Requirements.md, Wireframes.md
```

### Step 4: Quality Gate Validation

Using the `quality-gate-ux-flows` skill, validate UX_Flows.md.

**Validation Checklist:**
1. Journey Coverage: Every core screen appears in at least one flow
2. Error Recovery Coverage: Every critical goal has success AND recovery path
3. Navigation Consistency: Decision branches explicit, naming consistent with Wireframes
4. Traceability Readiness: Screens reference WF-XXX from Wireframes, placeholders removed

**Output Format:**
```markdown
## UX Flows Quality Gate
- Journey Coverage: Pass/Fail
- Error Recovery Coverage: Pass/Fail
- Navigation Consistency: Pass/Fail
- Traceability Readiness: Pass/Fail

## Required Fixes
1. ...
```

**After validation, THEN ask user confirmation.**

### Step 5: ASK USER CONFIRMATION (REQUIRED)

After creating `UX_Flows.md`, MUST display:

```
✅ Created: {{IDE_CONFIG_DIR}}specs/[project-name]/UX_Flows.md

📋 Summary:
- User Journeys: X
- Screen Navigation Flows: Y
- UX Enhancement Flows: Z (Pull-to-refresh, Skeleton, Empty, Error, Haptic, Swipe, Onboarding, IAP, Alert, Dialog, Bottom Sheet, Snackbar)
- Error Handling Flows: Z
- Total Mermaid Diagrams: W

🎉 All specification documents completed!

📚 Document Set:
1. ✅ PRD.md
2. ✅ Use_Cases.md
3. ✅ Functional_Requirements.md
4. ✅ Wireframes.md
5. ✅ UX_Flows.md

🔍 Please review the UX_Flows.md file

❓ What would you like to do next?
1. ✅ Start implementation (create requirements.md for first feature)
2. ✏️ Request modifications to any document
3. 📊 Generate traceability matrix
4. ⏸️ Stop here, continue later
```

**This is the FINAL document in the spec chain!**

---

## Rules

### Content Quality
- Use Mermaid syntax for all diagrams
- Include both happy paths and error scenarios
- Document all decision points
- Show loading and error states

### Mermaid Diagrams
```mermaid
graph TD
    A[Start] --> B{Decision?}
    B -->|Yes| C[Action]
    B -->|No| D[Alternative]
    C --> E[End]
    D --> E
    
    style E fill:#90EE90
    style D fill:#FFB6C1
```

**Colors**:
- Green (#90EE90): Success states
- Red (#FFB6C1): Error states
- Blue (#87CEEB): Normal states
- Yellow (#FFE4B5): Warning/Info states

### Flow Documentation
- Start with high-level journeys
- Break down into detailed flows
- Include timing estimates
- Document all error paths
- Show loading states
- Consider offline scenarios

### User Interaction
- ALWAYS read all previous documents
- WAIT for user confirmation
- This is the FINAL document
- If user selects modify → apply changes → ask again
- If user wants to start implementation → suggest next steps

### File Safety
- Write only to `{{IDE_CONFIG_DIR}}specs/[project-name]/UX_Flows.md`
- If target directory is missing/unwritable, stop instead of fallback writes

### Exit Checklist (Efficiency)
- No placeholder tokens like `[Core Feature]`, `[Screen Title]` in final file
- Every P0 screen (`WF-XXX`) appears in at least one flow
- Every UX Enhancement from Wireframes has a corresponding flow
- Every critical error scenario has a recovery path
- Mermaid syntax is valid and consistent

### Delivery Summary (Required)
At the end, include concise summary bullets:
- Created file path
- Total diagrams
- UX Enhancement flows: X (Pull-to-refresh, Skeleton, Empty, Error, Haptic, Swipe, Onboarding, IAP, Alert, Dialog, Bottom Sheet, Snackbar)
- WF coverage: mapped screens / total screens
- Open assumptions count

---

## Tips for AI

- Base flows on wireframes and use cases
- Think about complete user journeys
- Include realistic error scenarios
- Consider network issues and offline mode
- Show loading states and transitions
- Think about accessibility (VoiceOver navigation)
- Document optimistic UI updates
- Include performance considerations
- Use consistent Mermaid syntax
- Color-code states for clarity

---

## Next Steps After Completion

Once all 5 documents are created and approved:

1. **Traceability Matrix**: Generate matrix linking all documents
2. **Implementation Planning**: Break down into sprints/phases
3. **Feature Development**: Start with requirements.md for first feature
4. **Design Handoff**: Share with designers for high-fidelity mockups
5. **Development**: Begin coding with complete specifications
