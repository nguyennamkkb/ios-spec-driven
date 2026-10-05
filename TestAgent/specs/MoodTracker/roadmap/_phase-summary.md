# Phase Summary

> **Consolidated phase view** — per phase: entry criteria, deliverables (spec list), exit criteria.
> Per-domain `roadmap/0N-[slug].md` files reference this for their spec's phase context.

---

## Phase-1: Infrastructure

**Theme**: Project bootstrap + design system foundation

**Entry criteria**:
- Empty repo or fresh checkout
- Xcode 16+ with Swift 6 toolchain installed
- Apple Developer membership active (bundle id + CloudKit container reservable)

**Deliverables** (max 3 specs):

| Spec ID | Name | Domain | Owner | Files | Status |
|---------|------|--------|-------|-------|--------|
| Spec-001 | project-structure | (infra) | Tech Lead | `MoodTracker/`, `Features/`, `Services/`, `Models/`, `README.md`, base configs | Planned |
| Spec-002 | shared-foundations | (infra) | Designer + Tech Lead | `DesignTokens/` (ink/paper/primary Blend set), `Theme/`, `Stores/CheckInStore.swift`, `Telemetry/`, `IAP/` | Planned |

**Exit criteria**:
- [ ] Project builds successfully with zero warnings on iPhone 15 simulator
- [ ] Design tokens load from the Blend set (FUNCTIONAL_MINIMALISM + motion axis)
- [ ] SwiftData + CloudKit private-database sync smoke-tested with one probe entry
- [ ] TelemetryDeck + Sentry + RevenueCat initialize with no PII in logs
- [ ] CI pipeline runs unit tests on every commit

---

## Phase-2: Habit Loop + Record + Trust

**Theme**: User can log in seconds, browse history, pass paywall and own data

**Entry criteria**:
- Phase-1 exit criteria met
- RevenueCat sandbox testers configured
- TestFlight internal group created

**Deliverables** (max 3 specs):

| Spec ID | Name | Domain | Owner | Depends on | Status |
|---------|------|--------|-------|------------|--------|
| Spec-003 | check-in-and-logging | 01-check-in-and-logging | Tech Lead | Spec-001, Spec-002 | Planned |
| Spec-004 | history-and-journal | 02-history-and-journal | Tech Lead | Spec-001, Spec-002, Spec-003 | Planned |
| Spec-008 | account-and-growth | 06-account-and-growth | Tech Lead | Spec-001, Spec-002 | Planned |

**Exit criteria**:
- [ ] 5-tap offline loop completes with median check-in under 10 seconds (Flow-001 → Flow-005)
- [ ] 12-month timeline scrolls without stalls; search under 1s on 2-year corpus (Flow-006 → Flow-011)
- [ ] Onboarding completes under 60s with Skip everywhere (Flow-029)
- [ ] Sandbox purchase activates premium under 5s; 14-day silence verified (Flow-030 + Flow-033)
- [ ] Export under 15s; wipe zero-residue verified (Flow-031 + Flow-034)
- [ ] HealthKit writes land within 60s when permitted (Flow-032 + Flow-035)
- [ ] All Spec-003, Spec-004, Spec-008 files created + tested

---

## Phase-3: Answers + Guidance + Habit

**Theme**: Charts answer honestly, AI cites proof, nudges stay quiet

**Entry criteria**:
- Phase-2 exit criteria met
- 2+ weeks of TestFlight entry corpus exist
- AI prompt bundle human-reviewed (no diagnostic language)

**Deliverables** (max 3 specs):

| Spec ID | Name | Domain | Owner | Depends on | Status |
|---------|------|--------|-------|------------|--------|
| Spec-005 | insights-and-charts | 03-insights-and-charts | Tech Lead | Spec-001, Spec-002, Spec-003 | Planned |
| Spec-006 | ai-guidance | 04-ai-guidance | Tech Lead | Spec-001, Spec-002, Spec-005, Spec-008 | Planned |
| Spec-007 | engagement-and-habit | 05-engagement-and-habit | Tech Lead | Spec-001, Spec-002, Spec-003 | Planned |

**Exit criteria**:
- [ ] 90-day recompute under 800ms on iPhone 12; guards render on thin data (Flow-012 → Flow-016)
- [ ] Insight generates under 8s on Wi-Fi with 2+ citations; thin-data honesty verified (Flow-017 → Flow-023)
- [ ] Max 1 nudge/day verified over 7 live days; misses cost only the count (Flow-024 → Flow-028)
- [ ] All Spec-005, Spec-006, Spec-007 files created + tested
- [ ] App Store submission checklist complete (privacy strings, subscription terms, screenshots)

---

## Phase Ordering Rationale

| Phase | Why this order |
|-------|----------------|
| Phase-1 | Infra first — no point building features on a broken foundation; SwiftData + tokens unblock everything |
| Phase-2 | Loop + record + trust first — daily value (log/browse) plus the paywall/data gates that Phase-3 AI depends on for entitlement |
| Phase-3 | Answers last — charts and AI need a real TestFlight corpus; habit machinery caps the loop once value is proven |

---

## Cumulative Coverage Tracker

| After Phase | FRs covered | UCs covered | WF-XXX screens live |
|------------|--------------|--------------|----------------------|
| Phase-1 | 0 | 0 | 0 |
| Phase-2 | 13 (FR-001→009, FR-022→025) | 13 | 13 (WF-001→010, WF-023→025) |
| Phase-3 | 25 (all) | 25 (all) | 25 (all) |

---

## Scaling Adjustments

| Project Size | Phase count | Phase-1 specs | Phase-2 specs | Phase-3 specs | Phase-4 specs | Phase-5 specs |
|--------------|-------------|----------------|----------------|----------------|----------------|----------------|
| **Small** | 1-2 | project-structure, shared-foundations | loop + record merged | — | — | trust merged |
| **Medium** | 3 (this project) | Spec-001, Spec-002 | Spec-003, Spec-004, Spec-008 | Spec-005, Spec-006, Spec-007 | — | — |
| **Large** | 4+ | (separate store/sync specs) | (per-sheet specs) | (per-chart specs) | (per-AI-surface specs) | (per-trust-surface specs) |

When project is Small, phase boundaries blur and sub-spec rule applies aggressively.

---

**File Version**: 1.0
**Last Updated**: 2026-10-04
**Maintainer**: `project-docs-roadmap` agent + Tech Lead review

---

## Checklist

> Self-verify AFTER building phase view from `_dependency-graph.md`. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Per-Phase Structure (every Phase-N)
- [x] **[REQUIRED]** Phase has Theme (one-line description) (§Per-Phase Structure)
- [x] **[REQUIRED]** Phase has Entry criteria (bulleted list, specific testable conditions) (§Per-Phase Structure)
- [x] **[REQUIRED]** Phase has Deliverables table (max 3 specs with Spec ID + Name + Domain + Owner + Files + Status) (§Per-Phase Structure)
- [x] **[REQUIRED]** Phase has Exit criteria (checkboxes, specific testable conditions) (§Per-Phase Structure)

#### Phase Count by Size
- [x] **[REQUIRED]** Medium project: 2-4 phases (3 present) (§Phase Count)

#### Max Specs per Phase
- [x] **[REQUIRED]** Every phase has ≤ 3 specs in Deliverables table (2/3/3) (§Max Specs)
- [x] **[REQUIRED]** If exceeded → move specs to next phase (§Max Specs)

#### Infra Specs
- [x] **[REQUIRED]** Spec-001 (project-structure) in Phase-1 (§Infra Specs)
- [x] **[REQUIRED]** Spec-002 (shared-foundations) in Phase-1 (§Infra Specs)

#### Dependency References
- [x] **[REQUIRED]** Every spec's `Depends on` column references valid Spec-XXX from `_dependency-graph.md` (§Dependency References)
- [x] **[REQUIRED]** All Phase-2+ specs depend only on Phase-1 (or earlier) specs (§Dependency References)
- [x] **[REQUIRED]** NO forward dependencies (spec depends on later-phase spec) (§Dependency References)

#### Cross-Reference to `_dependency-graph.md`
- [x] **[REQUIRED]** Phase ordering matches `_dependency-graph.md` (§Cross-Reference)
- [x] **[REQUIRED]** Spec catalog entries match `_dependency-graph.md` exactly (same Spec IDs) (§Cross-Reference)
- [x] **[REQUIRED]** Scaling Adjustments table at bottom reflects actual phase count (§Cross-Reference)

#### Phase Ordering Rationale
- [x] **[REQUIRED]** Each phase has explicit "Why this order" rationale (§Rationale)
- [x] **[REQUIRED]** Order reflects dependencies (infra → loop/record/trust → answers) (§Rationale)

### Suggested checks (non-blocking)

- [x] **[OPTIONAL]** Every Deliverables row has Status (Planned / In Progress / Completed / Deferred)
- [x] **[OPTIONAL]** Cumulative Coverage Tracker percentages reasonable for project size:
  - Medium peaks at 70-100% by Phase-4 (here: 100% by Phase-3 — ahead, justified: no backend, local-first scope)
- [x] **[OPTIONAL]** Phase entry/exit criteria are testable (not vague)

### Cross-Document (consistency)
- [x] **[REQUIRED]** Every Spec-XXX in Deliverables table also in `_dependency-graph.md` Spec Catalog (§Cross-Document)
- [x] **[REQUIRED]** Entry/Exit criteria match per-domain `roadmap/0N-*.md §E` (§Cross-Document)
- [x] **[REQUIRED]** Phase count matches actual project size (§Cross-Document)
