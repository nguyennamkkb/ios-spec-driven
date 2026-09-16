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

## 3. MICRO Envelope (Lane = MICRO, ≤20 lines)

> Use ONLY when all 5 MICRO gates hold (decided at STEP 1): **M1** diff ≤5 lines in
> exactly 1 file, no new file · **M2** no new token/schema/API/copy/export format ·
> **M3** reversible with one command (`git checkout -- <file>`) · **M4** edit fully
> specified below, no discovery needed · **M5** for UI: literal application of an
> already-approved spec item (`NNN-answer §MFk`), no new design judgment.
> A missing field is DISPATCH THEATER. This envelope is NOT for research, audit,
> design, or any task needing discovery.

```markdown
# Task NNN — <short title> (<peer>)
### Lane — MICRO
### Source — <approved spec item: NNN-answer-...md §MFk> (+ Human approval note if any)
### Edit — <path>:<line>
old: <exact code>
new: <exact code>
### Rules — 1 file only · no token/schema/copy change · build via wrapper · no tests
### Escalate — if >5 lines or >1 file needed → STOP, return `PARTIAL: needs STANDARD lane`
### Done — write <answer-path>; reply: bash .agents/skills/slp-collab/scripts/slp-send.sh Lead "[DONE] <peer>: <answer-path> — CONFIRM"
```
