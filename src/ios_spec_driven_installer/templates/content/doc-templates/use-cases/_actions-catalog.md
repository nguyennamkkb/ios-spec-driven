# Actions & Reactions Catalog

> **Canonical vocabulary** for all UC step decomposition.
> Every UC in `use-cases/0N-*.md` MUST cite a §X.Y reference from this catalog.
> Never invent a new reaction pattern — pick one from here or extend this catalog explicitly.

This catalog is the single source of truth for HOW the app reacts to user actions. Five reaction categories:

1. **§1 Modal Reactions** — interruptive UI that demands user attention
2. **§2 Inline Reactions** — non-blocking feedback embedded in content
3. **§3 Haptic Catalog** — tactile feedback patterns
4. **§4 Visual Transitions** — animation patterns
5. **§5 Recovery Patterns** — what happens when things fail or are interrupted

---

## §1 Modal Reactions

Use modal reactions when the user must make an explicit decision before continuing. Modal = blocking, requires dismissal.

| ID | Reaction | When to use | Anatomy | Haptic (cite §3) | Visual transition (cite §4) | Dismiss / Duration |
|----|----------|-------------|---------|------------------|------------------------------|--------------------|
| 1.1 | **Alert** | Critical single decision (errors, irreversible actions) | `Title` + `Body message` + 1-2 buttons stacked | Heavy (3.3) | Scale (4.5) + Fade backdrop (4.3) | Tap button only |
| 1.2 | **Confirm Dialog** | Need explicit yes/no before proceeding (subscribe, cancel) | `Title` + `Body` + `[Cancel]` (left) + `[Confirm]` (right, primary) | Medium (3.2) | Scale (4.5) | Tap button only |
| 1.3 | **Destructive Confirm** | Action cannot be undone (delete account, remove all data) | `Title` (red) + `Body` + `[Cancel]` + `[Delete]` (destructive color) | Heavy (3.3) + Warning sound | Scale (4.5) + brief shake | Tap button only |
| 1.4 | **Action Sheet** | Choose 1 of 2-4 options (sort, share target, picker) | `Title` (optional) + list of options + `[Cancel]` at bottom | Light (3.1) | Slide (4.4) from bottom | Tap option / drag down / tap outside |
| 1.5 | **Bottom Sheet** | Non-blocking selection (filter, picker, settings sheet) | `Drag handle` + `Header` + scrollable content | Light (3.1) | Slide (4.4) + Spring (4.1) | Drag down past threshold |
| 1.6 | **Full-screen Modal** | Focused multi-step task (compose post, onboarding wizard, IAP) | Custom `Nav bar` + body + `Bottom CTA bar` | — | Slide (4.4) full screen | Back gesture / explicit close |
| 1.7 | **Popover (iPad)** | Action originating from icon on iPad / Mac Catalyst | Arrow + small list | Light (3.1) | Fade (4.3) | Tap outside |

**Citing convention in UCs**: `see §1.2 Confirm Dialog` or inline `[Confirm Dialog §1.2]`.

---

## §2 Inline Reactions

Inline reactions live WITHIN the screen content. Non-blocking. User can keep scrolling/interacting.

| ID | Reaction | When to use | Anatomy | Haptic (cite §3) | Duration |
|----|----------|-------------|---------|------------------|----------|
| 2.1 | **Toast** | Confirm non-blocking success (saved, added, copied) | Icon (success) + 1-2 line text, bottom-anchored | Light (3.1) | 2-4s auto-dismiss |
| 2.2 | **Snackbar** | Confirm + offer action (Undo, Retry, View) | Icon + text + `[Action]` button | Light (3.1) | 4-10s (or until user acts) |
| 2.3 | **Inline Error** | Validation failure under a field | Red text + error icon, directly below input | None | Persistent until resolved |
| 2.4 | **Inline Success** | Field validated OK (e.g., username available) | Green checkmark icon, right of input | Selection (3.0) | Persistent while valid |
| 2.5 | **Banner** | Persistent status (offline, sync pending, account locked) | Full-width strip + icon + text + `[Action]` | None | Until dismissed or resolved |
| 2.6 | **Badge** | Numeric indicator on icon (cart count, notifications) | Small number/dot on top-right of icon | None | Until count clears |
| 2.7 | **Progress Inline** | Within-button or within-list loading | Spinner + text, replaces static content | None | Until operation completes |

**Citing convention**: `[Toast §2.1]` or `[Inline Error §2.3]`.

---

## §3 Haptic Catalog

Haptics give physical feedback. Pick the lightest haptic that conveys the meaning — overuse of Heavy cheapens it.

| ID | Type | iOS API | Use case | When to use |
|----|------|---------|----------|-------------|
| 3.0 | **Selection** | `UISelectionFeedbackGenerator` | Picker scroll tick, tab switch, segmented control change | Continuous micro-feedback during selection |
| 3.1 | **Light** | `UIImpactFeedbackGenerator(.light)` | Tap success, toggle on, swipe completed | Subtle positive ack, fast interactions |
| 3.2 | **Medium** | `UIImpactFeedbackGenerator(.medium)` | Confirm a non-trivial action, drag-and-drop completed | User committed something important |
| 3.3 | **Heavy** | `UIImpactFeedbackGenerator(.heavy)` | Error, destructive action, force-stop | Something failed or has serious consequence |
| 3.4 | **Success** | `UINotificationFeedbackGenerator(.success)` | Task done (added to cart, payment confirmed) | Operation completed successfully |
| 3.5 | **Warning** | `UINotificationFeedbackGenerator(.warning)` | Low storage, approaching limit | Caution, but not failure |
| 3.6 | **Error** | `UINotificationFeedbackGenerator(.error)` | Payment failed, network down, action rejected | Operation failed |

**Citing convention**: `[Haptic §3.4 Success]` in UC tables.

---

## §4 Visual Transitions

Animation patterns. Pick transitions that reinforce spatial / temporal meaning.

| ID | Transition | Curve | Duration | Use |
|----|------------|-------|----------|-----|
| 4.1 | **Spring** | `spring(response: 0.35, dampingFraction: 0.75)` | 0.3-0.5s | Natural element appear (button press, badge bounce) |
| 4.2 | **Ease** | `easeInOut` | 0.25s | Standard move / reposition |
| 4.3 | **Fade** | `easeOut` | 0.2s | Content swap, modal backdrop |
| 4.4 | **Slide** | `easeInOut` | 0.35s | Modal present / dismiss, sheet appear |
| 4.5 | **Scale** | `easeOut` | 0.15s | Button feedback, alert appear, element emphasis |
| 4.6 | **Cross-dissolve** | `linear` | 0.25s | Tab content swap, view transition |

**Citing convention**: `[Transition §4.1 Spring]` in UC tables.

---

## §5 Recovery Patterns

What happens when a flow fails, is interrupted, or needs to be undone.

| ID | Pattern | When to use | UI |
|----|---------|-------------|-----|
| 5.1 | **Undo toast** | Action is reversible (delete, archive, send) | `[Toast §2.1]` with `[Undo]` button, 5s window |
| 5.2 | **Retry button** | Network/API failure, transient error | Inline error message + `[Retry]` CTA |
| 5.3 | **Fallback screen** | Feature unavailable (region lock, age gate) | Empty state illustration + alternative path CTA |
| 5.4 | **Auto-save + restore prompt** | Form interrupted (app killed, crash) | Modal on next launch: "Resume draft?" + `[Resume] [Discard]` |
| 5.5 | **Soft block** | Permission missing (camera, notifications, location) | Inline explainer + `[Grant permission]` CTA (no full block) |
| 5.6 | **Hard block** | Cannot proceed without (no internet for core, login required) | Full-screen state with retry / login CTA |

**Citing convention**: `[Recovery §5.1 Undo toast]` in UC alternative flows.

---

## Usage Rules

1. **Cite by ID**. Never write "show a toast" — write `[Toast §2.1]`.
2. **Combine freely**. A UC step can cite multiple categories: e.g., `user taps Delete → [Destructive Confirm §1.3] + [Haptic §3.3 Heavy] + on confirm [Toast §2.1] + [Recovery §5.1 Undo]`.
3. **Stay consistent**. Same trigger → same reaction across all UCs. If you need a new pattern, add it to this catalog with explicit justification.
4. **Justify deviations**. If a real-world case forces you off-catalog, document why in the UC's "Wireframe Implications" section.
5. **Audit before Quality Check**. The `## Quality Check` in `use-cases/_domain-skeleton.md` will reject any UC step whose reaction is not traceable to a §X.Y here.

---

**Catalog Version**: 1.0
**Last Updated**: 2026
**Owner**: PM lead (shared across all domains)

---

## Catalog Extension Log (NEW — v2.0)

> Track every entry added beyond the template base. Required for audit + validator acceptance.

| Date | Author | New Entry ID | Section | Justification | Project |
|------|--------|--------------|---------|---------------|---------|
| _none_ | _none_ | _none_ | _none_ | _Template starts empty; PMs add entries here when a project's UCs require a reaction pattern not in the base._ | _none_ |

**Rule**: The `## Quality Check` section in `use-cases/_domain-skeleton.md` (catalog discipline check) rejects any UC step that cites a `§X.Y` not found in either the base catalog (this file's sections §1–§5) OR this Extension Log.

**Adding new entries**:
- DO NOT edit the base catalog (this template).
- Append a row here with: date, author name, new entry ID, target section, one-line justification, project name.
- The validator will then accept citations to extended entries.
- Keep format consistent across all 5 catalogs (UC actions, FR NFR, WF app-wide, Flow app-wide, WF common-components).