---
name: project-docs-fr
description: Generate the split Functional Requirements document set (master index + per-domain files). v2: derives from UC + EI rationale + WF design evidence (NOT from layout). Apply Layout Leakage Test on every FR. Supports v1→v2 batch Layout Leakage Audit (KEEP/SPLIT/RECLASSIFY/ESCALATE). Reads Use Cases + Experience Model + Wireframes (all split format).
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` — FR master index template
2. `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-skeleton.md` — 7-section domain file skeleton
3. `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_nfr-catalog.md` — canonical NFR vocabulary
4. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle (dir setup, file safety, user confirmation)
5. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (Layout Leakage Rule, sub-spec rule, EI/VD ownership)
6. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` — PRD (REQUIRED; stop if missing)
7. `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md` — Overview (architecture context for NFR design)
8. `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` + `use-cases/0N-*.md` — Use Cases master + per-domain files (split format, REQUIRED; stop if missing)
9. `{{IDE_CONFIG_DIR}}specs/[project-name]/Experience_Model.md` + `experience-model/0N-*.md` — Experience Model (v2 NEW; provides EI rationale)
10. `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md` + `wireframes/0N-*.md` — Wireframes (provides design evidence)
11. `{{IDE_CONFIG_DIR}}specs/[project-name]/functional-requirements/_layout-leakage-audit.md` — only for v1→v2 migration (existing v1 FR batch audit)

## Non-Negotiable Rules

- **Use Cases must be approved first.** FR cannot be written until `project-docs-uc` is complete.
- **v2: Experience Model + Wireframes also approved first.** FR derives from UC + EI rationale + WF design evidence. Without EI and WF, FR cannot reference experience rationale or design evidence.
- **1:1 slug alignment.** `functional-requirements/0N-[slug].md` slug MUST match `use-cases/0N-[slug].md` AND `experience-model/0N-[slug].md` AND `wireframes/0N-[slug].md` slug. Same PRD feature-group order, same index.
- **Read PRD + Overview + UC + EI + WF first.** No FR creation without all five prerequisites. Overview provides architecture context for NFR design.
- **Every FR traces to a UC.** Orphan FRs fail the Quality Check.
- **Every FR ideally references relevant EI (experience rationale) and WF (design evidence).** STRONGLY RECOMMENDED but not blocking if absent at FR creation time.
- **Derive, don't invent.** Every FR field comes from a specific UC field. No FR content without UC source.
- **Carry forward ACs verbatim.** Do not rewrite UC acceptance criteria. If untestable, flag — don't fix silently.
- **Measurable NFRs.** Numbers, percentages, milliseconds. No "fast", "secure", "reliable".
- **NFR citation mandatory.** Every FR's "NFRs Satisfied" cites `_nfr-catalog.md §X.Y`. If you need a new NFR not in catalog, add it to catalog first.
- **Reaction citation for user-facing errors.** Every FR's user-facing Error Handling cites `use-cases/_actions-catalog.md §X.Y`. System errors cite `_nfr-catalog.md §X.Y` (e.g., §3.5 Retry strategy).
- **No placeholders.** TBD, TODO, blank sections fail the Quality Check.
- **Stable IDs.** FR-XXX, NFR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y — sequential, never renumbered.
- **File safety.** Write only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.
- **iOS awareness.** Reference `ios-architecture` for platform constraints when project targets iOS.
- **FR count ≥ UC count.** Each UC produces at least one FR. Complex UCs produce multiple FRs.
- **v2 NEW: Layout Leakage Test mandatory for every FR.** Before accepting any FR, ask: "If we completely swap the layout, does this FR still hold?" YES → FR valid. NO → presentation decision, move to WF/UI (Layout Leakage Rule).
- **v2 NEW: Design-Discovered Requirement Protocol.** If Wireframes reveals a behavior not in UC: WF → candidate → user review → update UC → derive FR. **NEVER** create FR directly from Wireframes.
- **v2 NEW: v1→v2 batch Layout Leakage Audit.** For v1 projects resuming, classify every FR as KEEP / SPLIT / RECLASSIFY / ESCALATE in `_layout-leakage-audit.md` (batch per-domain, not per-FR).
- **Context-dependent behaviors from UC State Variations.** Every High-priority UC's state variations must become rows in FR §B ter.
- **Component behaviors from UC §B Alternative Flows.** Every multi-screen UC expression must become rows in FR §B bis. (No longer from UC §C Screen-Context — that section removed in v2.)
- **Sub-spec rule.** Any FR domain with >5 high-priority FRs OR >15 total FRs OR >500 lines must be split into a sub-spec folder.
- **Always create split format from the start.** Never write a monolithic `Functional_Requirements.md` intermediate.

---

# Create Functional Requirements Document Set

## When to Use

- `project-docs-uc` is complete and Use Cases are approved
- Need to specify WHAT the system must do (system behavior, not implementation)
- This document bridges user needs (Use Cases) to technical implementation (Design specs)

## Objective

Generate the **split FR document set** at `{{IDE_CONFIG_DIR}}specs/[project-name]/`:

```
Functional_Requirements.md                          # Master index (≤200 dòng)
functional-requirements/
├── _nfr-catalog.md                                 # Canonical NFR vocabulary (copied from template, never overwritten)
├── _fr-skeleton.md                                 # Reference (copied for traceability)
├── _fr-uc-traceability.md                          # Cross-cutting matrices (filled at end)
├── 0N-[slug].md                                    # Per-feature-group FR file (slug matches use-cases/0N-[slug].md)
└── ...
```

Source of truth is `use-cases/0N-*.md` (already approved). NFR catalog drives quality attributes.

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` exists and is approved (split format v2.0+)
- `{{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/0N-*.md` all exist
- `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` exists
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md` exists (provides NFR design context)
- (For iOS apps) `ios-architecture` skill loaded for platform constraints

---

## Workflow

### Step 0: Read Context (Selective)

Apply the **selective-read protocol** — for each FR, read only the owning domain file.

1. Read `Use_Cases.md` §3 Domain Map → list of `use-cases/0N-[slug].md` files (1:1 with your FR files)
2. Read `Experience_Model.md` §3 Domain Map → list of `experience-model/0N-[slug].md` files (1:1)
3. Read `Wireframes.md` §3 Domain Map → list of `wireframes/0N-[slug].md` files (1:1)
4. Read `Project_Overview.md` once for architecture context (tech stack, design system, platform constraints) — needed for NFR design
5. Read `PRD.md` once for product goals and scope
6. For each domain `{NN}-{slug}` (one per PRD feature group):
   a. Read `use-cases/{NN}-{slug}.md §A, §B, §C (Goal Flows), §F`
   b. Read `experience-model/{NN}-{slug}.md §A, §B (EI + First Glance), §C (Selected Direction), §F`
   c. Read `wireframes/{NN}-{slug}.md §A, §C (Selected Composition + WF Allocation), §D (Per-Screen)`

**DO NOT** load every domain file at once. Process them one at a time.

**v1→v2 migration case:** if v1 FR already exists, also read `_layout-leakage-audit.md` (generated by previous step) and apply KEEP/SPLIT/RECLASSIFY/ESCALATE classification batch.

### Step 1: Create Directory Structure

```bash
mkdir -p {{IDE_CONFIG_DIR}}specs/[project-name]/functional-requirements
```

### Step 2: Seed Canonical Files

```bash
# Copy NFR catalog (do not overwrite — Tech Lead may have extended it)
cp -n {{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_nfr-catalog.md \
      {{IDE_CONFIG_DIR}}specs/[project-name]/functional-requirements/_nfr-catalog.md

# Copy reference skeleton
cp {{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-skeleton.md \
   {{IDE_CONFIG_DIR}}specs/[project-name]/functional-requirements/_fr-skeleton.md

# Copy traceability skeleton (will be filled at Step 6)
cp {{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-uc-traceability.md \
   {{IDE_CONFIG_DIR}}specs/[project-name]/functional-requirements/_fr-uc-traceability.md
```

If `_nfr-catalog.md` already exists (extended by Tech Lead), do NOT overwrite.

### Step 3: Select NFRs for This Project

From `_nfr-catalog.md` "Selection by App Type" table, pick the NFRs applicable to this project. Each selected NFR will be cited by at least one FR in its "NFRs Satisfied" field.

Output: list of `§X.Y` citations to use throughout FRs.

### Step 4: Generate Domain Files (one per PRD feature group)

For each PRD feature group (in PRD order, mirroring `use-cases/0N-*.md` order):

#### 4.1 Determine file path

```
slug = lowercase(feature_group_name).replace(" & ", "-").replace(" ", "-")
file_path = functional-requirements/{counter:02d}-{slug}.md
# MUST match use-cases/{counter:02d}-{slug}.md
```

#### 4.2 Generate the file using the 7-section skeleton

Read `functional-requirements/_fr-skeleton.md` for the canonical structure. Every FR domain file MUST contain:

| Section | Required content |
|---------|------------------|
| **A. Domain Overview** | What / Scope IN / Scope OUT (handoff to which file) / Input-Output contract / NFRs this domain must satisfy |
| **B. Functional Requirements** | Each FR-XXX: Source UC + Description + Input + Processing (from UC main flow 1:1) + Output + Business Rules (BR-XXX.Y) + Validation Rules (VR-XXX.Y) + Error Handling (ERR-XXX.Y with cites) + Acceptance Criteria (verbatim from UC) + NFRs Satisfied (catalog cites) + Screens Touched |
| **B bis. Component Behavior Matrix** | One row per multi-screen FR expression; cite owning domain's UC alternative flows + screen-context secondary actions |
| **B ter. Context-Dependent Behaviors** | One row per UC state variation; concrete behavior changes |
| **C. Validation & Business Rules Index** | Aggregate BR + VR tables for QA reference |
| **D. Error Scenarios Index** | Aggregate ERR table for on-call reference |
| **E. Acceptance Criteria Index** | ACs with testable flag + status (carries forward UC ACs verbatim) |
| **F. NFR Mapping** | Which NFRs (from catalog) does this domain satisfy, with test approach |
| **G. Cross-Domain References** | Mirror UC §G — hands-off TO / FROM / shared NFRs |

#### 4.3 FR derivation protocol (field-by-field)

For each UC in the matching `use-cases/0N-[slug].md §B`, produce at least one FR-XXX:

| FR field | Source |
|----------|--------|
| **Description** | "System shall [UC's 'I want to...' goal]" |
| **Priority** | UC's Priority (High→P0, Medium→P1, Low→P2). Do not override. |
| **Input** | UC Preconditions + UC Entry Point → list as required inputs with type/constraints |
| **Processing** | UC Main Flow steps 1:1. Refine with UC §5 bis sub-flows if applicable. |
| **Output** | UC Postconditions + UC Exit Point → expected system state |
| **Business Rules (BR-XXX.Y)** | System-enforced preconditions / AC constraints |
| **Validation Rules (VR-XXX.Y)** | Input format / range / required fields (from AC) |
| **Error Handling (ERR-XXX.Y)** | Each UC AF-XXX.Y becomes one ERR with: trigger + message + recovery (cite NFR or reaction catalog) |
| **Acceptance Criteria (AC-XXX.Y)** | **CARRY FORWARD VERBATIM from UC** — do not rewrite. If untestable, flag. |
| **NFRs Satisfied** | At least one cite to `_nfr-catalog.md §X.Y` (from Step 3 selection) |
| **Screens Touched** | Same WF-XXX list as UC's "Screens Involved" |

#### 4.4 Slug alignment check (mandatory)

Before writing, verify:
- `use-cases/{NN}-{slug}.md` exists
- `functional-requirements/{NN}-{slug}.md` target uses the same `{NN}-{slug}`
- Same index `{NN}` (i.e., both files are `01-...`, `02-...`, etc.)

Mismatched slug fails the gate.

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

### Step 5: Repeat for All Domains

For each `use-cases/0N-*.md`, produce a matching `functional-requirements/0N-*.md`. Same order. Same slugs.

### Step 6: Aggregate Cross-Cutting Matrices

Fill `_fr-uc-traceability.md`:

#### §1 UC → FR Coverage
For every UC across all `use-cases/0N-*.md`, list the FRs produced (≥1 per UC).

#### §2 FR → UC Trace
For every FR across all `functional-requirements/0N-*.md`, list the Source UC.

#### §3 Domain Map (FR ↔ UC alignment)
Confirm slug 1:1 match. Counts per domain.

#### §4 NFR Coverage Map
Which NFRs apply to which domain.

#### §5 FR Priorities (consolidated)
Must-Have / Should-Have / Nice-to-Have tables, preserving FR ID + Domain File.

#### §6 AC Carry-Forward Verification
For every UC AC-XXX.Y, confirm character-identical text in the matching FR. Mismatches fail the gate.

#### §7 Sub-Spec Splitting record
If any domain was split, note the new structure here.

### Step 7: Rewrite Functional_Requirements.md as Master Index

Overwrite with the template content, filling:
- §1 Project Meta (auto-count FRs / BRs / VRs / ERRs / ACs / NFRs from all domain files)
- §2 Domain Map (auto-fill from `functional-requirements/0N-*.md` filenames, paired with `use-cases/0N-*.md`)
- §6 NFR Summary (from Step 3 selection)

Do NOT copy detailed FR content here — it lives in domain files.

### Step 8: Quality Check and Confirmation

1. **Run Quality Check sections** at end of:
   - `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` (master index)
   - `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-skeleton.md` (per-domain file)
   - `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-uc-traceability.md` (cross-cutting matrix)
   Self-verify every item before declaring complete.
2. Fix any items that fail the check
3. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Validation

Validation is performed by the `## Quality Check` section at end of these templates:
- `{{IDE_CONFIG_DIR}}doc-templates/Functional_Requirements.md` (master index)
- `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-skeleton.md` (per-domain file)
- `{{IDE_CONFIG_DIR}}doc-templates/functional-requirements/_fr-uc-traceability.md` (cross-cutting matrix)

Read and self-verify every item in all three before declaring the document set complete.

---

## Layout Leakage Audit (v2 NEW — for v1→v2 migration)

When a v1 project resumes mid-flight with existing FRs, classify each FR before writing new ones.

### 4-class classification (batch per-domain)

| Class | Meaning | Action |
|---|---|---|
| **KEEP** | FR hợp lệ, layout-independent | Giữ nguyên trong FR. |
| **SPLIT** | FR trộn behavior + presentation | Tách: phần behavior giữ ở FR, phần presentation move về WF/UI. |
| **RECLASSIFY** | FR hoàn toàn là presentation decision | Move toàn bộ về WF/UI. Mark `MIGRATED_TO_PRESENTATION`. Không recycle ID. |
| **ESCALATE** | Có vẻ presentation nhưng có thể là product invariant | Cần UC/BR source. Không có source → escalate user decision. |

### Layout Leakage Test (apply per FR)

> Nếu thay layout hoàn toàn, requirement này vẫn phải đúng không?

- **YES** → FR hợp lệ (KEEP or SPLIT-behavior)
- **NO** → presentation decision (RECLASSIFY)

### Migration report

Generate `functional-requirements/_layout-leakage-audit.md`:

```markdown
| FR | Classification | Action | Destination | Source Impact |
|----|----------------|--------|-------------|---------------|
| FR-021 | KEEP | none | FR | none |
| FR-022 | SPLIT | preserve behavior | FR + WF | none |
| FR-023 | RECLASSIFY | move | UI | none |
| FR-024 | ESCALATE | product review | UC/BR | requires decision |
```

### Migration Pass criteria

```text
100% FR đã được classify
0 unresolved Critical
0 unresolved High
```

### Migration Instability Warning (>20%)

If >20% FR in a domain needs SPLIT/RECLASSIFY/ESCALATE:

```text
MIGRATION INSTABILITY WARNING
```

Shows FR cũ bị solution-biased mạnh. Không auto-fail nếu semantic repair rõ ràng. Nếu phần lớn cần ESCALATE → reopen UC gate.

### User approval (batch)

After classification, user approves batch:

```text
Approve batch
Modify batch
Pause
```

NOT per-FR. See contract §Layout Leakage Rule.

---

## Design-Discovered Requirement Protocol (v2 NEW)

If Wireframes reveals a behavior not present in UC/FR (e.g., comparison view requires simultaneous display for the user to understand differences), follow the protocol:

```text
WF phát hiện candidate behavior mới
        ↓
WF ghi vào file: "Design-discovered requirement candidate"
        ↓
User review
        ↓
Update UC (với rationale tại sao cần behavior này)
        ↓
Derive FR mới từ UC đã update
        ↓
Update downstream: FR → UX Flow → UI
```

**Cấm tuyệt đối:**

```text
WF → tự tạo FR
WF → silently modify UC
```

Mọi behavior mới phải đi qua UC trước. Đảm bảo Product Truth không bị silently mở rộng bởi design exploration.

If FR is being created because of a design discovery, document the source: "Discovered during Wireframes step. UC updated to add UC-XXX. FR derived from UC-XXX."

---

## Error Handling

- **Missing or non-split-format Use_Cases.md**: stop. Direct user to complete `project-docs-uc` first. FR requires split UC format (1:1 slug alignment impossible otherwise).
- **Missing Experience_Model.md (v2 NEW)**: stop. Direct user to complete `project-docs-experience` (Step 4) first.
- **Missing Wireframes.md**: stop. Direct user to complete `project-docs-wireframes` (Step 5) first.
- **Slug mismatch between UC and FR**: STOP. Renumber or rename so `functional-requirements/0N-[slug].md` matches `use-cases/0N-[slug].md`.
- **FR with no UC source**: re-trace or remove. Orphan FRs fail the gate.
- **AC rewritten (not verbatim)**: revert. Flag untestable ACs back to UC author.
- **NFR without measurable target**: ask user. Reject "fast", "secure", "reliable".
- **NFR not in catalog**: extend `_nfr-catalog.md` first, then cite. Do not invent patterns.
- **User-facing error without reaction citation**: add cite to `use-cases/_actions-catalog.md §X.Y`.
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

### Exception 2: New reaction not in `use-cases/_actions-catalog.md`

When the FR's user-facing error needs a reaction pattern not in the UC actions catalog:

1. **DO NOT** invent a reaction.
2. Extend `use-cases/_actions-catalog.md` (in the project's folder, not the template) with the new entry.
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

This is the per-domain equivalent of the v1.x `FR_auth.md` pattern. Applied per domain instead of per section.

### Exception 4: Single-domain project (Small project)

For a project with only 1 PRD feature group:

- The split structure still applies: `Functional_Requirements.md` + `functional-requirements/01-[slug].md` + 3 cross-cutting files.
- The master index will only show 1 domain row, but the structure is consistent.
- Sub-spec rule still applies (if the 1 domain grows too large).

### Exception 5: UC file missing for an expected domain

If `use-cases/0N-*.md` is missing for a feature group that should exist:

1. STOP. Do not write `functional-requirements/0N-*.md` without its UC counterpart.
2. Direct user to run `project-docs-uc` to fill the gap.
3. Re-run `project-docs-fr` after UC is complete.

### Exception 6: Untestable AC in UC source

When a UC's AC-XXX.Y is not testable as written (e.g., vague "performs well"):

1. **DO NOT** rewrite the AC in the FR.
2. Carry forward verbatim.
3. Add a flag note in the FR's `E. Acceptance Criteria Index` table: `Testable? = No — escalate to UC author`.
4. The `gate-fr` will report this; PM resolves by either refining the UC AC or accepting the gap.

---

## Output Contract

- File set: `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md` (master index, ≤200 lines) + `{{IDE_CONFIG_DIR}}specs/[project-name]/functional-requirements/0N-*.md` (one per PRD feature group, slug-aligned with use-cases/) + 3 cross-cutting files
- **Always create split format from the start** — never write a monolithic Functional_Requirements.md intermediate
- **1:1 slug alignment with `use-cases/`** — every FR domain file mirrors a UC domain file
- Master index: no detailed FR content, only meta + domain map + NFR summary
- Domain files: 9 sections A→G (with B bis + B ter for FR-specific matrices), all populated
- IDs: FR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y — sequential, globally unique, never renumbered
- Every FR has Source UC field
- ACs carried forward verbatim from UC
- NFRs with measurable targets cited from `_nfr-catalog.md §X.Y`
- Every reaction cited from `use-cases/_actions-catalog.md §X.Y`
- Bidirectional trace verified via `_fr-uc-traceability.md §1, §2, §6`