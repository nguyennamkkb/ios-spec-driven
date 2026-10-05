# App-Wide UX Flow Patterns

> **Cross-cutting patterns** applied app-wide — error handling, loading states, offline, empty states, pull-to-refresh, accessibility.
> Per-domain flows cite this file by section. Do NOT reproduce pattern specs in per-domain files.

This file is the **single source of truth** for app-wide flow patterns. Every per-domain `ux-flows/0N-[slug].md` cites these patterns by section.

---

## §1 Error Handling Patterns

### §1.1 Network Error (any API call)

**Pattern**:
- User action → API call → network failure or 5xx
- Show error illustration (centered, full-width)
- Message: "Couldn't connect. Check your connection and try again."
- Primary CTA: `[Retry]` button → re-attempts the call
- Secondary: `[Cancel]` → dismisses error, returns to previous screen
- Haptic: `[Haptic §3.6 Error]`
- Reaction: `[Alert §1.1]` if blocking, `[Banner §2.5]` if non-blocking

**Implementation note**: use `Task` with retry per `[NFR §3.5]` (typically 3 attempts with exponential backoff before surfacing user error).

**Cite**: `_app-wide-patterns.md §1.1` in any per-domain `§F Domain-Specific Error Paths` for network errors.

### §1.2 Validation Error (form input)

**Pattern**:
- User taps Submit with invalid fields
- Each invalid field shows `[Inline Error §2.3]` below input
- First invalid field receives focus + announces error via VoiceOver
- Submit button stays disabled until all required fields valid

**Cite**: `_app-wide-patterns.md §1.2` for validation errors.

### §1.3 Session Expired (401) — NOT APPLICABLE to MoodTracker

**Pattern** (retained for catalog completeness; no mandatory auth exists — Sign in with Apple is optional, CloudKit uses the system account, no 401 surface):
- Any API call returns 401
- Save current state (deep link target)
- Redirect to the system sign-in surface
- After sign-in → redirect to saved state

**Cite**: `_app-wide-patterns.md §1.3` — unused in this project; no per-domain file cites it.

### §1.4 Permission Denied

**Pattern**:
- User denies notification / location / camera permission
- Show `[Soft block §5.5]` — explain why permission is needed
- CTA: `[Grant Permission]` → re-prompt system dialog
- If denied twice: `[Banner §2.5]` persistent until granted

**Cite**: `_app-wide-patterns.md §1.4`.

### §1.5 Server Validation Error (4xx with error message)

**Pattern**:
- API returns 4xx with structured error
- Map error code to user-friendly message
- Show `[Inline Error §2.3]` in relevant field OR `[Alert §1.1]` if blocking

**Cite**: `_app-wide-patterns.md §1.5`.

### §1.6 Destructive Action Confirmation

**Pattern**:
- User taps destructive action (delete, remove, cancel)
- Show `[Destructive Confirm §1.3]` modal
- Title in destructive color
- `[Cancel]` (left) + `[Delete]` (right, destructive color)
- Haptic: `[Haptic §3.3 Heavy]`

**Cite**: `_app-wide-patterns.md §1.6` for destructive actions.

### §1.7 Unavailable Feature

**Pattern**:
- Feature not available (region lock, age gate, plan tier)
- Show `[Fallback screen §5.3]` — empty state illustration + alternative path
- Message: explain why unavailable + offer alternative

**Cite**: `_app-wide-patterns.md §1.7`.

---

## §2 Loading State Patterns

### §2.1 Skeleton Loading (list / grid)

**Pattern**:
- Screen mounts with no data
- Show skeleton placeholders matching layout of actual content
- 3-5 placeholder rows by default
- Skeleton has shimmer animation (left → right, 1.5s loop)
- When data arrives → crossfade to actual content (0.2s)

**Implementation**: render skeleton with same layout structure, use `_common-components.md §12.4 Skeleton`.

**Cite**: `_app-wide-patterns.md §2.1` for screens with skeleton.

### §2.2 Spinner Loading (single item)

**Pattern**:
- Action triggered → show spinner replacing button content
- Disable button (no double-tap)
- Timeout: 30s default → if exceeded, show error per §1.1

**Cite**: `_app-wide-patterns.md §2.2` for actions awaiting server response.

### §2.3 Progress Bar (long operation)

**Pattern**:
- Upload / download / sync operation
- Show progress bar at top or bottom of screen
- Allow background continuation (user can navigate away)
- Show `[Snackbar §2.2]` when complete

**Cite**: `_app-wide-patterns.md §2.3` for uploads / downloads.

### §2.4 Inline Loading (button)

**Pattern**:
- Tap button → spinner replaces button label
- Button disabled, `[Haptic §3.1 Light]` on tap (immediate feedback)
- On success: button reverts, success reaction
- On error: button reverts, error reaction

**Cite**: `_app-wide-patterns.md §2.4`.

### §2.5 Lazy Load (infinite scroll)

**Pattern**:
- User scrolls near bottom of list
- Trigger load next page (10-20 items)
- Show small spinner at bottom of list
- No skeleton (would shift content)

**Cite**: `_app-wide-patterns.md §2.5` for infinite scroll lists.

### §2.6 Optimistic Update

**Pattern**:
- User taps action → apply UI change immediately (before server confirms)
- If server rejects → revert + show error toast
- Use for: likes, saves, simple toggles

**Cite**: `_app-wide-patterns.md §2.6`.

---

## §3 Offline Support Patterns

### §3.1 Offline Detection

**Pattern**:
- Network monitor detects offline
- Show `[Banner §2.5]` persistent: "You're offline. Showing cached data."
- Banner color: warning (`${color.palette.warning}`)

**Cite**: `_app-wide-patterns.md §3.1` for any screen with API calls.

### §3.2 Offline Action Queue

**Pattern**:
- User attempts action while offline
- Action saved to local queue with metadata
- Show `[Snackbar §2.2]`: "Saved. Will sync when online."
- On reconnect → process queue with conflict resolution

**Cite**: `_app-wide-patterns.md §3.2` for write actions in offline-capable apps.

### §3.3 Cached Data Fallback

**Pattern**:
- API call fails OR user offline
- Load from local cache
- Show banner indicating stale data: "Last updated 2h ago"

**Cite**: `_app-wide-patterns.md §3.3` for read actions with cache.

### §3.4 Conflict Resolution

**Pattern**:
- Server state diverged from local state
- Show conflict resolution UI: side-by-side comparison + user chooses
- Cite per `[NFR §3.3]` if defined

**Cite**: `_app-wide-patterns.md §3.4`.

---

## §4 Empty State Patterns

### §4.1 First-Time Empty (no data, no history)

**Pattern**:
- User has never had data
- Show illustration + welcoming message + primary CTA
- Example: "Welcome! Tap + to add your first item."

**Cite**: `_app-wide-patterns.md §4.1`.

### §4.2 User-Cleared Empty (no data, has history)

**Pattern**:
- User previously had data, cleared it
- Show illustration + message + primary CTA
- Example: "Nothing here yet. Add items to get started."

**Cite**: `_app-wide-patterns.md §4.2`.

### §4.3 Filtered Empty (filters returned nothing)

**Pattern**:
- Filter combination yields no results
- Show message + "Adjust filters" CTA
- Example: "No results for 'red shoes' under $50. [Adjust filters]"

**Cite**: `_app-wide-patterns.md §4.3`.

### §4.4 Search No Results

**Pattern**:
- Search query yields nothing
- Show message + suggestions + "Clear search" CTA
- Example: "No results for '[query]'. Try different keywords."

**Cite**: `_app-wide-patterns.md §4.4`.

---

## §5 Pull-to-Refresh Pattern

**Pattern**:
- User scrolls to top of scrollable list
- Pulls down with finger
- Platform spinner appears at top
- Triggers data refresh
- On success: spinner disappears, list updates, brief haptic feedback
- On error: spinner disappears, error toast per `[NFR §3.5]` retry

**Implementation**: `.refreshable { await load() }` in SwiftUI.

**Cite**: `_app-wide-patterns.md §5` for any scrollable list.

---

## §6 VoiceOver Navigation Patterns

### §6.1 Reading Order

- All screens verified for logical reading order (top → bottom, left → right)
- Decorative elements: `accessibilityHidden(true)`
- Informative elements: descriptive `accessibilityLabel`

**Cite**: `_app-wide-patterns.md §6.1` for any new screen.

### §6.2 Focus Management

- Modal opens → focus moves to modal first interactive element
- Modal dismisses → focus returns to triggering element
- Navigation push → focus moves to new screen's title
- Navigation pop → focus returns to previous screen's triggering element

**Cite**: `_app-wide-patterns.md §6.2`.

### §6.3 Dynamic Content Announcements

- Cart count changes → `[UIAccessibility.post(notification: .announcement, ...)]`
- Error displayed → announce with hint for recovery
- Success achieved → announce success

**Cite**: `_app-wide-patterns.md §6.3`.

---

## §7 Dynamic Type Patterns

- All text uses Dynamic Type categories (never hardcoded point sizes)
- Long text → verify at AX5 (3x scale)
- Truncation → prefer over overflow at large sizes
- Buttons → expand vertically for text growth

**Cite**: `_app-wide-patterns.md §7` (verify any new screen).

---

## §8 Reduce Motion Patterns

When `UIAccessibility.isReduceMotionEnabled`:
- Replace spring animations with fades
- Disable parallax scrolling
- Disable auto-playing video
- Cross-fade instead of slide/scale for modal transitions

**Cite**: `_app-wide-patterns.md §8` for any animation.

---

> Project-allocated IDs below — no sample-app residue.

## §9 Onboarding Flow Pattern

**Standard onboarding flow** (Journey-001 in cross-cutting flows):

```
WF-001 Onboarding → 4 slides + Skip
  ├─ slide 4 → reminder opt-in preset
  ├─ system permission sheet (at most once)
  │     ├─ granted → WF-002 Check-In Home fresh
  │     └─ denied → manual-path note → WF-002 Check-In Home fresh
  └─ Skip on any slide → WF-002 Check-In Home fresh
```

Variants:
- **Skip-friendly**: user can skip on every slide, go straight to home
- **Required permissions**: none hard-blocking; denial never blocks onboarding
- **Reminder preset**: carried to WF-020 when accepted

**Cite**: `_app-wide-patterns.md §9` in any onboarding flow.

---

## §10 IAP / Paywall Flow Pattern

```
WF-023 Paywall (price-first)
  ├─ Plans displayed (monthly USD 4.99, annual USD 34.99)
  ├─ User selects plan → confirm purchase via StoreKit
  │     ├─ success → grant entitlement under 5s → close paywall → origin unlocked
  │     ├─ user cancels or closes → close paywall → 14-day global silence
  │     └─ purchase fails → store-verified inline retry, origin preserved
  └─ Restore purchases link → recover incl. new device
```

**Cite**: `_app-wide-patterns.md §10` for IAP flows.

---

## §11 Search Flow Pattern

```
WF-010 Search and Filter
  ├─ User types query → debounced local search (300ms)
  ├─ Results load → rows with counts + match highlight
  ├─ User picks emotion/date facets → results update
  ├─ Empty results → §4.4 + Loosen action
  ├─ Tap result → WF-009 Entry Detail
  └─ Apply → WF-007 History Timeline prefiltered
```

**Cite**: `_app-wide-patterns.md §11` for search flows.

---

## §12 Settings / Preferences Flow Pattern

```
WF-024 Settings and Data
  ├─ Sub-row tap → WF-020 Reminders / WF-022 Widgets / WF-025 Health Sync / WF-023 Paywall
  ├─ Export row → format pick → system share sheet (CSV/PDF)
  ├─ Delete row → double-confirm + acknowledgment → atomic wipe → fresh state
  └─ Analytics toggle → instant apply; version/about rows static
```

**Cite**: `_app-wide-patterns.md §12` for settings flows.

---

## §13 Modal / Sheet Lifecycle

| Action | Pattern |
|--------|---------|
| Open modal | `[Haptic §3.1 Light]` + backdrop fade + slide up |
| Close modal (button) | `[Haptic §3.1 Light]` + slide down + backdrop fade |
| Close modal (swipe down) | `[Haptic §3.1 Light]` + slide down with drag gesture |
| Close modal (tap outside) | For sheets: dismiss. For alerts: do not dismiss (force button) |

**Cite**: `_app-wide-patterns.md §13` for modal/sheet flows.

---

## §14 Navigation Transitions

| Transition | Use | Duration | Curve |
|-----------|-----|----------|-------|
| Push | Standard nav | 0.35s | easeInOut |
| Pop | Back gesture | 0.35s | easeInOut |
| Modal present | Sheet / Full-screen | 0.35s | easeInOut |
| Modal dismiss | All | 0.35s | easeInOut |
| Tab switch | Tab bar | 0.25s | linear (cross-dissolve) |
| Section expand | Accordion / expand | 0.3s | spring(0.7) |

Cite UC actions catalog `§4 Visual Transitions` for canonical durations and curves.

---

## §15 Color Coding Consistency (Mermaid)

| Color | Hex | Use |
|-------|-----|-----|
| Green | `#90EE90` | Success / happy path |
| Red | `#FFB6C1` | Error / failure states |
| Blue | `#87CEEB` | Normal navigation |
| Yellow | `#FFE4B5` | Warning / confirmation |
| Purple | `#DDA0DD` | Cross-domain handoff |
| Gray | `#D3D3D3` | Disabled / inactive |

---

**File Version**: 1.0
**Last Updated**: 2026
**Maintainer**: Designer (cross-cutting standards)

---

## Catalog Extension Log

> Track every entry added beyond the template base. Required for audit + validator acceptance.

| Date | Author | New Entry ID | Section | Justification | Project |
|------|--------|--------------|---------|---------------|---------|

**Rule**: The `## Quality Check` section in `ux-flows/_ux-flows-skeleton.md` (catalog discipline check) rejects any flow that cites `_app-wide-patterns.md §X.Y` not found in either the base file (this file's sections §1–§15) OR this Extension Log.

**Adding new entries**:
- DO NOT edit the base catalog (this template).
- Append a row here with: date, author name, new entry ID, target section, one-line justification, project name.
- The validator will then accept citations to extended entries.
- New patterns must apply app-wide (not per-domain) — per-domain concerns belong in `ux-flows/0N-[slug].md §F/§G`.