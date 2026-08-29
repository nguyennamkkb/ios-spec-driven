# Pencil Naming Convention (Reference)

**Authority**: `project-docs-contract/SKILL.md §Pencil Naming Convention`
**Obligation**: This reference obeys the contract; it does NOT redefine ID semantics.

## Purpose

Pencil artifacts (frames, components, states, variants, documents) use canonical naming derived from Workflow IDs. This preserves traceability:

```
UC-012 (Step 3) → EI-007 (Step 4) → WF-013 (Step 5) → VD-001 (Step 8) → Pencil Frame "WF-013 / Style Selection" → SwiftUI
```

## Canonical Patterns

| Artifact | Pattern | Example |
|---|---|---|
| Pre-selection Low-Fi concept | `EI-XXX / Concept-A / lowfi` | `EI-007 / Concept-A / lowfi` |
| Pre-selection Low-Fi concept | `EI-XXX / Concept-B / lowfi` | `EI-007 / Concept-B / lowfi` |
| Pre-selection Low-Fi concept | `EI-XXX / Concept-C / lowfi` | `EI-007 / Concept-C / lowfi` |
| Functional Prototype state | `EI-XXX / Prototype-A / P0` | `EI-007 / Prototype-A / P0` |
| Functional Prototype state | `EI-XXX / Prototype-B / P1` | `EI-007 / Prototype-B / P1` |
| Approved Wireframe frame | `WF-XXX / Screen Name` | `WF-013 / Style Selection` |
| State (per frame) | `WF-XXX / state-name` | `WF-013 / default`, `WF-013 / selected`, `WF-013 / loading`, `WF-013 / error` |
| Adaptive variant | `WF-XXX / variant-name` | `WF-013 / compact`, `WF-013 / tablet`, `WF-013 / landscape` |
| Custom component | `COMP / Name` | `COMP / PrimaryButton`, `COMP / StyleOption`, `COMP / ResultPreview`, `COMP / InlineError` |
| Visual Direction document/page | `VD-XXX / Mood Name` | `VD-001 / Calm Editorial` |

## Rules

- **Slash-separated** (hierarchical).
- **Case-sensitive** (`WF-013` ≠ `wf-013`).
- **Space-tolerant** in Name parts (`Style Selection`, `Calm Editorial`).
- **No new ID prefixes** — no `LF-XXX`, `WC-XXX`. Pre-selection concepts use local labels within EI scope.
- **Pencil does NOT allocate** EI-XXX / WF-XXX / VD-XXX. These are workflow responsibilities.
- `Prototype-A/B` and `P0/P1/...` are local labels inside an EI, not workflow IDs. Do not create `PT-XXX`, `PROTO-XXX`, or `FP-XXX`.
- **Names are stable** — once allocated, never renamed. Pencil renderer creates new names with `-v2` suffix if conflict.
- **Component name reuse** — `COMP / PrimaryButton` can be reused across WF (one component, many instances).

## Traceability verification

When a user asks "what does this Pencil frame implement?", the name itself answers:

```
Pencil Frame "WF-013 / Style Selection" → WF-013 → EI-007 → UC-012
```

No need to inspect frame internals.

## What NOT to do

- ❌ `Screen_1`, `Frame_v2_final`, `WF-013 - Final` — not canonical.
- ❌ `EI-007 / Style Selection` — mixes concept ID with screen name; use WF-XXX after Gate.
- ❌ `WF-013-v2` — versioning not in canonical pattern; use `WF-014` if new WF allocated.
