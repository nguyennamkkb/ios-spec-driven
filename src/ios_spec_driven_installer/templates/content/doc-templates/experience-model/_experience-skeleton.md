# Experience Model — Per-Domain File Skeleton (v2 NEW)

This is the canonical 6-section skeleton for `experience-model/0N-[slug].md` files. Each per-domain file MUST follow this structure.

---

## A. Domain Overview

### A.1 What

<One paragraph: what perceptual space this domain covers. What user goals, what attention patterns.>

### A.2 Scope boundary

**IN** (belongs here):
- <behavior / perceptual concern 1>
- <behavior / perceptual concern 2>

**OUT** (handoff to other domains):
- ... → handoff to `02-[slug].md` EI-XXX
- ... → handoff to `05-[slug].md` EI-XXX

### A.3 Primary actors

- <actor 1>: <perceptual profile>
- <actor 2>: <perceptual profile>

### A.4 Entry + Exit summary

- **Entry**: <what brings user into this perceptual space>
- **Exit**: <what perceptual shift happens on success>

### A.5 Perceptual thesis summary

<One paragraph: the dominant perceptual pattern for this domain. What wins First Glance. How attention moves.>

---

## B. Experience Intents (EI)

### B.0 EI Index

| EI ID | Class | Source UCs | Counter Hypothesis? |
|---|---|---|---|
| EI-XXX | Core | UC-XXX | ✓ |
| EI-YYY | Supporting | UC-YYY, UC-ZZZ | ✓ (short) |
| EI-ZZZ | Commodity | UC-AAA | N/A (justified) |

### B.1 EI-XXX — <Intent name>

#### Class: Core (or Supporting / Commodity)

#### Source UCs

`UC-XXX`, `UC-YYY` (bidirectional — these UCs list EI-XXX as mapped intent)

#### First Glance

```markdown
**First Glance Statement**: <one sentence — what user understands in 1-2 seconds>
**Immediate Understanding**: <what user knows without reading>
**Primary First Fixation**: <visual object that wins attention>
**Emotional Impression**: <feeling/impression user should have>
**What Must NOT Win Attention**: <elements that must stay peripheral/suppressed>
```

#### Scan Trace

```markdown
1. First fixation
2. Second discovery
3. Decision context
4. Primary action
5. Peripheral information
```

Minimum 3 attention moments. Single-purpose surface can have <5 with justification.

#### Attention Architecture

```markdown
**Focal**: <what wins attention>
**Supporting**: <evidence/context>
**Peripheral**: <optional/secondary>
**Suppressed**: <must NOT win attention>
```

#### Interaction Gravity

<one of: direct manipulation | swipe exploration | tap choice | bottom action | inline action | context action>

#### Screen Value Contract

```markdown
**Screen value**: <useful understanding, progress, or outcome delivered>
**Primary meaning**: <what must be understood first>
**Primary decision/action**: <what belongs on this screen now>
**Minimum evidence**: <what must remain visible before that decision>
**Supporting context**: <helpful but non-competing content>
**Deferred content**: <what can appear later, on demand, or elsewhere>
**Memorable carrier**: <content-led idea: object, preview, comparison, sequence, visualization, canvas, etc.>
```

#### Counter Hypothesis (mandatory for Core)

```markdown
**Chosen First Glance**: <chosen perceptual anchor>
**Counter Hypothesis**: <alternative attention anchor considered>
**Why rejected**: <perceptual/task impact analysis>
```

[Commodity EI may use `N/A + justification: <reason>`]

---

### B.2 EI-YYY — <Intent name>

[Repeat structure from B.1]

---

## C. Selected Direction

For each EI in this domain, document the selected divergent concept.

### C.1 EI-XXX / Concept Selected — <concept name>

**Core idea**: <one paragraph>
**Why selected**: <Experience Gate score + rationale>
**Trade-offs accepted**: <what's sacrificed>
**Experience Gate score**: <X>/100

### C.2 EI-YYY / Concept Selected — <concept name>

[Same structure]

---

## D. Rejected Concept Archive

For each EI in this domain, document rejected concepts (lightweight).

### D.1 EI-XXX / Concept Rejected A — <name>

```markdown
Core idea: <one sentence>
Score: <X>/100
Reason rejected: <perceptual/fidelity rationale>
What was valuable: <insight to keep>
Revisit if: <condition to reconsider>
```

### D.2 EI-XXX / Concept Rejected C — <name>

[Same structure]

---

## E. Per-EI Coverage Notes

For each EI, edge cases + persona-specific concerns:

### E.1 EI-XXX coverage notes

- **First-time user**: <concern>
- **Returning user**: <concern>
- **Power user / edge case**: <concern>
- **Persona-specific**: <concern>

---

## F. Cross-Domain References

### F.1 Hands off TO (this domain → other)

- After EI-XXX completes → user enters `experience-model/02-[slug].md` (EI-YYY)

### F.2 Hands off FROM (other → this domain)

- After `experience-model/01-[slug].md` EI-XXX → user enters this domain's EI-XXX

### F.3 Shared perceptual concerns

- EI-XXX shares First Glance target with `experience-model/03-[slug].md` EI-YYY

---

## Quality Check

Before declaring this domain file complete:

- [ ] Section A complete (Scope IN/OUT explicit)
- [ ] Section B: every EI has 5-field First Glance + Scan + Attention + Interaction Gravity + Screen Value Contract + Counter Hypothesis (Core)
- [ ] Core EI concepts differ in value carrier/information pacing, not merely card/container styling
- [ ] Section C: selected direction has rationale + Experience Gate score
- [ ] Section D: rejected concepts archived (5-8 lines each, lightweight)
- [ ] Section E: persona concerns noted
- [ ] Section F: cross-domain references (no empty handoff blocks)
- [ ] All EI IDs valid (sequential, no renumbering, no recycling)
- [ ] Bidirectional UC ↔ EI mapping verified in `_uc-ei-coverage.md`
- [ ] No placeholders
- [ ] Experience Gate score for this domain documented
