# FR ↔ UC Traceability

> **Cross-cutting matrix** maintained by `project-docs-fr` agent.
> Bidirectional check: every FR traces to a UC; every UC produces at least one FR.
> Read this file once per session — gives whole-project view without loading every domain file.

> **Maintenance rule**: Every domain Tech Lead updates their rows when adding/changing FRs. The orchestrator re-aggregates this file as the last step.

---

## §1 UC → FR Coverage

| UC ID | UC Name | Domain (UC) | FRs Produced | Domain (FR) | Coverage |
|-------|---------|-------------|---------------|--------------|----------|
| UC-001 | [name] | PRD.md §5 | FR-XXX, FR-XXX | functional-requirements/0N-[slug].md | ✓ / partial (with note) |
| UC-XXX | ... | ... | ... | ... | ... |

**Rules:**
- Every UC must produce ≥1 FR.
- "partial" is allowed only if at least 1 FR exists; the note explains what's deferred.
- Rows where the PRD §5 group and FR domain share the same `0N-[slug]` are the common case.
- **Negative test: a row whose FRs Produced cell is empty, MISSING, or `—` FAILS the checklist — an unwritten cell is not a placeholder, it is an unfinished P6. The master index MUST NOT be rewritten while any such row exists.**

---

## §2 FR → UC Trace

| FR ID | FR Name | Source UC | Domain (FR) | Priority | Status |
|-------|---------|-----------|-------------|----------|--------|
| FR-001 | [name] | UC-001 | functional-requirements/0N-[slug].md | High | Planned |
| FR-XXX | ... | ... | ... | ... | ... |

**Rules:**
- Every FR has exactly one Source UC field (verbatim from the FR file).
- Orphan FRs (no UC source) fail the Quality Check.
- ACs are carried forward verbatim from UC; this matrix links to those.

---

## §3 Domain Map (FR ↔ UC alignment)

| Domain slug | UC file | FR file | UCs | FRs | ACs (carried forward) |
|-------------|---------|---------|-----|-----|------------------------|
| auth-account | PRD.md §5 | functional-requirements/01-auth-account.md | N | N | N |
| ... | ... | ... | ... | ... | ... |

**Rules:**
- Slug MUST match 1:1 between the PRD §5 group and FR domain file.
- Mismatched slug fails the gate.
- If a domain has many UCs but few FRs (or vice versa), investigate.

---

## §4 NFR Coverage Map

> Which NFRs (from `_nfr-catalog.md`) apply to which domain? NFRs are cross-cutting, so most appear in multiple domains.

| NFR (cite _nfr-catalog.md) | Domains that satisfy it | Test approach | Owner |
|----------------------------|--------------------------|---------------|-------|
| `[NFR §1.1 App launch time]` | All (app-wide) | Cold start test on [devices] | Tech Lead |
| `[NFR §2.1 Data at rest]` | auth-account, settings | Keychain audit | Security |
| `[NFR §3.1 Crash-free rate]` | All | Crashlytics dashboard | Mobile Lead |
| ... | ... | ... | ... |

---

## §5 FR Priorities (consolidated)

### §5.1 Must-Have (MVP)

| FR ID | Name | Priority | Complexity | Source UC | Domain File |
|-------|------|----------|------------|-----------|-------------|
| FR-XXX | [name] | High | Medium | UC-XXX | functional-requirements/0N-[slug].md |

### §5.2 Should-Have (Post-MVP)

| FR ID | Name | Priority | Complexity | Source UC | Domain File |
|-------|------|----------|------------|-----------|-------------|

### §5.3 Nice-to-Have (Future)

| FR ID | Name | Priority | Complexity | Source UC | Domain File |
|-------|------|----------|------------|-----------|-------------|

---

## §6 AC Carry-Forward Verification

> After all FRs are written, the agent must verify every UC AC-XXX.Y appears verbatim in the corresponding FR's Acceptance Criteria.

| UC ID | AC ID | UC text (source) | FR ID | FR text (mirror) | Match? |
|-------|-------|------------------|-------|-------------------|--------|
| UC-001 | AC-001.1 | WHEN ... THEN ... | FR-001 | WHEN ... THEN ... | ✓ / ✗ |
| ... | ... | ... | ... | ... | ... |

**Rules:**
- Text must be **character-identical** including WHEN/IF/THEN keywords.
- Mismatches fail the Quality Check — fix the FR, do not edit the UC.
- **Negative test: §6 MUST contain one row per UC AC — a missing §6, or a §6 with no AC rows, FAILS the checklist. The master index MUST NOT claim "§6 all rows ✓" while this section is empty.**
- **Derived-AC projects: if PRD §5 carries EARS checkboxes but no AC-XXX.Y lines, verbatim carry-forward is impossible — write FR acceptance from EARS text + FS Given/When/Then, and the master MUST say DERIVED, never "character-identical". Claiming verbatim without a source text fails the gate.**

---

## §7 Sub-Spec Splitting (if needed)

> Per `project-docs-contract`: any FR domain with **>5 high-priority FRs** OR **>15 total FRs** should be split into a dedicated sub-spec folder.

When a domain becomes too large:

```
functional-requirements/0N-[slug]/
├── 00-index.md              # mirror of the flat file's §A + §G + scope
├── 01-[sub-feature-1].md    # FR-XXX to FR-YYY
├── 02-[sub-feature-2].md    # FR-YYY+1 to FR-YYY+N
└── ...
```

- The main file becomes an index linking to sub-specs.
- IDs stay globally unique across all sub-specs.
- `_fr-uc-traceability.md §3` is updated to reflect the new structure.

---

**File Version**: 1.0
**Last Updated**: 2026
**Maintainer**: `project-docs-fr` orchestrator + each domain Tech Lead

---

## Checklist

> Self-verify AFTER aggregating all FR domain files. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### §1 UC → FR Coverage
- [ ] **[REQUIRED]** Every UC in `PRD.md §5` has a row here (NO missing UCs) (§1)
- [ ] **[REQUIRED]** Every UC produces ≥ 1 FR (no orphan UCs) (§1)
- [ ] **[REQUIRED]** "partial" coverage rows have explicit note explaining what's deferred (§1)
- [ ] **[REQUIRED]** Domain (FR) column references the file where the FRs live (§1)

#### §2 FR → UC Trace
- [ ] **[REQUIRED]** Every FR across `functional-requirements/0N-*.md §B` has a row here (NO missing FRs) (§2)
- [ ] **[REQUIRED]** Every FR has exactly ONE Source UC (no orphan FRs) (§2)
- [ ] **[REQUIRED]** Source UC matches the `Source UC:` field in the FR file (verbatim) (§2)
- [ ] **[REQUIRED]** Priority column matches FR's Priority declaration (§2)

#### §3 Domain Map (1:1 Alignment — critical invariant)
- [ ] **[REQUIRED]** Every row has matching `0N-[slug]` between the PRD §5 group and FR file (§3)
- [ ] **[REQUIRED]** Slugs identical (lowercase, hyphenated, same index number) (§3)
- [ ] **[REQUIRED]** UCs count per domain matches `PRD.md §5` (§3)
- [ ] **[REQUIRED]** FRs count per domain matches `functional-requirements/0N-[slug].md` (§3)
- [ ] **[REQUIRED]** ACs count per domain matches both (carry forward invariant) (§3)

#### §4 NFR Coverage Map
- [ ] **[REQUIRED]** Every selected NFR (from `Functional_Requirements.md §6`) has a row (§4)
- [ ] **[REQUIRED]** Each NFR lists which domains contribute to it (§4)
- [ ] **[REQUIRED]** Each NFR has a test approach (§4)
- [ ] **[REQUIRED]** Cross-cutting NFRs (Performance, Security, etc.) appear in multiple domains (§4)

#### §5 FR Priorities (consolidated)
- [ ] **[REQUIRED]** Every FR appears in §5.1 / §5.2 / §5.3 (Must / Should / Nice-to-Have) (§5)
- [ ] **[REQUIRED]** Source UC + Domain File columns populated (§5)

#### §6 AC Carry-Forward Verification (critical — most important)
- [ ] **[REQUIRED]** Every UC AC-XXX.Y has a row here (§6)
- [ ] **[REQUIRED]** Every row's "FR text (mirror)" is **character-identical** to "UC text (source)" (§6)
- [ ] **[REQUIRED]** WHEN / IF / THEN / WHERE keywords preserved verbatim (§6)
- [ ] **[REQUIRED]** Match column shows ✓ for all rows (✗ = fix FR, do NOT edit UC) (§6)
- [ ] **[REQUIRED]** AC counts match: total UC ACs == total FR ACs (NO additions, NO omissions) (§6)

#### §7 Sub-Spec Splitting
- [ ] **[REQUIRED]** If any FR domain has >5 High FRs OR >15 total FRs, sub-spec rule applied (§7)
- [ ] **[REQUIRED]** The new sub-spec folder structure recorded here (§7)
- [ ] **[REQUIRED]** `_fr-uc-traceability.md §3` updated to reflect sub-spec structure (§7)
- [ ] **[REQUIRED]** Sub-spec IDs (FR-XXX) globally unique across all sub-specs (§7)

### Suggested checks (non-blocking)

- [ ] **[OPTIONAL]** No FR appears in multiple priority buckets
- [ ] **[OPTIONAL]** Status column populated for each FR (Planned / In Progress / Completed / Deferred)

### Cross-Document (consistency invariants)
- [ ] **[REQUIRED]** Slug mirrors `wireframes/0N-[slug].md` (Stage 5 allocated the order) (§Cross-Document)
- [ ] **[REQUIRED]** WF evidence cross-checked here — file cites the `WF-XXX` design evidence it consumes (§Cross-Document)
- [ ] **[REQUIRED]** Roadmap (Step 8) will use this for FR → Spec Covers (§Cross-Document)