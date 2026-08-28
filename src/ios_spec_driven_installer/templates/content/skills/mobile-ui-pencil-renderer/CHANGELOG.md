# Changelog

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
