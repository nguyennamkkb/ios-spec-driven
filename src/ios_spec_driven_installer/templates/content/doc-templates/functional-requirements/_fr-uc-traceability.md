# FR ↔ UC Traceability

> **Cross-cutting matrix** maintained by `project-docs-fr` agent.
> Bidirectional check: every FR traces to a UC; every UC produces at least one FR.
> Read this file once per session — gives whole-project view without loading every domain file.

> **Maintenance rule**: Every domain Tech Lead updates their rows when adding/changing FRs. The orchestrator re-aggregates this file as the last step.

---

## §1 UC → FR Coverage

| UC ID | UC Name | Domain (UC) | FRs Produced | Domain (FR) | Coverage |
|-------|---------|-------------|---------------|--------------|----------|
| UC-001 | [name] | use-cases/0N-[slug].md | FR-XXX, FR-XXX | functional-requirements/0N-[slug].md | ✓ / partial (with note) |
| UC-XXX | ... | ... | ... | ... | ... |

**Rules:**
- Every UC must produce ≥1 FR.
- "partial" is allowed only if at least 1 FR exists; the note explains what's deferred.
- Rows where UC and FR domains share the same `0N-[slug]` are the common case.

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
| auth-account | use-cases/01-auth-account.md | functional-requirements/01-auth-account.md | N | N | N |
| ... | ... | ... | ... | ... | ... |

**Rules:**
- Slug MUST match 1:1 between UC and FR domain files.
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

## Quality Check

> Self-verify AFTER aggregating all FR domain files. Unchecked item = incomplete. The user reviews and approves before next step.

### 🔴 MAJOR (must pass — blocks user review)

#### §1 UC → FR Coverage
- [ ] Every UC across `use-cases/0N-*.md §B` has a row here (NO missing UCs)
- [ ] Every UC produces ≥ 1 FR (no orphan UCs)
- [ ] "partial" coverage rows have explicit note explaining what's deferred
- [ ] Domain (FR) column references the file where the FRs live

#### §2 FR → UC Trace
- [ ] Every FR across `functional-requirements/0N-*.md §B` has a row here (NO missing FRs)
- [ ] Every FR has exactly ONE Source UC (no orphan FRs)
- [ ] Source UC matches the `Source UC:` field in the FR file (verbatim)
- [ ] Priority column matches FR's Priority declaration

#### §3 Domain Map (1:1 Alignment — critical invariant)
- [ ] Every row has matching `0N-[slug]` between UC file and FR file
- [ ] Slugs identical (lowercase, hyphenated, same index number)
- [ ] UCs count per domain matches `use-cases/0N-[slug].md`
- [ ] FRs count per domain matches `functional-requirements/0N-[slug].md`
- [ ] ACs count per domain matches both (carry forward invariant)

#### §4 NFR Coverage Map
- [ ] Every selected NFR (from `Functional_Requirements.md §6`) has a row
- [ ] Each NFR lists which domains contribute to it
- [ ] Each NFR has a test approach
- [ ] Cross-cutting NFRs (Performance, Security, etc.) appear in multiple domains

#### §5 FR Priorities (consolidated)
- [ ] Every FR appears in §5.1 / §5.2 / §5.3 (Must / Should / Nice-to-Have)
- [ ] Source UC + Domain File columns populated

#### §6 AC Carry-Forward Verification (critical — most important)
- [ ] Every UC AC-XXX.Y has a row here
- [ ] Every row's "FR text (mirror)" is **character-identical** to "UC text (source)"
- [ ] WHEN / IF / THEN / WHERE keywords preserved verbatim
- [ ] Match column shows ✓ for all rows (✗ = fix FR, do NOT edit UC)
- [ ] AC counts match: total UC ACs == total FR ACs (NO additions, NO omissions)

#### §7 Sub-Spec Splitting
- [ ] If any FR domain has >5 High FRs OR >15 total FRs, sub-spec rule applied
- [ ] The new sub-spec folder structure recorded here
- [ ] `_fr-uc-traceability.md §3` updated to reflect sub-spec structure
- [ ] Sub-spec IDs (FR-XXX) globally unique across all sub-specs

### 🟡 MINOR (should pass — warn if fail)

- [ ] No FR appears in multiple priority buckets
- [ ] Status column populated for each FR (Planned / In Progress / Completed / Deferred)

### Cross-Document (consistency invariants)
- [ ] Slug 1:1 alignment between UC and FR (critical invariant for traceability chain)
- [ ] Wireframes (Step 3F) will use this for Source FR cite
- [ ] Roadmap (Step 6) will use this for FR → Spec Covers