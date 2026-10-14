# UX Flows Per-Domain File Skeleton

> **Reference template** — `project-docs-flows` agent generates one `ux-flows/0N-[slug].md` per PRD feature group using this skeleton.
> Read first, then fill with project-specific content.
> Slug rule: feature group name → lowercase, hyphenated. **Must match `wireframes/0N-[slug].md` slug 1:1**.

---

## File naming convention

```
ux-flows/
├── 0N-[slug-from-prd-§2.N].md    # MUST match wireframes/0N-[slug].md (same index 0N, same slug)
├── ...
├── _ux-flows-skeleton.md         # this file (reference)
├── _cross-cutting-flows.md       # multi-domain journeys (login→home→checkout)
└── _app-wide-patterns.md         # error/loading/offline/a11y (applied app-wide)
```

---

## Per-domain file structure (sections A→G)

```markdown
# [NN] — [Domain Name]

> Part of: UX Flows (master: ../UX_Flows.md)
> Multi-domain journeys: ../ux-flows/_cross-cutting-flows.md
> App-wide patterns: ../ux-flows/_app-wide-patterns.md
> Source Wireframes file: ../../wireframes/0N-[slug].md   ← 1:1 match (mandatory)
> Source UC: PRD.md §5 (UC-XXX + GF flows)             ← 1:1 match (mandatory)
> Source FR file: ../../functional-requirements/0N-[slug].md ← 1:1 match (mandatory)
> Screens in scope: WF-XXX → WF-YYY | Owner: [Designer]

## A. Domain Overview

### A.1 What this domain covers
[1 paragraph: which screens participate in flows, what user goals this domain supports]

### A.2 Screen inventory

| Screen (WF-XXX) | Source Wireframe | Source UC | Source FR |
|------------------|--------------------|-----------|-----------|
| WF-XXX | `wireframes/0N-[slug].md §B.X` | UC-XXX | FR-XXX |
| ... | ... | ... | ... |

### A.3 Flow types in this domain

- **Navigation flows**: [which screens connect within domain]
- **Enhancement flows**: [pull-to-refresh / skeleton / swipe / etc.]
- **Cross-domain handoffs**: [which flows leave/enter this domain — see §D/§E]

### A.4 Entry / Exit summary
- Entry: [where users come from when entering this domain's flows]
- Exit: [where users go when leaving]

---

## B. Screen Navigation Flows

> One Mermaid diagram per screen showing how users navigate from this screen to others (within domain + cross-domain references).
> Color coding: green=success, red=error, blue=normal, yellow=warning.

### B.1 [Screen Name] (WF-XXX)

**Source Wireframe**: `wireframes/0N-[slug].md §B.X`

**Source UC**: UC-XXX (Main Flow + Alternative Flows)

```mermaid
flowchart TD
    WF-XXX[WF-XXX Screen Name] -->|success| WF-YYY[WF-YYY Next Screen]
    WF-XXX -->|tap action 1| WF-XXX-A1[Action Target A]
    WF-XXX -->|tap action 2| WF-XXX-A2[Action Target B]
    WF-XXX -->|error| WF-XXX-ERR[Error State]
    style WF-XXX fill:#87CEEB
    style WF-YYY fill:#90EE90
    style WF-XXX-ERR fill:#FFB6C1
```

**Navigation paths:**
- [From → To]: [trigger condition] → [reaction cite `_actions-catalog.md §X.Y`]

**Cross-domain references:**
- Out: see §E for cross-domain flows leaving this screen
- In: see §D for cross-domain flows arriving at this screen

---

### B.2 [Next Screen] (WF-XXX)
[Repeat structure for every screen in this domain]

---

## C. UX Enhancement Flows

> Per-screen enhancements (pull-to-refresh, skeleton loading, swipe actions, etc.) that apply within this domain.
> Full pattern specs in `_app-wide-patterns.md` — cite by section, do not reproduce.

### C.1 [Screen WF-XXX] — Pull-to-Refresh
- **Pattern**: cite `_app-wide-patterns.md §5 Pull-to-Refresh`
- **Trigger**: [user pulls down]
- **Behavior**: [visual + interaction spec, citation pattern]

### C.2 [Screen WF-XXX] — Swipe Actions
- **Pattern**: cite `_app-wide-patterns.md §X Swipe Actions`
- **Trigger**: [user swipes left/right on row]
- **Revealed actions**: [list with icons]
- **Reaction**: [haptic + visual]

### C.3 [Screen WF-XXX] — Empty State
- **Pattern**: cite `_app-wide-patterns.md §4 Empty State`
- **Trigger**: [no data to display]
- **Behavior**: [illustration + CTA]

[Repeat per screen per enhancement]

---

## D. Cross-Domain Flows IN

> Flows arriving at this domain from other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### D.1 From `02-[other-slug].md` (Domain 02)

**Journey reference**: `_cross-cutting-flows.md §Journey-XXX`
- Source screen: WF-XXX (in `02-[other-slug].md`)
- Destination screen: WF-YYY (in this domain)
- Trigger: [user action that triggers handoff]
- UI reaction: [transition spec, cite `_app-wide-patterns.md §Transition`]

[Repeat per incoming cross-domain flow]

---

## E. Cross-Domain Flows OUT

> Flows leaving this domain to other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### E.1 To `03-[other-slug].md` (Domain 03)

**Journey reference**: `_cross-cutting-flows.md §Journey-XXX`
- Source screen: WF-XXX (in this domain)
- Destination screen: WF-YYY (in `03-[other-slug].md`)
- Trigger: [user action that triggers handoff]
- UI reaction: [transition spec]

[Repeat per outgoing cross-domain flow]

---

## F. Domain-Specific Error Paths

> Error paths specific to this domain's screens. Cite `_app-wide-patterns.md §1 Error Handling` for the general pattern, then describe domain-specific error states.

### F.1 [Screen WF-XXX] — Network Error

- **Trigger**: API call fails (cite `functional-requirements/0N-[slug].md §B FR-XXX ERR-XXX.Y`)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: [error illustration + retry CTA]
- **Haptic**: `[Haptic §3.6 Error]`
- **Recovery**: cite `_app-wide-patterns.md §1.1 → Recovery §5.2 Retry button`

### F.2 [Screen WF-XXX] — Validation Error

- **Trigger**: [form field fails validation — cite `functional-requirements/0N-[slug].md §C VR-XXX.Y`]
- **Pattern**: cite `_app-wide-patterns.md §1.2 Validation Error`
- **UI**: [inline error below field]
- **Recovery**: [user corrects + retries]

[Repeat per error per screen]

---

## G. Domain-Specific Recovery Paths

> Recovery paths specific to this domain. Cite `_app-wide-patterns.md §1` for the recovery pattern catalog.

### G.1 [Screen WF-XXX] — Recovery from Network Error

- **Pattern**: cite `_app-wide-patterns.md §1.3 Recovery`
- **User action**: tap retry button
- **Behavior**: re-fetch + show success/error toast

### G.2 [Screen WF-XXX] — Undo Last Action

- **Pattern**: cite `_actions-catalog.md §5.1 Undo toast` (5s window)
- **User action**: tap Undo in snackbar
- **Behavior**: revert last destructive action

[Repeat per recovery per screen]

---

**Domain Version**: 1.0
**Last Updated**: 2026
**Owner**: [Designer name]

---

## Checklist

> Self-verify AFTER writing this domain file. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Structural (all 7 sections required)
- [ ] **[REQUIRED]** §A Domain Overview — A.1 What (1 paragraph), A.2 Screen inventory table, A.3 Flow types (Navigation / Enhancement / Cross-domain), A.4 Entry/Exit (§Structural)
- [ ] **[REQUIRED]** §B Screen Navigation Flows — per-screen Mermaid diagrams with success (green) + alternative (red) paths, navigation paths table, cross-domain references (§Structural)
- [ ] **[REQUIRED]** §C UX Enhancement Flows — per-screen enhancements cite `_app-wide-patterns.md §X.Y` (Pull-to-Refresh / Skeleton / Swipe / Empty / Error etc.) (§Structural)
- [ ] **[REQUIRED]** §D Cross-Domain Flows IN — list of journeys arriving at this domain, reference `§Journey-XXX` from `_cross-cutting-flows.md` (§Structural)
- [ ] **[REQUIRED]** §E Cross-Domain Flows OUT — list of journeys leaving this domain, reference `§Journey-XXX` (§Structural)
- [ ] **[REQUIRED]** §F Domain-Specific Error Paths — per-screen error states with reaction citations (`_actions-catalog.md §X.Y`) (§Structural)
- [ ] **[REQUIRED]** §G Domain-Specific Recovery Paths — per-screen recovery with reaction citations + `_app-wide-patterns.md §X.Y` (§Structural)

#### Counts (verify with grep)
- [ ] **[REQUIRED]** Total flows in this domain: __ (§Counts)
- [ ] **[REQUIRED]** Total Mermaid diagrams: __ (≥ 1 per screen) (§Counts)
- [ ] **[REQUIRED]** Every critical user goal has success path AND recovery path (count: __) (§Counts)
- [ ] **[REQUIRED]** Every screen has ≥ 1 flow in §B (§Counts)

#### IDs & Sequence
- [ ] **[REQUIRED]** Flow-XXX sequential within this file (no gaps) (§IDs)
- [ ] **[REQUIRED]** NO orphan flows (every flow references real WF-XXX from `wireframes/0N-[slug].md`) (§IDs)
- [ ] **[REQUIRED]** Once assigned, IDs never change (no renumbering when adding new) (§IDs)

#### Mermaid Standards (strict)
- [ ] **[REQUIRED]** Every Mermaid block has `flowchart TD` or `flowchart LR` header (§Mermaid)
- [ ] **[REQUIRED]** Every diagram has valid edges (no broken syntax — verify parse mentally) (§Mermaid)
- [ ] **[REQUIRED]** Color coding uses ONLY canonical hex (§Mermaid):
  - `#90EE90` (green/success), `#FFB6C1` (red/error), `#87CEEB` (blue/normal)
  - `#FFE4B5` (yellow/warning), `#DDA0DD` (purple/cross-domain), `#D3D3D3` (gray/disabled)
- [ ] **[REQUIRED]** NO arbitrary colors like `#FF0000` or `#00FF00` (§Mermaid)

#### WF Coverage (most critical)
- [ ] **[REQUIRED]** Every WF-XXX from `wireframes/0N-[slug].md` appears in ≥ 1 flow in §B (§Coverage)
- [ ] **[REQUIRED]** Every screen has success path (green edge) defined (§Coverage)
- [ ] **[REQUIRED]** Every screen with API calls has recovery path defined (§Coverage)
- [ ] **[REQUIRED]** No dead ends (every flow has at least one exit) (§Coverage)

#### Multi-Domain Dedup (critical)
- [ ] **[REQUIRED]** NO multi-domain journeys in this per-domain file (those belong in `_cross-cutting-flows.md`) (§Dedup)
- [ ] **[REQUIRED]** Per-domain §D / §E reference Journey IDs by `§Journey-XXX` format only (§Dedup)
- [ ] **[REQUIRED]** Verify manually: scan all §B Mermaid diagrams for any with ≥ 2 different slug prefixes (§Dedup)

#### Catalog Citations
- [ ] **[REQUIRED]** Every `_app-wide-patterns.md §X.Y` citation resolves in base catalog or Extension Log (§Citations)
- [ ] **[REQUIRED]** Every `use-cases/_actions-catalog.md §X.Y` (project copy, seeded by FR P2) citation resolves (§Citations)
- [ ] **[REQUIRED]** NO invented patterns (§Citations)

### Suggested checks (non-blocking)

- [ ] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High flows OR >15 total flows OR >500 lines
- [ ] **[OPTIONAL]** Recovery paths cite `_app-wide-patterns.md §1.X` for error pattern
- [ ] **[OPTIONAL]** Domain-Specific Error Paths cite `_app-wide-patterns.md §1.X`

### Cross-Document (downstream)
- [ ] **[REQUIRED]** Slug 1:1 with `wireframes/0N-[slug].md` AND `functional-requirements/0N-[slug].md` (3-way alignment) (§Cross-Document)
- [ ] **[REQUIRED]** Will be picked up by `roadmap/` (Step 8) with same slug — leave UNCHECKED until Step 8 Roadmap is approved; ticking it now fails this checklist (§Cross-Document)
- [ ] **[REQUIRED]** Every Flow-XXX will be referenced in Roadmap spec `Covers` field — leave UNCHECKED until Step 8 Roadmap is approved; ticking it now fails this checklist (§Cross-Document)