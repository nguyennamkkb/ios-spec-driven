---
name: project-docs-contract
description: Govern the project documentation workflow contract: document sequence (PRD through UX Flows plus Roadmap), ID schemes, cross-reference rules, boundary ownership, scaling guidance, Checklist cascading, and resume protocol. Use when orchestrating or validating the project docs pipeline.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Project Docs Flow Contract

## Purpose

Govern the full project documentation pipeline. Every doc has a defined place, ownership boundary, and traceability chain. No duplication, no gaps, no orphan requirements.

---

## Document Sequence

Documents must be produced in this order. Each step depends on its predecessor.

**8-stage chain:**

```
Step 1:  PRD.md                                  (market, problem, competitors, goals;
                                                 Overview.md + Product Truth §5 for medium/large)
         [Overview.md skip nếu size=small, với user confirm]
Step 2:  Overview.md                             (standalone; produced by project-docs-prd)
Step 3:  Design Direction (concept collection + stage 3 UI direction + approval)
        Concept collection: Design_Direction.md §§1–3 (directions + Identity + rejected archive, user choice, no scoring)
        UI direction: Design_Direction.md §§4–5  (UI direction + VD annex)
        Approval: user Approve amounts to design validation (approved UI direction + VD annex, no renders)
Step 4:  Feature_Screen.md                       (master index ≤200 dòng — an index, not a container)
        + feature-screens/FS-NNN-[slug].md       (one file per screen; `FS-XXX`)
Step 5:  Wireframes.md                       (master index ≤200 dòng)
            + wireframes/0N-[slug].md           (slug 1:1 với functional-requirements/)
            + wireframes/_common-components.md
            + wireframes/_app-wide-patterns.md
        5A-5D: Divergent concepts + Functional Prototype Sprint + UX Direction Gate + WF allocation
Step 6:  Functional_Requirements.md              (master index ≤200 dòng)
        + functional-requirements/0N-[slug].md  (slug 1:1 với wireframes/)
        + functional-requirements/_nfr-catalog.md
        + functional-requirements/_fr-uc-traceability.md
Step 7:  UX_Flows.md                             (master index ≤200 dòng)
        + ux-flows/0N-[slug].md                 (slug 1:1 với wireframes/)
        + ux-flows/_ux-flows-skeleton.md
        + ux-flows/_cross-cutting-flows.md
        + ux-flows/_app-wide-patterns.md
Step 8:  Project_Implementation_Roadmap.md       (master index ≤200 dòng)
        + roadmap/0N-[slug].md                  (slug 1:1 với ux-flows/)
        + roadmap/_roadmap-skeleton.md
        + roadmap/_dependency-graph.md
        + roadmap/_phase-summary.md
```

**Key chain notes (8 stages):**
- **Step 3 is design-direction only** — concept collection + stage 3 UI direction + approval; wireframe content lives at stage 5.
- **Concept collection** — ≥3 product-level concept directions (nav model + mental model + metaphor), anti-default-pattern checklist, Identity Statement ("chất riêng"), completeness checklist (no scoring), user chọn hướng (`concept_direction`).
- **UI direction chạy TRƯỚC function** — UI direction đọc PRD truth + DD §§1–3; FR (stage 6) và UX Flows (stage 7) kế thừa design đã approved (UI-direction approval) làm bằng chứng.
- **Slug 1:1 alignment**: from Step 2 onward, all **per-domain** files across `wireframes/`, `functional-requirements/`, `ux-flows/`, `roadmap/` share the same `{NN}-{slug}.md` filename. `feature-screens/` is **per screen** (`FS-NNN-[slug].md`) and is deliberately not part of this alignment — Stage 4 is per-screen, Stages 5–8 are per-domain, and the bridge is the PRD feature group named in each FS §1. Truth lives in `PRD.md §5 Product Truth`; reaction vocabulary lives in `doc-templates/_actions-catalog.md`.
- **Step 4 is a master index + one file per screen** — `Feature_Screen.md` lists the `FS-XXX` rows and nothing else; the screens themselves live in `feature-screens/FS-NNN-[slug].md`. A single `Feature_Screen.md` holding all the screens inline is a monolithic document: no downstream stage can address one screen, and the machine gate refuses it.

Rules:

- PRD-first always. Skip PRD only with explicit user confirmation.
- Skip Overview.md only when `size=small` AND user confirms.
- Never skip concept collection — it is the anti-boxing + identity mechanism (incomplete collection rejects reskins).
- Never skip stage 3 UI direction when visual expression matters — it allocates `VD-XXX` and produces the visual direction contract in `Design_Direction.md` §5.
- Roadmap (Step 8) depends on all prior docs being complete and reviewed, including the UI-direction approval.
- **Naming: `Step N` / `Stage N` means pipeline stage only (1–8).** Per-doc skills label their internal procedures `PN` (`project-docs-fr` P0–P8, `project-docs-flows` P1–P8, `project-docs-roadmap` P1–P9, `project-docs-feature-screens` P0–P5, `project-docs-wireframes` P0–P10, `project-docs-design-direction` P1–P8, `project-docs-prd` Phase 4.1–4.4). A `P9` inside the wireframes/roadmap skill is skill-internal — never pipeline Step 9.

---

## ID Schemes

Every artifact gets a stable, typed ID. Format: `TYPE-NNN` with optional sub-IDs using `.Y` notation.

**EI- (Experience Intent) is a real allocated ID, produced at Stage 3.** It is the perceptual-rationale bridge from Product Truth to visual realization (`UC- → EI- → WF- → VD-`); it is not a screen — one EI may become one screen, several screens, a sheet, an inline interaction, or no screen at all. Allocated by `project-docs-design-direction` in `Design_Direction.md` §2 EI Annex, frozen after allocation, never renumbered. Stage 4 (Feature Screen) cites the `EI-XXX` it serves in its §1 trace; Stage 5 (Wireframe) cites `Source EI`. **No stage other than Stage 3 allocates `EI-XXX`.**

| Prefix | Artifact | Example | Allocated at |
|--------|----------|---------|--------------|
| UC- | Use Case | UC-003 | PRD §5 Product Truth |
| **GF-** | **Goal Flow** | **GF-003** | **PRD §5 Product Truth (layout-agnostic, UC-only references)** |
| **EI-** | **Experience Intent** | **EI-007** | **Stage 3 `project-docs-design-direction` — `Design_Direction.md` §2 EI Annex (screen-agnostic; not a stage artifact)** |
| **FS-** | **Feature Screen** | **FS-005** | **Stage 4 `project-docs-feature-screens` — `feature-screens/FS-NNN-[slug].md`, numbered in PRD §8 inventory order** |
| F- | Function | F-007 | Step 4 `project-docs-feature-screens` — `feature-screens/_function-map.md`, frozen after |
| WF- | Wireframe Screen | WF-013 | Step 5 Wireframes (post UX Direction Gate) |
| FR- | Functional Requirement | FR-031 | Step 6 Functional Requirements |
| NFR- | Non-Functional Requirement | NFR-002 | Step 6 Functional Requirements |
| AC- | Acceptance Criterion | AC-003.1 | PRD §5 Product Truth (carried forward) |
| AF- | Alternative Flow | AF-001.1 | PRD §5 Product Truth |
| **TF-** | **Detailed Interaction Flow** | **TF-009** | **Step 7 UX Flows ONLY (screen-aware, state-aware, event-aware)** |
| **SF-** | **Interaction Sub-Flow** | **SF-002.1** | **Step 7 UX Flows ONLY** |
| BR- | Business Rule | BR-004.1 | PRD §5 Product Truth |
| ERR- | Error Scenario | ERR-005.2 | Step 6 / 7 |
| VR- | Validation Rule | VR-003.1 | Step 6 |
| VD- | Visual Direction | VD-001 | **Stage 3 UI direction** |

**ID prefixes:** `EI-` (Experience Intent) and `VD-` (Visual Direction).

**ID relationship chain:**

```
UC-012
  ↓
EI-007                    ← Experience Intent (1 hoặc nhiều, hoặc không — screen-agnostic)
  ↓
FS-005  (feature-screens/) ← Feature Screen (cấp ở bước 4, theo thứ tự PRD §8)
  ↓
WF-013 / WF-014           ← Wireframe Screen (cấp ở Step 5, back-fill vào FS §1)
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
- **EI-XXX frozen + VD-XXX cũng tuân thủ stability rule.** Frozen EI IDs KHÔNG recycle. New `EI-XXX` is allocated ONLY at Stage 3 (`project-docs-design-direction`) — never retro-allocated by Stage 4/5/6; a downstream stage that needs a new perceptual rationale raises a loop-back to Stage 3 instead of minting an ID.
- Sub-IDs (`.Y`) extend a parent. `AC-003.1` is the first criterion of `UC-003`. (AC extends UC, not FR — UC skill assigns AC IDs at UC creation time; FR carries them forward verbatim.)
- Cross-references always use the full ID, never plain text descriptions.
- **No premature ID allocation:** PRD không cấp WF-XXX. Chỉ Wireframe skill mới cấp WF-XXX (stage 5).
- **`FS-NNN` is numbered in PRD §8 inventory order** — `FS-001` is screen #1 of §8. A screen §8 lists but Stage 4 defers is recorded as `deferred` in `Feature_Screen.md`; a screen Stage 4 adds that §8 does not list is a §8 gap — fix §8 first. This is the only thing that keeps the two lists synchronised, and it is checkable.
- **Cardinality (the bridge rules).** One UC → 1..n FS · one FS → 1..n UC · **every FS cites ≥1 EI** · one EI → 1..n FS **only where its thesis genuinely recurs** · FS ↔ WF is ~1:1, and a merge or split between Stage 4 and Stage 5 is recorded, never silent.
- **An FS names its PRD feature group** in §1. Stage 4 is per-screen (`FS-NNN-[slug].md`) while Stages 5–8 are per-domain (`0N-[slug].md`), so the two never align by filename — the feature group is how Stage 6 knows which per-domain file a screen's FRs land in.
- **An EI thesis must be screen-agnostic** — a perceptual rule, not a description of one screen. `The primary daily action dominates its surface` recurs and may be cited by several screens; `…dominates Home` names one screen, so it is that screen's EI and must not be cited elsewhere. A run cited a Home-specific EI on 11 screens and made the whole column decorative.
- **F-XXX is minted only at Step 4 (`project-docs-feature-screens` P0)** in `feature-screens/_function-map.md`, frozen after. No later stage mints, renumbers, or recycles F-IDs.
- **Every FS §5 action cites exactly one F-XXX** from the function map (the Function column). An action without its function cite is unmapped work.
- **Every F-XXX maps to ≥1 screen** — a function no screen claims (empty Screen column) is an orphan and fails the handoff gate.
- **FRs derived from an FS action carry its F-ID forward** into the FR record, so the roadmap and the ID matrix can trace behavior back to the function. (Recorded for roadmap/matrix use; the FR template itself is unchanged.)

### GF- vs TF- ownership

Clean separation between Goal Flow (UC-level) and Detailed Interaction Flow (UX Flow-level):

**GF-XXX (Goal Flow)** — recorded in **PRD §5 Product Truth**:
- User goal sequence (Entry → understand → inspect → choose → verify → confirm → success)
- **Layout-agnostic** (no UI composition implied)
- **Screen-agnostic** (no WF-XXX reference)
- **Component-agnostic** (no specific button/card/sheet implied)
- Each step should be expressible in many different UI compositions
- References only UC-XXX

**TF-XXX (Detailed Interaction Flow)** — allocated at **Step 7 UX Flows ONLY**:
- Screen-aware (references WF-XXX)
- State-aware (loading, error, recovery, interruption, cancel, back, retry, permission, offline)
- Event-aware (user actions, system reactions, transitions)
- References WF + UC + EI + FR

## ID Linkage Matrix

> Machine-checkable ID linkage for the roadmap stage. The vocabulary, ownership, and banned edges below are normative; `roadmap/_id-matrix.md` is the per-project instance.

### Vocabulary (closed set)

| Rel | From → To | Minted at |
|-----|-----------|-----------|
| `groups` | GF → UC | PRD §5 Product Truth |
| `groups` | Phase → Spec | Roadmap (`_dependency-graph.md` Phase Structure) |
| `derives` | UC → FR | Stage 6 Functional Requirements |
| `inspires` | UC → EI | Stage 3 `project-docs-design-direction` (EI Annex) |
| `serves` | FS → EI | Stage 4 Feature Screen (§1 trace) |
| `realizes` | WF → EI | Stage 5 Wireframes (Source EI) |
| `traces` | WF → UC | Stage 5 Wireframes |
| `covers` | Spec → FR / UC / WF | Roadmap per-domain §B + §C (`Covers` field) |
| `covers` | File → FR | Roadmap per-domain §C (`Covers` field) |
| `visits` | Flow → WF | Stage 7 UX Flows |
| `depends-on` | Spec → Spec | Roadmap (`_dependency-graph.md` + per-domain §F) |
| `lands-in` | Spec → Phase | Roadmap per-domain §E |
| `constrained-by` | Spec → NFR | Roadmap (cites FR `_nfr-catalog.md`) |

### Edge ownership per stage

| Stage | Mints |
|-------|-------|
| PRD (Product Truth) | `groups` (GF → UC) |
| Stage 3 Design Direction | `inspires` (UC → EI); allocates `EI-XXX`, `VD-XXX` |
| Stage 4 Feature Screen | `serves` (FS → EI); allocates `FS-XXX` |
| Stage 5 Wireframes | `realizes` (WF → EI), `traces` (WF → UC); allocates `WF-XXX` |
| Stage 6 Functional Requirements | `derives` (UC → FR); `constrained-by` source (`NFR-XXX` catalog); cites WF as design evidence (`traces`/`covers`) |
| Stage 7 UX Flows | `visits` (Flow → WF); allocates `Flow-XXX` |
| Stage 8 Roadmap | `covers` (Spec → FR/UC/WF, file → FR), `depends-on` (Spec → Spec), `lands-in` (Spec → Phase), `groups` (Phase → Spec) |

Rules:

- **Canonical detailed-flow ID is `Flow-XXX`.** `TF-/SF-XXX` are deprecated aliases and MUST NOT be minted in new docs.
- **`blocks` is DERIVED, never stored.** It is the inverse of `depends-on`, computed by the validator — never write a `blocks` edge in `_id-matrix.md`.
- **Banned edges (validator rejects):** `WF → FR` direct and `FR --derives--> WF` (behavior source is PRD/FS, never layout); PRD mints `WF-XXX`; any stage but Stage 3 mints `EI-`/`VD-XXX`. `FR --traces/covers--> WF` (design evidence) is allowed.

---

## Cross-Reference Rules

Documents must link forward and backward to maintain traceability.

**Chain:** UC ↔ EI → WF ↔ UX Flow ↔ UI; FR runs parallel to design evidence (FR ↔ UC ↔ EI ↔ WF).

| Source | Must Reference | Example |
|--------|---------------|---------|
| UC- entries | EI- intents | `UC-012` involves `EI-007` |
| UC- entries | Primary EI | `UC-012` primary intent `EI-007` |
| EI- entries | Source UC- list | `EI-007` from `UC-003, UC-004` |
| EI- entries | VD- direction | `EI-007` realized under `VD-001` |
| WF- screens | EI- intent | `WF-013` serves `EI-007` |
| WF- screens | UC- requirements | `WF-013` covers `UC-003, UC-004` |
| WF- screens | FR- requirements (FR at Stage 6 cites back WF as design evidence) | `WF-013` is cited by `FR-031` |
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

- **Every UC maps to ≥1 EI** (EI = perceptual-rationale label, nếu UX-relevant) HOẶC mark `N/A-EXPERIENCE` với justification (vd background sync, internal telemetry).
- **Every EI maps to ≥1 UC** (no orphan EI-label).
- **Bidirectional mapping:** nếu `FS-XXX` trace `UC-XXX` (PRD §5) thì wireframe stage (Step 5) back-fill `WF-XXX` vào FS §1 — two-phase trace, links work both ways after phase 2.
- Every FR (Stage 6) must trace to at least one FS (FR is **behavioral**, derives from FS functions + PRD truth + business constraints, NOT from layout).
- Every FR may cite relevant WF as design evidence (`traces`/`covers`) — STRONGLY RECOMMENDED but not blocking if absent. FR never **derives** from WF.
- Every WF must trace to at least one FS (back-filled) carrying UC truth from PRD §5 (the screen+function set that justifies its existence).
- Every UX Flow must reference the WF screens it traverses + FS states + relevant FRs (for state behavior).
- Every Task Flow in UX Flow §D references WF + FS + FR + PRD truth (Goal Flow, layout-agnostic).
- Every FS records a Counter Hypothesis for Core screens (Supporting mandatory nhưng có thể ngắn; Commodity cho phép `N/A + justification`).
- Orphan IDs (no incoming or outgoing references) fail the Checklist.

---

## Boundary Contract

Each document owns a domain. Downstream docs refine, never duplicate.

In split format, each row below applies per-domain file where applicable.

**8-stage chain:**

| Document | Owns | Does Not Own |
|----------|------|--------------|
| PRD | Market analysis, competitor depth, business goals, success metrics, **Overview.md (medium/large) + Product Truth §5 (feature groups, GF flows, AC traceability)** | Implementation details, UX layout |
| Wireframes (master + per-domain) | **WF-ID allocation** (chỉ tại stage 5, sau Concept Sprint + UI direction) |
| FR (master + per-domain) | Feature specs, acceptance criteria, business rules, constraints, NFR mapping, **Layout Leakage Audit** classification (KEEP/SPLIT/RECLASSIFY/ESCALATE) | **Screen layouts**, **navigation flows**, **layout-derived requirements** (Layout Leakage Rule), **design system mapping** (UI territory) |
| UX Flows (master + per-domain) | **Detailed Interaction Flow** (loading/error/recovery/interruption/cancel/back/retry/permission/offline), navigation paths, state transitions, **multi-domain journeys** (cross-cutting), **app-wide patterns** (error/loading/offline — cross-cutting) | Screen content details (reference WF), behavioral spec (FR territory) |
| **Design Direction (visual direction contract)** | **VD-ID allocation**, **the 12-section visual direction contract** (typography, color, spacing, shape, surface, imagery, iconography, motion, component states, a11y, adaptive, **First Glance Preservation**), **design token mapping** (Adopt/Blend/Derive strategy), **component registry + state matrix**, **UI validation** (VD-annex checklist: Perceptual Fidelity, Product/Behavior, A11y, ...) | **WF/FR allocation** (upstream territory), **silent modification of Product Truth**, **silent change of WF structure**, **turning visual style into new business behavior** |
| Roadmap (master + per-domain) | Phase grouping, milestone deadlines, priority ordering, **animation risk**, **custom interaction risk**, **design-system implementation risk**, **accessibility complexity**, **dependency graph** (cross-cutting), **phase summary** (cross-cutting) | New requirements, new analysis, visual/UX design |

Cross-cutting files are read-only references shared by all per-domain files. They document app-wide concerns that don't fit a single domain (typography, common components, error patterns, dependency graph, EI coverage matrix).

When a document needs content from another domain, reference the owning document's file path + ID rather than restating the content.

**Example reference (cross-doc):**
- `PRD.md §5 UC-007` (UC source — product truth)
- `wireframes/01-auth-account.md §B WF-005` (screen for that UC)
- `functional-requirements/01-auth-account.md §B FR-012` (FR satisfying that UC)
- `ux-flows/01-auth-account.md §B Flow-Login` (Interaction Flow using that screen)
- `Design_Direction.md §5` VD annex (Visual Direction applied to that surface)
- `roadmap/01-auth-account.md §B Spec-Auth-Login` (spec implementing that flow)

---

## Scaling Guidance

Scale document depth to project size. Over-documenting small projects wastes time. Under-documenting large ones creates risk.

### Small (fewer than 5 features)

- Feature groups (PRD §5): 10-18 | FRs: 12-25 | Screens: ≥12 (incl. modals/overlays) | Per-Screen Nav Flows: 3-5 | Phases: 1-2

### Medium (5-10 features)

- Feature groups (PRD §5): 20-35 | FRs: 50-100 | Screens: ≥25 (incl. modals/overlays) | Per-Screen Nav Flows: 6-10 | Phases: 2-4

### Large (10+ features)

- Feature groups (PRD §5): 35+ | FRs: 100+ | Screens: ≥40 (incl. modals/overlays) | Per-Screen Nav Flows: 10+ | Phases: 4+

Adjust by domain complexity, not just feature count. A 3-feature fintech app needs more rigor than a 10-feature TODO list.

> **Flows metric scope:** The "Per-Screen Nav Flows" count above is the **target** for detailed screen-to-screen navigation flows (per-template §3). The `project-docs-flows` skill additionally defines a "High-Level Journeys" count (2-3 / 3-5 / 5+ for Small/Medium/Large) — these are separate metrics, not duplicates.

> **Scope note:** These counts are **targets** for production-quality specs. Each value is typically 2-3× the minimum viable floor defined in the corresponding per-doc skill (e.g., FR count floors in `project-docs-fr`). When a project is on a tight schedule, treat the per-doc skill counts as the working target and document the rationale for deviating from the contract targets.

---

## Checklist Cascading

Each document must complete its Checklist (the `## Checklist` section at end of its template) before the next document starts. Checks cascade: unchecked **[REQUIRED]** items hold all steps after N until the user resolves them.

Status format for each document:

```
CHECKLIST: [DocumentName]
STATUS: Complete | Incomplete
CHECKS:
  - [x] IDs present and sequential
  - [x] Cross-references valid
  - [x] No orphan IDs
  - [x] Boundary rules respected
  - [x] No unresolved placeholders
  - [ ] [document-specific checks]

DEFERRED (if Incomplete):
  - Question 1: description
```

Rules:

- An incomplete Checklist means revisions, not progression.
- User must explicitly approve each Checklist before proceeding.
- If a downstream doc reveals an upstream gap, fix the upstream doc first, then regenerate downstream.
- Checks are defined in the `## Checklist` section at end of each template file. Do not duplicate them here.

---

## Resume Protocol

When resuming a partially completed pipeline:

1. Scan `specs/[project-name]/` for existing files.
2. For each existing file, re-run the `## Checklist` section at end of its template.
3. If a file passes validation, skip its creation step.
4. If a file fails validation, flag it for revision and re-enter that step.
5. Never overwrite a passing file without user confirmation.
6. Continue from the first incomplete step.

---

## Local Labels Convention (doc-artifacts — no renders, no manifest)

Concept labels and prototype state labels use canonical naming derived from Workflow IDs. This convention is the **single source of truth** for doc-artifact traceability.

**Rules:**
- All labels obey project ID boundaries (WF-XXX, VD-XXX, FS-XXX).
- No actor allocates WF-XXX / VD-XXX / FS-XXX outside its owning skill (these are workflow responsibilities).
- No actor renames existing IDs (workflow IDs are stable forever).
- Naming is hierarchical, slash-separated, case-sensitive.

### Canonical naming patterns

| Artifact | Pattern | Example |
|---|---|---|
| **Concept label** (pre-selection) | `FS-XXX / Concept-A / lowfi` | `FS-001 / Concept-A / lowfi` |
| **Concept label** (pre-selection) | `FS-XXX / Concept-B / lowfi` | `FS-001 / Concept-B / lowfi` |
| **Concept label** (pre-selection) | `FS-XXX / Concept-C / lowfi` | `FS-001 / Concept-C / lowfi` |
| **Functional Prototype state** | `FS-XXX / Prototype-A / P0` | `FS-001 / Prototype-A / P0` |
| **Functional Prototype state** | `FS-XXX / Prototype-B / P1` | `FS-001 / Prototype-B / P1` |
| **Approved Wireframe** | `WF-XXX / Screen Name` | `WF-013 / Style Selection` |
| **State** | `WF-XXX / state-name` | `WF-013 / default`, `WF-013 / selected`, `WF-013 / loading`, `WF-013 / error` |
| **Adaptive variant** | `WF-XXX / variant-name` | `WF-013 / compact`, `WF-013 / tablet`, `WF-013 / landscape` |
| **Component** | `COMP / Name` | `COMP / PrimaryButton`, `COMP / StyleOption`, `COMP / ResultPreview`, `COMP / InlineError` |
| **Visual Direction record** | `VD-XXX / Mood Name` | `VD-001 / Calm Editorial` |

### No new ID prefix

Low-Fi concepts and Functional Prototype states use **local labels** (`Concept-A/B/C`, `Prototype-A/B`, `P0/P1/...`) within the scope of an EI. Do NOT create new ID prefixes like `LF-XXX`, `PT-XXX`, `PROTO-XXX`, `FP-XXX`, or `WC-XXX` — this prevents ID explosion and preserves EI ownership.

### Traceability chain (end-to-end)

```
UC-012 (Use Case, PRD §5 Product Truth)
  ↓
WF-013 (Wireframe, Step 5 — allocated AFTER UX Direction Gate)
  ↓
VD-001 (Visual Direction, stage 3 UI direction — recorded in Design_Direction §5 VD annex)
  ↓
SwiftUI implementation: StyleSelectionView.swift
```

This chain is preserved end-to-end through doc-artifact labels.

---

## Step 3 Evidence Rules (doc-artifacts — no render handoffs)

There is no render pipeline. Step 3 collection is satisfied by doc-artifacts plus checklists, with no pause/resume:

- Concept collection persists product-level concept directions in `Design_Direction.md` §§1–3. Collection checklist verifies directions; the user selects (`concept_direction`).
- Low-Fi substance checklist (wireframes skill) runs on the doc concepts in `wireframes/0N-[slug].md §B`.
- After the Low-Fi check, prototype candidates are selected, persisting Function Visibility Matrix + state sequences in §D. Functional Prototype substance checklist (wireframes skill) runs on the doc sequences. Only after the prototype check, stress tests, comparison, and the existing UX Direction Gate may the winner receive `WF-XXX`.
- Stage 3 UI direction records the chosen direction in `Design_Direction.md` §4 (+ VD annex §5) after VD-annex checklist + explicit user approval. FR (Step 6) records only after UI-direction approval.
- Review findings flow back via loop-back rules (see §Loop-back Rules).

### Responsibilities

**`mobile-ui-master`** owns:
- Design reasoning
- Perceptual reasoning
- UI specification reasoning
- Design critique

If review (`mode=review`) detects upstream issues → raise loop-back request (see §Loop-back Rules).

---

## Template References

Each document uses a template from the `doc-templates/` directory.

```
{{IDE_CONFIG_DIR}}doc-templates/
  PRD.md                                          # incl. Product Truth §5 + Overview.md
  _actions-catalog.md                              # reaction citations (UC/FR/Flow/WF cite §X.Y)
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
    _layout-leakage-audit.md                      # live batch-audit tool
    0N-[slug].md
  UX_Flows.md                                     # master index
  ux-flows/                                       # per-domain flow files
    _ux-flows-skeleton.md
    _cross-cutting-flows.md
    _app-wide-patterns.md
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

**Triggers by doc-set** (không uniform nữa — mỗi doc-set có metric riêng):

| Doc-set | Trigger 1 | Trigger 2 | Notes |
|---|---|---|---|
| Wireframes (stage 5) | >5 High-priority WFs | >15 total WFs OR >~500 dòng | Không đổi |
| Functional Requirements (stage 6) | >5 High-priority FRs | >15 total FRs OR >~500 dòng | Không đổi |
| UX Flows (stage 7) | >5 High flows | >15 total flows OR >~500 dòng | Không đổi |
| **UI Direction (stage 3)** | **>8 WF designs/domain** | **>~500 dòng** | **Không split theo technical layer**. Nếu nhiều visual sub-feature độc lập thì split theo sub-feature. |
| Roadmap (stage 8) | >5 High-priority FRs | >15 total FRs OR >~500 dòng | Không đổi |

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
- Cross-cutting matrices (`_fr-uc-traceability.md`, `_phase-summary.md`, `_dependency-graph.md`) are updated to reflect the new structure.
- Sub-spec IDs must NOT renumber. `FR-012` stays `FR-012` regardless of file.
- **Rejected-directions archive format** (lightweight, ~5-8 dòng/concept rejected, ~8-12 dòng/concept selected): chỉ giữ `Core idea | Reason rejected | Valuable insight | Revisit condition`. KHÔNG lưu visual/mockup chi tiết trong archive (đó là UI territory).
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

The Checklist section at end of each per-domain skeleton template enforces the sub-spec-depth limit --project <dir>`) enforces this limit across all 5 doc sets. Exceeding depth 2 fails the Checklist with a fix suggestion: "Refactor domain boundaries or merge sub-spec back into parent."

**Justification for Level 2**: in `0N-[slug]/00-index.md`, document why Level 2 is needed (e.g., "Sub-feature has its own FR domain boundaries"). The validator warns (Major, not Critical) for Level 2 without justification.

---

## Authority by Concern

Mỗi loại artifact owns một **concern** riêng biệt. Không có rank order giữa các concern — chúng là các dimension khác nhau của product truth. Conflict được resolve bằng **concern ownership**, không phải bằng position.

```
PRD
  owns: WHY / Business Truth + Product Truth §5 (feature groups, GF flows, ACs) + §7 platform/architecture incl. the navigation model

Overview
  owns: Vision / Architecture / Stack summary (medium/large)

Design Direction
  owns: Concept + UI direction + perceptual contracts (First Glance / Counter Hypothesis) + VD annex

FS
  owns: Screen Build Contract — sections, fields, actions, states, error cover per screen

FR
  owns: System Behavior Contract — HOW the system responds to behavior

WF
  owns: Structural Design Decision — composition, interaction, navigation

UX Flow
  owns: State + Transition Contract — loading, error, recovery, retry

UI
  owns: Visual Expression — typography, color, motion, surface

Roadmap
  owns: Implementation Ordering — phase grouping, dependencies
```

**Important**: Trong cùng một concern, có ownership rõ ràng (PRD §5 owns user behavior, không phải FR). Giữa các concern khác nhau, không có rank order — chỉ có reconciliation qua loop-back rules.

**Reconciliation rule (precedence khi conflict xảy ra):**

```
PRD §5 truth   >  creative hypothesis
PRD §7 model   >  creative hypothesis
```

Nghĩa là:
- Nếu DD/UI đề xuất thay đổi product behavior → PRD wins, refuse change.
- Nếu Step 3 (anti-default-pattern checklist) từ chối mô hình điều hướng mà PRD §7.2 đã chốt → PRD §7.2 giữ nguyên; Stage 3 ghi một `PDR-` và DỪNG, không ghi đè âm thầm. Kèm ràng buộc ngược: PRD §7.2 phải chốt **một** mô hình cụ thể — không để ngỏ phương án cho tầng sau tự chọn.
- Nếu UI style đòi hỏi structural change → PRD + DD + WF wins, UI loop back qua Wireframes Gate.
- Nếu FR conflict với PRD §5 → PRD wins, FR phải re-derive (Layout Leakage Rule cũng enforce điều này).
- Nếu WF conflict với DD rationale → DD rationale wins, WF phải loop back qua UX Direction Gate.

**Important**: Mỗi artifact protects its own concern against override. EI rationale **bảo vệ perceptual thesis** chống lại visual/structural override. UC rationale **bảo vệ Product Truth** chống lại mọi creative override. FR rationale **bảo vệ behavioral contract** chống lại layout leakage.

**Không có rule "WF > FR" hoặc "FR > WF"**. Hai artifact này reconcile theo ownership (Layout Leakage Rule).

---

## Layout Leakage Rule

**Rule**: Functional Requirements phải **survive layout swap**. Nếu thay layout hoàn toàn mà FR không còn đúng → đó là presentation decision, không phải FR hợp lệ.

**Layout Leakage Test** (apply trước khi accept mọi FR):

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

**4-class classification** (batch per-domain):

| Class | Meaning | Action |
|---|---|---|
| **KEEP** | FR hợp lệ, layout-independent | Giữ nguyên trong FR |
| **SPLIT** | FR trộn behavior + presentation | Tách: phần behavior giữ ở FR, phần presentation move về WF/UI |
| **RECLASSIFY** | FR hoàn toàn là presentation decision | Move toàn bộ về WF/UI. Mark `RECLASSIFIED_TO_PRESENTATION`. Không recycle ID. |
| **ESCALATE** | Có vẻ presentation nhưng có thể là product invariant | Cần UC/BR source. Không có source → escalate user/product decision. |

**Audit pass criteria:**

```text
100% FR đã được classify
0 unresolved Critical
0 unresolved High
```

**Instability Warning** (không auto-fail):

```text
>20% FR của domain cần SPLIT / RECLASSIFY / ESCALATE
```

→ Cảnh báo FR bị solution-biased mạnh. Nếu phần lớn cần ESCALATE → reopen UC gate.

---

## Design-Discovered Requirement Protocol

Wireframe (stage 5) có thể phát hiện behavior mới không có trong UC/FR (vd so sánh đồng thời cần thiết để user hiểu difference).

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

## Loop-back Rules

Khi downstream doc phát hiện vấn đề ở upstream, dùng controlled loop-back thay vì silently sửa.

| Phát hiện ở | Loop về | Lý do |
|---|---|---|
| Concept collection | — (fix EI rationale in place) | Nếu concept mâu thuẫn EI hypothesis → EI sai: sửa EI rationale, không sửa concept |
| Wireframes (stage 5) | Concept collection | Nếu wireframe không thể realize EI hypothesis → EI sai: sửa EI rationale; nếu mâu thuẫn selected direction → quay lại concept collection |
| Step 6 FR | PRD §5 Product Truth | Nếu FR cần behavior mới → update PRD §5 trước (Design-Discovered Protocol) |
| Step 7 UX Flow | Step 6 FR hoặc Step 5 WF | Nếu state behavior thiếu → FR; nếu screen topology sai → WF |
| Stage 3 UI direction | Step 5 Wireframes | Nếu chỉ color/type/radius → không loop. Nếu structural composition → reopen WF Gate. Nếu perceptual thesis sai → reopen Concept Gate. |
| Stage 3 UI direction | PRD §5 Product Truth | Nếu visual style phát hiện product behavior mới → update PRD §5 trước |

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

**Design validation loop-back (from `mode=review` findings):**

Khi review (`mode=review`) trên doc-artifacts phát hiện vấn đề, loop-back theo ownership:

| Phát hiện trong Review | Loop về |
|---|---|
| First Glance thesis sai (doc concept không match EI perceptual hypothesis) | Design_Direction — reopen direction |
| Composition không realize EI (structural issue trong doc-artifact) | Wireframe — reopen UX Direction Gate |
| Behavior thiếu (user không thể complete core task theo doc spec) | UC + FR — update UC, derive FR |
| State transition thiếu (required state undistinguishable) | UX Flow — add state coverage |
| Visual language yếu (VD chưa phù hợp) | revise `VD-XXX` or revise `Design_Direction.md` §5 |
| Chỉ polish văn bản (wording, spacing văn bản, decoration) | Edit trực tiếp, không loop |

**Important**: review findings on upstream issues MUST raise loop-back request — không được silently modify.

---

## Non-Negotiable Rules

1. **File safety**: Write only under `specs/[project-name]/`. Never outside.
2. **ID stability**: Once assigned, IDs stay. No renumbering, no recycling. VD-XXX cũng tuân thủ rule này.
3. **No placeholders**: `TBD`, `TODO`, blank sections, and the bracket-placeholder family the templates are written in — `[..]`, `[name]`, `[N]pt`, `[code]`, `[X]` — all fail the Checklist. **A generic sentence that merely looks like content is still a placeholder**: replacing `[..]` with prose that would fit any screen is a failed item, not a filled one. The test is whether the line would change if this screen or domain were a different one — if it would not, it is placeholder text.
4. **Traceability**: Every FR→FS, every WF→FS (+UC truth via PRD §5), every UX Flow→WF+FS+FR, every UI→VD. No orphans. Every WF↔FS link is bidirectional after the wireframe back-fill.
5. **Boundary respect**: Own your domain. Reference across docs, do not duplicate.
6. **User approval**: User must approve each document. No auto-advancing.
7. **Resume awareness**: Check existing files first. Never overwrite without confirmation.
8. **Completion summary**: After pipeline, list every file, ID count, and Checklist result.
9. **Split format always**: From stage 5 onward, every doc set is master index + per-domain folder. Never produce a monolithic intermediate.
10. **Slug 1:1 alignment**: Per-domain files across `functional-requirements/`, `wireframes/`, `ux-flows/`, `roadmap/` share the same `{NN}-{slug}.md` filename. Mismatched slug fails the Checklist.

11. **Use Case defines WHAT must remain true. It does NOT prescribe HOW the interface looks.** (Core principle từ §1 và §2 philosophy.) UC không được phép chứa screen composition, content zones, layout topology, WF-ID, hoặc visual style selection.
12. **No premature screen binding** — UC không cấp `WF-XXX`. Chỉ Wireframe skill (Step 5) mới được cấp `WF-XXX`.
  13. **No premature styling** — Use Case, Experience Model, Concept Sprint và Wireframe KHÔNG được chọn design token / preset (Glassmorphism/Bento/Aurora/...). Design System selection chỉ xảy ra ở stage 3 UI direction, dưới dạng `adopt` / `blend` (max 2 visual axes) / `derive`.
  14. **Layout Leakage Rule** — Functional Requirements phải **survive layout swap**. Nếu thay layout hoàn toàn mà FR không còn đúng → đó là presentation decision, không phải FR hợp lệ. Apply **Layout Leakage Test** trước khi accept mọi FR.
15. **Design-Discovered Requirement Protocol** — Nếu Wireframe phát hiện behavior mới không có trong UC/FR, **KHÔNG tự tạo FR**. Phải: WF → candidate → user review → update UC → derive FR. Đảm bảo Product Truth không bị silently mở rộng.
16. **Counter Hypothesis required per screen** — Mọi FS đều phải có Counter Hypothesis (Core screens mandatory; Supporting mandatory nhưng có thể ngắn; Commodity cho phép `N/A + justification`). Counter Hypothesis phải đề xuất một alternative attention anchor thực sự khác, giải thích perceptual/task impact, và giải thích vì sao chosen hypothesis tốt hơn.
17. **Visual style does NOT change structural decision** — Nếu UI Design phát hiện visual style cần layout khác (vd Glassmorphism cần negative space nhiều hơn), KHÔNG tự động thay layout. Phải loop về Wireframe Gate.
18. **PR/UC truth wins over creative hypothesis** — Authority by Concern (xem §Authority by Concern): Mỗi artifact owns concern riêng, không có rank order giữa các concern. Reconciliation: PRD/UC truth > creative hypothesis. Mọi conflict resolve qua ownership (UC owns user behavior, EI owns perceptual, etc.).

19. **Local labels obey contract** — Mọi concept / prototype state / component / variant phải dùng canonical naming pattern theo §Local Labels Convention. KHÔNG allocate EI/WF/VD IDs ngoài owning skill (đó là workflow responsibility).
20. **Review loop-back is mandatory** — Khi review phát hiện issue upstream, MUST raise loop-back request theo §Loop-back Rules. Không silently modify.
21. **English only** — Every artifact in the set is written in English: prose, headings, table cells, and Checklist lines. A non-English artifact fails its Checklist, and the failure cascades like any other unchecked **[REQUIRED]** item. Two carve-outs, and only two:
    - the product's own name and proper nouns keep their spelling;
    - **quoted user-facing copy** — where a doc shows the literal string a user will read (button label, error text, notification body, empty-state line), write it in the product's UI language and mark it as UI copy. English is the language of the *specification*, not of the *product*.
    This rule is about the artifacts, not about conversation: you may discuss the project with the user in any language.
22. **Exact file names** — the stage 1–4 artifacts use their template's file name verbatim: `PRD.md`, `Overview.md`, `Design_Direction.md`, `Feature_Screen.md`. No pluralising, no renaming, no re-casing. Every downstream stage locates these files by name, so a renamed master is a silent break, not a style choice.
