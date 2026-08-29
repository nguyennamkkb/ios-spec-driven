# Pencil Manifest

Persistent evidence index for the Project Docs Step 5 Low-Fi + Functional Prototype and Step 8 High-Fi handoffs. The Pencil document remains the visual source of truth; this file records traceability and review evidence only.

## Metadata

- Project: `<project-name>`
- Pencil document: `<path-or-document-id>`
- Current target: `lowfi | prototype | highfi`
- Updated at: `<ISO-8601>`

## Low-Fi Evidence

| EI | Class | Concept | Canonical frame name | Render evidence | Render status | Evidence review | Notes / Commodity justification |
|---|---|---|---|---|---|---|---|
| EI-XXX | Core / Supporting / Commodity | Concept-A | `EI-XXX / Concept-A / lowfi` | `<screenshot-path>` | pending / rendered | pending / passed / failed | — |

Required coverage: Core = A/B/C; Supporting = two structurally distinct concepts; Commodity may be skipped only with a written justification.

## Functional Prototype Evidence

| EI | Class | Candidate | State | Canonical frame name | Prototype spec source | Render evidence | Evidence review | Notes / skip justification |
|---|---|---|---|---|---|---|---|---|
| EI-XXX | Core / Supporting / Commodity | Prototype-A | P0 | `EI-XXX / Prototype-A / P0` | `wireframes/0N-slug.md §D` | `<screenshot-path>` | pending / passed / failed | — |

Required coverage: Core = top two Low-Fi directions with every specified state; Supporting = winner only when interaction is non-trivial/contextual/state-heavy/progressive/gesture-based; Commodity may skip with written justification. The manifest records evidence but does not allocate a prototype ID.

## High-Fi Evidence

| WF | Screen / state / variant | Canonical frame name | UI spec source | Render evidence | Render status | Review status | Notes |
|---|---|---|---|---|---|---|---|
| WF-XXX | default | `WF-XXX / default` | `ui-design/0N-slug.md §X` | `<screenshot-path>` | pending / rendered | pending / passed / failed | — |

Required coverage: every approved WF plus every state and adaptive variant required by its UI specification.

## Review Checkpoints

| Target | Gate | Result | Score | Hard fail | Reviewed at | Evidence scope |
|---|---|---|---:|---|---|---|
| lowfi | Low-Fi Evidence Gate | pending / passed / failed | N/A | yes / no | `<ISO-8601>` | `<EI rows>` |
| prototype | Functional Prototype Evidence Check | pending / passed / failed | N/A | yes / no | `<EI state rows>` |
| highfi | High-Fi Review Gate | pending / passed / failed | 0 | yes / no | `<ISO-8601>` | `<WF rows>` |

## Final High-Fi Approval

- User approval: `pending | approved`
- Approved at: `<ISO-8601 or null>`
- UI Design Visual Status: `Not Render-Validated | Render-Validated`

Do not mark final approval from a Low-Fi result. `Render-Validated` requires a passed High-Fi Review Gate and explicit user approval.
