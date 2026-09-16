# ENVELOPE AUTHORING — Turn decisions into assignment contracts

> Use at STEP 2. Lead writes `## Knowledge` so each Peer opens only its own knowledge.

## 1. Template (2-line header + the fields below; a missing field is DISPATCH THEATER)

```markdown
# NNN — <short title>
Lane: <MICRO|NOTICE|STANDARD|FULL> · lease: <no-write | write: <exact paths> | DENIED> · origin: <Human <ref> | review <NNN>#<ID> | MEMORY §n>

## Outcome
- <objective, 1 sentence> · Done when: <observable criteria> · Stop when: <what returns BLOCKED>

## Scope
- Owned: <exact files/dirs, ONE WRITER ONLY> · Excluded: <forbidden paths> · External effects: <DENIED | authorized list>

## Knowledge
- Primary: <SCOUT-|ENGINEER-|REVIEWER-|DESIGNER-BASELINE.md per Role> · Supplemental: <file or none> · Disposition: <IMPLEMENT|AUDIT|INVESTIGATE|VERIFY|REVIEW|RESEARCH|DESIGN>
- Project: <exact artifact paths, NEVER "read the whole project"> · Known unknowns: <open facts; CONSULT/RESEARCH allowed, BLOCK only when unsafe>
- Loading rule: load only the above. Do not discover unrelated knowledge.

## Verify
- <exact commands + the results to report>

## Done
- Write `<answer-path>`, then `update_state.sh finish` (it builds the `[DONE]` callback — never hand-write it).
```

**Header rule:** the header carries ONLY what cannot be derived. Peer, role, engine and
date are already in the path (`<peer>/NNN-request-YYYY-MM-DD-*.md`), the filename and
`tasks.json` — do not restate them. There is no Identity block: `Parent: Lead` and the four
`Skills:` are constants, and the tool already injects the skills + role knowledge
(`slp-open`). Lane/lease/origin is the one line that must be explicit.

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

> Use ONLY when all 5 MICRO gates hold (decided at STEP 1): **M1 risk-bearing lines ≤5** in
> exactly 1 file, no new file — count *insertions + modified lines*; **deleting** a block that
> the envelope quotes verbatim is free (a pure deletion is reversible and adds no new state) ·
> **M2** no new token/schema/API/copy/export format · **M3** reversible with one command
> (`git checkout -- <file>`) · **M4** edit fully specified below, no discovery needed ·
> **M5** the change is the literal application of an already-approved decision — a spec item
> (`NNN-answer §MFk`) *or* an accepted review finding (`NNN-answer §MAJOR-k|MINOR-k`).
> A missing field is DISPATCH THEATER. This envelope is NOT for research, audit,
> design, or any task needing discovery.

```markdown
# Task NNN — <short title>
Lane: MICRO · lease: write: <path> · origin: <NNN-answer §MFk | §MINOR-k>
### Edit — <path>:<line>
old: <exact code>
new: <exact code>
### Rules — 1 file only · no token/schema/copy change · build via wrapper · no tests
### Escalate — if the edit needs >5 risk-bearing lines, a second file, or discovery → STOP, return `PARTIAL: needs STANDARD lane`
### Done — write <answer-path>, then `update_state.sh finish` (it builds the callback)
```

**Pure deletion (still MICRO, any number of lines):** replace `### Edit` with the block to
remove, quoted verbatim, plus `### Proof — repo-wide grep <symbol> = 0` so "unused" is not
assumed. Verify with the real build + grep; the answer is the 5-line template in
[slp-peer §4.3](../slp-peer/SKILL.md).

## 4. NOTICE Lane (no file mutation, ≤8 lines)

> For tasks that change no file at all: directional messages, connectivity/handshake checks,
> policy acknowledgements, consult answers. Full envelope + 7-section handback is waste here.

```markdown
# Task NNN — <short title>
Lane: NOTICE · lease: no-write · origin: <Human | Lead>
### Ask — <the single action: exact command to run / message to send / rule to acknowledge>
### Report — write <answer-path> with: what you ran, its exit/output, and nothing else
### Done — `update_state.sh finish` (it builds the callback)
```
