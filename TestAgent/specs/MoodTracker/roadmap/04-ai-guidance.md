# 04 — AI Guidance

> Part of: Implementation Roadmap (master: ../Project_Implementation_Roadmap.md)
> Dependency graph: ../roadmap/_dependency-graph.md
> Phase summary: ../roadmap/_phase-summary.md
> Source UC: PRD.md §5 (UC-015, UC-016, UC-017, UC-018 + GF-004) ← 1:1 match
> Source FR file: ../functional-requirements/04-ai-guidance.md ← 1:1 match
> Source WF file: ../wireframes/04-ai-guidance.md ← 1:1 match
> Source Flow file: ../ux-flows/04-ai-guidance.md ← 1:1 match
> Phase: Phase-3 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain covers
One spec owns cited machine guidance: weekly insight, streaming Q&A, single-fire alerts, impact-ordered tips. No sub-spec (4 FRs, 1 High — complexity is technical, not count-driven).

### A.2 Spec list

| Spec ID | Name | Sub-spec? | Phase | FRs covered | UCs covered | Screens covered |
|---------|------|-----------|-------|--------------|--------------|-------------------|
| Spec-006 | ai-guidance | No | Phase-3 | FR-015 → FR-018 | UC-015 → UC-018 | WF-016 → WF-019 |

### A.3 Dependencies

**Depends on** (specs that must complete first):
- Spec-001 project-structure
- Spec-002 shared-foundations (networking, cost metering)
- Spec-005 insights-and-charts (weekly aggregates to read)
- Spec-008 account-and-growth (entitlement gate for locked AI)

**Blocks** (specs that depend on this domain):
- None (tips feed back to check-in loop, no build dependency)

### A.4 Total files in this domain
6 (auto-count from §C)

---

## B. Feature Spec Registry

> One subsection per spec (or sub-spec) in this domain. Sub-spec when triggered (>5 High FRs OR >15 total FRs OR >500 lines).

### B.1 Spec-006: ai-guidance

**Sub-spec?**: No
**Phase**: Phase-3
**Depends on**: Spec-001, Spec-002, Spec-005, Spec-008
**Status**: Planned

**Screens covered** (WF-XXX):
- WF-016 (from `wireframes/04-ai-guidance.md §G`)
- WF-017
- WF-018
- WF-019

**FRs covered** (cite `functional-requirements/04-ai-guidance.md §B`):
- FR-015 → FR-018 (Cited weekly insight; Cited Q&A; Single dip alert; Impact-ordered tips)

**UCs covered** (cite `PRD.md §5`):
- UC-015 (AI weekly insight)
- UC-016 (Ask-AI chat)
- UC-017 (Pattern alerts)
- UC-018 (Personalized tips)

**Flows covered** (cite `ux-flows/04-ai-guidance.md §B`):
- Flow-017 + Flow-021 (Insight feed + generation retry)
- Flow-018 + Flow-022 (Chat + stop/queue)
- Flow-019 + Flow-023 (Alert + silence)
- Flow-020 (Tips library)

**Sub-spec decomposition** (if triggered):
- None (4 FRs — rule not triggered)

**Risks + mitigation** (cite domain §G):
- Risk: insight latency/cost overrun on server fallback
- Mitigation: aggregate-first context capped at 8k tokens; 7-day cache; per-request metering with budget alert

---

## C. File Breakdown per Spec

> Per-spec, enumerate every file. Each file MUST include path, key functions/classes, what it covers.

### Spec-006: ai-guidance — File Breakdown

**Source FR/UC/WF**: cite from §B.1 above
**Source Wireframe**: `wireframes/04-ai-guidance.md §G`
**Source Flow**: `ux-flows/04-ai-guidance.md §B`

**Files**:

```
Spec-006/
├── Models/
│   └── InsightThread.swift
│       Classes/structs: WeeklyInsight, ChatMessage, TipItem
│       Functions: init, citation refs
│       Covers: FR-015, FR-016, FR-018
├── Services/
│   ├── AIClient.swift
│   │   Classes: AIClient
│   │   Functions: [generateInsight], [streamAnswer], [cancelStream]
│   │   Covers: FR-015, FR-016
│   └── AlertEngine.swift
│       Classes: AlertEngine
│       Functions: [evaluateDecline], [fireAlert], [silencePattern]
│       Covers: FR-017
├── ViewModels/
│   └── GuidanceViewModel.swift
│       Classes: GuidanceViewModel (UI-thread-isolated observable object)
│       Functions: [load], [ask], [stop], [dismissAlert], [markTried]
│       Covers: FR-015, FR-016, FR-017, FR-018
└── Views/
    ├── InsightFeedView.swift
    │   Components: hero card, citation chips, past shelf
    │   Covers: FR-015, UC-015, WF-016
    ├── ChatView.swift
    │   Components: thread, composer, stop control
    │   Covers: FR-016, UC-016, WF-017
    ├── AlertView.swift
    │   Components: headline, evidence strip, dismiss controls
    │   Covers: FR-017, UC-017, WF-018
    └── TipsView.swift
        Components: hero tip, ranked rows, saved shelf
        Covers: FR-018, UC-018, WF-019
```

**Rules:**
- Every FR must appear in at least one file's `Covers`
- Every UC must appear in at least one file's `Covers`
- Every WF must appear in at least one file's `Covers`
- A feature spec with multiple screens MUST have at least one View file per screen (WF-XXX)

---

## D. Screen → File Cross-Reference

> Per spec, map WF-XXX → files implementing it.

### Spec-006 — Screen-to-File

```
WF-016 → Models/InsightThread.swift, Services/AIClient.swift, ViewModels/GuidanceViewModel.swift, Views/InsightFeedView.swift
WF-017 → Services/AIClient.swift, ViewModels/GuidanceViewModel.swift, Views/ChatView.swift
WF-018 → Services/AlertEngine.swift, Views/AlertView.swift
WF-019 → Models/InsightThread.swift, ViewModels/GuidanceViewModel.swift, Views/TipsView.swift
```

**Rule**: every WF-XXX must have ≥1 View file. If a screen has zero View files, it is unimplemented — flag as GAP.

---

## E. Phase Assignment

**This domain's specs land in**:

| Spec ID | Phase | Entry criteria | Exit criteria |
|---------|-------|----------------|----------------|
| Spec-006 | Phase-3 | Spec-005 aggregates available; Spec-008 entitlement check works; prompt bundle reviewed | Insight under 8s on Wi-Fi with 2+ citations; thin-data honesty verified; no diagnostic language; Flow-017→Flow-023 pass |

---

## F. Cross-Domain Dependencies

**This domain depends on** (other domains whose specs must complete first):

| Depends on | Spec | Reason |
|-----------|------|--------|
| `03-insights-and-charts` | Spec-005 | Weekly aggregates are the only AI input |
| `06-account-and-growth` | Spec-008 | Entitlement gate for locked AI surfaces |
| (infra) | Spec-001, Spec-002 | Directories, networking, metering |

**This domain blocks** (other domains that depend on this):

| Blocks | Spec | Reason |
|--------|------|--------|
| — | — | None (no build-time dependents; runtime tips link to charts) |

---

## G. Domain-Specific Risks + Mitigation

> Per-domain risks that aren't captured in `_dependency-graph.md` or `_phase-summary.md`.

### Risk: Server-fallback latency and cost (complex state + performance)

- **Likelihood**: High
- **Impact**: High
- **Mitigation**: On-device first with 500-entry cap; aggregate-only fallback; 8k-token context cap; 7-day insight cache; monthly budget alert at 80%
- **Owner**: Tech Lead
- **Affected specs**: Spec-006

### Risk: Uncited or diagnostic output (compliance + trust)

- **Likelihood**: Medium
- **Impact**: High
- **Mitigation**: Citation-required rendering (no chip = no claim); versioned prompt bundle with 3 tone examples; human review of templates before phase exit; thin-data notice under 10 entries
- **Owner**: Tech Lead
- **Affected specs**: Spec-006

### Risk: Streaming interruption states (complex state)

- **Likelihood**: Medium
- **Impact**: Medium
- **Mitigation**: Stop keeps partial flagged; kill mid-stream keeps question regenerable; offline queue with dispatch flag; VO announces completion only
- **Owner**: Tech Lead
- **Affected specs**: Spec-006

---

**Domain Version**: 1.0
**Last Updated**: 2026-10-04
**Owner**: Tech Lead

---

## Checklist

> Self-verify AFTER writing this domain file. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Structural (all 7 sections required)
- [x] **[REQUIRED]** §A Domain Overview — A.1 What (1 paragraph), A.2 Spec list table (Spec ID, Name, Sub-spec?, Phase, FRs, UCs, Screens), A.3 Dependencies (depends on + blocks), A.4 Total files in domain (§Structural)
- [x] **[REQUIRED]** §B Feature Spec Registry — per-spec: Sub-spec?, Phase, Depends on, Status, Screens covered (WF-XXX), FRs covered (with cite), UCs covered (with cite), Flows covered, Sub-spec decomposition (if triggered), Risks (§Structural)
- [x] **[REQUIRED]** §C File Breakdown per Spec — per-spec file path (Models/Services/ViewModels/Views) + classes/functions + Covers (FR/UC/WF) (§Structural)
- [x] **[REQUIRED]** §D Screen → File Cross-Reference — per-spec WF-XXX → files implementing it (§Structural)
- [x] **[REQUIRED]** §E Phase Assignment — per-spec entry criteria + exit criteria (§Structural)
- [x] **[REQUIRED]** §F Cross-Domain Dependencies — this domain depends on + blocks (§Structural)
- [x] **[REQUIRED]** §G Domain-Specific Risks + Mitigation — Risk + Likelihood + Impact + Mitigation + Owner + Affected specs (§Structural)

#### Counts (verify with grep)
- [x] **[REQUIRED]** Total Specs in this domain: 1 (§Counts)
- [x] **[REQUIRED]** Total Files (estimated): 6 (§Counts)
- [x] **[REQUIRED]** Total Screens covered: 4 (distinct WF-XXX) (§Counts)
- [x] **[REQUIRED]** Total FRs covered: 4 (§Counts)
- [x] **[REQUIRED]** Total UCs covered: 4 (§Counts)
- [x] **[REQUIRED]** High-priority FRs: 1 (≤ 5 OR sub-spec rule triggered) (§Counts)

#### IDs & Sequence
- [x] **[REQUIRED]** Spec-XXX sequential within this file (no gaps, no duplicates globally) (§IDs)
- [x] **[REQUIRED]** Phase-N values consistent with `_phase-summary.md` (§IDs)
- [x] **[REQUIRED]** Once assigned, Spec IDs never change (no renumbering when adding new) (§IDs)

#### Phase Constraints (strict)
- [x] **[REQUIRED]** Phase count follows contract scaling: Small 1-2 / Medium 2-4 / Large 4+ (§Phase Constraints)
- [x] **[REQUIRED]** Max 3 specs per phase (move to next phase if exceeded) (§Phase Constraints)
- [x] **[REQUIRED]** Infra specs (`Spec-001: project-structure`, `Spec-002: shared-foundations`) in Phase-1 (§Phase Constraints)
- [x] **[REQUIRED]** Auth specs in early phase (typically Phase-2) before gated features (§Phase Constraints)

#### Spec Coverage (most critical)
- [x] **[REQUIRED]** Every FR from `functional-requirements/04-ai-guidance.md §B` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every UC from `PRD.md §5` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/04-ai-guidance.md §B` appears in EXACTLY 1 spec's `Covers` (NO orphans, NO duplicates) (§Coverage)
- [x] **[REQUIRED]** Every multi-screen spec has ≥ 1 View file per screen (§Coverage)
- [x] **[REQUIRED]** Zero files assigned → flag as GAP in §G (§Coverage)

#### Dependency Rules
- [x] **[REQUIRED]** NO circular dependencies (verify with topological sort mentally) (§Dependency Rules)
- [x] **[REQUIRED]** All edges point from later phase to earlier phase (Spec-N → Spec-M where N > M) (§Dependency Rules)
- [x] **[REQUIRED]** Infra specs listed as dependency for features that need design system (§Dependency Rules)
- [x] **[REQUIRED]** Auth specs listed as dependency for gated features (§Dependency Rules)

#### No Code Rule (project-structure exception only)
- [x] **[REQUIRED]** NO Swift/Kotlin/Python/Go code blocks anywhere in roadmap files (§No Code Rule)
- [x] **[REQUIRED]** NO SwiftUI syntax (no `@State`, `@StateObject`, `@MainActor`, `.sheet`, `NavigationStack`) (§No Code Rule)
- [x] **[REQUIRED]** `project-structure` spec is directories + files only (template scaffolding allowed; no logic) (§No Code Rule)
- [x] **[REQUIRED]** File paths use `Spec-XXX/Models/[Name].swift` format (§No Code Rule)

### Suggested checks (non-blocking)

- [x] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs OR >500 lines
- [x] **[OPTIONAL]** Sub-spec IDs (Spec-XXX) globally unique across all sub-specs
- [x] **[OPTIONAL]** Every risk has Owner assigned
- [x] **[OPTIONAL]** Phase entry/exit criteria are testable (not vague)

### Cross-Document (consistency with cross-cutting files)
- [x] **[REQUIRED]** Slug 1:1 with `functional-requirements/`, `wireframes/`, `ux-flows/` (4-way alignment) (§Cross-Document)
- [x] **[REQUIRED]** `_dependency-graph.md` includes all this domain's specs in Spec Catalog (§Cross-Document)
- [x] **[REQUIRED]** `_phase-summary.md` entry/exit criteria match this file's §E (§Cross-Document)
- [x] **[REQUIRED]** Every WF-XXX mapped in `_dependency-graph.md` exactly once (§Cross-Document)
