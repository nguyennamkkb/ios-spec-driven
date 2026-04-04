---
name: quality-gate-prd
description:
  PRD quality gate for mobile apps. Use when creating or reviewing PRD.md to enforce complete, evidence-based, mobile-specific requirements before project documentation proceeds.
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch
---

# PRD Quality Gate (Mobile)

## Purpose
Use this skill to ensure `PRD.md` is complete, actionable, and traceable before moving to `Project_Overview.md`.

This is a quality gate, not a writing style preference.

Guiding principle:
- There is no single universal PRD template for every team.
- Enforce a stable minimum baseline (Core-8), then scale detail by product complexity.

---

## 1) Required Output

File path:

```text
{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md
```

PRD must include:
- explicit scope and prioritization
- evidence-backed claims
- mobile-specific constraints
- measurable launch metrics

---

## 2) Core-8 Mandatory Baseline (Pass/Fail)

The PRD is considered valid only when all Core-8 groups are present with concrete content:

1. Goal and Context
- what is being built
- why now
- business objective alignment

2. User Problem and Target Audience
- primary user segments/personas
- pain points and use context

3. Scope and Out of Scope
- clear in-scope items
- explicit out-of-scope items for this phase

4. Requirements and Features
- capabilities/user stories to implement
- acceptance criteria level detail for build/test teams

5. Assumptions, Dependencies, Risks
- explicit assumptions
- cross-functional dependencies
- top risks with mitigation intent

6. Success Metrics
- business outcome and product KPI targets
- measurable definitions, not vague language

7. Open Questions
- unresolved decisions and decision owners

8. Delivery Coordination
- owner
- participants/stakeholders
- status
- target release window

Fail conditions:
- any Core-8 group missing
- placeholders remain (`[Feature]`, `[Description]`)
- no explicit out-of-scope

---

## 3) Recommended Extended Sections (Complex Mobile Products)

Add these when complexity/risk is medium-high:
- competitive analysis
- user flows (including error/recovery)
- technical constraints
- screen inventory
- business model/monetization
- timeline and milestones
- appendix (sources/glossary/changelog)

These are strongly recommended but not universally mandatory.

---

## 4) Evidence Standard (Required)

Every high-impact claim MUST be evidence-backed with REAL data fetched from web sources.

PRD must include this block:

```markdown
## Evidence Table
| Claim | Source URL | Date | Confidence (High/Med/Low) |
|-------|------------|------|----------------------------|
| ... | https://... | 2026-03 | High |
```

**STRICT RULES - NO FABRICATED DATA:**
- Every claim MUST have a Source URL from actual WebFetch
- URLs must be real, accessible webpages (not invented)
- If data cannot be fetched, mark as "Assumption - needs verification"
- Do NOT fabricate numbers, statistics, or market claims
- Do NOT use claims without a verifiable source URL
- All data in Evidence Table must come from actual WebFetch calls

**Required fetch workflow:**
1. Use WebSearch to find data sources
2. Use WebFetch to extract ACTUAL content from webpages
3. Record the exact URL in Evidence Table
4. Never claim data exists without fetching it first

**Approved sources:**
- SensorTower, AppMagic, AppTweak, Appfigures, 42matters (app metrics)
- App Store (official ratings, reviews, pricing)
- Statista, industry reports (market data)

**Fail conditions:**
- Any claim without a source URL
- Invented/fabricated statistics or numbers
- URLs that do not match fetched content

---

## 5) Mobile-Specific Completeness (Required)

PRD must explicitly cover:

1. Platform Matrix
- iOS minimum version
- device support (iPhone/iPad)
- orientation rules

2. Reliability and Performance Targets
- launch time target
- API latency target
- crash-free target

3. Offline and Sync
- offline behavior (supported/partial/none)
- sync strategy and conflict handling

4. Notifications
- push strategy (trigger, frequency, opt-in policy)

5. Accessibility
- VoiceOver support
- Dynamic Type support
- contrast and touch target requirements

6. Privacy and Security Baseline
- personal data handling
- consent and policy expectations
- account deletion requirement if account creation exists

7. App Release Readiness
- app metadata readiness assumptions
- review/testing readiness notes

---

## 6) Scope Quality Standard (Required)

MVP scope table must be specific and testable:
- each MVP feature has user story and acceptance criteria
- each feature has priority (`P0|P1|P2`)
- non-MVP features are explicitly listed in Out of Scope or later phases

Reject vague statements such as:
- "fast"
- "user-friendly"
- "secure"

Require measurable alternatives instead.

---

## 7) Metrics and Instrumentation Standard

PRD must define:
- acquisition metric
- engagement metric
- retention metrics (D1/D7/D30)
- revenue or conversion metric
- quality metric (crash/error/performance)

PRD should include event tracking table with event names and triggers.

---

## 8) Quality Gate Decision

Before handoff to `project-docs-orchestrator` or `project-docs-write-overview`, produce a gate summary:

```markdown
## PRD Quality Gate
- Core-8 Completeness: Pass/Fail
- Evidence Quality: Pass/Fail
- Evidence Authenticity: Pass/Fail (no fabricated data)
- Mobile-Specific Coverage: Pass/Fail
- Scope Clarity: Pass/Fail
- Metrics Readiness: Pass/Fail

## Blockers
- [list blockers or "None"]

## Required Fixes
1. ...
2. ...
```

If any category fails:
- do not mark PRD ready
- provide concrete fix requests

---

## 9) Handoff Contract

A PRD is handoff-ready only when:
- quality gate is all-pass
- Core-8 baseline is all-pass
- `Evidence Table` exists
- `Delivery Summary` exists with counts for competitors, sources, assumptions

Required footer:

```markdown
## Delivery Summary
- Created file: {{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md
- Mode: Lite or Full
- Competitors analyzed: N
- Sources reviewed: N
- Open assumptions: N
- Recommended next action: project-docs-orchestrator
```

---

## 10) Non-Negotiable Rules

- Never skip discovery questions for new app ideas.
- Never pass PRD if any Core-8 group is missing.
- Never pass PRD without evidence table.
- Never pass PRD without explicit out-of-scope section.
- Never pass PRD with unresolved placeholders like `[Feature]` or `[Description]`.
- Never fabricate or invent data - ALL claims must come from WebFetch sources.
- Never pass PRD with claims that lack verifiable source URLs.
- Keep edits concise and structured (tables and bullets preferred).
