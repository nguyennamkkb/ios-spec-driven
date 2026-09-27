# FR Domain File Skeleton

> **Reference template** — `project-docs-fr` agent generates one `functional-requirements/0N-[slug].md` per PRD feature group using this skeleton.
> Read first, then fill with project-specific content.
> Slug rule: feature group name → lowercase, hyphenated (e.g., "Authentication & Account" → `auth-account`). **Must match the corresponding `use-cases/0N-[slug].md` slug 1:1** so domain files line up.

---

## File naming convention

```
functional-requirements/
├── 0N-[slug-from-prd-§2.N].md   # MUST match use-cases/0N-[slug].md
├── ...
├── _fr-skeleton.md               # this file (reference)
├── _nfr-catalog.md               # canonical NFR vocabulary
└── _fr-uc-traceability.md        # FR ↔ UC cross-cutting matrix
```

**1:1 slug match with `use-cases/`** is mandatory — the `project-docs-fr` agent uses the same PRD feature-group order, and downstream skills look up FR by the UC's slug.

---

## Domain file structure (7 sections A→G — mirrors UC, but FR-flavored)

```markdown
# [NN] — [Domain Name]

> Part of: Functional Requirements (master: ../Functional_Requirements.md)
> NFR vocabulary: ../functional-requirements/_nfr-catalog.md
> Source UC file: ../../use-cases/0N-[slug].md   ← 1:1 match
> Source PRD: §[X.X] | FRs owned: FR-XXX → FR-YYY | Owner: [Tech Lead]

## A. Domain Overview

### A.1 What this domain's system must do
[1 paragraph: behavioral spec — what the system does for users in this feature group]

### A.2 Scope boundary

**IN** (system behaviors owned here):
- ...

**OUT** (system behaviors owned by other domains):
- ... → see `functional-requirements/0M-[other-slug].md`
- ... → see NFR catalog §X.Y (cross-cutting)

### A.3 Input / Output contract
- **Inputs**: [data the system receives from user / upstream FRs / external services]
- **Outputs**: [data / state / side effects the system produces]
- **Side effects**: [notifications, analytics events, sync, etc.]

### A.4 NFRs this domain must satisfy
[Cite NFR catalog §X.Y for each applicable NFR — see _nfr-catalog.md for selection by app type]

---

## B. Functional Requirements

> One FR-XXX per UC in the matching `use-cases/0N-[slug].md` file (minimum 1 FR per UC; complex UCs may produce 2-3 FRs).
> IDs: FR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y — sequential, never renumbered.
> ACs are carried forward verbatim from UC — do not rewrite.

### FR-XXX: [Requirement Name]
**Source UC**: UC-XXX (from `use-cases/0N-[slug].md` §B)
**Priority**: High / Medium / Low  ← matches UC priority
**Status**: Planned / In Progress / Completed / Deferred

**Description**:
System shall [action derived from UC's "I want to..." goal].

**Input**:
- [Parameter 1]: [Type, constraints]
- [Parameter 2]: [Type, constraints]

**Processing**:
1. [Step 1 — from UC main flow step 1]
2. [Step 2 — from UC main flow step 2]
3. [Step 3 — refined by UC §5 bis sub-flow if applicable]

**Output**:
- [Expected system state — references exit screen from UC]

**Business Rules**:
- **BR-XXX.1**: [Rule derived from UC precondition or AC]
- **BR-XXX.2**: [System-enforced constraint]

**Validation Rules**:
- **VR-XXX.1**: [Input format / range / required field]
- **VR-XXX.2**: [State check before action]

**Error Handling**:
- **ERR-XXX.1**: [Error condition from UC AF-XXX.1] → [Error message] → [Recovery cite `_nfr-catalog.md §3.5` if retry, or reaction cite `../../use-cases/_actions-catalog.md §1.1` if user-facing]
- **ERR-XXX.2**: ...

**Acceptance Criteria** (carried forward verbatim from UC, do not rewrite):
- **AC-XXX.1**: WHEN [trigger] THEN [behavior]
- **AC-XXX.2**: IF [condition] THEN [behavior]

**NFRs Satisfied** (cite _nfr-catalog.md):
- `[NFR §1.2 API response time]`
- `[NFR §2.1 Data at rest]`
- ...

**Screens Touched**: WF-XXX, WF-XXX

---

### FR-XXX: [Next FR]
[Repeat structure for every FR in this domain]

---

## B bis. Component Behavior Matrix

> Same FR, different behavior per screen. Derived from `use-cases/0N-[slug].md §B Alternative Flows` + `§C Screen-Context secondary actions by Layer`.

| FR ID | Component | Screen (WF) | Context | Behavior Difference |
|-------|-----------|-------------|---------|---------------------|
| FR-XXX | BtnPrimary "Submit" | WF-005 Detail | Full data view | Full-width, validates all fields, requires confirm |
| FR-XXX | InlineAction "Save" | WF-004 Feed | Quick capture | One-tap save, no confirm, no validation |
| FR-XXX | SwipeAction "Archive" | WF-010 List | Power user | Revealed on swipe, no modal, undo toast 5s |

**Rules:**
- Every FR that appears on ≥2 screens MUST appear in this matrix
- Each row documents WHAT changes: component, interaction pattern, input required, validation rules, output
- If behavior is identical across screens, they are not separate expressions — merge them

---

## B ter. Context-Dependent Behaviors

> How FR behavior changes per user state, data state, device context. Derived from `use-cases/0N-[slug].md §B per-UC State Variations`.

| FR ID | Context | Trigger | Behavior Change |
|-------|---------|---------|------------------|
| FR-XXX | First-time user | No data exists | Show onboarding CTA, default empty state with [Reaction cite use-cases/_actions-catalog §2.7] |
| FR-XXX | Returning user | Has data, familiar | Cache + show instantly, hide onboarding |
| FR-XXX | Power user | High engagement | Advanced shortcuts, bulk actions |
| FR-XXX | Offline | No network | Cached data + [Banner §2.5] + queue actions per [NFR §3.4] |
| FR-XXX | Error | API failure | [Reaction cite] + retry per [NFR §3.5] |

**Rules:**
- Every High-priority FR must have ≥2 context-dependent behavior rows
- Contexts come from UC §B per-UC State Variations
- Behavior changes must be concrete (component / data / flow change, not vague "better UX")
- "Show error" is not a behavior change — specify WHICH reaction + WHICH recovery

---

## C. Validation & Business Rules Reference

> Aggregate of all BR-XXX.Y / VR-XXX.Y from this domain. Quick-reference for QA + developers.

### C.1 Business Rules Index

| BR ID | Owner FR | Description |
|-------|----------|-------------|
| BR-XXX.1 | FR-XXX | [Rule summary] |

### C.2 Validation Rules Index

| VR ID | Owner FR | Field | Rule |
|-------|----------|-------|------|
| VR-XXX.1 | FR-XXX | [field] | [constraint] |

---

## D. Error Scenarios Index

> Aggregate of all ERR-XXX.Y from this domain. Quick-reference for QA + on-call.

| ERR ID | Owner FR | Trigger | User-facing message | Recovery (cite) |
|--------|----------|---------|---------------------|-----------------|
| ERR-XXX.1 | FR-XXX | [condition] | [message] | [Recovery §5.X / NFR §3.5] |

---

## E. Acceptance Criteria Index

> AC-XXX.Y are the test surface. Quick-reference for QA test plan.

| AC ID | Owner FR | Source UC AC | Testable? | Status |
|-------|----------|---------------|-----------|--------|
| AC-XXX.1 | FR-XXX | AC-XXX.1 (verbatim from UC) | Yes | Pending |

---

## F. NFR Mapping

> Which NFRs (from `_nfr-catalog.md`) does this domain contribute to? Cross-cutting NFRs may appear in multiple domains.

| NFR (cite catalog §X.Y) | How this domain satisfies it | Test approach |
|--------------------------|------------------------------|---------------|
| `[NFR §1.2 API response time]` | [e.g., cached read for feed FRs] | [load test N concurrent users] |
| `[NFR §2.1 Data at rest]` | [e.g., Keychain for token] | [manual audit + scanner] |

---

## G. Cross-Domain References

> Mirror the `use-cases/0N-[slug].md §G Cross-Domain References` — FR system behaviors follow UC handoffs.

### G.1 Hands off TO (this domain → other)
- After FR-XXX → system triggers FR-YYY in `functional-requirements/0M-[other-slug].md`

### G.2 Hands off FROM (other → this domain)
- After FR-XXX in `functional-requirements/0M-[other-slug].md` → this domain's FR-XXX takes over

### G.3 Shared NFRs
- [NFR §X.Y] also applies to `functional-requirements/0M-[other-slug].md`

---

**Domain Version**: 1.0
**Last Updated**: 2026
**Owner**: [Tech Lead name]

---

## Quality Check

> Self-verify AFTER writing this domain file. Unchecked item = incomplete. The user reviews and approves before next step.

### 🔴 MAJOR (must pass — blocks user review)

#### Structural (all 9 sections required — A→G with B bis + B ter)
- [ ] §A Domain Overview — A.1 What system does, A.2 Scope Boundary (IN/OUT), A.3 I/O Contract (Inputs/Outputs/Side effects), A.4 NFRs this domain satisfies (cite catalog)
- [ ] §B Functional Requirements — each FR has ALL fields: Source UC, Priority (matches UC), Description, Input, Processing (from UC main flow 1:1), Output, BR (Business Rules), VR (Validation Rules), ERR (Error Handling with cite), AC (verbatim from UC), NFRs Satisfied (cite catalog), Screens Touched
- [ ] §B bis Component Behavior Matrix — rows for every multi-screen FR expression (component, screen, context, behavior difference)
- [ ] §B ter Context-Dependent Behaviors — ≥ 2 rows per High-priority FR (context, trigger, behavior change)
- [ ] §C Validation & Business Rules Reference — BR index table + VR index table
- [ ] §D Error Scenarios Index — ERR table with trigger + user-facing message + recovery
- [ ] §E Acceptance Criteria Index — AC table with Owner FR + Source UC AC + testable flag + status
- [ ] §F NFR Mapping — NFR → how this domain satisfies + test approach
- [ ] §G Cross-Domain References — Hands off TO + Hands off FROM + Shared NFRs

#### Counts (verify by grep)
- [ ] Total FRs: __ (≥ 1 per UC in matching `use-cases/0N-[slug].md`)
- [ ] Total BRs: __
- [ ] Total VRs: __
- [ ] Total ERRs: __
- [ ] Total ACs: __ (MUST equal source UC's AC count — carry forward verbatim)
- [ ] High-priority FRs: __ (≤ 5 OR sub-spec rule triggered)

#### AC Carry-Forward (critical invariant)
- [ ] Every AC-XXX.Y in this file matches source UC's AC-XXX.Y **character-identical** (including WHEN/IF/THEN/WHERE keywords, whitespace, punctuation)
- [ ] Total AC count in FR file = Total AC count in source UC file (NO additions, NO omissions)
- [ ] NO rewriting of ACs (verbatim carry-forward only)

#### IDs & Sequence
- [ ] FR-XXX sequential within this file (no gaps, no duplicates globally)
- [ ] BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y use `.Y` correctly (sub of parent FR)
- [ ] AC-XXX.Y matches source UC's AC-XXX.Y verbatim

#### Source UC Trace
- [ ] Every FR has `Source UC:` field pointing to valid UC-XXX in `use-cases/0N-[slug].md §B`
- [ ] Every UC in `use-cases/0N-[slug].md §B` has ≥ 1 FR in this file (no orphan UCs)
- [ ] Every FR's Priority matches source UC's Priority (High→P0, Medium→P1, Low→P2) — NO override
- [ ] No invented FRs (all FRs derive from UC fields)

#### Catalog Citations (discipline)
- [ ] Every FR's `NFRs Satisfied` cites ≥ 1 `_nfr-catalog.md §X.Y` (with measurable target)
- [ ] Every FR's user-facing `Error Handling` cites `use-cases/_actions-catalog.md §X.Y`
- [ ] Every FR's system `Error Handling` cites `_nfr-catalog.md §X.Y` (e.g., §3.5 Retry strategy)
- [ ] NO invented NFR patterns (only base catalog or Extension Log entries)
- [ ] NO invented reaction patterns

### 🟡 MINOR (should pass — warn if fail)

- [ ] Every FR has explicit Status (Planned/In Progress/Completed/Deferred)
- [ ] Every High-priority FR has ≥ 2 context-dependent behavior rows in §B ter
- [ ] Every multi-screen FR appears in §B bis Component Behavior Matrix
- [ ] Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs
- [ ] BR/VR/ERR tables in §C/§D are complete (no missing rows)

### Cross-Document (downstream)
- [ ] Slug 1:1 with `use-cases/0N-[slug].md` (mandatory invariant)
- [ ] Domain file name matches UC domain file name exactly
- [ ] Wireframes (Step 3F) will use this file's FRs as Source FR
- [ ] Roadmap (Step 6) will use FR-XXX in spec `Covers` field

---

## Per-FR reaction + NFR example (showing catalog citation)

When filling FR Processing / Error Handling, cite BOTH reaction catalog (for user-facing) and NFR catalog (for cross-cutting):

```markdown
**Processing**:
1. User taps "Submit" → validate token (see VR-XXX.1) → encrypt payload per [NFR §2.1] → POST to /api/submit
2. Server responds ≤ 200ms per [NFR §1.2] → on success update local store → [Toast §2.1] confirm

**Error Handling**:
- **ERR-XXX.1**: Network timeout
  - Trigger: API call exceeds [NFR §1.2] timeout
  - System: auto-retry per [NFR §3.5 Retry strategy]
  - User-facing: if retry exhausted → [Toast §2.1] error + [Recovery §5.2 Retry button]
  - Haptic: [Haptic §3.6 Error]
```

This pattern is enforced by the `## Quality Check` section at end of this template: every error path must cite either a `_nfr-catalog.md §X.Y` (system behavior) or `../../use-cases/_actions-catalog.md §X.Y` (user-facing reaction).