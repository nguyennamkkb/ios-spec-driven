---
name: project-docs-workflow
description: Orchestrate the full project documentation chain from PRD through Roadmap. Runs each step in order, invokes per-doc skills, handles resume and mode switching. Use when generating or continuing a complete project documentation set.
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch
---

# PREREQUISITES (read in order before starting)

Before executing this workflow, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/PRD.md`
2. `{{IDE_CONFIG_DIR}}doc-templates/Project_Overview.md`
3. `{{IDE_CONFIG_DIR}}doc-templates/Use_Cases.md` + `{{IDE_CONFIG_DIR}}doc-templates/use-cases/` folder (split format)
4. `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` + `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/` folder (split format)
5. `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` + `{{IDE_CONFIG_DIR}}doc-templates/wireframes/` folder (split format)
6. `{{IDE_CONFIG_DIR}}doc-templates/UX_Flows.md` + `{{IDE_CONFIG_DIR}}doc-templates/ux-flows/` folder (split format)
7. `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` + `{{IDE_CONFIG_DIR}}doc-templates/roadmap/` folder (split format)
8. `{{IDE_CONFIG_DIR}}skills/project-docs-prd/SKILL.md`
9. `{{IDE_CONFIG_DIR}}skills/project-docs-overview/SKILL.md`
10. `{{IDE_CONFIG_DIR}}skills/project-docs-uc/SKILL.md`
11. `{{IDE_CONFIG_DIR}}skills/project-docs-fr/SKILL.md`
12. `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/SKILL.md`
13. `{{IDE_CONFIG_DIR}}skills/project-docs-flows/SKILL.md`
  14. `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/SKILL.md`
  15. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` (sub-spec rule + slug alignment)

  Only after reading all prerequisites, proceed with the workflow below.

## Non-Negotiable Rules

- MUST write files only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`
- MUST NOT skip a step in the chain without explicit user confirmation
- MUST NOT proceed past a failing Quality Check
- MUST NOT overwrite an existing file without user confirmation
- MUST NOT fabricate prerequisite content for missing upstream documents
- MUST invoke per-doc skills for document creation, never inline the content here
- MUST read the `## Quality Check` section at end of each template for validation, never inline the checks here
- MUST pause for user confirmation between steps
- MUST keep section IDs and naming stable across all documents for traceability
- MUST run the `## Quality Check` section on existing documents before skipping on resume

### State file management

Every project MUST have `.project-docs-state.json` at root, mirroring the template at `{{IDE_CONFIG_DIR}}doc-templates/project-docs-state.json.template`.

- `project-docs-prd` creates it on first run (after Q6 Size confirmation in Phase 1.5).
- `project-docs-prd` writes `size` + `size_confirmed_at` immediately after user picks.
- `project-docs-wireframes` writes `design_system` + `design_system_confirmed_at` in Step 0.4 (Design System Selection).
- Each subsequent skill updates `current_step`, `completed_steps`, and `gate_results` field for its gate.
- Validator runs append a record to `validator_runs`.
- Resume protocol reads this file FIRST before scanning files.

If the state file is missing on resume, default `size = "medium"` (backward compat for old projects).

# Project Docs Workflow

## When to Use

- User invokes `/ios-project-docs [project-name]` to start a new project doc set
- User invokes `/ios-project-docs [project-name] --continue` to resume an interrupted set
- All seven project documents need to be created or updated end-to-end

## Objective

Orchestrate the full documentation chain. Delegate document creation to per-doc skills, validation to the `## Quality Check` section at the end of each template, and lifecycle steps to `project-docs-lifecycle`.

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/` does not exist OR only contains files for completed stages
- All seven templates exist in `{{IDE_CONFIG_DIR}}doc-templates/`
- User has confirmed project scope and naming

---

## Document Chain

Each step produces a **master index** + **per-domain files** (split format from Step 3 onward). Steps must run in order because downstream docs depend on upstream ones.

| Step | Document | Per-doc skill | Quality gate | Depends on | Template + folder |
|------|----------|--------------|-------------|-----------|---------------------|
| 1 | PRD.md | project-docs-prd | gate-prd | none | PRD.md |
| 2 | Project_Overview.md | project-docs-overview | gate-overview | PRD | Project_Overview.md |
| 3 | Use_Cases.md + use-cases/ | project-docs-uc | gate-uc | PRD, Overview | Use_Cases.md + use-cases/ folder |
| 4 | Functional_Requirements.md + functional-requirements/ | project-docs-fr | gate-fr | PRD, Overview, Use_Cases | Functional_Requirements.md + functional-requirements/ folder |
| 5 | Wireframes.md + wireframes/ | project-docs-wireframes | gate-wireframes | PRD, Use_Cases, FR | Wireframes.md + wireframes/ folder |
| 6 | UX_Flows.md + ux-flows/ | project-docs-flows | gate-flows | PRD, Use_Cases, WF, FR | UX_Flows.md + ux-flows/ folder |
| 7 | Project_Implementation_Roadmap.md + roadmap/ | project-docs-roadmap | gate-roadmap | all above | Project_Implementation_Roadmap.md + roadmap/ folder |

**Slug alignment** (Steps 3-7): per-domain files share the same `{NN}-{slug}.md` filename across `use-cases/`, `functional-requirements/`, `wireframes/`, `ux-flows/`, `roadmap/`. Index `{NN}` matches PRD feature-group order.

**Sub-spec rule**: if any per-domain file exceeds threshold (>5 High FRs OR >15 total FRs OR >500 lines), split into a `{NN}-{slug}/` sub-folder. See `project-docs-contract` for details.

Templates live in `{{IDE_CONFIG_DIR}}doc-templates/`.

All output files go to `{{IDE_CONFIG_DIR}}specs/[project-name]/`.

---

## Workflow

### Step-by-step execution protocol

For each step in the chain:

1. **Check prerequisites**: verify all upstream documents exist in `{{IDE_CONFIG_DIR}}specs/[project-name]/`
2. **Invoke per-doc skill**: use the skill listed in the chain table
3. **Run Quality Check**: read the `## Quality Check` section at end of each template file (master + per-domain + cross-cutting as applicable) — self-verify every item
4. **Quality Check decision**:
   - Pass: ask user to confirm before proceeding to next step
   - Fail: report failing items, require fixes, loop back to step 2
5. **User confirmation**: pause after each document and ask:
   - **Approve**: proceed to next step
   - **Modify**: revise current document, re-run Quality Check
   - **Pause**: stop workflow, record progress for resume

### Step 8: Completion

After Roadmap is approved:
- Display completion summary listing all files created (master + per-domain for Steps 3-7)
- For each doc set show: master file path, per-domain folder, # of per-domain files, total IDs across all files
- Offer next step: `/ios-spec <feature-name>` to begin feature-level spec creation
- Record final status in the project directory

> **Note:** `project-docs-review` is available as a standalone tool (invoke directly when needed) but is not part of the standard pipeline. Each per-doc skill's Quality Check already covers traceability, orphan IDs, and placeholders.

---

## Validation

Validation is performed per-step by reading the `## Quality Check` section at end of each template file. The check is self-verified by the agent — there is no external skill to invoke.

| Step | Validation Source |
|------|-------------------|
| PRD | `Quality Check` in `doc-templates/PRD.md` |
| Overview | `Quality Check` in `doc-templates/Project_Overview.md` |
| Use Cases | `Quality Check` in `Use_Cases.md` master + `use-cases/_domain-skeleton.md` per-domain + `use-cases/_screen-uc-coverage.md` cross-cutting |
| Functional Reqs | `Quality Check` in `Functional_Requirements.md` master + `functional-requirements/_fr-skeleton.md` per-domain + `functional-requirements/_fr-uc-traceability.md` cross-cutting |
| Wireframes | `Quality Check` in `Wireframes.md` master + `wireframes/_wireframes-skeleton.md` per-domain |
| UX Flows | `Quality Check` in `UX_Flows.md` master + `ux-flows/_ux-flows-skeleton.md` per-domain + `ux-flows/_cross-cutting-flows.md` cross-cutting |
| Roadmap | `Quality Check` in `Project_Implementation_Roadmap.md` master + `roadmap/_roadmap-skeleton.md` per-domain + `roadmap/_dependency-graph.md` + `roadmap/_phase-summary.md` |

---

## Error Handling / Resume

### Resume protocol

When resuming an interrupted workflow:
1. Scan `{{IDE_CONFIG_DIR}}specs/[project-name]/` for existing files
2. For each step's doc set, check both master file AND per-domain folder:
   - Step 3+: master `{Name}.md` + `{name}/` folder with `0N-*.md` files
   - If any per-domain file is missing but the master exists, treat step as incomplete
3. For each existing document (master + per-domain), run the `## Quality Check` section at end of its template to verify integrity
4. Skip steps whose docs exist and pass the Quality Check
5. Re-enter the chain at the first incomplete step
6. If a document exists but fails the Quality Check, offer the user:
   - **Fix**: revise and re-validate the failing document
   - **Recreate**: delete and regenerate from scratch

Never assume a document is complete without Quality Check verification.

### Mode handling

**fast mode (default):**
- Skip external research unless user requests it
- Concise output with essential sections only
- Quality gates check Core requirements only
- Reduced section depth in documents

**strict mode:**
- Full research with `WebSearch` and `WebFetch` for every evidence claim
- All sections present, detailed content
- Quality gates check every criterion
- Complete cross-references and traceability

Switch modes when user explicitly requests. Document the active mode at the start of each step.

### Validation verification between steps

Before advancing from step N to step N+1:
1. Confirm the output file exists at `{{IDE_CONFIG_DIR}}specs/[project-name]/[DocumentName].md`
2. Confirm the `## Quality Check` for step N passed (every item checked)
3. Confirm user approved the document
4. Log progress: which step completed, mode used, issues found

If any check fails, hold at the current step and report the issue.

---

## Output Contract

After Roadmap is approved, present:
- Completion summary listing all files created
- Next-step recommendation: `/ios-spec` for the first feature
- Final status recorded in the project directory
