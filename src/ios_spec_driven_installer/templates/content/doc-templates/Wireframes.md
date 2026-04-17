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
│   explains the benefit to users    │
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

**Scaling guidance:**
- Small project (< 10 screens): 2-4 dynamic sections
- Medium project (10-20 screens): 5-8 dynamic sections
- Large project (20+ screens): 9+ sections, group by feature area

---

## 4. Common Components

<!-- NOTE: Detailed iOS component catalog (Navigation Bar, Buttons, Text Fields, Cards, Lists, Alerts, Dialogs, Bottom Sheets, Snackbars) is available in the ios-components skill. Reference it when implementing. -->

### 4.1 Navigation
- Standard iOS navigation patterns (NavigationStack, TabView, Sheet)
- Reference ios-components skill for detailed specs

### 4.2 Core UI Elements
- Buttons (Primary, Secondary, Text)
- Text Fields (Standard, Secure, Search)
- Cards (Content, Action, List Item)
- Lists (Plain, Grouped, Inset)
- Reference ios-components skill for detailed specs

### 4.3 Feedback Components
- Alerts (System, Custom)
- Dialogs (Confirmation, Input, Selection)
- Bottom Sheets (Partial, Medium, Full)
- Snackbars / Toast
- Reference ios-components skill for detailed specs

---

## 5. Responsive Design

### 5.1 Device Support
- iPhone SE (375pt width) - Minimum
- iPhone 14 (390pt width) - Primary
- iPhone 14 Pro Max (430pt width) - Large
- iPad (768pt width) - Optional

### 5.2 Orientation
- Portrait: Primary
- Landscape: Supported for main screens

### 5.3 Adaptive Layout
- Use Auto Layout with constraints
- Stack views for flexible layouts
- Safe area insets respected
- Dynamic Type support

---

## 6. Accessibility

### 6.1 VoiceOver
- All interactive elements labeled
- Meaningful labels (not "Button")
- Logical reading order

### 6.2 Dynamic Type
- All text scales with system settings
- Minimum 11pt, maximum 34pt
- Layout adapts to larger text

### 6.3 Color Contrast
- Text: 4.5:1 minimum
- Interactive elements: 3:1 minimum
- Support for high contrast mode

### 6.4 Touch Targets
- Minimum: 44x44pt
- Recommended: 48x48pt
- Adequate spacing between targets

---

## 7. Dark Mode

All screens support dark mode with:
- System background colors
- Elevated backgrounds for cards
- Adjusted shadows and borders
- Semantic colors (not hardcoded)

---

## 8. Design Assets

### 8.1 Icons
- SF Symbols for system icons (preferred)
- Custom icons: 24x24pt, 1pt stroke
- Asset catalog with light/dark variants

### 8.2 Images
- @2x and @3x resolutions
- Lazy loading for lists
- Placeholder images for empty states

### 8.3 Animations
- Spring animations: duration 0.3s, damping 0.7
- Fade transitions: duration 0.25s
- Slide transitions: duration 0.3s

### 8.4 SwiftUI Style Files
For implementation, map to shared style files:
- `{{IDE_CONFIG_DIR}}shared/Styles/AppColors.swift` - Color roles
- `{{IDE_CONFIG_DIR}}shared/Styles/AppFonts.swift` - Typography scale
- `{{IDE_CONFIG_DIR}}shared/Styles/AppSpacing.swift` - Spacing rhythm

---

## 9. Figma Integration (Optional)

If using Figma, document:
- **Design Tokens**: [Link to Figma variables/tokens]
- **Component Library**: [Link to shared components]
- **Screen Specs**: [Link to screen-specific frames]

For Framelink MCP integration:
- Use `mcp-figma` skill to extract tokens and layout context
- Map tokens to SwiftUI style files before implementing

---

**Document Version**: 1.0
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: PRD.md, Use_Cases.md, Functional_Requirements.md