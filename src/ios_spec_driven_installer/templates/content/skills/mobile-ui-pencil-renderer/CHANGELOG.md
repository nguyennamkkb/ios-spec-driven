# Changelog

## 1.4.0 — Concept Sprint Integration (v2.3 Concept-First)

- Added `--concept` action: renders Concept Sprint product directions as rough concept boards (`PROJECT / Concept-X / board`) from persisted `Prototype_Concept.md`.
- Added `concept` phase plus `concept_status` / `concept_review_status` fields; auto-review routes to the new Concept Gate (mobile-ui-master §18.6).
- Added `references/concept-rendering.md`; direction selection stays user-owned via orchestrator (`concept_direction`) — the renderer never picks a winner.
- Re-pointed all handoff steps to the merged Step 3 (3B concept → 3C low-fi → 3D prototype → 3H high-fi) of the six-step v2.3 pipeline.
- State schema extended in place: `handoff_step: 3 | null`, phase enum `idle | concept | lowfi | prototype | highfi | complete`.

## 1.3.0 — Functional Prototype Sprint

- Added resumable `--prototype` rendering between reviewed Low-Fi and the Step 5 UX Direction Gate.
- Added neutral state-sequence rendering and canonical `EI-XXX / Prototype-X / P<n>` naming without a new workflow ID prefix.
- Added target-specific prototype state, manifest evidence, review reporting, and revision handling.
- Added `references/prototype-rendering.md`; function placement remains owned by Step 5 reasoning, not the renderer.

## 1.2.0 — Screen Value and Anti-Boxing Review

- Added the Creative Information Composition reference to both Low-Fi and High-Fi review inputs.
- Review now checks screen value, purposeful whitespace, empty/overloaded states, and semantic justification for visible containers.
- Boxed/card-stack composition that obscures meaning is treated as a gate failure instead of visual polish feedback.

## 1.1.0 — Resumable Step 5 / Step 8 Handoffs

- Split Low-Fi and High-Fi render/review state so a passed Low-Fi check cannot mark the full Pencil pipeline complete.
- Added explicit Step 5 and Step 8 handoff fields, target-specific prerequisites, selective per-frame reads, and deterministic auto-mode routing.
- Added persistent `pencil/Pencil_Manifest.md` evidence for each EI concept and WF/state/variant.
- Added Pencil CLI adapter fallback when host-provided Pencil MCP is unavailable.
- Defined metadata ownership: only final approved High-Fi review may change `UI_Design.md` Visual Status to `Render-Validated`; specification bodies remain read-only.
- Blocked Roadmap until High-Fi review, approval timestamp, manifest evidence, and UI metadata agree.

## 1.0.0 — Pencil MCP Renderer Skill (initial release)

**Project Docs Workflow v2.1 — Pencil integration milestone.**

This is the first release of `mobile-ui-pencil-renderer`. It is invoked by the new `/pencil-ui <project>` command (separate from `/ios-project-docs`).

### Skill structure

```
mobile-ui-pencil-renderer/
├── SKILL.md
├── CHANGELOG.md
├── references/
│   ├── pencil-naming.md          — Canonical naming patterns (obeys contract)
│   ├── lowfi-rendering.md        — Low-Fi protocol (before UX Direction Gate)
│   ├── highfi-rendering.md       — High-Fi protocol (after UI Blueprint approved)
│   └── revision-protocol.md      — Revision loop workflow
└── templates/
    └── pencil-review-report.md   — Review Gate output template
```

### What this skill does

- **Low-Fi rendering** (`--lowfi`): Render divergent concepts (A/B/C) in Pencil BEFORE UX Direction Gate. Neutral foundation (no visual polish) — tests composition, scan, density, hierarchy.
- **High-Fi rendering** (`--highfi`): Render approved WF with Visual Direction Contract applied. All states + variants per Component Specification.
- **Review** (`--review`): Invoke `mobile-ui-master-skill` with `mode=review` to validate visual fidelity against EI + WF + UI Blueprint + VD.

### What this skill MUST NOT do

- Allocate `EI-XXX` / `WF-XXX` / `VD-XXX` IDs (these are workflow responsibilities).
- Silently modify upstream spec (UC, EI, WF, FR, UX Flow, VD, UI Blueprint).
- Call `mobile-ui-master-skill` with `mode=ui` (would re-decide design → drift from approved spec).
- Create new ID prefixes like `LF-XXX` or `WC-XXX` (use local labels `Concept-A/B/C` within EI scope).

### Cross-pipeline architecture

```
Project Docs Pipeline (Step 1-9)
    ↓ handoff at Step 5 (Low-Fi) + Step 8 (High-Fi)
Pencil Design Pipeline (/pencil-ui command)
    ↓ handoff after Review Gate passes
Implementation Pipeline (Roadmap → iOS Spec → SwiftUI)
```

### Pencil canonical naming (canonical from contract)

| Artifact | Pattern | Example |
|---|---|---|
| Pre-selection Low-Fi | `EI-XXX / Concept-A / lowfi` | `EI-007 / Concept-A / lowfi` |
| Approved Wireframe | `WF-XXX / Screen Name` | `WF-013 / Style Selection` |
| State | `WF-XXX / state-name` | `WF-013 / default`, `WF-013 / selected` |
| Adaptive variant | `WF-XXX / variant-name` | `WF-013 / compact`, `WF-013 / tablet` |
| Component | `COMP / Name` | `COMP / PrimaryButton` |
| Visual Direction | `VD-XXX / Mood Name` | `VD-001 / Calm Editorial` |

### State integration

Adds minimal `pencil` block to `.project-docs-state.json`:

```json
{
  "pencil": {
    "lowfi_status": "pending | rendered | reviewed",
    "highfi_status": "pending | rendered | reviewed",
    "review_status": "pending | passed | failed",
    "approved_at": "<ISO timestamp or null>"
  }
}
```

Pencil document/file remains source of truth for visual artifact. State file only tracks progress.

### References

- `mobile-ui-master-skill §0.4 mode=review` — invocation contract
- `mobile-ui-master-skill §18.3 Review Gate` — review rubric (9 dimensions, 7 hard fail)
- `project-docs-contract §Pencil Naming Convention` — canonical naming rules
- `project-docs-contract §Pencil Handoff Rules` — responsibility split
- `project-docs-contract §Loop-back Rules` — when to escalate upstream

### Loop-back (when Pencil review detects upstream issue)

| Phát hiện | Loop về |
|---|---|
| First Glance thesis sai | Experience Model |
| Composition không realize EI | Wireframe |
| Behavior thiếu | UC + FR |
| State transition thiếu | UX Flow |
| Visual language yếu | UI Design |
| Ch� visual polish | Pencil edit trực tiếp (no loop) |
