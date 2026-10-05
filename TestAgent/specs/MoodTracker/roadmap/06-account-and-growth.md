# 06 — Account and Growth

> Part of: Implementation Roadmap (master: ../Project_Implementation_Roadmap.md)
> Dependency graph: ../roadmap/_dependency-graph.md
> Phase summary: ../roadmap/_phase-summary.md
> Source UC: PRD.md §5 (UC-022, UC-023, UC-024, UC-025 + GF-006) ← 1:1 match
> Source FR file: ../functional-requirements/06-account-and-growth.md ← 1:1 match
> Source WF file: ../wireframes/06-account-and-growth.md ← 1:1 match
> Source Flow file: ../ux-flows/06-account-and-growth.md ← 1:1 match
> Phase: Phase-2 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain covers
One spec owns trust surfaces: onboarding, price-first paywall with respected decline, reachable export with atomic wipe, per-direction health consent. It also carries the optional Apple sign-in and entitlement checks that gated features depend on (account-gate role in place of a mandatory-auth spec). No sub-spec (4 FRs, 2 High).

### A.2 Spec list

| Spec ID | Name | Sub-spec? | Phase | FRs covered | UCs covered | Screens covered |
|---------|------|-----------|-------|--------------|--------------|-------------------|
| Spec-008 | account-and-growth | No | Phase-2 | FR-022 → FR-025 | UC-022 → UC-025 | WF-001, WF-023 → WF-025 |

### A.3 Dependencies

**Depends on** (specs that must complete first):
- Spec-001 project-structure
- Spec-002 shared-foundations (RevenueCat entitlement, HealthKit scaffold, tokens)

**Blocks** (specs that depend on this domain):
- Spec-006 ai-guidance (entitlement gate for locked AI)

### A.4 Total files in this domain
7 (auto-count from §C)

---

## B. Feature Spec Registry

> One subsection per spec (or sub-spec) in this domain. Sub-spec when triggered (>5 High FRs OR >15 total FRs OR >500 lines).

### B.1 Spec-008: account-and-growth

**Sub-spec?**: No
**Phase**: Phase-2
**Depends on**: Spec-001, Spec-002
**Status**: Planned

**Screens covered** (WF-XXX):
- WF-001 (from `wireframes/06-account-and-growth.md §G`)
- WF-023
- WF-024
- WF-025

**FRs covered** (cite `functional-requirements/06-account-and-growth.md §B`):
- FR-022 → FR-025 (Onboarding; Subscription; Export + wipe; HealthKit sync)

**UCs covered** (cite `PRD.md §5`):
- UC-022 (Onboarding)
- UC-023 (Subscription)
- UC-024 (Settings export delete)
- UC-025 (HealthKit sync)

**Flows covered** (cite `ux-flows/06-account-and-growth.md §B`):
- Flow-029 (Onboarding)
- Flow-030 + Flow-033 (Paywall + purchase sub-flow)
- Flow-031 + Flow-034 (Settings + wipe sub-flow)
- Flow-032 + Flow-035 (Health sync + deny sub-flow)

**Sub-spec decomposition** (if triggered):
- None (4 FRs — rule not triggered)

**Risks + mitigation** (cite domain §G):
- Risk: StoreKit sandbox vs production entitlement drift
- Mitigation: RevenueCat sandbox testers + TestFlight review before phase exit; verify-then-retry on every purchase path

---

## C. File Breakdown per Spec

> Per-spec, enumerate every file. Each file MUST include path, key functions/classes, what it covers.

### Spec-008: account-and-growth — File Breakdown

**Source FR/UC/WF**: cite from §B.1 above
**Source Wireframe**: `wireframes/06-account-and-growth.md §G`
**Source Flow**: `ux-flows/06-account-and-growth.md §B`

**Files**:

```
Spec-008/
├── Models/
│   └── AccountState.swift
│       Classes/structs: Plan, Entitlement, SyncStatus
│       Functions: init, isPremium
│       Covers: FR-023, FR-025
├── Services/
│   ├── EntitlementService.swift
│   │   Classes: EntitlementService
│   │   Functions: [purchase], [restore], [silenceWindow]
│   │   Covers: FR-023
│   ├── DataExport.swift
│   │   Classes: DataExport
│   │   Functions: [exportCSV], [exportPDF], [wipeAll]
│   │   Covers: FR-024
│   └── HealthSync.swift
│       Classes: HealthSync
│       Functions: [requestDirections], [writeEntry], [importDaily], [disconnect]
│       Covers: FR-025
├── ViewModels/
│   └── AccountViewModel.swift
│       Classes: AccountViewModel (UI-thread-isolated observable object)
│       Functions: [load], [subscribe], [export], [confirmWipe], [toggleSync]
│       Covers: FR-022, FR-023, FR-024, FR-025
└── Views/
    ├── OnboardingView.swift
    │   Components: slide pager, Skip, reminder opt-in
    │   Covers: FR-022, UC-022, WF-001
    ├── PaywallView.swift
    │   Components: plan cards, story, subscribe footer
    │   Covers: FR-023, UC-023, WF-023
    ├── SettingsView.swift
    │   Components: account/data/preference blocks
    │   Covers: FR-024, UC-024, WF-024
    └── HealthSyncView.swift
        Components: explainer, toggles, sync log
        Covers: FR-025, UC-025, WF-025
```

**Rules:**
- Every FR must appear in at least one file's `Covers`
- Every UC must appear in at least one file's `Covers`
- Every WF must appear in at least one file's `Covers`
- A feature spec with multiple screens MUST have at least one View file per screen (WF-XXX)

---

## D. Screen → File Cross-Reference

> Per spec, map WF-XXX → files implementing it.

### Spec-008 — Screen-to-File

```
WF-001 → ViewModels/AccountViewModel.swift, Views/OnboardingView.swift
WF-023 → Models/AccountState.swift, Services/EntitlementService.swift, ViewModels/AccountViewModel.swift, Views/PaywallView.swift
WF-024 → Services/DataExport.swift, ViewModels/AccountViewModel.swift, Views/SettingsView.swift
WF-025 → Models/AccountState.swift, Services/HealthSync.swift, ViewModels/AccountViewModel.swift, Views/HealthSyncView.swift
```

**Rule**: every WF-XXX must have ≥1 View file. If a screen has zero View files, it is unimplemented — flag as GAP.

---

## E. Phase Assignment

**This domain's specs land in**:

| Spec ID | Phase | Entry criteria | Exit criteria |
|---------|-------|----------------|----------------|
| Spec-008 | Phase-2 | Spec-002 entitlement + HealthKit scaffolds build; sandbox testers ready | Onboarding under 60s; purchase under 5s + 14-day silence verified; export under 15s; wipe zero-residue; Flow-029→Flow-035 pass |

---

## F. Cross-Domain Dependencies

**This domain depends on** (other domains whose specs must complete first):

| Depends on | Spec | Reason |
|-----------|------|--------|
| (infra) | Spec-001, Spec-002 | Directories, RevenueCat + HealthKit scaffolds, tokens |

**This domain blocks** (other domains that depend on this):

| Blocks | Spec | Reason |
|--------|------|--------|
| `04-ai-guidance` | Spec-006 | Entitlement gate for locked AI (account-gate role; no mandatory auth exists, so no auth-spec edge) |

---

## G. Domain-Specific Risks + Mitigation

> Per-domain risks that aren't captured in `_dependency-graph.md` or `_phase-summary.md`.

### Risk: StoreKit review + entitlement drift (account-gate)

- **Likelihood**: Medium
- **Impact**: High
- **Mitigation**: Sandbox + TestFlight purchase drills; verify-then-retry; silence-window integration test across locked taps
- **Owner**: Tech Lead
- **Affected specs**: Spec-008

### Risk: Atomic wipe residue (privacy)

- **Likelihood**: Low
- **Impact**: High
- **Mitigation**: Kill-mid-wipe test asserting zero residue across local + iCloud + created HealthKit records; partial-file discard test on export
- **Owner**: Tech Lead
- **Affected specs**: Spec-008

### Risk: HealthKit per-direction consent confusion (trust)

- **Likelihood**: Medium
- **Impact**: Medium
- **Mitigation**: Separate toggles with explicit explainer; denied-state manual path tested; no blanket consent anywhere
- **Owner**: Designer
- **Affected specs**: Spec-008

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
- [x] **[REQUIRED]** Total Files (estimated): 7 (§Counts)
- [x] **[REQUIRED]** Total Screens covered: 4 (distinct WF-XXX) (§Counts)
- [x] **[REQUIRED]** Total FRs covered: 4 (§Counts)
- [x] **[REQUIRED]** Total UCs covered: 4 (§Counts)
- [x] **[REQUIRED]** High-priority FRs: 2 (≤ 5 OR sub-spec rule triggered) (§Counts)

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
- [x] **[REQUIRED]** Every FR from `functional-requirements/06-account-and-growth.md §B` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every UC from `PRD.md §5` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/06-account-and-growth.md §B` appears in EXACTLY 1 spec's `Covers` (NO orphans, NO duplicates) (§Coverage)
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
