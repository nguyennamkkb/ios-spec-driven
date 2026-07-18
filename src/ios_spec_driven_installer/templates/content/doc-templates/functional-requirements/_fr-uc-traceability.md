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
- Orphan FRs (no UC source) fail the quality gate.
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
- Mismatches fail the quality gate — fix the FR, do not edit the UC.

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