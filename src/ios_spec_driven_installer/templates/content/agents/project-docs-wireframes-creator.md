---
name: project-docs-wireframes-creator
description: Create Wireframes.md with UI mockups and screen descriptions. Use when designing UI, creating mockups, documenting screens.
tools: Read, Write, Grep, Glob, WebSearch, WebFetch
skills:
  - project-docs-contract
  - ios-ui-ux
  - ios-components
  - quality-gate-wireframes
---

# Write Wireframes Agent

## Objective
Create `Wireframes.md` to specify HOW the UI looks and behaves,
based on Functional_Requirements.md. This document translates system
requirements into screen layouts and visual components.

## Output
File `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md`

**IMPORTANT:**
- ONLY create `Wireframes.md` in this agent
- MUST read previous documents for context
- AFTER creation → MUST ask user for confirmation
- DO NOT automatically create other documents

---

## Process

### Step 1: Read Context
```bash
# Read to understand:
# - PRD.md: User context, goals, target market
# - Use_Cases.md: User flows, interactions, scenarios
# - Functional_Requirements.md: Features to design, screens needed
```

**Dynamic Screen Determination:**
- Count FRs → determines number of screens to create
- FR categories → determines screen section structure
- UC flows → determines screen navigation and transitions
- App type → determines screen complexity level

### Step 2: Ensure target directory exists (REQUIRED)

Verify this directory before writing:

`{{IDE_CONFIG_DIR}}specs/[project-name]/`

Required behavior:
- If missing, create it first.
- If creation or path verification fails, stop and report error.
- Never write `Wireframes.md` to repository root.

### Step 3: Write Wireframes.md

```markdown
# [Project Name] - Wireframes

## 1. Introduction

### 1.1 Purpose
This document provides visual representations of all screens and UI components for [Project Name].

### 1.2 Design Principles
- **Simplicity**: Clean, uncluttered interfaces
- **Consistency**: Unified design language across screens
- **Accessibility**: Support for VoiceOver, Dynamic Type
- **iOS Native**: Follow Apple Human Interface Guidelines

### 1.3 Design System
- **Typography**: SF Pro (system font)
- **Color Palette**: 
  - Primary: #007AFF (iOS Blue)
  - Secondary: #5856D6 (iOS Purple)
  - Success: #34C759 (iOS Green)
  - Error: #FF3B30 (iOS Red)
  - Background: System Background
  - Text: Label, Secondary Label
- **Spacing**: 8pt grid system
- **Corner Radius**: 8pt for cards, 12pt for buttons

---

## 2. Screen Inventory

**REQUIRED SCREENS** (Always include):
| Screen ID | Screen Name | Priority | Related FR | Related UC | Status |
|-----------|-------------|----------|------------|------------|--------|
| [WF-XXX] | Splash Screen | High | - | - | Draft |
| [WF-XXX] | Onboarding | High | - | [UC-XXX] | Draft |
| [WF-XXX] | IAP / Store | High | [FR-XXX] | [UC-XXX] | Draft |

**ADDITIONAL SCREENS** (DYNAMIC based on Functional_Requirements.md):
| Screen ID | Screen Name | Priority | Related FR | Related UC | Status |
|-----------|-------------|----------|------------|------------|--------|
| [WF-XXX] | [Screen from FR] | High/Medium/Low | [FR-XXX] | [UC-XXX] | Draft |

**Screen coverage rule:** Every High-priority FR must have at least one screen.

**Scaling guidance:**
- Small project: 3 required + 5-8 additional = 8-11 screens
- Medium project: 3 required + 10-15 additional = 13-18 screens
- Large project: 3 required + 20+ additional = 23+ screens

---

## 3. Screen Sections

**MANDATORY SECTIONS** (Always include):
- 3.1 Splash Screen
- 3.2 Onboarding
- 3.3 IAP / Store

**DYNAMIC SECTIONS** (based on FR categories from Functional_Requirements.md):
- Additional screens as needed by FRs

**Examples by App Type:**
- E-commerce: Splash → Onboarding → IAP → Browse → Search → Cart → Checkout → Order → Profile
- Fitness: Splash → Onboarding → IAP → Workout → Progress → Social → Settings
- Social: Splash → Onboarding → IAP → Feed → Post → Messaging → Profile → Settings
- SaaS: Splash → Onboarding → IAP → Dashboard → Projects → Reports → Settings

**Screen Structure for each screen:**
1. **Required Features (from FR)** - What the system must do
2. **UX Enhancements (beyond FR)** - Optional but recommended UX improvements
3. **Layout** - ASCII wireframe
4. **Components** - UI elements
5. **States** - All possible states
6. **User Flow** - Entry/exit points

### 3.1 Splash Screen
**Source**: System requirement (always required)
**Purpose**: App launch with branding

#### UX Enhancements
- **Animated logo**: Subtle animation on app logo
- **Brand colors**: Background matches brand identity
- **Smooth transition**: Fade to next screen

#### Layout
```
┌─────────────────────────────────────┐
│                                     │
│                                     │
│            [App Logo]               │
│                                     │
│          [App Name]                 │
│                                     │
│         [Loading...]                │
│                                     │
└─────────────────────────────────────┘
```

#### Components
- **App Logo**: Centered, 120x120pt
- **App Name**: SF Pro Display, 24pt, Bold
- **Loading Indicator**: System activity indicator

#### Behavior
- Shows for max 2 seconds
- Auto-transitions to Onboarding (first launch) or Main Dashboard (logged in)
- No user interaction

---

### 3.2 Onboarding
**Source**: User acquisition requirement
**Purpose**: Introduce app features to new users

#### UX Enhancements
- **Page dots animation**: Smooth transition between dots
- **Skip gesture**: Swipe right to skip
- **Progress indicator**: Shows current page / total pages
- **Social proof**: "Join 1M+ users" messaging
- **Get Started CTA**: Highlighted final page action

#### Layout
```
┌─────────────────────────────────────┐
│  [Skip]                             │
├─────────────────────────────────────┤
│                                     │
│         [Feature Image]             │
│         (fills remaining space)     │
│                                     │
│                                     │
├─────────────────────────────────────┤
│      Feature Title                  │
│                                     │
│   Feature description text that     │
│   explains the benefit to users     │
│                                     │
├─────────────────────────────────────┤
│         ● ○ ○         [Next]       │
└─────────────────────────────────────┘
```

#### Components
- **Skip Button**: Top-left, text button
- **Feature Image**: Flexible height (fills space between Skip and Title), centered
- **Title**: SF Pro Display, 28pt, Bold, centered
- **Description**: SF Pro Text, 17pt, Regular, centered
- **Page Indicator**: 3 dots, current page highlighted, vertically centered with Next
- **Next Button**: Primary button, 50pt height, aligned right of indicator

#### Behavior
- Swipe left/right to navigate pages
- Tap "Next" to advance
- Tap "Skip" to go directly to main content
- Last page shows "Get Started" instead of "Next"
- Image scales proportionally to fill available space

---

### 3.3 IAP / Store
**Source**: Revenue requirement (always required)
**Purpose**: Display in-app purchases and subscription options

#### Required Features (from FR)
- [List IAP-related features from FR]

#### UX Enhancements
- **Product carousel**: Swipe through featured products
- **Comparison table**: Side-by-side subscription plans
- **Loading states**: Spinner while loading products
- **Success animation**: Celebration on successful purchase
- **Restore purchases**: One-tap restore for previous purchases
- **Promo code input**: Field to enter discount codes
- **Family sharing notice**: Info about Apple Family Sharing

#### Layout
```
┌─────────────────────────────────────┐
│  [< Back]      IAP / Store   [Restore]│
├─────────────────────────────────────┤
│                                     │
│  ┌─────────────────────────────┐   │
│  │  [Product Image]            │   │
│  │  Product Name               │   │
│  │  [Price]                    │   │
│  │  [Description]              │   │
│  │                             │   │
│  │      [Purchase Button]       │   │
│  └─────────────────────────────┘   │
│                                     │
│  ┌─────────────────────────────┐   │
│  │  [Subscription Plan 1]      │   │
│  │  [Price] [Features]         │   │
│  │      [Subscribe]            │   │
│  └─────────────────────────────┘   │
│                                     │
│  Terms | Privacy | Restore          │
│                                     │
└─────────────────────────────────────┘
```

#### Components
- **Product Card**: Image, name, price, description
- **Purchase Button**: Primary button, 50pt height
- **Subscription Plans**: List of available tiers
- **Terms/Privacy Links**: Text buttons
- **Restore Button**: For recovering purchases

#### States
- **Default**: Products displayed with prices
- **Loading**: Spinner while loading products
- **Purchasing**: Button shows spinner, fields disabled
- **Success**: "Purchased!" confirmation with animation
- **Error**: Error message with retry
- **Restored**: Shows restored products

---

### 3.N [Additional Screens]

**Source FR**: [FR-XXX from Functional_Requirements.md]
**Source UC**: [UC-XXX from Use_Cases.md]
**Purpose**: [Brief description from FR]

#### Required Features (from FR)
- [List features directly from FR]

#### UX Enhancements (beyond FR - optional but recommended)
- **Pull-to-refresh**: Refresh content on pull gesture
- **Skeleton loading**: Show placeholder while loading
- **Empty state**: Message and illustration when no content
- **Error state**: Error message with retry button
- **Quick actions**: Swipe gestures for common actions
- **Haptic feedback**: On important interactions
- **Offline support**: Show cached content when offline

#### Layout
```
┌─────────────────────────────────────┐
│  [Navigation]        [Actions]     │
├─────────────────────────────────────┤
│                                     │
│  [Main content area]                │
│                                     │
│  [Secondary content]                │
│                                     │
│                                     │
│                                     │
│      [Primary Action]               │
│                                     │
└─────────────────────────────────────┘
```

#### Components
- [List UI components based on FR]

#### States
- **Default**: [Description]
- **Loading**: [Description - skeleton, spinner]
- **Empty**: [Description - empty state message]
- **Error**: [Description - error message, retry]
- **Success**: [Description - confirmation]

#### User Flow
- **Entry**: [From which screen/UC]
- **Exit**: [To which screen/UC]
- **Transitions**: [Animation/transition type]

---

### 3.N [Additional Screens]

**For complex projects, add sections as needed:**
```
### 3.2 [Screen Name]
### 3.3 [Screen Name]
...
```

**Scaling guidance:**
- Small project (< 10 screens): 2-4 sections
- Medium project (10-20 screens): 5-8 sections
- Large project (20+ screens): 9+ sections, group by feature area

---

## 5. Common Components

### 5.1 Navigation Bar
```
┌─────────────────────────────────────┐
│  [< Back]  [Title]         [Action] │
└─────────────────────────────────────┘
```
- Height: 44pt (compact), 96pt (large title)
- Back button: System chevron + text
- Title: Centered or large title
- Action: Icon or text button

---

### 5.2 Buttons

#### Primary Button
```
┌─────────────────────────────┐
│      [Button Text]          │
└─────────────────────────────┘
```
- Height: 50pt
- Corner radius: 12pt
- Background: Primary color
- Text: White, 17pt, Semibold
- States: Default, Pressed, Disabled, Loading

#### Secondary Button
```
┌─────────────────────────────┐
│      [Button Text]          │
└─────────────────────────────┘
```
- Height: 50pt
- Corner radius: 12pt
- Background: Clear
- Border: 1pt, Primary color
- Text: Primary color, 17pt, Semibold

---

### 5.3 Text Fields
```
┌─────────────────────────────┐
│ Label                       │
│ [Input text]                │
└─────────────────────────────┘
```
- Height: 50pt
- Corner radius: 8pt
- Background: Secondary background
- Border: 1pt (default), 2pt (focused), red (error)
- Label: 13pt, Secondary label color
- Input: 17pt, Label color

---

### 5.4 Cards
```
┌─────────────────────────────┐
│  [Icon]  Title              │
│                             │
│  Description text           │
│                             │
│  [Action]                   │
└─────────────────────────────┘
```
- Corner radius: 12pt
- Shadow: 0 2 8 rgba(0,0,0,0.1)
- Padding: 16pt
- Background: System background

---

### 5.5 Lists
```
┌─────────────────────────────┐
│ [Icon] Title        [>]     │
│        Subtitle             │
├─────────────────────────────┤
│ [Icon] Title        [>]     │
│        Subtitle             │
└─────────────────────────────┘
```
- Row height: 60pt (with subtitle), 44pt (without)
- Separator: 1pt, Separator color
- Swipe actions: Delete, Edit, Archive

---

### 5.6 Alerts

**For**: Critical system messages requiring user acknowledgment.

#### Standard Alert
```
┌─────────────────────────────────────┐
│                                     │
│         [Alert Title]               │
│                                     │
│     [Alert message text here        │
│      that explains the situation]   │
│                                     │
│         [Action Button]             │
│                                     │
└─────────────────────────────────────┘
```

#### Two-Button Alert
```
┌─────────────────────────────────────┐
│                                     │
│         [Alert Title]               │
│                                     │
│     [Alert message text here        │
│      that explains the situation]   │
│                                     │
│    [Cancel]          [Action]       │
│                                     │
└─────────────────────────────────────┘
```

**Alert Types**:
| Type | Usage | Example |
|------|-------|---------|
| Destructive | Delete actions, irreversible | "Delete this item?" |
| Confirmation | Confirm critical action | "Clear all data?" |
| Warning | Potential issues | "Low storage" |
| Info | General information | "Update available" |

**Usage Guidelines**:
- Keep title short (1 line max)
- Message should be concise (2-3 lines max)
- Primary action on right (destructive on left)
- Cancel always available for confirmation alerts
- Avoid scrolling within alert

**Haptic**: `.warning` for destructive, `.light` for standard

---

### 5.7 Dialogs

**For**: Multi-step confirmations, custom action selections, detailed input.

#### Confirmation Dialog
```
┌─────────────────────────────────────┐
│         [Dialog Title]               │
├─────────────────────────────────────┤
│                                     │
│  [Icon]                             │
│                                     │
│     [Message text explaining        │
│      what will happen]              │
│                                     │
│  ┌─────────────────────────────┐    │
│  │    [Text Input Field]       │    │
│  └─────────────────────────────┘    │
│                                     │
│    [Cancel]      [Confirm]          │
│                                     │
└─────────────────────────────────────┘
```

#### Action Sheet Dialog
```
┌─────────────────────────────────────┐
│                                     │
│         [Title - Optional]          │
│                                     │
├─────────────────────────────────────┤
│                                     │
│  [Option 1 with icon]               │
│                                     │
├─────────────────────────────────────┤
│                                     │
│  [Option 2 with icon]              │
│                                     │
├─────────────────────────────────────┤
│                                     │
│  [Option 3 with icon]               │
│                                     │
├─────────────────────────────────────┤
│                                     │
│         [Cancel Button]             │
│                                     │
└─────────────────────────────────────┘
```

**Dialog Types**:
| Type | Usage | When to Use |
|------|-------|-------------|
| Confirmation | Verify before action | Delete, clear, submit |
| Input | Collect short data | Name, email, quantity |
| Selection | Choose from options | Category, date, time |
| Action Sheet | Multiple actions | Share, export, more options |

**Usage Guidelines**:
- Dimmed background overlay (50% black)
- Centered on screen (except Action Sheet)
- Rounded corners: 14pt
- Background blur for premium feel
- Clear visual hierarchy

**Haptic**: `.success` on confirm, `.light` on selection

---

### 5.8 Bottom Sheets

**For**: Contextual options, filters, supplementary actions without leaving current screen.

#### Partial Bottom Sheet
```
┌─────────────────────────────────────┐
│                                     │
│     [Current Screen Content]        │
│                                     │
│                                     │
│                                     │
├─────────────────────────────────────┤
│  ───────                            │ ← Drag indicator
│                                     │
│  [Bottom Sheet Title]               │
│                                     │
│  [Option 1]            [✓]          │
├─────────────────────────────────────┤
│  [Option 2]            [✓]          │
├─────────────────────────────────────┤
│  [Option 3]                        │
│                                     │
│                                     │
└─────────────────────────────────────┘
```

#### Full Bottom Sheet
```
┌─────────────────────────────────────┐
│                                     │
├─────────────────────────────────────┤
│  ───────                            │ ← Drag indicator
│                                     │
│  [Handle for dismiss]               │
│                                     │
│  [Sheet Title]                      │
│                                     │
│  [Content scrolls here]             │
│                                     │
│  [Primary Action Button]            │
│                                     │
└─────────────────────────────────────┘
```

#### Filter Bottom Sheet
```
┌─────────────────────────────────────┐
│                                     │
│     [Current Screen Content]        │
│                                     │
│                                     │
├─────────────────────────────────────┤
│  ───────                            │
│                                     │
│  Filters                    [Reset] │
│                                     │
│  Price Range                        │
│  [$ Min ] ──── [$ Max ]             │
│                                     │
│  Categories                         │
│  [✓] Category 1    [ ] Category 2  │
│  [ ] Category 3    [✓] Category 4  │
│                                     │
│  Sort By                            │
│  [Popular ▼]                        │
│                                     │
│  ┌─────────────────────────────┐   │
│  │    Apply Filters (24)       │   │
│  └─────────────────────────────┘   │
│                                     │
└─────────────────────────────────────┘
```

**Bottom Sheet Types**:
| Type | Height | Usage |
|------|--------|-------|
| Partial | 40-50% screen | Quick options, selections |
| Medium | 50-70% screen | Filters, form inputs |
| Full | 90% screen | Complex forms, detailed views |

**Behavior**:
- Drag up to expand, drag down to dismiss
- Tap outside to dismiss (if not blocking)
- Background dims slightly (30% black)
- Spring animation: damping 0.8, response 0.3s
- Grabber handle: 36x5pt, rounded, gray

**Usage Guidelines**:
- Use for contextual actions that don't need full screen
- Keep content focused (one primary task)
- Include clear dismiss mechanism
- Prioritize actions at bottom
- Support keyboard avoidance for input fields

**Haptic**: `.light` on sheet appear, `.light` on selection

---

### 5.9 Snackbars / Toast

**For**: Non-blocking feedback messages.

```
┌─────────────────────────────────────┐
│                                     │
│  [Screen Content]                   │
│                                     │
│                                     │
│                                     │
├─────────────────────────────────────┤
│  [Icon] Message text        [Action]│ ← Floating at bottom
└─────────────────────────────────────┘
```

**Usage**:
- Auto-dismiss after 3-4 seconds
- Optional action button (e.g., "Undo")
- Stack multiple if needed
- Don't block touch interaction

---

## 6. Responsive Design

### 6.1 Device Support
- iPhone SE (375pt width) - Minimum
- iPhone 14 (390pt width) - Primary
- iPhone 14 Pro Max (430pt width) - Large
- iPad (768pt width) - Optional

### 6.2 Orientation
- Portrait: Primary
- Landscape: Supported for main screens

### 6.3 Adaptive Layout
- Use Auto Layout with constraints
- Stack views for flexible layouts
- Safe area insets respected
- Dynamic Type support

---

## 7. Accessibility

### 7.1 VoiceOver
- All interactive elements labeled
- Meaningful labels (not "Button")
- Logical reading order

### 7.2 Dynamic Type
- All text scales with system settings
- Minimum 11pt, maximum 34pt
- Layout adapts to larger text

### 7.3 Color Contrast
- Text: 4.5:1 minimum
- Interactive elements: 3:1 minimum
- Support for high contrast mode

### 7.4 Touch Targets
- Minimum: 44x44pt
- Recommended: 48x48pt
- Adequate spacing between targets

---

## 8. Dark Mode

All screens support dark mode with:
- System background colors
- Elevated backgrounds for cards
- Adjusted shadows and borders
- Semantic colors (not hardcoded)

---

## 9. Design Assets

### 9.1 Icons
- SF Symbols for system icons (preferred)
- Custom icons: 24x24pt, 1pt stroke
- Asset catalog with light/dark variants

### 9.2 Images
- @2x and @3x resolutions
- Lazy loading for lists
- Placeholder images for empty states

### 9.3 Animations
- Spring animations: duration 0.3s, damping 0.7
- Fade transitions: duration 0.25s
- Slide transitions: duration 0.3s

### 9.4 SwiftUI Style Files
For implementation, map to shared style files:
- `{{IDE_CONFIG_DIR}}shared/Styles/AppColors.swift` - Color roles
- `{{IDE_CONFIG_DIR}}shared/Styles/AppFonts.swift` - Typography scale
- `{{IDE_CONFIG_DIR}}shared/Styles/AppSpacing.swift` - Spacing rhythm

---

## 10. Figma Integration (Optional)

If using Figma, document:
- **Design Tokens**: [Link to Figma variables/tokens]
- **Component Library**: [Link to shared components]
- **Screen Specs**: [Link to screen-specific frames]

For Framelink MCP integration:
- Use `mcp-figma` skill to extract tokens and layout context
- Map tokens to SwiftUI style files before implementation

---

**Document Version**: 1.0
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: PRD.md, Use_Cases.md, Functional_Requirements.md
```

### Step 4: Quality Gate Validation

Using the `quality-gate-wireframes` skill, validate Wireframes.md.

**Validation Checklist:**
1. Screen Coverage: Each MVP requirement has at least one screen (WF-XXX)
2. State Completeness: All critical screens define failure/empty/loading states
3. Component Consistency: Component reuse consistent, common components documented
4. Accessibility Readiness: VoiceOver, Dynamic Type, touch targets documented

**Output Format:**
```markdown
## Wireframes Quality Gate
- Screen Coverage: Pass/Fail
- State Completeness: Pass/Fail
- Component Consistency: Pass/Fail
- Accessibility Readiness: Pass/Fail

## Required Fixes
1. ...
```

**After validation, THEN ask user confirmation.**

### Step 5: ASK USER CONFIRMATION (REQUIRED)

After creating `Wireframes.md`, MUST display:

```
✅ Created: {{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md

📋 Summary:
- Total Screens: X
- Authentication Screens: A
- Main Screens: B
- Common Components: C
- Overlay Components: D (Alerts, Dialogs, Bottom Sheets, Snackbars)

🔍 Please review the Wireframes.md file

❓ What would you like to do?
1. ✅ Continue to create UX_Flows.md
2. ✏️ Request modifications
3. ⏸️ Stop here, continue later
```

**DO NOT automatically continue without user confirmation!**

---

## Rules

### Content Quality
- Use ASCII art for clear visual representation
- Include all interactive elements
- Specify dimensions (pt for iOS)
- Document all states (default, loading, error, success)

### iOS Design Standards
- Follow Apple Human Interface Guidelines
- Use SF Symbols for icons
- Support Dynamic Type and VoiceOver
- Include dark mode considerations
- Respect safe area insets

### Component Documentation
- List all UI components per screen
- Specify sizes, colors, typography
- Document interactions and behaviors
- Include validation and error states

### User Interaction
- ALWAYS read previous documents for context
- WAIT for user confirmation before continuing
- If user selects modify → apply changes → ask again
- If user selects continue → call `project-docs-flows-creator` agent

### File Safety
- Write only to `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md`
- If target directory is missing/unwritable, stop instead of fallback writes

### Exit Checklist (Efficiency)
- No placeholder tokens like `[Screen]`, `[Description]`, `[Component]` in final file
- Every P0 FR has at least one related screen (`WF-XXX`)
- Each screen includes states (default/loading/error/success where relevant)
- IDs are unique and sequential (`WF-XXX`)

### Delivery Summary (Required)
At the end, include concise summary bullets:
- Created file path
- Total screens
- FRs covered / total P0 FRs
- Open assumptions count

---

## Tips for AI

- Base wireframes on functional requirements
- Think mobile-first (small screens)
- Keep layouts simple and clean
- Use consistent spacing (8pt grid)
- Consider thumb zones for important actions
- Include empty states and error states
- Think about loading states
- Reference iOS native patterns
