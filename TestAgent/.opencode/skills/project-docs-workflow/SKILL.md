---
name: project-docs-workflow
description:
  Orchestrate the full project documentation chain from PRD through cross-review. Runs each step in order, invokes per-doc skills and quality gates, handles resume and mode switching. Use when generating or continuing a complete project documentation set.
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch
---

# PREREADIS (read in order before starting)

Before executing this workflow, you MUST read these files:

1. `.opencode/doc-templates/PRD.md`
2. `.opencode/doc-templates/Project_Overview.md`
3. `.opencode/doc-templates/Use_Cases.md`
4. `.opencode/doc-templates/Functional_Requirements.md`
5. `.opencode/doc-templates/Wireframes.md`
6. `.opencode/doc-templates/UX_Flows.md`
7. `.opencode/doc-templates/Project_Implementation_Roadmap.md`
8. `.opencode/skills/project-docs-prd/SKILL.md`
9. `.opencode/skills/project-docs-overview/SKILL.md`
10. `.opencode/skills/project-docs-uc/SKILL.md`
11. `.opencode/skills/project-docs-fr/SKILL.md`
12. `.opencode/skills/project-docs-wireframes/SKILL.md`
13. `.opencode/skills/project-docs-flows/SKILL.md`
14. `.opencode/skills/project-docs-roadmap/SKILL.md`
15. `.opencode/skills/project-docs-review/SKILL.md`

Only after reading all 15 files, proceed with the workflow below.

# Project Docs Workflow

Orchestrate the full documentation chain. Delegate document creation to per-doc skills, quality gates to `quality-gate-*` skills, and lifecycle steps to `project-docs-lifecycle`.

---

## Document Chain

Each step produces one file. Steps must run in order because downstream docs depend on upstream ones.

| Step | Document | Per-doc skill | Quality gate | Depends on | Template |
|------|----------|--------------|-------------|-----------|----------|
| 1 | PRD.md | project-docs-prd | quality-gate-prd | none | PRD.md |
| 2 | Project_Overview.md | project-docs-overview | quality-gate-overview | PRD | Project_Overview.md |
| 3 | Use_Cases.md | project-docs-uc | quality-gate-use-cases | PRD, Overview | Use_Cases.md |
| 4 | Functional_Requirements.md | project-docs-fr | quality-gate-functional-requirements | PRD, Overview, Use_Cases | Functional_Requirements.md |
| 5 | Wireframes.md | project-docs-wireframes | quality-gate-wireframes | PRD, Use_Cases, FR | Wireframes.md |
| 6 | UX_Flows.md | project-docs-flows | quality-gate-ux-flows | PRD, Use_Cases, Wireframes | UX_Flows.md |
| 7 | Project_Implementation_Roadmap.md | project-docs-roadmap | quality-gate-roadmap | all above | Project_Implementation_Roadmap.md |
| 8 | Cross-Review | project-docs-review | none | all above | none |
| 9 | Handoff | none | none | all above | none |

Templates live in `.opencode/doc-templates/`.

All output files go to `.opencode/specs/[project-name]/`.

---

## Execution Protocol

For each step in the chain:

1. **Check prerequisites**: verify all upstream documents exist in `.opencode/specs/[project-name]/`
2. **Invoke per-doc skill**: use the skill listed in the table above
3. **Run quality gate**: use the quality gate skill listed in the table
4. **Gate decision**:
   - Pass: ask user to confirm before proceeding to next step
   - Fail: report blockers, require fixes, loop back to step 2
5. **User confirmation**: pause after each document and ask:
   - **Approve**: proceed to next step
   - **Modify**: revise current document, re-run quality gate
   - **Pause**: stop workflow, record progress for resume

---

## Resume Protocol

When resuming an interrupted workflow:

1. Scan `.opencode/specs/[project-name]/` for existing documents
2. For each existing document, run its quality gate to verify integrity
3. Skip steps whose documents exist and pass quality gate
4. Re-enter the chain at the first incomplete step
5. If a document exists but fails its quality gate, offer the user:
   - **Fix**: revise and re-validate the failing document
   - **Recreate**: delete and regenerate from scratch

Never assume a document is complete without quality gate verification.

---

## Mode Handling

### fast mode (default)

- Skip external research unless user requests it
- Concise output with essential sections only
- Quality gates check Core requirements only
- Reduced section depth in documents

### strict mode

- Full research with WebSearch and WebFetch for every evidence claim
- All sections present, detailed content
- Quality gates check every criterion
- Complete cross-references and traceability

Switch modes when user explicitly requests. Document the active mode at the start of each step.

---

## Gate Verification Between Steps

Before advancing from step N to step N+1:

1. Confirm the output file exists at `.opencode/specs/[project-name]/[DocumentName].md`
2. Confirm the quality gate for step N passed
3. Confirm user approved the document
4. Log progress: which step completed, mode used, issues found

If any check fails, hold at the current step and report the issue.

---

## Step 8: Cross-Review

After all seven documents are approved:

- Invoke `project-docs-review` skill
- Check for: contradictions, missing traceability, duplicated content, orphan references
- Produce a review report in `.opencode/specs/[project-name]/Cross_Review_Report.md`
- If issues found: loop back to fix the relevant document, re-run its quality gate
- If clean: proceed to handoff

---

## Step 9: Handoff

After cross-review passes:

- Display completion summary listing all files created
- Offer next step: `/ios-spec` to begin feature-level spec creation
- Record final status in the project directory

---

## Non-Negotiable Rules

- Write files only under `.opencode/specs/[project-name]/`
- Never skip a step in the chain without explicit user confirmation
- Never proceed past a failing quality gate
- Never overwrite an existing file without user confirmation
- Never fabricate prerequisite content for missing upstream documents
- Always invoke per-doc skills for document creation, never inline the content here
- Always invoke quality gate skills for validation, never inline the checks here
- Always pause for user confirmation between steps
- Keep section IDs and naming stable across all documents for traceability
- On resume, always verify existing documents with quality gates before skipping
