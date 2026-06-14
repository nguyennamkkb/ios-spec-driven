---
name: project-docs-review
description: Cross-review project documentation for consistency, traceability, contradictions, and PRD/Overview duplication. Use when validating project docs, checking document quality, verifying traceability.
allowed-tools:
  - Read
  - Grep
  - Glob
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (document sequence, ID schemes, cross-reference rules)
2. `{{IDE_CONFIG_DIR}}skills/project-docs-quality-gates/SKILL.md` — Quality gate definitions (to know which checks to verify)

## Non-Negotiable Rules

- MUST be READ ONLY: do not edit any files. This skill reviews only.
- MUST NOT create any new files. The output is a review report delivered to the user, not a written document unless the user requests.
- **Issue cap scales with project size:**
  - Base cap: 15 total issues across all severities combined
  - Large projects (100+ FRs): add 5 more issues per 100 FRs beyond 100 (e.g., 200 FRs → 20 cap, 300 FRs → 25 cap)
  - Critical issues are ALWAYS reported regardless of cap
- **PRD/Overview duplication** must be flagged as at least Major severity.
- MUST prefer specific, minimal edits that preserve the authors' intent over broad rewrites.
- MUST NOT exceed the cap by filling with low-priority issues when Critical or Major issues exist; surface the most important first.

# Project Documentation Cross-Review

## When to Use

- After all 7 project docs are approved (or at least exist as drafts)
- When the user explicitly requests a quality audit
- Invoked as a standalone tool (not part of the standard pipeline — each per-doc skill's quality gate already covers traceability, orphan IDs, and placeholders)

## Objective

Cross-review the full project doc set for consistency, traceability, contradictions, and PRD/Overview duplication. Surface actionable issues grouped by severity.

## Prerequisites

- The 7 project docs in `{{IDE_CONFIG_DIR}}specs/[project-name]/`:
  1. `PRD.md`
  2. `Project_Overview.md`
  3. `Use_Cases.md`
  4. `Functional_Requirements.md`
  5. `Wireframes.md`
  6. `UX_Flows.md`
  7. `Project_Implementation_Roadmap.md`

If any file is missing, report the gap but continue reviewing what exists.

---

## Workflow

### Step 1: Read all 7 docs

Read each doc end-to-end. Build a mental model of:
- ID schemes used (UC, FR, WF, AC, AF, TF, SF, NFR, BR, ERR, VR)
- Cross-references between docs
- Boundary ownership (what each doc owns vs. references)

### Step 2: Apply 4 review categories

For each category, look for issues across all 7 docs:

#### 2.1 Consistency
- Same entity described differently in different docs (e.g., "User" vs "Customer")
- Conflicting numbers (e.g., UC count mismatch between Use_Cases.md and Roadmap)
- Conflicting decisions (e.g., design system chosen in WF differs from Overview)

#### 2.2 Traceability
- Orphan IDs (UC, FR, WF, AC with no incoming or outgoing reference)
- Broken cross-references (e.g., `FR-012` referenced but doesn't exist)
- Missing forward links (e.g., FR exists but not in any UC, or AC exists but not in design)

#### 2.3 Coverage
- PRD features without corresponding UCs
- UCs without corresponding FRs
- FRs without corresponding WF screens
- WF screens not in any flow
- Mandatory docs (Splash, Onboarding, IAP) missing from Wireframes

#### 2.4 Clarity
- Vague wording where measurable alternatives exist
- Placeholders (TBD, TODO, blank sections)
- Inconsistent terminology or formatting
- Sections that contradict the doc's own template structure

### Step 3: Produce report

The review output covers 7 sections (see Output Contract).

### Step 4: Severity Levels

- **Critical** — blocks delivery. Must fix. Always reported.
- **Major** — significant gap in quality or completeness. Fix recommended.
- **Minor** — polish and cleanup. Fix if time permits.

When the issue cap is reached, prioritize: Critical > Major > Minor.

---

## Quality Gates (self-referential)

This skill has no upstream gate. It is a standalone quality audit skill. Invoke directly when a manual cross-document review is needed.

Self-check criteria:
- All 7 docs read end-to-end (or gaps reported)
- Issues grouped by severity
- PRD/Overview duplication flagged as Major+
- Cap respected (with scale-up applied)
- Each issue includes: file, severity, what is wrong, why it matters

---

## Error Handling

- **Missing doc(s)**: report the gap explicitly in the review; continue reviewing what exists
- **Issue cap reached with unresolved Critical/Major**: state explicitly that more issues exist; the cap is a presentation limit, not a coverage limit
- **Cross-doc inconsistency**: list in Traceability Gaps with both files referenced
- **Author disputes a finding**: include the author's note in the report; final decision is user's

---

## Output Contract

The review report covers 7 sections:

1. **Scorecard** — 4 categories (Consistency, Traceability, Coverage, Clarity), each Pass / Needs Work
2. **Critical Issues** — must-fix items. Each: file, severity, what is wrong, why it matters
3. **Top 5 Quick Fixes** — prioritized, one-line each, actionable edits only
4. **Change Requests** — grouped by file. Include rationale and proposed edit for each
5. **Traceability Gaps** — items present in one doc but missing from downstream docs that should reference them
6. **PRD vs Overview Duplication Check** — duplicated market or competitor analysis. Flag text in Overview that should reference PRD instead of restating it
7. **Optional Improvements** — nice-to-haves that don't affect delivery

The report is delivered in the chat response. If the user requests a written artifact, create `Cross_Review_Report.md` at `{{IDE_CONFIG_DIR}}specs/[project-name]/`.
