# Functional Prototype Rendering Protocol

**When**: `--prototype` mode, after Low-Fi evidence review and before the Step 5 UX Direction Gate.

## Goal

Simulate how a user completes the core task across states so Step 5 can judge function placement, disclosure, screen economy, recoverability, and interaction cost before allocating `WF-XXX`.

This is not High-Fi and not a fake app. Use clickable links only when the Pencil runtime supports them reliably; otherwise use clearly ordered sequential frames.

## Input Boundary

Read only:

- Source EI + UC product truth.
- Reviewed Low-Fi evidence for the selected candidate directions.
- `wireframes/0N-[slug].md §D` prototype specification, including Function Visibility Matrix and state sequence.
- Existing manifest rows for this EI.

Do not read or invent WF allocation, FR, UX Flow, UI Blueprint, design tokens, or final visual direction. The renderer executes the specification; it does not decide function placement.

## Coverage

| EI class | Prototype requirement |
|---|---|
| Core | Render the top two reviewed Low-Fi directions. |
| Supporting | Render the winner only when interaction is non-trivial, contextual, state-heavy, progressive, or gesture-based. |
| Commodity | Skip when native convention is sufficient; record justification. |

## Neutral Foundation

- No brand color, final typography, gradient, glass, shadow polish, decorative imagery, or final component styling.
- Use realistic content lengths and data shapes so density and disclosure can be judged.
- Keep visual differences limited to what is necessary to understand state, selection, availability, and interaction.

## Per-Candidate State Sequence

Render every state specified by Step 5, from entry to primary outcome or recovery:

```text
EI-XXX / Prototype-A / P0  entry / initial availability
EI-XXX / Prototype-A / P1  user intent becomes clearer
EI-XXX / Prototype-A / P2  contextual or progressive functions appear
EI-XXX / Prototype-A / P3  primary decision / action
EI-XXX / Prototype-A / P4  outcome, confirmation, or recovery
```

Use as many `P<n>` states as the task requires; do not add empty frames to satisfy a count. Each transition records:

- user action or system event;
- functions appearing, disappearing, moving, or changing availability;
- progress preserved or discarded;
- recovery path;
- next state.

## Evidence Check

Before returning to Step 5, verify:

- Every required candidate and specified state has a manifest row and screenshot/render.
- State order is unambiguous and completes the documented task.
- Visibility matches the Function Visibility Matrix (`IMMEDIATE`, `CONTEXTUAL`, `PROGRESSIVE`, `SECONDARY`, `RARE`).
- Contextual functions appear only when their context exists.
- Required behavior and business rules remain intact.
- Neutral rendering permits comparison without visual-style bias.
- Touch/reachability and assistive-technology feasibility can be evaluated.
- No frame uses a premature `WF-XXX` or a new prototype ID prefix.

Invoke `mobile-ui-master-skill` with `mode=review`, target `prototype`. This is a Functional Prototype Evidence Check, not a new weighted design gate. On pass set `prototype_status = "reviewed"` and `prototype_review_status = "passed"`, then return to Project Docs Step 5 for stress tests, comparison, and the existing UX Direction Gate.
