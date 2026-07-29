# Phase Summary

> **Consolidated phase view** — per phase: entry criteria, deliverables (spec list), exit criteria.
> Per-domain `roadmap/0N-[slug].md` files reference this for their spec's phase context.

---

## Phase-1: Infrastructure

**Theme**: Project bootstrap + design system foundation

**Entry criteria**:
- Empty repo or fresh checkout
- Development environment set up (Xcode, package manager)

**Deliverables** (max 3 specs):

| Spec ID | Name | Domain | Owner | Files | Status |
|---------|------|--------|-------|-------|--------|
| Spec-001 | project-structure | (infra) | Tech Lead | `Package.swift`, `project.yml`, `.gitignore`, `README.md`, base config files | Planned |
| Spec-002 | shared-foundations | (infra) | Designer + Tech Lead | `DesignTokens/`, `Theme/`, `Extensions/`, base utilities | Planned |

**Exit criteria**:
- [ ] Project builds successfully (`xcodebuild` exits 0)
- [ ] Design tokens loaded from chosen token file (`DESIGN_TOKEN_*.json`)
- [ ] Theme applied app-wide
- [ ] Base utility functions available (`Color+Extensions`, `View+Extensions`)
- [ ] CI pipeline runs on every commit
- [ ] All Spec-001 + Spec-002 files created and pass lint

---

## Phase-2: Auth & Onboarding

**Theme**: User can sign up / sign in and reach home

**Entry criteria**:
- Phase-1 exit criteria met
- Backend auth API available (or mocked for offline dev)

**Deliverables** (max 3 specs):

| Spec ID | Name | Domain | Owner | Depends on | Status |
|---------|------|--------|-------|------------|--------|
| Spec-003 | auth-account | 01-auth-account | Tech Lead | Spec-001, Spec-002 | Planned |
| Spec-004 | splash | (system) | Tech Lead | Spec-001, Spec-002 | Planned |
| Spec-005 | onboarding | 01-auth-account | Designer + Tech Lead | Spec-003, Spec-004 | Planned |

**Exit criteria**:
- [ ] User can sign up with email + password
- [ ] User can sign in with email + password
- [ ] Token persisted to Keychain
- [ ] Session expiry triggers re-auth flow (`_cross-cutting-flows.md §Journey-005`)
- [ ] Splash screen shows while token check runs
- [ ] Onboarding displays for first-time users only
- [ ] All Spec-003, Spec-004, Spec-005 files created + tested

---

## Phase-3: Core Features

**Theme**: Main feature flows work end-to-end

**Entry criteria**:
- Phase-2 exit criteria met
- Backend core API available (or mocked)

**Deliverables** (max 3 specs):

| Spec ID | Name | Domain | Owner | Depends on | Status |
|---------|------|--------|-------|------------|--------|
| Spec-006 | browse-discovery | 02-browse-discovery | Tech Lead | Spec-003, Spec-005 | Planned |
| Spec-007 | product-detail | 03-product-content | Tech Lead | Spec-006 | Planned |
| Spec-008 | cart-checkout | 04-cart-transaction | Tech Lead | Spec-007 | Planned |

**Exit criteria**:
- [ ] User can browse feed on home screen
- [ ] User can search and filter results
- [ ] User can view product detail
- [ ] User can add product to cart
- [ ] User can complete checkout flow (`_cross-cutting-flows.md §Journey-003`)
- [ ] All Spec-006, Spec-007, Spec-008 files created + tested

---

## Phase-4: Engagement & Retention

**Theme**: Engagement features + push notifications

**Entry criteria**:
- Phase-3 exit criteria met
- Push notification service configured

**Deliverables** (max 3 specs):

| Spec ID | Name | Domain | Owner | Depends on | Status |
|---------|------|--------|-------|------------|--------|
| Spec-009 | engagement | 05-engagement | Tech Lead | Spec-006, Spec-007 | Planned |
| Spec-010 | content-creation | 06-content-creation | Tech Lead | Spec-003, Spec-005 | Planned |
| Spec-011 | notifications | 07-notifications | Tech Lead | Spec-003 | Planned |

**Exit criteria**:
- [ ] User can like / save / share content
- [ ] User can create + publish content
- [ ] User receives push notifications
- [ ] User can manage notification settings
- [ ] All Spec-009, Spec-010, Spec-011 files created + tested

---

## Phase-5: Settings & System

**Theme**: User settings + edge case handling

**Entry criteria**:
- Phase-4 exit criteria met

**Deliverables** (max 3 specs):

| Spec ID | Name | Domain | Owner | Depends on | Status |
|---------|------|--------|-------|------------|--------|
| Spec-012 | settings | 08-settings | Tech Lead | Spec-003 | Planned |
| Spec-013 | system-edge | 10-system-edge | Tech Lead | Spec-001, Spec-002 | Planned |

**Exit criteria**:
- [ ] User can edit profile (name, avatar, etc.)
- [ ] User can manage preferences (theme, language, notifications)
- [ ] User can sign out
- [ ] User can delete account (with confirmation)
- [ ] Error states handled app-wide
- [ ] Offline states handled app-wide
- [ ] All Spec-012, Spec-013 files created + tested
- [ ] App Store submission checklist complete

---

## Phase Ordering Rationale

| Phase | Why this order |
|-------|----------------|
| Phase-1 | Infra first — no point building features on broken foundation |
| Phase-2 | Auth first — most features need user identity |
| Phase-3 | Core flows second — primary user value (browse, buy) |
| Phase-4 | Engagement after core — can't engage users before they can use the app |
| Phase-5 | Settings last — low risk, high polish, easy to ship incrementally |

---

## Cumulative Coverage Tracker

| After Phase | FRs covered | UCs covered | WF-XXX screens live |
|------------|--------------|--------------|----------------------|
| Phase-1 | 0 | 0 | 0 |
| Phase-2 | 5-10 | 5-10 | 3-5 (splash, onboarding, login, signup) |
| Phase-3 | 30-50 | 30-50 | 15-25 (browse, product, cart) |
| Phase-4 | 50-70 | 50-70 | 25-35 |
| Phase-5 | 70-100 | 70-100 | 35+ |

---

## Scaling Adjustments

| Project Size | Phase count | Phase-1 specs | Phase-2 specs | Phase-3 specs | Phase-4 specs | Phase-5 specs |
|--------------|-------------|----------------|----------------|----------------|----------------|----------------|
| **Small** | 1-2 | project-structure, shared-foundations | auth + splash + onboarding (merged) | core features (merged into 1-2 specs) | — | settings + edge (merged) |
| **Medium** | 3-4 | project-structure, shared-foundations | auth, splash, onboarding | browse, product, cart | engagement + notifications | settings |
| **Large** | 4+ | (separate infra specs) | (separate auth + onboarding) | (per-feature spec) | (per-feature spec) | (per-feature spec) |

When project is Small, phase boundaries blur and sub-spec rule applies aggressively.

---

**File Version**: 1.0
**Last Updated**: 2026
**Maintainer**: `project-docs-roadmap` agent + Tech Lead review

---

## Quality Check

> Self-verify AFTER building phase view from `_dependency-graph.md`. Unchecked item = incomplete. The user reviews and approves before next step.

### 🔴 MAJOR (must pass — blocks user review)

#### Per-Phase Structure (every Phase-N)
- [ ] Phase has Theme (one-line description)
- [ ] Phase has Entry criteria (bulleted list, specific testable conditions)
- [ ] Phase has Deliverables table (max 3 specs with Spec ID + Name + Domain + Owner + Files + Status)
- [ ] Phase has Exit criteria (checkboxes, specific testable conditions)

#### Phase Count by Size
- [ ] Small project: 1-2 phases
- [ ] Medium project: 2-4 phases
- [ ] Large project: 4+ phases

#### Max Specs per Phase
- [ ] Every phase has ≤ 3 specs in Deliverables table
- [ ] If exceeded → move specs to next phase

#### Infra Specs
- [ ] Spec-001 (project-structure) in Phase-1
- [ ] Spec-002 (shared-foundations) in Phase-1

#### Dependency References
- [ ] Every spec's `Depends on` column references valid Spec-XXX from `_dependency-graph.md`
- [ ] All Phase-2+ specs depend only on Phase-1 (or earlier) specs
- [ ] NO forward dependencies (spec depends on later-phase spec)

#### Cross-Reference to `_dependency-graph.md`
- [ ] Phase ordering matches `_dependency-graph.md`
- [ ] Spec catalog entries match `_dependency-graph.md` exactly (same Spec IDs)
- [ ] Scaling Adjustments table at bottom reflects actual phase count

#### Phase Ordering Rationale
- [ ] Each phase has explicit "Why this order" rationale
- [ ] Order reflects dependencies (infra → auth → features → polish)

### 🟡 MINOR (should pass — warn if fail)

- [ ] Every Deliverables row has Status (Planned / In Progress / Completed / Deferred)
- [ ] Cumulative Coverage Tracker percentages reasonable for project size:
  - Small peaks at 70-100% by Phase-2
  - Medium peaks at 70-100% by Phase-4
  - Large peaks at 70-100% by Phase-5+

### Cross-Document (consistency)
- [ ] Every Spec-XXX in Deliverables table also in `_dependency-graph.md` Spec Catalog
- [ ] Entry/Exit criteria match per-domain `roadmap/0N-*.md §E`
- [ ] Phase count matches actual project size