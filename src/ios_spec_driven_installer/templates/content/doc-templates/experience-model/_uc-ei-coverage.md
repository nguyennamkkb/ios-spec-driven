# UC ↔ EI Coverage Matrix (v2 NEW — MANDATORY)

This matrix tracks bidirectional mapping between Use Cases (Step 2) and Experience Intents (Step 3A). MUST satisfy 5 coverage rules (A-E). Generated/updated by `project-docs-experience` skill.

---

## Matrix

| UC | UX-Relevant? | EI Mapping | Coverage Status | Notes |
|---|---|---|---|---|
| UC-001 | Yes | EI-001 | Covered | — |
| UC-002 | Yes | EI-001, EI-002 | Covered | multi-anchor |
| UC-003 | No | — | N/A-EXPERIENCE | background sync (justified) |
| UC-004 | Yes | EI-003 | Covered | Core EI |
| UC-005 | Yes | EI-003, EI-004 | Covered | — |
| UC-006 | No | — | N/A-EXPERIENCE | internal telemetry (justified) |
| UC-007 | Yes | EI-005 | Covered | Core EI |
| UC-008 | Yes | EI-005 | Covered | — |
| ... | ... | ... | ... | ... |

---

## Coverage Rules

### Rule A — Every UX-relevant UC maps to ≥1 EI

If `UX-Relevant? = Yes`, then `EI Mapping` MUST contain ≥1 EI ID.

**Pass criteria:** 100% Yes rows have ≥1 EI.

### Rule B — UC without EI must mark N/A-EXPERIENCE

If `UX-Relevant? = No`, then `Coverage Status` MUST be `N/A-EXPERIENCE` with `Notes` justification.

**Allowed N/A-EXPERIENCE justifications:**
- Background cache invalidation
- Internal telemetry
- Server retry orchestration (no user-facing state)
- Background job scheduling
- Other non-user-facing behavior

**Pass criteria:** 100% No rows have explicit `N/A-EXPERIENCE` + Notes.

### Rule C — Every EI maps to ≥1 UC (no orphan EI)

For each `EI-XXX` allocated, verify it appears in `EI Mapping` column of ≥1 row.

**Pass criteria:** No EI appears in `EI-XXX allocated IDs` but absent from this matrix.

### Rule D — Every Must-Have core user goal has ≥1 Core EI

Identify Must-Have UCs from UC §B Priority field. For each Must-Have UC, verify its mapped EI is in `Core` class (not just Supporting/Commodity).

**Pass criteria:** No Must-Have UC maps only to Commodity EI.

### Rule E — Bidirectional mapping

If `UC-012 → EI-007` (in this matrix), then `experience-model/.../EI-007 §B` MUST list `Source UCs: UC-012`.

**Pass criteria:** 100% bidirectional. EI files list their Source UCs explicitly.

---

## Coverage Pass

```markdown
100% UC classified:
  - Covered
  - N/A-EXPERIENCE with justification

0 orphan EI
0 missing bidirectional mapping
0 Must-Have core user goal without Core EI
```

---

## Quality Check

Before declaring this matrix complete:

- [ ] All 5 coverage rules (A-E) satisfied
- [ ] 100% UC classified
- [ ] No orphan EI
- [ ] Bidirectional mapping verified (every UC → EI edge has reverse edge)
- [ ] Must-Have UCs mapped to Core EI (not just Supporting/Commodity)
- [ ] N/A-EXPERIENCE justifications explicit and reasonable
- [ ] No placeholders
- [ ] EI IDs valid (sequential, no renumbering)
