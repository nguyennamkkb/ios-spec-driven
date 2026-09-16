# ENVELOPE AUTHORING — Turn decisions into assignment contracts

> Use at STEP 2. Lead writes `## Knowledge` so each Peer opens only its own knowledge.

## 1. Template (all 6 fields; a missing field is DISPATCH THEATER)

```markdown
## Knowledge
### Primary — <SCOUT-|ENGINEER-|REVIEWER-|DESIGNER-BASELINE.md per Role>
### Supplemental — <Lead-named file or "none"; >1 needs exception + reason>
### Project Knowledge — <exact artifact paths, NEVER "read the whole project">
### Known Unknowns — <open facts; CONSULT/RESEARCH allowed, BLOCK only when unsafe>
### Disposition — <IMPLEMENT|AUDIT|INVESTIGATE|VERIFY|REVIEW|RESEARCH|DESIGN>
### Loading Rule — Load only the above. Do not discover unrelated knowledge.
```

## 2. Rules

1. **Primary matches Role.** Hybrid dispositions (`AUDIT → IMPLEMENT`) don't change Role —
   borrow a fragment as supplemental, never mint a new baseline.
   The out-of-browser `RESEARCH` disposition (via the `kimi-webbridge` skill) belongs to Scout
   (see [SCOUT-BASELINE](../slp-peer-knowledge/references/SCOUT-BASELINE.md) §1/§3b);
   the envelope must state browser permission + read-only vs lease limits.
2. **Supplemental ≤1 by default.** Need more → split the task (decomposition pressure),
   except with a recorded reason.
3. **Exact project paths** (`_decisions/004-*.md`, `docs/*.md`), never whole directories.
4. **Known Unknowns ≠ failure.** State explicitly whom the Peer may consult / what to research.
5. **Never paste reference content** into the envelope. Envelopes carry decisions,
   not textbooks.
6. Read MEMORY.md + registry + old answers BEFORE writing (anti DISPATCH THEATER).
