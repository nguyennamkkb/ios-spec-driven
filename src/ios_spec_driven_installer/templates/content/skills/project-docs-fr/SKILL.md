---
name: project-docs-fr
description: Generate the split Functional Requirements document set (master index + per-domain files). Derives from FS functions + PRD truth + DD rationale (NOT from layout). Apply Layout Leakage Test on every FR (live batch-audit tool: KEEP/SPLIT/RECLASSIFY/ESCALATE). Reads PRD §5 + Design Direction + Feature Screens (all split format). Use when specifying system behavior from screen functions and product truth before implementation.
---

# Required Skills & Files

Before executing this skill, you MUST read these files and invoke these skills:

1. `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` — FR master index template
2. `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-skeleton.md` — 7-section domain file skeleton
3. `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_nfr-catalog.md` — canonical NFR vocabulary
4. Invoke the `project-docs-lifecycle` skill for Lifecycle (dir setup, file safety, user confirmation).
5. Invoke the `project-docs-contract` skill for Workflow contract (Layout Leakage Rule, sub-spec rule, ID ownership).
6. `specs/[project-name]/PRD.md` — PRD (REQUIRED; stop if missing; `Overview.md` §2 provides architecture context for NFR design)
7. `specs/[project-name]/PRD.md` §5 Product Truth — feature groups, GF flows, ACs (REQUIRED; stop if missing)
8. `specs/[project-name]/Design_Direction.md` §§1–3 — selected direction + First Glance/Counter Hypothesis (REQUIRED)
9. `specs/[project-name]/Feature_Screen.md` (`FS-XXX`) — screens + functions with UC trace (REQUIRED; FR derives from FS)
10. `specs/[project-name]/functional-requirements/_layout-leakage-audit.md` — live batch-audit tool (KEEP/SPLIT/RECLASSIFY/ESCALATE per FR)

## Non-Negotiable Rules

- **Stage-5 wireframe gate must pass before Stage 6 begins.** `python {{IDE_CONFIG_DIR}}scripts/validate_wireframe.py <spec-dir>` runs clean on the approved Wireframes (non-zero blocks Stage 6); the run is in `state.validator_runs`. FR never starts on an unaligned WF set.
- **Approved Wireframes as design evidence ONLY.** Read `specs/[project-name]/Wireframes.md` + `wireframes/` for rationale, traceability, and contradiction detection — behavior source stays PRD/FS (Layout Leakage). NEVER derive behavior from layout.
- **1:1 slug alignment.** `functional-requirements/0N-[slug].md` slug MUST match the PRD feature-group order and mirror `wireframes/0N-[slug].md` (allocated at the previous stage). Same index.
- **Read PRD (§5 truth) + Design Direction + FS first.** No FR creation without all three prerequisites. `Overview.md` §2 provides architecture context for NFR design.
- **Every FR traces to a UC.** Orphan FRs fail the Checklist.
- **Every FR ideally references relevant EI (experience rationale) and WF (design evidence).** STRONGLY RECOMMENDED but not blocking if absent at FR creation time.
- **Derive, don't invent.** Every FR field comes from a specific FS function or PRD §5 field. No FR content without PRD/FS source.
- **Carry forward ACs verbatim.** Do not rewrite PRD §5 acceptance criteria. If untestable, flag — don't fix silently.
- **Measurable NFRs.** Numbers, percentages, milliseconds. No "fast", "secure", "reliable".
- **NFR citation mandatory.** Every FR's "NFRs Satisfied" cites `_nfr-catalog.md §X.Y`. If you need a new NFR not in catalog, add it to catalog first.
- **Reaction citation for user-facing errors.** Every FR's user-facing Error Handling cites `use-cases/_actions-catalog.md (project copy, seeded by FR P2 §X.Y`. System errors cite `_nfr-catalog.md §X.Y` (e.g., §3.5 Retry strategy).
- **No placeholders.** TBD, TODO, blank sections fail the Checklist.
- **Stable IDs.** FR-XXX, NFR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y — sequential, never renumbered.
- **File safety.** Write only under `specs/[project-name]/`.
- **iOS awareness.** Reference `ios-architecture` for platform constraints when project targets iOS.
- **FR count ≥ FS function count.** Each FS action produces at least one FR. Complex actions produce multiple FRs.
- **Layout Leakage Test mandatory for every FR.** Before accepting any FR, ask: "If we completely swap the layout, does this FR still hold?" YES → FR valid. NO → presentation decision, move to WF/UI (Layout Leakage Rule).
- **Design-Discovered Requirement Protocol.** If FS/DD reveals a behavior not in PRD §5: FS → candidate → user review → update PRD §5 → derive FR. **NEVER** create FR directly from Wireframes.
- **Context-dependent behaviors from FS screen states.** Every High-priority FS's states must become rows in FR §B ter.
- **Component behaviors from FS multi-screen actions.** Every multi-screen FS action must become rows in FR §B bis.
- **Sub-spec rule.** Any FR domain with >5 high-priority FRs OR >15 total FRs OR >500 lines must be split into a sub-spec folder.
- **Always create split format from the start.** Never write a monolithic `Functional_Requirements.md` intermediate.

---

# Create Functional Requirements Document Set

## When to Use

- PRD §5 + Design_Direction §§1–3 + Feature_Screen set are complete and approved
- Wireframes are approved AND the Stage-5 wireframe gate passes (`validate_wireframe.py` clean, run recorded in `state.validator_runs`)
- Need to specify WHAT the system must do (system behavior, not implementation)
- This document bridges screen functions (Feature Screens) to technical implementation (Design specs)

## Objective

Generate the **split FR document set** at `specs/[project-name]/`:

```
Functional_Requirements.md                          # Master index (≤200 dòng)
functional-requirements/
├── _nfr-catalog.md                                 # Canonical NFR vocabulary (copied from template, never overwritten)
├── _fr-skeleton.md                                 # Reference (copied for traceability)
├── _fr-uc-traceability.md                          # Cross-cutting matrices (filled at end)
├── 0N-[slug].md                                    # Per-feature-group FR file (slug mirrors wireframes/0N-[slug].md from the previous stage)
└── ...
```

Source of truth is `PRD.md` §5 (already approved). NFR catalog drives quality attributes.

## Prerequisites

- `specs/[project-name]/PRD.md` §5 Product Truth exists and is approved (split format)
- `specs/[project-name]/Design_Direction.md` §§1–3 exists and is approved
- `specs/[project-name]/Feature_Screen.md` (`FS-XXX`) exists and is approved
- `specs/[project-name]/PRD.md` exists (provides NFR design context via `Overview.md` §2)
- (For iOS apps) `ios-architecture` skill loaded for platform constraints

Every FR must trace to a UC. Every UC must be covered by at least one FR. This is the central traceability contract — broken traces fail the checklist.

## Workflow

### P0: Read Context (Selective)

Apply the **selective-read protocol** — for each FR, read only the owning domain file.

1. Read `PRD.md` §5 Product Truth → feature groups + GF flows + ACs (1:1 with your FR files)
2. Read `Design_Direction.md` §§1–3 → selected direction, First Glance/Counter Hypothesis, Identity
3. Read `Feature_Screen.md` (`FS-XXX` screens in this domain: sections, fields, actions §5, states §6, error mapping §7)
4. Read `PRD.md` once for product goals, scope, and architecture context (`Overview.md` §2 Key Architectural Decisions — tech stack, platform constraints) — needed for NFR design
5. For each domain `{NN}-{slug}` (one per PRD feature group):
   a. Read `Feature_Screen.md` (`FS-XXX` screens in this domain)
   b. Read `Design_Direction.md` §§1–3 (direction + Identity for this domain's screens)

**DO NOT** load every domain file at once. Process them one at a time.

**Existing-FR audit:** if FR already exists, also read `_layout-leakage-audit.md` and apply the KEEP/SPLIT/RECLASSIFY/ESCALATE classification batch.

### P1: Create Directory Structure

```bash
mkdir -p specs/[project-name]/functional-requirements
```

### P2: Seed Canonical Files

```bash
# Copy NFR catalog (do not overwrite — Tech Lead may have extended it)
cp -n {{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_nfr-catalog.md \
      specs/[project-name]/functional-requirements/_nfr-catalog.md

# Copy reference skeleton
cp {{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-skeleton.md \
   specs/[project-name]/functional-requirements/_fr-skeleton.md

# Copy traceability skeleton (will be filled at P4)
cp {{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-uc-traceability.md \
   specs/[project-name]/functional-requirements/_fr-uc-traceability.md

# Copy actions catalog into the project (do not overwrite — Tech Lead may have
# extended it). FR cites the PROJECT copy, never the template path.
mkdir -p specs/[project-name]/use-cases
cp -n {{IDE_CONFIG_DIR}}doc-templates/_actions-catalog.md \
      specs/[project-name]/use-cases/_actions-catalog.md
```

If `_nfr-catalog.md` already exists (extended by Tech Lead), do NOT overwrite.

### P3: Select NFRs for This Project

From `_nfr-catalog.md` "Selection by App Type" table, pick the NFRs applicable to this project. Each selected NFR will be cited by at least one FR in its "NFRs Satisfied" field.

Output: list of `§X.Y` citations to use throughout FRs.

### P4: Generate Domain Files (one per PRD feature group)

For each PRD feature group (in PRD order, mirroring `functional-requirements` order):

#### 4.1 Determine file path

```
slug = lowercase(feature_group_name).replace(" & ", "-").replace(" ", "-")
file_path = functional-requirements/{counter:02d}-{slug}.md
# MUST match the PRD feature-group order (mirrors wireframes/{counter:02d}-{slug}.md from the previous stage)
```

#### 4.2 Generate the file using the 7-section skeleton

Read `functional-requirements/_fr-skeleton.md` for the canonical structure. Every FR domain file MUST contain:

| Section | Required content |
|---------|------------------|
| **A. Domain Overview** | What / Scope IN / Scope OUT (handoff to which file) / Input-Output contract / NFRs this domain must satisfy |
| **B. Functional Requirements** | Each FR-XXX: Source FS + Description + Input + Processing (from FS action 1:1) + Output + Business Rules (BR-XXX.Y) + Validation Rules (VR-XXX.Y) + Error Handling (ERR-XXX.Y with cites) + Acceptance Criteria (verbatim from PRD §5) + NFRs Satisfied (catalog cites) + Screens Touched |
| **B bis. Component Behavior Matrix** | One row per multi-screen FR expression; cite owning FS actions + error mapping |
| **B ter. Context-Dependent Behaviors** | One row per FS screen-state variation; concrete behavior changes |
| **C. Validation & Business Rules Index** | Aggregate BR + VR tables for QA reference |
| **D. Error Scenarios Index** | Aggregate ERR table for on-call reference |
| **E. Acceptance Criteria Index** | ACs with testable flag + status (carries forward PRD §5 ACs verbatim) |
| **F. NFR Mapping** | Which NFRs (from catalog) does this domain satisfy, with test approach |
| **G. Cross-Domain References** | Mirror PRD §5 traceability — hands-off TO / FROM / shared NFRs |

#### 4.3 FR derivation protocol (field-by-field)

For each FS action in the matching `Feature_Screen.md`, produce at least one FR-XXX:

| FR field | Source |
|----------|--------|
| **Description** | "System shall [UC's 'I want to...' goal]" — write the verb ONCE; re-read the sentence after writing (a doubled "System shall system shall" fails the FR gate) |
| **Priority** | UC's Priority (High→P0, Medium→P1, Low→P2). Do not override. |
| **Input** | FS preconditions + FS entry → list as required inputs with type/constraints |
| **Processing** | FS action + task path 1:1. Refine with FS error mapping if applicable. |
| **Output** | FS postconditions + FS exit → expected system state |
| **Business Rules (BR-XXX.Y)** | System-enforced preconditions / AC constraints |
| **Validation Rules (VR-XXX.Y)** | Input format / range / required fields (from AC) |
| **Error Handling (ERR-XXX.Y)** | Each FS failure-mapping row becomes one ERR with: trigger + message + recovery (cite NFR or reaction catalog) |
| **Acceptance Criteria (AC-XXX.Y)** | **CARRY FORWARD VERBATIM from UC** — do not rewrite. If untestable, flag. |
| **NFRs Satisfied** | At least one cite to `_nfr-catalog.md §X.Y` (from P3 selection) |
| **Screens Touched** | Same WF-XXX list as UC's "Screens Involved" |

#### 4.4 Slug alignment check (mandatory)

Before writing, verify:
- PRD §5 feature group exists for this `{NN}-{slug}`
- `functional-requirements/{NN}-{slug}.md` target uses the same `{NN}-{slug}`
- Same index `{NN}` (i.e., both files are `01-...`, `02-...`, etc.)

Mismatched slug fails the Checklist.

#### 4.5 Sub-spec rule check

After generating the file, count:
- Number of High-priority FRs
- Total FRs

If High > 5 OR Total > 15, **split into sub-spec folder**:

```
functional-requirements/0N-[slug]/
├── 00-index.md              # §A + §G + scope + index
├── 01-[sub-feature-1].md    # FR-XXX to FR-YYY
├── 02-[sub-feature-2].md    # FR-YYY+1 to FR-YYY+N
└── ...
```

The flat `0N-[slug].md` becomes an index linking to sub-specs. Update `_fr-uc-traceability.md §3` accordingly.

### P5: Repeat for All Domains

For each PRD §5 feature group, produce a matching `functional-requirements/0N-*.md`. Same order. Same slugs.

### P6: Aggregate Cross-Cutting Matrices

Fill `_fr-uc-traceability.md`:

#### §1 FS → FR Coverage
For every FS action across all `Feature_Screen.md` screens, list the FRs produced (≥1 per action).

#### §2 FR → FS Trace
For every FR across all `functional-requirements/0N-*.md`, list the Source FS.

#### §3 Domain Map (FR ↔ UC alignment)
Confirm slug 1:1 match. Counts per domain.

#### §4 NFR Coverage Map
Which NFRs apply to which domain.

#### §5 FR Priorities (consolidated)
Must-Have / Should-Have / Nice-to-Have tables, preserving FR ID + Domain File.

#### §6 AC Carry-Forward Verification
For every UC AC-XXX.Y, confirm character-identical text in the matching FR. Mismatches fail the Checklist.

#### §7 Sub-Spec Splitting record
If any domain was split, note the new structure here.

### P7: Rewrite Functional_Requirements.md as Master Index

**Gate: P7 MUST NOT run until P6 §1/§2/§6 are non-empty.** A traceability matrix with MISSING cells, an empty §2, or a missing §6 means P6 is not done — rewriting the master first lets the master's ticked checklist certify work that does not exist. If any of the three is empty, stop and finish P6.

Overwrite with the template content, filling:
- §1 Project Meta (auto-count FRs / BRs / VRs / ERRs / ACs / NFRs from all domain files)
- §2 Domain Map (auto-fill from `functional-requirements/0N-*.md` filenames, paired with PRD §5 feature groups)
- §6 NFR Summary (from P3 selection)

Do NOT copy detailed FR content here — it lives in domain files.

### P8: Checklist and Confirmation

0. **Run the machine gate first** — `python {{IDE_CONFIG_DIR}}scripts/validate_fr.py specs/[project-name]` must exit 0. A non-zero exit means the set is not done: fix every printed line, re-run until clean. The Checklist below certifies judgment; the script certifies structure. Never declare complete on Checklist alone.
1. **Run Checklist sections** at end of:
   - `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` (master index)
   - `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-skeleton.md` (per-domain file)
   - `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-uc-traceability.md` (cross-cutting matrix)
   Self-verify every item before declaring complete.
2. Fix any items that fail the check
3. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Validation

Validation is performed by the `## Checklist` section at end of these templates:
- `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` (master index)
- `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-skeleton.md` (per-domain file)
- `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-uc-traceability.md` (cross-cutting matrix)

Read and self-verify every item in all three before declaring the document set complete.

---

## Layout Leakage Audit

Classify each existing FR before writing new ones.

### 4-class classification (batch per-domain)

| Class | Meaning | Action |
|---|---|---|
| **KEEP** | FR hợp lệ, layout-independent | Giữ nguyên trong FR. |
| **SPLIT** | FR trộn behavior + presentation | Tách: phần behavior giữ ở FR, phần presentation move về WF/UI. |
| **RECLASSIFY** | FR hoàn toàn là presentation decision | Move toàn bộ về WF/UI. Mark `RECLASSIFIED_TO_PRESENTATION`. Không recycle ID. |
| **ESCALATE** | Có vẻ presentation nhưng có thể là product invariant | Cần UC/BR source. Không có source → escalate user decision. |

### Layout Leakage Test (apply per FR)

> Nếu thay layout hoàn toàn, requirement này vẫn phải đúng không?

- **YES** → FR hợp lệ (KEEP or SPLIT-behavior)
- **NO** → presentation decision (RECLASSIFY)

### Audit report

Generate `functional-requirements/_layout-leakage-audit.md`:

```markdown
| FR | Classification | Action | Destination | Source Impact |
|----|----------------|--------|-------------|---------------|
| FR-021 | KEEP | none | FR | none |
| FR-022 | SPLIT | preserve behavior | FR + WF | none |
| FR-023 | RECLASSIFY | move | UI | none |
| FR-024 | ESCALATE | product review | UC/BR | requires decision |
```

### Audit pass criteria

```text
100% FR đã được classify
0 unresolved Critical
0 unresolved High
```

### Instability Warning (>20%)

If >20% FR in a domain needs SPLIT/RECLASSIFY/ESCALATE:

```text
INSTABILITY WARNING
```

Shows FR bị solution-biased mạnh. Không auto-fail nếu semantic repair rõ ràng. Nếu phần lớn cần ESCALATE → reopen UC gate.

### User approval (batch)

After classification, user approves batch:

```text
Approve batch
Modify batch
Pause
```

NOT per-FR. See contract §Layout Leakage Rule.

---

## Design-Discovered Requirement Protocol

If FS/DD reveals a behavior not present in PRD §5/FR (e.g., comparison view requires simultaneous display for the user to understand differences), follow the protocol (entry P5 item 6, verbatim route):

```text
FS / Design_Direction
→ Design-Discovered Requirement Candidate
→ PRD §5 review/update
→ FR derive
        ↓
Update downstream: FR → UX Flow → UI
```

**Cấm tuyệt đối:**

```text
WF → tự tạo FR
FS → silently modify PRD §5
```

Mọi behavior mới phải đi qua PRD §5 trước. Đảm bảo Product Truth không bị silently mở rộng bởi design exploration.

If FR is being created because of a design discovery, document the source: "Discovered during FS/DD/WF work. PRD §5 updated. FR derived from PRD §5."

---

## Error Handling

- **Missing PRD §5 Product Truth**: stop. Direct user to complete Stage 1 first. FR requires feature groups + GF flows + ACs (impossible without Product Truth).
- **Missing Design_Direction §§1–3**: stop. Direct user to complete concept + Identity first.
- **Slug mismatch between FS screens and FR**: STOP. Renumber or rename so `functional-requirements/0N-[slug].md` follows PRD §5 group order.
- **FR with no FS/PRD source**: re-trace or remove. Orphan FRs fail the Checklist.
- **AC rewritten (not verbatim)**: revert. Flag untestable ACs back to PRD §5 author.
- **NFR without measurable target**: ask user. Reject "fast", "secure", "reliable".
- **NFR not in catalog**: extend `_nfr-catalog.md` first, then cite. Do not invent patterns.
- **User-facing error without reaction citation**: add cite to `use-cases/_actions-catalog.md (project copy, seeded by FR P2 §X.Y`.
- **System error without NFR citation**: add cite to `_nfr-catalog.md §X.Y` (e.g., §3.5 Retry strategy).
- **Sub-spec rule triggered but not applied**: split the domain into sub-spec folder.
- **Tempted to write a single Functional_Requirements.md**: STOP. Always write the split format from the start — master index + N domain files. Never produce a monolithic intermediate.
- **Quality gate failure**: revise, re-run gate.

---

## Exceptions (handled explicitly)

### Exception 1: New NFR not in catalog

When the project needs a measurable quality attribute not in `_nfr-catalog.md`:

1. **DO NOT** cite an invented pattern.
2. Add the new NFR to the project's `_nfr-catalog.md` (extending the template) with:
   - §X.Y ID (next free in category)
   - Name
   - Measurement target template
   - When to use
3. Justification note in the catalog's "Extension Log" section.
4. THEN cite it in the FR's "NFRs Satisfied" field.

### Exception 2: New reaction not in `use-cases/_actions-catalog.md (project copy, seeded by FR P2`

When the FR's user-facing error needs a reaction pattern not in the UC actions catalog:

1. **DO NOT** invent a reaction.
2. Extend `use-cases/_actions-catalog.md (project copy, seeded by FR P2` (the installed copy under `{{IDE_CONFIG_DIR}}doc-templates/`, not the package template) with the new entry.
3. Justification note in catalog's "Extension Log" section.
4. THEN cite it in the FR's Error Handling.

This exception exists to prevent the FR skill from drifting from the UC skill. Both must share the same reaction vocabulary.

### Exception 3: Domain too large (sub-spec rule)

Triggered when a single domain file would have:
- >5 High-priority FRs, OR
- >15 total FRs

Solution: split into `functional-requirements/0N-[slug]/` folder:

```
functional-requirements/0N-[slug]/
├── 00-index.md              # §A + §G + scope + index
├── 01-[sub-feature-1].md    # FR-XXX to FR-YYY
├── 02-[sub-feature-2].md    # FR-YYY+1 to FR-YYY+N
└── ...
```

The flat `0N-[slug].md` is replaced by the folder. Update `_fr-uc-traceability.md §3` and §7.

Applied per domain instead of per section.

### Exception 4: Single-domain project (Small project)

For a project with only 1 PRD feature group:

- The split structure still applies: `Functional_Requirements.md` + `functional-requirements/01-[slug].md` + 3 cross-cutting files.
- The master index will only show 1 domain row, but the structure is consistent.
- Sub-spec rule still applies (if the 1 domain grows too large).

### Exception 5: FS screens missing for an expected domain

If `Feature_Screen.md` (`FS-XXX`) screens are missing for a feature group that should exist:

1. STOP. Do not write `functional-requirements/0N-*.md` without its FS screens.
2. Direct user to complete P4 first.
3. Re-run `project-docs-fr` after FS is complete.

### Exception 6: Untestable AC in PRD §5 source

When a PRD §5 AC-XXX.Y is not testable as written (e.g., vague "performs well"):

1. **DO NOT** rewrite the AC in the FR.
2. Carry forward verbatim.
3. Add a flag note in the FR's `E. Acceptance Criteria Index` table: `Testable? = No — escalate to PRD author`.
4. The `gate-fr` will report this; PM resolves by either refining the PRD §5 AC or accepting the gap.

---

## Output Contract

- File set: `specs/[project-name]/Functional_Requirements.md` (master index, ≤200 lines) + `specs/[project-name]/functional-requirements/0N-*.md` (one per PRD feature group, slug mirrors the previous stage's wireframes/) + 3 cross-cutting files
- **Always create split format from the start** — never write a monolithic Functional_Requirements.md intermediate
- **1:1 slug alignment (wireframes leads)** — every FR domain file mirrors a wireframe domain file from the previous stage
- Master index: no detailed FR content, only meta + domain map + NFR summary
- Domain files: 9 sections A→G (with B bis + B ter for FR-specific matrices), all populated
- IDs: FR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y — sequential, globally unique, never renumbered
- Every FR has Source FS field
- ACs carried forward verbatim from PRD §5
- NFRs with measurable targets cited from `_nfr-catalog.md §X.Y`
- Every reaction cited from `use-cases/_actions-catalog.md (project copy, seeded by FR P2 §X.Y`
- Bidirectional trace verified via `_fr-uc-traceability.md §1, §2, §6`