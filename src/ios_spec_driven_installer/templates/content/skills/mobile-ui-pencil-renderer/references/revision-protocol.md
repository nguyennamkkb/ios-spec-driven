# Revision Protocol

**When**: `mode=review` returns findings (BLOCKER / HIGH / MEDIUM / LOW)

## Goal

Apply Pencil revisions based on review findings. Iterate until no BLOCKER remains.

## Loop

```text
mode=review
    ↓
findings (BLOCKER / HIGH / MEDIUM / LOW)
    ↓
For each finding:
    ↓
Generate Pencil revision instruction
    ↓
Apply to Pencil
    ↓
Re-render
    ↓
Re-review
    ↓
[BLOCKER cleared?] ──Yes──→ target review status = "passed"
    ↓
    No
    ↓
[Iteration > 3 rounds?] ──Yes──→ Loop-back to upstream
    ↓
    No
    ↓
Apply revision again
```

## Finding format

Each finding from `mode=review`:

```markdown
[BLOCKER | HIGH | MEDIUM | LOW]
Observation: <what was found>
Impact: <what perceptual/task consequence>
Expected: <what EI/WF/UI Blueprint/VD requires>
Revision: <specific Pencil instruction>
```

## Per-severity action

| Severity | Required Action |
|---|---|
| **BLOCKER** | MUST fix before the active target review can pass. Iterate until cleared. |
| **HIGH** | SHOULD fix before approval. User may accept with USER OVERRIDE block. |
| **MEDIUM** | SHOULD fix. Optional for v1; fix in v2. |
| **LOW** | Polish. Optional. Fix if time permits. |

## Loop-back conditions

Stop iteration and raise loop-back if:

1. **Same BLOCKER persists after 3 iterations** → upstream issue, not Pencil issue.
2. **`mode=review` discovers EI hypothesis error** → reopen Experience Gate.
3. **`mode=review` discovers WF composition error** → reopen Wireframe Gate (UX Direction).
4. **`mode=review` discovers missing behavior** → reopen UC + FR (Design-Discovered Requirement Protocol).
5. **`mode=review` discovers missing state** → reopen UX Flow.

## Revision output format

Per revision instruction generated for renderer:

```markdown
[Revision Instruction]
Target: <frame name e.g., "WF-013 / Style Selection">
Severity: <BLOCKER | HIGH | MEDIUM | LOW>
Action: <specific Pencil edit, e.g., "Reduce chip contrast to ${token.color.text.tertiary}. Increase vertical breathing room by ${token.space.xl}.">
Reason: <1-line reference to finding Observation>
```

## Example iteration

```text
Round 1:
  mode=review → 1 BLOCKER (CTA hidden)
  Apply revision: increase CTA contrast + size
  Re-review → 0 BLOCKER, 2 MEDIUM
Round 2:
  Apply revision: improve spacing rhythm
  Re-review → 0 BLOCKER, 0 MEDIUM
highfi_review_status = "passed"
user approval → review_status = "passed", approved_at = "<ISO>"
```

## State updates

After each round:

```json
{
  "pencil": {
    "review_target": "lowfi | prototype | highfi",
    "lowfi_review_status": "pending | passed | failed",
    "prototype_review_status": "pending | passed | failed",
    "highfi_review_status": "pending | passed | failed"
  }
}
```

Update only the active target field. Low-Fi and Prototype never change aggregate `review_status` or `approved_at`. High-Fi may set aggregate `review_status` and `approved_at` only after its gate passes and the user explicitly approves.

## Anti-patterns

- ❌ Iterate indefinitely → use loop-back after 3 rounds.
- ❌ Skip BLOCKER fix to "save time" → BLOCKER is gate failure, must fix.
- ❌ Modify upstream spec to make Pencil pass → loop-back, don't modify spec.
- ❌ Accept HIGH without user approval → HIGH requires USER OVERRIDE.
