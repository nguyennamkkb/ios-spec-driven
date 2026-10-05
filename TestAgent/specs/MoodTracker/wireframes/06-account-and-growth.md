# 06 — Account and Growth

> Part of: Wireframes (master: ../Wireframes.md)
> **Design System**: FUNCTIONAL_MINIMALISM
> Source UC: PRD.md §5 (UC-022..UC-025 + GF-006) | Source FR: `functional-requirements/06-account-and-growth.md` (FR-022..FR-025)
> Source FS: FS-001, FS-023, FS-024, FS-025 | Source EI: EI-007, EI-008

## §A. Domain + Sources

**Domain scope**: Trust surfaces — first-run promise, priced choice, data ownership, health consent.
**Source UC**: UC-022..UC-025. **Source FS**: FS-001, FS-023, FS-024, FS-025.
**Selected direction First Glance**: Progress kept quiet (onboarding); trust explicit, plainly priced, reversible (paywall/settings/sync).
**Wireframe structural interpretation**: Onboarding is 4 slides with permanent Skip; paywall states price before story; settings put deletion at reachable depth; sync explains both directions before asking.
**EI Scan Trace**: 1. Focal (promise / price / account / explainer) → 2. Supporting (slides / story / blocks / statuses) → 3. Decision (continue / plan / export-or-delete / toggles) → 4. Primary action (CTA/subscribe/confirm/enable) → 5. Peripheral (dots/terms/about/log).
**Screen Value Contracts**:
- FS-001: promise made in 60 seconds; minimum evidence = 4 slides + Skip; supporting = reminder preset; deferred = permissions (asked once, at most).
- FS-023: price understood before purchase; minimum evidence = plan cards + Subscribe; supporting = story; deferred = re-prompts (forbidden 14 days).
- FS-024: ownership reachable; minimum evidence = account + data blocks; supporting = preferences; deferred = hiding deletion (forbidden).
- FS-025: consent per direction; minimum evidence = explainer + toggles; supporting = log; deferred = blanket consent (forbidden).
**Entry/exit**: Cold launch → FS-001 → FS-002; locked taps → FS-023 → origin; settings hub → FS-020/022/023/025.

---

## §B. Divergent Composition Concepts

### FS-023 / Concept-A / lowfi — Price-first paywall (plans → story → subscribe)
- composition: plan cards top, value story mid, subscribe footer
- interaction model: tap select + subscribe
- hierarchy: single focal (the choice)
- disclosure: immediate price
- navigation: modal over origin
- mental model: outcome-centric

### FS-023 / Concept-B / lowfi — Story-first paywall (benefits → plans → subscribe)
- composition: benefit story hero, plans below, subscribe footer
- interaction model: tap select + subscribe
- hierarchy: single focal (the story)
- disclosure: progressive (price after persuasion)
- navigation: modal over origin
- mental model: guided

### FS-001 — Commodity: skip with justification
4-slide pager with persistent Skip is the platform onboarding pattern; divergence (chatbot onboarding, video) would delay time-to-first-check-in past the 60-second budget.
### FS-024 — Commodity: skip with justification
Grouped settings rows (account/data/preferences) are the iOS convention; alternatives (search-driven settings, card dashboard) add chrome without new jobs.
### FS-025 — Commodity: skip with justification
Explainer + per-direction toggles + log is dictated by the HealthKit consent model; no structural alternative respects per-direction asks.

---

## §C. Low-Fi Structural Evidence

| Concept | Distinctness | Neutrality | EI/UC fidelity | Result |
|---------|--------------|-------------|----------------|--------|
| FS-023 / Concept-A / lowfi | distinct price-first | neutral | EI-008 price plainly + UC-023 choice | complete |
| FS-023 / Concept-B / lowfi | distinct story-first | neutral | EI-008 weakened: persuasion precedes price (false-hierarchy scent) | complete |

---

## §D. Functional Prototype Sprint

### FS-023 / Prototype-A / P0 — Price-first (from Concept-A)
**Function Visibility Matrix**:
| Function | Class | Frequency | Importance | Context | Reason |
|----------|-------|-----------|------------|---------|--------|
| Subscribe CTA | `IMMEDIATE` | once | critical | always | become Plus |
| Plan cards | `CONTEXTUAL` | once | critical | always | the choice CTA executes |
| Value story | `CONTEXTUAL` | once | high | always | reasons from touched locks |
| Restore | `SECONDARY` | rare | high | always | returning payers |
| Close | `SECONDARY` | once | high | always | decline arms silence |
| Terms links | `RARE` | rare | low | always | legal provenance |
**State sequence**: P0 entry (products or skeleton) → P1 plan select (CTA price updates) → P2 subscribe (store spinner) → P3 premium + close to origin / Close (silence armed).
**Task path**: decide = 2 taps; buy = 1 tap; decline = 1 tap; in-flight close finishes in background with receipt toast.
**Function placement/disclosure**: price above story; restore/close always present; no countdowns.
**Risks**: product-fetch failure (cached prices + stale flag); offline disables buy only.

### FS-023 / Prototype-B / P0 — Story-first (from Concept-B)
**Function Visibility Matrix**: story `IMMEDIATE`; plans `CONTEXTUAL` (below fold on SE); CTA `CONTEXTUAL`; restore/close `SECONDARY`.
**State sequence**: P0 story → P1 scroll to plans → P2 select → P3 subscribe.
**Task path**: +1 scroll before price is visible; SE users may never see annual math.
**Function placement/disclosure**: persuasion occupies the hero; price discovered.
**Risks**: false-hierarchy reading (prominence implies the story matters more than price); SE fold hides math.

---

## §E. Prototype Comparison

| Candidate | Strengths | Weaknesses | Placement/discoverability | Density/a11y/power-user risk |
|-----------|-----------|------------|---------------------------|------------------------------|
| FS-023 A | price visible in 0 scrolls; honest | less persuasive theater | choice obvious | low risk |
| FS-023 B | stronger narrative | price below fold; hierarchy scent | choice discovered late | SE + trust risk |

**Remove 30% result**: FS-023 A without value story still sells (kept: story grounded in touched locks converts without theater).
**Power User result**: Returning payers use Restore in 1 tap in both; price-first shortens nothing for them but harms nobody.
**Recommendation**: FS-023 A; FS-001/024/025 direct to §G.

---

## §F. UX Direction Gate

**Decision: Approve**.
- concept rationale: Price-first paywall + conventional onboarding/settings/sync keep trust surfaces boring on purpose; story-first persuation risks the false-hierarchy flag.
- Low-Fi evidence: 2 doc concepts checked complete (§C).
- Prototype evidence: 2 candidates with matrices + sequences (§D).
- Remove 30%: story kept (grounded conversion), nothing structural removed.
- Power User: 1-tap restore; settings rows direct.
- Dimensions: GF-006 onboard→settle intact; First Glance explicit-trust; ethics (14-day silence, guarded delete, per-direction consent — Step 5 screen clean).
- Mobile ergonomics: ≥44pt controls; terms clear of bottom edge per _app-wide-patterns §1.8/§2.1.
No USER OVERRIDE. WF allocation authorized.

---

## §G. Approved Wireframes

### WF-001 — Onboarding (FS-001; Source EI: EI-007; Source UC: UC-022; Source FR: FR-022)
- Archetype: Discovery. Density: Light.
- Visual Hierarchy: #1 slide promise → #2 Continue → #3 reminder row (slide 4) → #4 Skip/dots.
- Content Zones: A slide viewport; B CTA; D footer/dots.
- ASCII layout:
```
+[fullScreenCover §6.3]--------------+
| (illustration 1:1)                 |
| One line a day becomes self-       |
| knowledge             (dots ...)   |
| [Skip]            [CTA Continue]   |
+------------------------------------+
```
- Components: [Full-screen Modal §6.3], [Primary Button §3.1], [Switch §9.1] slide-4 opt-in.
- Layout Variants: SE compresses illustration; AX5 stacks footer.
- 7 States: First Visit (the only visit), Returning N/A, Error (permission-dismiss note), Default, Loading N/A (bundled), Empty N/A, Disabled (swipe-back on slide 1).
- a11y: slide content announced per page §1.1; Skip always reachable §1.8.
- Entry/Exit: cold launch/deep link; → WF-002; permission sheet inline on slide 4.

### WF-023 — Paywall (FS-023; Source EI: EI-008; Source UC: UC-023; Source FR: FR-023)
- Archetype: Action. Density: Medium.
- Visual Hierarchy: #1 plan cards → #2 Subscribe → #3 story → #4 restore/close.
- Content Zones: A plans; B story + CTA; D restore/close/terms.
- ASCII layout:
```
+[fullScreenCover §6.3]--------------+
| Monthly $4.99 | Annual $34.99 ✓    |
| 3 Plus benefits from locked taps    |
| [CTA Subscribe — $34.99/yr §3.1]    |
| [Restore] [Close] terms · privacy   |
+------------------------------------+
```
- Components: [Full-screen Modal §6.3], [Outlined Card §4.3] plan cards, [Primary Button §3.1], [Secondary Button §3.2].
- Layout Variants: fetch-failure (retry + cached stale prices); offline (buy disabled, close live).
- 7 States: First Visit (story grounded in entry lock), Returning (same), Error (product/purchase/restore failures), Default, Loading (skeleton cards), Empty N/A, Disabled (offline buy).
- a11y: prices are headings not captions §1.1; 72pt cards §1.8; no countdown anywhere.
- Entry/Exit: locked taps/settings-row/expiry; success → origin unlocked; Close → origin + silence.

### WF-024 — Settings and Data (FS-024; Source EI: EI-008; Source UC: UC-024; Source FR: FR-024)
- Archetype: Management. Density: Light.
- Visual Hierarchy: #1 account block → #2 data block → #3 preferences → #4 version.
- Content Zones: B three blocks; D toggles/links.
- ASCII layout:
```
+[NavBar §1: Settings]---------------+
| Apple ID ·····  Plus row ›          |
| [Export CSV/PDF ›]                  |
| [Delete all data §3.3]  retention   |
| Analytics (o) · About · Privacy ›   |
+--[TabBar §2]-----------------------+
```
- Components: [NavBar §1], [List Row §7.1], [Destructive Button §3.3], [Switch §9.1], [Tab Bar §2].
- Layout Variants: no-entries (export disabled + hint); AX5 wraps retention note.
- 7 States: First Visit = Returning (three blocks), Error (export/wipe retry), Default, Loading N/A, Empty (no-entries export), Disabled (export off).
- a11y: delete separated + double-confirmed [Destructive Confirm §1.3]; VO block order §1.1.
- Entry/Exit: gear/deep-link/receipt rows; sub-rows → WF-020/022/023/025; export sheet; wipe toast.

### WF-025 — Health Sync (FS-025; Source EI: EI-008; Source UC: UC-025; Source FR: FR-025)
- Archetype: Management. Density: Light.
- Visual Hierarchy: #1 explainer → #2 toggles → #3 log → #4 disconnect.
- Content Zones: B explainer + switchboard + log; D disconnect.
- ASCII layout:
```
+[NavBar §1: < back Health sync]-----+
| Writes: entries → State of Mind    |
| Reads: daily mood import (learn ›) |
| Write (o)   Read (o)  statuses     |
| log rows (10, failed retryable)     |
+------------------------------------+
```
- Components: [NavBar §1 standard], [Switch §9.1] ×2, [List Row §7.1] log rows.
- Layout Variants: denied variant (manual-logging note, toggles off); unavailable variant (iOS<17 note).
- 7 States: First Visit (explainer emphasis), Returning (statuses), Error (auth-query retry), Default, Loading (auth resolve), Empty (never-synced CTA), Disabled (toggles off).
- a11y: toggles labeled per direction §1.1; log failures announced §1.1.
- Entry/Exit: settings/3rd-log/badge rows; system sheet on enable; Done returns; disconnect clears watermark.

**Screen value budget, grouping & overload (per-WF, recorded 2026-10-05):**

| WF | Value contract (what the budget protects) | Grouping / containers | Open-space role | Empty / overload strategy |
|----|-------------------------------------------|----------------------|-----------------|---------------------------|
| WF-001 | Promise-first: slide message outranks chrome | A slide viewport; B CTA; D footer/dots | Viewport whitespace keeps one promise per slide | Single viewport, no scroll; Skip always visible on every slide |
| WF-023 | Plans-first: price cards outrank story | A plans; B story + CTA; D restore/close/terms | Story whitespace supports, never outsells, the prices | Story sits below fold; restore/close sticky; declined state silences re-prompt 14 days |
| WF-024 | Blocks-first: account/data/preference order fixed | B three blocks; D toggles/links | Block dividers separate reversible from destructive | Blocks scroll; destructive separated at end with double-confirm; export sheet modal |
| WF-025 | Explainer-first: trust copy outranks switches | B explainer + switchboard + log; D disconnect | Log whitespace keeps sync history subordinate | Log caps at 10 rows with retry; denied variant shows manual-logging note |

**Component consistency note**: Modal [Full-screen Modal §6.3] shared WF-001/023; [Destructive Button §3.3] pattern identical to WF-009 delete; settings [List Row §7.1] + [Switch §9.1] match domain 05.
