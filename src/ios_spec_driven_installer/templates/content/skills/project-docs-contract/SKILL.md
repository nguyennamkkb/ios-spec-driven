---
name: project-docs-contract
description: Full workflow contract for project documentation. Enforces document sequence (PRD through UX Flows plus Roadmap), ID schemes, cross-reference rules, boundary ownership, scaling guidance, Quality Check cascading, and resume protocol. Use this skill when orchestrating or validating the project docs pipeline.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Project Docs Flow Contract

## Purpose

Govern the full project documentation pipeline. Every doc has a defined place, ownership boundary, and traceability chain. No duplication, no gaps, no orphan requirements.

---

## Document Sequence

Documents must be produced in this order. Each step depends on its predecessor.

**Project Docs Workflow v2.3 — 6-step Concept-First pipeline:**

```
Step 1:  PRD.md                                  (market, problem, competitors, goals;
                                                 Product Overview section + §7.2.1 architecture for medium/large)
         [Product Overview section skip nếu size=small, với user confirm]
Step 2:  Use_Cases.md                            (master index ≤200 dòng)
        + use-cases/0N-[slug].md                (one per PRD feature group)
        + use-cases/_actions-catalog.md         (canonical reactions)
        + use-cases/_screen-uc-coverage.md      (UC↔Screen matrices)
Step 3:  Prototype Concept + Wireframes (Creative Core — 3A→3H)
        3A: Experience_Model.md                 (master index ≤200 dòng)
            + experience-model/0N-[slug].md     (one per PRD feature group)
            + experience-model/_experience-skeleton.md
            + experience-model/_uc-ei-coverage.md   (UC↔EI matrix — mandatory)
        3B: Prototype_Concept.md                (product-level Concept Sprint, NEW v2.3)
        3C: Wireframes.md                       (master index ≤200 dòng)
            + wireframes/0N-[slug].md           (slug 1:1 với use-cases/ + functional-requirements/)
            + wireframes/_common-components.md
            + wireframes/_app-wide-patterns.md
        3D-3F: Functional Prototype Sprint + UX Direction Gate + WF allocation
        3G: UI_Design.md                        (master index ≤200 dòng)
            + ui-design/0N-[slug].md            (slug 1:1 với wireframes/)
            + ui-design/_ui-skeleton.md
            + ui-design/_visual-direction-contract.md
        3H: Pencil High-Fi → Render-Validated
Step 4:  Functional_Requirements.md              (master index ≤200 dòng)
        + functional-requirements/0N-[slug].md  (slug 1:1 với use-cases/)
        + functional-requirements/_nfr-catalog.md
        + functional-requirements/_fr-uc-traceability.md
Step 5:  UX_Flows.md                             (master index ≤200 dòng)
        + ux-flows/0N-[slug].md                 (slug 1:1 với wireframes/)
        + ux-flows/_ux-flows-skeleton.md
        + ux-flows/_cross-cutting-flows.md
        + ux-flows/_app-wide-patterns.md
Step 6:  Project_Implementation_Roadmap.md       (master index ≤200 dòng)
        + roadmap/0N-[slug].md                  (slug 1:1 với ux-flows/)
        + roadmap/_roadmap-skeleton.md
        + roadmap/_dependency-graph.md
        + roadmap/_phase-summary.md
```

**Key v2.3 changes from v2 (9-step):**
- **9 bước gộp thành 6** — Project_Overview retired (architecture/execution content hấp thụ vào PRD §7.2.1 + §7 + §13; metrics vào §10).
- **Step 3 là lõi sáng tạo Concept-First** — gộp Experience Model (3A) + Concept Sprint mới (3B) + Wireframes (3C-3F) + UI Design (3G) + High-Fi (3H) vào MỘT bước, điều phối bởi `mobile-ui-master`.
- **3B Concept Sprint is NEW** — ≥3 product-level concept directions (nav model + mental model + metaphor), anti-default-pattern checklist, Identity Statement ("chất riêng"), Concept Gate §18.6, user chọn hướng (`concept_direction`).
- **UI/hi-fi chạy TRƯỚC FR** — UI Blueprint (3G) đọc UC/EI/WF; FR (Step 4) và UX Flows (Step 5) kế thừa design đã Render-Validated làm bằng chứng.
- **Slug 1:1 alignment**: from Step 2 onward, all per-domain files across `use-cases/`, `experience-model/`, `wireframes/`, `functional-requirements/`, `ux-flows/`, `ui-design/`, `roadmap/` share the same `{NN}-{slug}.md` filename. **In v2: `experience-model/` and `ui-design/` ALSO follow 1:1 slug alignment** with their owning domain.

Rules:

- PRD-first always. Skip PRD only with explicit user confirmation.
- Skip the Product Overview section (inside PRD) only when `size=small` AND user confirms.
- Never skip Step 3A Experience Foundations — it is the mandatory "designer brain" bridge. Skipping breaks §No Premature Screen Binding rule.
- Never skip 3B Concept Sprint — it is the anti-boxing + identity mechanism (§18.6 hard fails reskins).
- Never skip 3G UI Blueprint when visual expression matters — it allocates VD-XXX and Visual Direction Contract.
- Roadmap (Step 6) depends on all prior docs being complete and reviewed, including High-Fi Render-Validated.

---

## ID Schemes

Every artifact gets a stable, typed ID. Format: `TYPE-NNN` with optional sub-IDs using `.Y` notation.

| Prefix | Artifact | Example | Allocated at |
|--------|----------|---------|--------------|
| UC- | Use Case | UC-003 | Step 2 Use Cases |
| EI- | Experience Intent | EI-007 | **Step 3A Experience Foundations (NEW v2)** |
| **GF-** | **Goal Flow** | **GF-003** | **Step 2 Use Cases (layout-agnostic, UC-only references)** |
| WF- | Wireframe Screen | WF-013 | Step 3F Wireframes (post UX Direction Gate) |
| FR- | Functional Requirement | FR-031 | Step 4 Functional Requirements |
| NFR- | Non-Functional Requirement | NFR-002 | Step 4 Functional Requirements |
| AC- | Acceptance Criterion | AC-003.1 | Step 2 Use Cases (carried forward) |
| AF- | Alternative Flow | AF-001.1 | Step 2 Use Cases |
| **TF-** | **Detailed Interaction Flow** | **TF-009** | **Step 5 UX Flows ONLY (screen-aware, state-aware, event-aware)** |
| **SF-** | **Interaction Sub-Flow** | **SF-002.1** | **Step 5 UX Flows ONLY** |
| BR- | Business Rule | BR-004.1 | Step 2 Use Cases |
| ERR- | Error Scenario | ERR-005.2 | Step 4 / 5 |
| VR- | Validation Rule | VR-003.1 | Step 4 |
| VD- | Visual Direction | VD-001 | **Step 3G UI Blueprint (NEW v2)** |

**v2 additions:** `EI-` (Experience Intent) and `VD-` (Visual Direction).

**ID relationship chain (v2):**

```
UC-012
  ↓
EI-007           ← Experience Intent (1 hoặc nhiều, hoặc không)
  ↓
WF-013 / WF-014  ← Wireframe Screen (được cấp ở Step 3F, SAU Experience + Concept Sprint)
  ↓
UI realization under VD-001  ← Visual Direction (product-level, không phải 1 VD/screen)
```

EI chưa phải screen. Một EI có thể trở thành:
- 1 screen
- nhiều screens
- sheet
- inline interaction
- gesture interaction
- hoặc không cần screen riêng

Rules:

- IDs are sequential within each prefix (UC-001, UC-002, not UC-100).
- Once assigned, IDs never change. New items get new IDs, they do not renumber existing ones.
- **EI-XXX và VD-XXX cũng tuân thủ stability rule.** EI merge/split KHÔNG recycle ID.
- Sub-IDs (`.Y`) extend a parent. `AC-003.1` is the first criterion of `UC-003`. (AC extends UC, not FR — UC skill assigns AC IDs at UC creation time; FR carries them forward verbatim.)
- Cross-references always use the full ID, never plain text descriptions.
- **No premature ID allocation:** UC không cấp WF-XXX. Experience Model không cấp WF-XXX. Chỉ Wireframe skill mới cấp WF-XXX (Step 3F). Wireframe không cấp EI-XXX. Chỉ Experience Model skill mới cấp EI-XXX (Step 3A).

### GF- vs TF- ownership (v2 NEW)

Clean separation between Goal Flow (UC-level) and Detailed Interaction Flow (UX Flow-level):

**GF-XXX (Goal Flow)** — allocated at **Step 2 Use Cases**:
- User goal sequence (Entry → understand → inspect → choose → verify → confirm → success)
- **Layout-agnostic** (no UI composition implied)
- **Screen-agnostic** (no WF-XXX reference)
- **Component-agnostic** (no specific button/card/sheet implied)
- Each step should be expressible in many different UI compositions
- References only UC-XXX

**TF-XXX (Detailed Interaction Flow)** — allocated at **Step 5 UX Flows ONLY**:
- Screen-aware (references WF-XXX)
- State-aware (loading, error, recovery, interruption, cancel, back, retry, permission, offline)
- Event-aware (user actions, system reactions, transitions)
- References WF + UC + EI + FR

**v1 backward compatibility:**
- v1 may have `TF-XXX` / `SF-XXX` IDs in UC files (used as Task Flow / Sub-Flow within UC).
- Do NOT renumber, do NOT recycle.
- v1 migration: read these as legacy IDs in UC, **do not** treat as new TF-XXX (which is now reserved for Step 5).
- Fresh v2: UC allocates `GF-` only. UX Flow allocates `TF-` and `SF-` only.

---

## Cross-Reference Rules

Documents must link forward and backward to maintain traceability.

**v2 chain:** UC ↔ EI → WF ↔ UX Flow ↔ UI; FR runs parallel to design evidence (FR � UC ↔ EI ↔ WF).

| Source | Must Reference | Example |
|--------|---------------|---------|
| UC- entries | EI- intents | `UC-012` involves `EI-007` |
| UC- entries | Primary EI | `UC-012` primary intent `EI-007` |
| EI- entries | Source UC- list | `EI-007` from `UC-003, UC-004` |
| EI- entries | WF- screen candidates | `EI-007` realized as `WF-013, WF-014` |
| EI- entries | VD- direction | `EI-007` realized under `VD-001` |
| WF- screens | EI- intent | `WF-013` serves `EI-007` |
| WF- screens | UC- requirements | `WF-013` covers `UC-003, UC-004` |
| WF- screens | FR- requirements (khi FR tồn tại) | `WF-013` covers `FR-031` |
| FR- entries | UC- parent | `FR-031` → `UC-012` |
| FR- entries | Relevant EI (experience rationale) | `FR-031` → `EI-007` |
| FR- entries | Relevant WF (design evidence) | `FR-031` → `WF-013` |
| UX_Flows | WF- screens | Flow: `WF-003 → WF-007` |
| UX_Flows | UC + EI + FR per step | Step 3 recovery: `WF-013`, `UC-012`, `EI-007`, `FR-031` |
| AC- criteria | UC- parent | `AC-003.1` validates `UC-003` |
| Roadmap phases | FR- batch groups | Phase 1: `FR-001`-`FR-008` |
| Roadmap specs | UI surface (VD) | Spec-Auth uses `VD-001` |
| NFR- entries | Affected FR- list | `NFR-002` constrains `FR-031, FR-035` |
| BR- entries | Applicable UC- list | `BR-004.1` governs `UC-003` |
| ERR- entries | Triggering FR-/UC- | `ERR-005.2` from `UC-003` alt |
| Task Flows (UC §D) | UC- only (Goal Flow, layout-agnostic) | `TF-003` references `UC-012` only |

Rules:

- **Every UC maps to ≥1 EI** (nếu UX-relevant) HOẶC mark `N/A-EXPERIENCE` với justification (vd background sync, internal telemetry).
- **Every EI maps to ≥1 UC** (no orphan EI).
- **Bidirectional mapping:** nếu `UC-012 → EI-007` thì `EI-007` phải list `Source UCs: UC-012`.
- Every FR must trace to at least one UC (FR is **behavioral**, derives from UC + business constraints, NOT from layout).
- Every FR ideally references relevant EI (experience rationale) and WF (design evidence) — STRONGLY RECOMMENDED but not blocking if absent at FR creation time.
- Every WF must trace to at least one EI (the experience intent that justifies its existence).
- Every UX Flow must reference the WF screens it traverses + UCs involved + relevant FRs (for state behavior).
- Every Task Flow in UC §D references only UC-XXX (Goal Flow, layout-agnostic). Task Flow in UX Flow §D references WF + UC + EI + FR.
- Every EI must have a Counter Hypothesis (Core EI mandatory; Supporting EI mandatory nhưng có thể ngắn; Commodity EI cho phép `N/A + justification`).
- Orphan IDs (no incoming or outgoing references) fail the Quality Check.

---

## Boundary Contract

Each document owns a domain. Downstream docs refine, never duplicate.

In split format, each row below applies per-domain file where applicable.

**v2.3 pipeline (8 docs):**

| Document | Owns | Does Not Own |
|----------|------|--------------|
| PRD | Market analysis, competitor depth, business goals, success metrics, **Product Overview section + §7.2.1 Key Architectural Decisions (medium/large)** | Implementation details, UX layout |
| Use Cases (master + per-domain) | Actor interactions, primary/alt flows, pre/post conditions, **Goal Flow (Task Flow in UC §D, layout-agnostic — UC-only reference, NOT WF-bound)**, business rules, AC, BR | Feature specifications (FR territory), **screen layouts**, **WF-ID allocation** (Wireframe territory), **Experience Intent allocation** (Experience Model territory) |
| **Experience Model (master + per-domain) [v2 NEW]** | **EI allocation**, **First Glance hypothesis**, **Scan Trace**, **Attention Architecture** (Focal/Supporting/Peripheral/Suppressed), **Interaction Gravity**, **divergent concepts** (≥2 per EI, Core ≥3), **Counter Hypothesis**, **rejected concept archive**, **`_uc-ei-coverage.md` matrix** (UC↔EI bidirectional, mandatory) | Visual style/design tokens (UI territory), component styling, screen topology, **WF-ID allocation** (Wireframe territory), behavioral spec (FR territory) |
| Wireframes (master + per-domain) | **WF-ID allocation** (chỉ tại Step 3F, sau Experience + Concept Sprint), screen layouts, component placement, visual hierarchy, **divergent composition concepts**, **Product Concept Sprint (Phase A, NEW v2.3)**, **Functional Prototype Sprint** (function visibility, state progression, disclosure, screen economy), **UX Direction Gate** scoring, **common component catalog** and **app-wide patterns** | **Design system selection** (UI territory), Experience Intent allocation (Experience Model territory), behavioral spec (FR territory) |
| FR (master + per-domain) | Feature specs, acceptance criteria, business rules, constraints, NFR mapping, **Layout Leakage Audit** classification (KEEP/SPLIT/RECLASSIFY/ESCALATE) cho v1→v2 migration | **Screen layouts**, **navigation flows**, **layout-derived requirements** (Layout Leakage Rule), **design system mapping** (UI territory) |
| UX Flows (master + per-domain) | **Detailed Interaction Flow** (loading/error/recovery/interruption/cancel/back/retry/permission/offline), navigation paths, state transitions, **multi-domain journeys** (cross-cutting), **app-wide patterns** (error/loading/offline — cross-cutting) | Screen content details (reference WF), behavioral spec (FR territory), Experience Intent allocation (Experience Model territory) |
| **UI Design (master + per-domain) [v2 NEW]** | **VD-ID allocation**, **Visual Direction Contract** (12 sections: typography, color, spacing, shape, surface, imagery, iconography, motion, states, a11y, adaptive, **First Glance Preservation**), **design token mapping** (Adopt/Blend/Derive strategy), **component realization**, **UI mockup**, **UI Gate** scoring (Perceptual Fidelity 20, Product/Behavior 20, A11y 15, ...) | **EI/WF/FR allocation** (upstream territory), **silent modification of Product Truth**, **silent change of WF structure**, **turning visual style into new business behavior** |
| Roadmap (master + per-domain) | Phase grouping, milestone deadlines, priority ordering, **animation risk**, **custom interaction risk**, **design-system implementation risk**, **accessibility complexity**, **dependency graph** (cross-cutting), **phase summary** (cross-cutting) | New requirements, new analysis, visual/UX design |

Cross-cutting files are read-only references shared by all per-domain files. They document app-wide concerns that don't fit a single domain (typography, common components, error patterns, dependency graph, EI coverage matrix).

When a document needs content from another domain, reference the owning document's file path + ID rather than restating the content.

**Example v2 reference (cross-doc):**
- `use-cases/01-auth-account.md §B UC-007` (UC source — product truth)
- `experience-model/01-auth-account.md §B EI-003` (Experience Intent for that UC)
- `wireframes/01-auth-account.md §B WF-005` (screen for that EI)
- `functional-requirements/01-auth-account.md §B FR-012` (FR satisfying that UC)
- `ux-flows/01-auth-account.md §B Flow-Login` (Interaction Flow using that screen)
- `ui-design/01-auth-account.md §B VD-001` (Visual Direction applied to that surface)
- `roadmap/01-auth-account.md §B Spec-Auth-Login` (spec implementing that flow)

---

## Scaling Guidance

Scale document depth to project size. Over-documenting small projects wastes time. Under-documenting large ones creates risk.

### Small (fewer than 5 features)

- Use Cases: 10-18 | FRs: 12-25 | Screens: ≥12 (incl. modals/overlays) | Per-Screen Nav Flows: 3-5 | Phases: 1-2

### Medium (5-10 features)

- Use Cases: 20-35 | FRs: 50-100 | Screens: ≥25 (incl. modals/overlays) | Per-Screen Nav Flows: 6-10 | Phases: 2-4

### Large (10+ features)

- Use Cases: 35+ | FRs: 100+ | Screens: ≥40 (incl. modals/overlays) | Per-Screen Nav Flows: 10+ | Phases: 4+

Adjust by domain complexity, not just feature count. A 3-feature fintech app needs more rigor than a 10-feature TODO list.

> **Flows metric scope:** The "Per-Screen Nav Flows" count above is the **target** for detailed screen-to-screen navigation flows (per-template §3). The `project-docs-flows` skill additionally defines a "High-Level Journeys" count (2-3 / 3-5 / 5+ for Small/Medium/Large) — these are separate metrics, not duplicates.

> **Scope note:** These counts are **targets** for production-quality specs. Each value is typically 2-3× the minimum viable floor defined in the corresponding per-doc skill (e.g., FR count floors in `project-docs-fr`). When a project is on a tight schedule, treat the per-doc skill counts as the working target and document the rationale for deviating from the contract targets.

---

## Quality Check Cascading

Each document must pass its Quality Check (the `## Quality Check` section at end of its template) before the next document starts. Checks cascade: a failure at step N blocks all steps after N.

Gate format for each document:

```
GATE: [DocumentName]
STATUS: Pass | Fail
CHECKS:
  - [x] IDs present and sequential
  - [x] Cross-references valid
  - [x] No orphan IDs
  - [x] Boundary rules respected
  - [x] No unresolved placeholders
  - [ ] [document-specific checks]

REQUIRED_FIXES (if Fail):
  - Fix 1: description
```

Rules:

- A failed Quality Check means revisions, not progression.
- User must explicitly approve each Quality Check before proceeding.
- If a downstream doc reveals an upstream gap, fix the upstream doc first, then regenerate downstream.
- Checks are defined in the `## Quality Check` section at end of each template file. Do not duplicate them here.

---

## Resume Protocol

When resuming a partially completed pipeline:

1. Scan `{{IDE_CONFIG_DIR}}specs/[project-name]/` for existing files.
2. For each existing file, re-run the `## Quality Check` section at end of its template.
3. If a file passes validation, skip its creation step.
4. If a file fails validation, flag it for revision and re-enter that step.
5. Never overwrite a passing file without user confirmation.
6. Continue from the first incomplete step.

---

## Pencil Naming Convention (v2.1 NEW — canonical for Pencil artifacts)

Pencil artifacts (frames, components, states, variants) use canonical naming derived from Workflow IDs. This convention is the **single source of truth** for Pencil traceability — no separate gitignored docs file.

**Rules:**
- All Pencil naming obeys project ID boundaries (WF-XXX, EI-XXX, VD-XXX).
- Pencil **does NOT allocate** EI-XXX / WF-XXX / VD-XXX (these are workflow responsibilities).
- Pencil **does NOT rename** existing IDs (workflow IDs are stable forever).
- Naming is hierarchical, slash-separated, case-sensitive.

### Canonical naming patterns

| Artifact | Pattern | Example |
|---|---|---|
| **Pencil Frame** (pre-selection low-fi) | `EI-XXX / Concept-A / lowfi` | `EI-007 / Concept-A / lowfi` |
| **Pencil Frame** (pre-selection low-fi) | `EI-XXX / Concept-B / lowfi` | `EI-007 / Concept-B / lowfi` |
| **Pencil Frame** (pre-selection low-fi) | `EI-XXX / Concept-C / lowfi` | `EI-007 / Concept-C / lowfi` |
| **Functional Prototype state** | `EI-XXX / Prototype-A / P0` | `EI-007 / Prototype-A / P0` |
| **Functional Prototype state** | `EI-XXX / Prototype-B / P1` | `EI-007 / Prototype-B / P1` |
| **Approved Wireframe** | `WF-XXX / Screen Name` | `WF-013 / Style Selection` |
| **State** | `WF-XXX / state-name` | `WF-013 / default`, `WF-013 / selected`, `WF-013 / loading`, `WF-013 / error` |
| **Adaptive variant** | `WF-XXX / variant-name` | `WF-013 / compact`, `WF-013 / tablet`, `WF-013 / landscape` |
| **Component** | `COMP / Name` | `COMP / PrimaryButton`, `COMP / StyleOption`, `COMP / ResultPreview`, `COMP / InlineError` |
| **Visual Direction document/page** | `VD-XXX / Mood Name` | `VD-001 / Calm Editorial` |

### No new ID prefix

Pencil Low-Fi concepts and Functional Prototype states use **local labels** (`Concept-A/B/C`, `Prototype-A/B`, `P0/P1/...`) within the scope of an EI. Do NOT create new ID prefixes like `LF-XXX`, `PT-XXX`, `PROTO-XXX`, `FP-XXX`, or `WC-XXX` — this prevents ID explosion and preserves EI ownership.

### Traceability chain (end-to-end)

```
UC-012 (Use Case, Step 2)
  ↓
EI-007 (Experience Intent, Step 3A)
  ↓
WF-013 (Wireframe, Step 3F — allocated AFTER UX Direction Gate)
  ↓
VD-001 (Visual Direction, Step 3G)
  ↓
Pencil Frame: "WF-013 / Style Selection"
  ↓
SwiftUI implementation: StyleSelectionView.swift
```

This chain is preserved end-to-end through Pencil naming.

---

## Pencil Handoff Rules (v2.1 NEW)

Project Docs does not manipulate the Pencil canvas. It performs four explicit, resumable handoffs to the **separate** `/pencil-ui` pipeline: Concept boards (3B), Low-Fi and Functional Prototype during Step 3C–3D, then High-Fi after 3G approval.

### Handoff contracts

**Project Docs → Pencil:**
- 3B persists product-level concept directions in `Prototype_Concept.md`, records a Concept handoff (`phase = "concept"`, `review_target = "concept"`), then pauses for `/pencil-ui --concept`. Concept Gate §18.6 scores directions; the user selects the winner (`concept_direction`).
- 3C persists divergent concept rationale in `wireframes/0N-[slug].md §B`, records a Low-Fi handoff, then pauses for `/pencil-ui --lowfi`.
- After Low-Fi evidence review, 3D selects prototype candidates and persists Function Visibility Matrix + state sequences in §D, then pauses for `/pencil-ui --prototype`. Only after prototype evidence, stress tests, comparison, and the existing UX Direction Gate may the winner receive `WF-XXX`.
- 3G UI Design Blueprint is the **executable specification** handed off to `/pencil-ui --highfi` after UI Gate + explicit user approval. FR (Step 4) stays blocked until High-Fi review and approval are recorded.

**Pencil → Project Docs:**
- Pencil artifact is the **visual implementation** of the design specification.
- Pencil calls `mobile-ui-master` with `mode=review` to validate visual fidelity (does NOT call `mode=ui` to avoid re-deciding design).
- Pencil records per-direction/per-EI/per-WF evidence in `pencil/Pencil_Manifest.md` and target-specific review state. Concept, Low-Fi, and Prototype approval resume their exact Step 3 checkpoints; High-Fi approval unlocks Step 4 (FR).
- Review findings flow back via loop-back rules (see §Loop-back Rules).

### Responsibilities

**`mobile-ui-master`** owns:
- Design reasoning
- Perceptual reasoning
- UI specification reasoning
- Design critique

**`mobile-ui-pencil-renderer`** owns:
- Pencil runtime execution (Pencil MCP when available, otherwise the installed `pencil-design` CLI adapter)
- Canvas manipulation
- Frame/component creation
- Rendering
- Revision application
- Pencil naming (obeys contract §Pencil Naming Convention)
- Render artifact extraction
- `.project-docs-state.json` Pencil block updates and `pencil/Pencil_Manifest.md` evidence updates
- The metadata-only `Visual Status` transition in `UI_Design.md` after final High-Fi review + explicit user approval

### Prohibitions

**`mobile-ui-pencil-renderer` MUST NOT:**
- Allocate EI-XXX / WF-XXX / VD-XXX
- Silently modify Product Truth (UC behavior, business rules)
- Silently modify WF structure (composition, navigation)
- Change visual style into new business behavior
- Call `mobile-ui-master` with `mode=ui` (would re-decide design)
- Modify the UI Blueprint body; its only permitted upstream write is changing `Visual Status` metadata to `Render-Validated` after the final High-Fi approval contract is satisfied

If Pencil renderer detects upstream issues → raise loop-back request (see §Loop-back Rules).

---

## Template References

Each document uses a template from the `doc-templates/` directory.

```
{{IDE_CONFIG_DIR}}doc-templates/
  PRD.md                                          # incl. Product Overview section + §7.2.1 [v2.3]
  Use_Cases.md                                    # master index
  use-cases/                                      # per-domain UC files
    _actions-catalog.md
    _domain-skeleton.md
    _screen-uc-coverage.md
    0N-[slug].md
  Experience_Model.md                             # master index [v2 NEW]
  experience-model/                               # per-domain EI files [v2 NEW]
    _experience-skeleton.md
    _uc-ei-coverage.md                            # mandatory UC↔EI matrix
    0N-[slug].md
  Wireframes.md                                   # master index
  wireframes/                                     # per-domain wireframe files (skeleton merged into project-docs-wireframes/SKILL.md §5.2)
    _common-components.md
    _app-wide-patterns.md
    0N-[slug].md
  Functional_Requirements.md                      # master index
  functional-requirements/                        # per-domain FR files
    _nfr-catalog.md
    _fr-skeleton.md
    _fr-uc-traceability.md
    _layout-leakage-audit.md                      # v1→v2 migration report [v2 NEW]
    0N-[slug].md
  UX_Flows.md                                     # master index
  ux-flows/                                       # per-domain flow files
    _ux-flows-skeleton.md
    _cross-cutting-flows.md
    _app-wide-patterns.md
    0N-[slug].md
  UI_Design.md                                    # master index [v2 NEW]
  ui-design/                                      # per-domain UI files [v2 NEW]
    _ui-skeleton.md
    _visual-direction-contract.md
    0N-[slug].md
  Project_Implementation_Roadmap.md               # master index
  roadmap/                                        # per-domain roadmap files
    _roadmap-skeleton.md
    _dependency-graph.md
    _phase-summary.md
    0N-[slug].md
```

Templates define section structure and ID placeholders. Per-doc creation instructions live in their respective skills, not here.

---

## Sub-Spec Splitting (per-domain rule)

When a single domain's content grows beyond the threshold, split it into a sub-spec folder.

**v2 triggers by doc-set** (không uniform nữa — mỗi doc-set có metric riêng):

| Doc-set | Trigger 1 | Trigger 2 | Notes |
|---|---|---|---|
| Use Cases (Step 2) | >5 High-priority UCs | >15 total UCs OR >~500 dòng | Giữ v1 rule |
| **Experience Model (Step 3A) [v2 NEW]** | **>8 EI/domain** | **>~500 dòng** (effective: selected concepts + rejected archive + matrices + reasoning) | **Không dùng FR count**. Archive vẫn tính vào 500 dòng (cognitive load). |
| Wireframes (Step 3C) | >5 High-priority WFs | >15 total WFs OR >~500 dòng | Giữ v1 rule |
| Functional Requirements (Step 4) | >5 High-priority FRs | >15 total FRs OR >~500 dòng | Giữ v1 rule |
| UX Flows (Step 5) | >5 High flows | >15 total flows OR >~500 dòng | Giữ v1 rule |
| **UI Design (Step 3G) [v2 NEW]** | **>8 WF designs/domain** | **>~500 dòng** | **Không split theo technical layer**. Nếu nhiều visual sub-feature độc lập thì split theo sub-feature. |
| Roadmap (Step 6) | >5 High-priority FRs | >15 total FRs OR >~500 dòng | Giữ v1 rule |

**Structure when triggered:**

```
[doc-set]/0N-[slug]/
├── 00-index.md              # mirror of flat file's §A + §G + scope + index
├── 01-[sub-feature-1].md    # FR-XXX to FR-YYY / Screen-1 to Screen-N / Spec-1 to Spec-N
├── 02-[sub-feature-2].md    # ...
└── ...
```

Rules:

- The flat `0N-[slug].md` is replaced by the folder.
- IDs stay globally unique across all sub-specs.
- Cross-cutting matrices (`_screen-uc-coverage.md`, `_fr-uc-traceability.md`, `_phase-summary.md`, `_dependency-graph.md`, **`_uc-ei-coverage.md`** [v2 NEW]) are updated to reflect the new structure.
- Sub-spec IDs must NOT renumber. `FR-012` stays `FR-012` regardless of file.
- **Experience Model archive format** (lightweight, ~5-8 dòng/concept rejected, ~8-12 dòng/concept selected): chỉ giữ `Core idea | Score | Reason rejected | Valuable insight | Revisit condition`. KHÔNG lưu visual/mockup chi tiết trong Experience (đó là UI territory).
- Sub-spec naming: `[FeatureGroup]-[SubFeature]` (e.g., `auth-login`, `auth-signup`).
- Always keep the parent domain's slug as the prefix to preserve 1:1 alignment across doc sets.
- Sub-spec IDs must NOT renumber. `FR-012` stays `FR-012` regardless of file.

### Sub-Spec Depth Limit

To prevent excessive folder fragmentation, depth is bounded:

- **Level 0** (root level): `0N-[slug].md` — flat per-domain file (default)
- **Level 1** (allowed): `0N-[slug]/00-index.md` + `0M-[sub].md` — sub-spec folder for a domain
- **Level 2** (allowed with explicit justification): `0N-[slug]/0M-[sub]/00-index.md` + `0P-[leaf].md`
- **Level 3+**: **forbidden**. If a leaf still exceeds thresholds, refactor domain boundaries upstream or merge back to parent.

**Path depth convention** (counts directory levels, not file):

```
[doc-set]/                                       ← depth 0
[doc-set]/0N-[slug]/                             ← depth 1
[doc-set]/0N-[slug]/0M-[sub]/                   ← depth 2 (allowed with justification)
[doc-set]/0N-[slug]/0M-[sub]/0P-[leaf]/         ← depth 3 (forbidden)
```

The Quality Check section at end of each per-domain skeleton template enforces the sub-spec-depth limit --project <dir>`) enforces this limit across all 5 doc sets. Exceeding depth 2 fails the gate with a fix suggestion: "Refactor domain boundaries or merge sub-spec back into parent."

**Justification for Level 2**: in `0N-[slug]/00-index.md`, document why Level 2 is needed (e.g., "Sub-feature has its own FR domain boundaries"). The validator warns (Major, not Critical) for Level 2 without justification.

---

## Authority by Concern (v2 NEW — replaces "Source-of-Truth Hierarchy")

Mỗi loại artifact owns một **concern** riêng biệt. Không có rank order giữa các concern — chúng là các dimension khác nhau của product truth. Conflict được resolve bằng **concern ownership**, không phải bằng position.

```
PRD
  owns: WHY / Business Truth

UC
  owns: User/Product Behavior Truth — WHAT must remain true

FR
  owns: System Behavior Contract — HOW the system responds to behavior

EI
  owns: Perceptual / Experience Hypothesis — attention, scan, mental model

WF
  owns: Structural Design Decision — composition, interaction, navigation

UX Flow
  owns: State + Transition Contract — loading, error, recovery, retry

UI
  owns: Visual Expression — typography, color, motion, surface

Roadmap
  owns: Implementation Ordering — phase grouping, dependencies
```

**Important**: Trong cùng một concern, có ownership rõ ràng (UC owns user behavior, không phải FR). Giữa các concern khác nhau, không có rank order — chỉ có reconciliation qua loop-back rules.

**Reconciliation rule (precedence khi conflict xảy ra):**

```
PRD / UC truth  >  creative hypothesis
```

Ngh�a là:
- Nếu EI/UI đề xuất thay đ�i product behavior → UC wins, refuse change.
- Nếu UI style đòi hỏi structural change → UC + EI + WF wins, UI loop back qua Wireframes Gate.
- Nếu FR conflict với UC → UC wins, FR phải re-derive (Layout Leakage Rule cũng enforce điều này).
- Nếu WF conflict với EI rationale → EI rationale wins, WF phải loop back qua Experience Gate.

**Important**: Mỗi artifact protects its own concern against override. EI rationale **bảo vệ perceptual thesis** chống lại visual/structural override. UC rationale **bảo vệ Product Truth** chống lại mọi creative override. FR rationale **bảo vệ behavioral contract** chống lại layout leakage.

**Không có rule "WF > FR" hoặc "FR > WF"**. Hai artifact này reconcile theo ownership (Layout Leakage Rule).

---

## Layout Leakage Rule (v2 NEW)

**Rule**: Functional Requirements phải **survive layout swap**. Nếu thay layout hoàn toàn mà FR không còn đúng → đó là presentation decision, không phải FR hợp lệ.

**Layout Leakage Test** (apply trước khi accept mọi FR, đặc biệt quan trọng trong v1→v2 migration):

> Nếu thay layout hoàn toàn, requirement này vẫn phải đúng không?

- **YES** → FR hợp lệ (behavioral/system invariant).
- **NO** → có thể là presentation decision, move về WF/UI territory.

**Ví dụ sai (layout leaked):**

```text
FR-021: Display styles in a 2-column grid.
```

→ Layout-bound. Thay Bento sang List, FR không còn đúng.

**Ví dụ đúng (layout-free):**

```text
FR-021: The system shall allow users to inspect all available styles.
FR-022: The system shall preserve exactly one current selection.
FR-023: The selected state shall remain identifiable before confirmation.
```

→ Layout-independent. Mọi layout đều phải thỏa 3 FR này.

**4-class classification** (dùng cho v1→v2 Layout Leakage Audit, batch per-domain):

| Class | Meaning | Action |
|---|---|---|
| **KEEP** | FR hợp lệ, layout-independent | Giữ nguyên trong FR |
| **SPLIT** | FR trộn behavior + presentation | Tách: phần behavior giữ ở FR, phần presentation move về WF/UI |
| **RECLASSIFY** | FR hoàn toàn là presentation decision | Move toàn bộ về WF/UI. Mark `MIGRATED_TO_PRESENTATION`. Không recycle ID. |
| **ESCALATE** | Có vẻ presentation nhưng có thể là product invariant | Cần UC/BR source. Không có source → escalate user/product decision. |

**Migration Pass criteria:**

```text
100% FR đã được classify
0 unresolved Critical
0 unresolved High
```

**Migration Instability Warning** (không auto-fail):

```text
>20% FR của domain cần SPLIT / RECLASSIFY / ESCALATE
```

→ Cảnh báo FR cũ bị solution-biased mạnh. Nếu phần lớn cần ESCALATE → reopen UC gate.

---

## Design-Discovered Requirement Protocol (v2 NEW)

Wireframe (Step 3C-3F) có thể phát hiện behavior mới không có trong UC/FR (vd so sánh đồng thời cần thiết để user hiểu difference).

**Protocol** — KHÔNG cho phép tự tạo FR:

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

---

## Loop-back Rules (v2 NEW)

Khi downstream doc phát hiện vấn đề ở upstream, dùng controlled loop-back thay vì silently sửa.

| Phát hiện ở | Loop về | Lý do |
|---|---|---|
| Step 3A Experience Model | không phát hiện gì | Designer Brain trước structural commitment |
| Step 3B Concept Sprint | Step 3A Experience Gate | Nếu concept mâu thuẫn EI hypothesis → EI sai, không sửa concept |
| Step 3C Wireframes | Step 3A Experience Gate + 3B Concept Gate | Nếu wireframe không thể realize EI hypothesis → EI sai; nếu mâu thuẫn selected direction → loop 3B |
| Step 4 FR | Step 2 UC | Nếu FR cần behavior mới → update UC trước (Design-Discovered Protocol) |
| Step 5 UX Flow | Step 4 FR hoặc Step 3F WF | Nếu state behavior thiếu → FR; nếu screen topology sai → WF |
| Step 3G UI Design | Step 3F Wireframes HOẶC Step 3A Experience | Nếu chỉ color/type/radius → không loop. Nếu structural composition → reopen WF Gate. Nếu perceptual thesis sai → reopen Experience Gate. |
| Step 3G UI Design | Step 2 UC | Nếu visual style phát hiện product behavior mới → update UC trước |

**Visual style KHÔNG được silently đổi structural decision.** Ví dụ:

```text
Glassmorphism cần negative space nhiều hơn
```

→ KHÔNG tự động cho phép thay layout. Nếu structure thực sự phải đ�i:

```text
UI → WF revision request
→ WF gate reopen
→ impacted downstream rerun
```

**v2.1 NEW — Loop-back từ Pencil Review:**

Khi Pencil review (`mode=review`) phát hiện vấn đề, loop-back theo ownership:

| Phát hiện trong Pencil Review | Loop về |
|---|---|
| First Glance thesis sai (visual reality không match EI perceptual hypothesis) | Experience Model — reopen EI allocation |
| Composition không realize EI (structural issue trong rendered artifact) | Wireframe — reopen UX Direction Gate |
| Behavior thiếu (user không thể complete core task theo rendered UI) | UC + FR — update UC, derive FR |
| State transition thiếu (required state undistinguishable) | UX Flow — add state coverage |
| Visual language yếu (VD chưa phù hợp với rendered reality) | UI Design — revise VD-XXX or rerun Visual Direction Contract |
| Chỉ visual polish (optical alignment, spacing, decoration) | Pencil — edit trực tiếp, không loop |

**Important**: Pencil renderer MUST raise loop-back request khi phát hiện issue upstream — không được silently modify.

---

## v1 → v2 Migration Rules (v2 NEW)

3 case cho project đang chạy dở trên v1 pipeline:

**Case A — v1 stopped after UC** (có PRD/Overview/UC, chưa có FR):

```text
preserve UC IDs
migrate state v1 → v2
continue → Experience Foundations (Step 3A)
```

**Case B — v1 stopped after FR** (có FR, chưa có WF):

```text
preserve FR IDs
migrate state v1 → v2
retrofit Experience Foundations (Step 3A)
run batch Layout Leakage Audit cho FR cũ:
  - classify KEEP/SPLIT/RECLASSIFY/ESCALATE per FR
  - generate `_layout-leakage-audit.md` report
  - user reviews batch (Approve / Modify / Pause) — không per-FR
  - nếu >20% cần SPLIT/RECLASSIFY → Migration Instability Warning
  - nếu phần lớn cần ESCALATE → reopen UC gate
continue → Wireframe Exploration (Step 3C)
```

**Case C — v1 có WF/Flow/Roadmap đã approve**:

```text
preserve all IDs (UC, FR, WF, Flow, Roadmap)
migrate state v1 → v2 (giữ legacy_design_system as audit evidence)
retrofit Experience Foundations (Step 3A):
  - existing WF = Legacy Direction (một trong các Direction có thể)
  - generate alternatives cho Core EI (≥3 directions bao gồm Legacy)
  - user chọn:
    - Keep Legacy (giữ WF cũ làm Direction đã chốt)
    - Revise (chọn Direction mới → rerun downstream chỉ khi impacted)
không renumber IDs
không recycle IDs
```

**State migration** (xem §state file):

```json
{
  "$schema_version": "project-docs-state-v2",
  "migration": {
    "from_schema": "project-docs-state-v1",
    "legacy_design_system": "<preset-name-or-null>"
  },
  "visual_direction": {
    "id": null,
    "strategy": null,
    "primary_preset": null,
    "secondary_preset": null,
    "secondary_scope": [],
    "confirmed_at": null
  }
}
```

Sau migration, không dùng field `design_system` (đã deprecate). Nếu user có v1 project với preset đã approve, Step 3G UI Blueprint hỏi user: "A. Adopt / B. Inspiration / C. Ignore and derive new direction". Không auto-confirm.

---

## Non-Negotiable Rules

1. **File safety**: Write only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`. Never outside.
2. **ID stability**: Once assigned, IDs stay. No renumbering, no recycling. EI-XXX và VD-XXX cũng tuân thủ rule này.
3. **No placeholders**: `TBD`, `TODO`, and blank sections fail the Quality Check.
4. **Traceability**: Every FR→UC, every WF→EI+UC, every UX Flow→WF+UC+EI+FR, every UI→VD. No orphans. Every EI phải có bidirectional mapping với UC (file `_uc-ei-coverage.md`).
5. **Boundary respect**: Own your domain. Reference across docs, do not duplicate.
6. **Approval gates**: User must approve each gate. No auto-advancing.
7. **Resume awareness**: Check existing files first. Never overwrite without confirmation.
8. **Completion summary**: After pipeline, list every file, ID count, and Quality Check result.
9. **Split format always**: From Step 2 onward, every doc set is master index + per-domain folder. Never produce a monolithic intermediate. `experience-model/` và `ui-design/` cũng follow rule này.
10. **Slug 1:1 alignment**: Per-domain files across `use-cases/`, `experience-model/`, `functional-requirements/`, `wireframes/`, `ux-flows/`, `ui-design/`, `roadmap/` share the same `{NN}-{slug}.md` filename. Mismatched slug fails the gate.

**v2 additions:**

11. **Use Case defines WHAT must remain true. It does NOT prescribe HOW the interface looks.** (Core principle từ §1 và §2 philosophy.) UC không được phép chứa screen composition, content zones, layout topology, WF-ID, hoặc visual style selection.
12. **No premature screen binding** — UC không cấp `WF-XXX`. Experience Model không cấp `WF-XXX`. Chỉ Wireframe skill (Step 3F) mới được cấp `WF-XXX`.
13. **No premature styling** — Use Case, Experience Model, Concept Sprint và Wireframe KHÔNG được chọn design token / preset (Glassmorphism/Bento/Aurora/...). Design System selection chỉ xảy ra ở Step 3G UI Blueprint, dưới dạng `adopt` / `blend` (max 2 visual axes) / `derive`.
14. **Layout Leakage Rule** — Functional Requirements phải **survive layout swap**. Nếu thay layout hoàn toàn mà FR không còn đúng → đó là presentation decision, không phải FR hợp lệ. Apply **Layout Leakage Test** trước khi accept mọi FR (đặc biệt quan trọng trong v1→v2 migration).
15. **Design-Discovered Requirement Protocol** — Nếu Wireframe phát hiện behavior mới không có trong UC/FR, **KHÔNG tự tạo FR**. Phải: WF → candidate → user review → update UC → derive FR. Đảm bảo Product Truth không bị silently mở rộng.
16. **EI Counter Hypothesis required** — Mọi EI đều phải có Counter Hypothesis (Core EI mandatory; Supporting EI mandatory nhưng có thể ngắn; Commodity EI cho phép `N/A + justification`). Counter Hypothesis phải đề xuất một alternative attention anchor thực sự khác, giải thích perceptual/task impact, và giải thích vì sao chosen hypothesis tốt hơn.
17. **Visual style does NOT change structural decision** — Nếu UI Design phát hiện visual style cần layout khác (vd Glassmorphism cần negative space nhiều hơn), KHÔNG tự động thay layout. Phải loop về Wireframe Gate.
18. **PR/UC truth wins over creative hypothesis** — Authority by Concern (xem §Authority by Concern): Mỗi artifact owns concern riêng, không có rank order giữa các concern. Reconciliation: PRD/UC truth > creative hypothesis. Mọi conflict resolve qua ownership (UC owns user behavior, EI owns perceptual, etc.).

**v2.1 additions:**

19. **UI Design Blueprint is a specification, not visual proof** — `UI_Design.md` is executable design specification (input cho Pencil MCP), không phải final rendered interface. Visual fidelity chỉ được claim sau khi Pencil rendering + Review Gate pass.
20. **Pencil naming obeys contract** — Mọi Pencil frame / component / state / variant phải dùng canonical naming pattern theo §Pencil Naming Convention. Pencil KHÔNG allocate EI/WF/VD IDs (đó là workflow responsibility).
21. **Pencil renderer does NOT call `mode=ui`** — Chỉ gọi `mode=review` sau khi render. Gọi `mode=ui` sẽ re-decide design → drift từ approved spec.
22. **Pencil loop-back is mandatory** — Khi Pencil review phát hiện issue upstream, MUST raise loop-back request theo §Loop-back Rules. Không silently modify.
