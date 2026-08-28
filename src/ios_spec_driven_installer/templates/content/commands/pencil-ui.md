---
description: Render Pencil UI from design specification and run visual fidelity review (3 modes: --lowfi, --highfi, --review). Separate pipeline from /ios-project-docs.
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
---

# COMMAND: Pencil UI Rendering & Review

Render the design specification into Pencil visual artifacts and validate fidelity. This is a **separate pipeline** from `/ios-project-docs` — it consumes the UI Design Blueprint produced by Step 8 and visualizes it.

## Philosophy

```text
Project Docs = reasoning + specification
Pencil       = visual execution
Review       = fidelity validation
```

Pencil does NOT decide UX. Pencil materializes design intent that was reasoned earlier.

## Options (parse from $ARGUMENTS)

- `--lowfi`: Render divergent concepts (A/B/C) BEFORE UX Direction Gate. Neutral foundation, no visual polish.
- `--highfi`: Render approved WF with Visual Direction Contract applied. All states + variants.
- `--review`: Validate rendered Pencil artifact via `mobile-ui-master-skill` `mode=review`. Detect First Glance inversion, hierarchy disruption, state indistinguishability.
- `<project-name>` (positional arg): project directory name
- `--auto`: auto-detect mode from state (default if no flag specified)

**Examples**:
```
/pencil-ui MyApp --lowfi
/pencil-ui MyApp --highfi
/pencil-ui MyApp --review
/pencil-ui MyApp            # auto-detect from state
```

## State Detection (auto mode)

If no flag specified, read `.project-docs-state.json.pencil` block:

```text
lowfi_status: pending  → invoke --lowfi
lowfi_status: rendered  → invoke --review on low-fi
highfi_status: pending  → invoke --highfi
highfi_status: rendered → invoke --review on high-fi
review_status: passed   → all done (no-op)
```

## Workflow

### Phase 1: Setup (all modes)

1. Read `.project-docs-state.json` — verify upstream doc-sets approved.
2. Check `pencil` block — determine current status.
3. Invoke `mobile-ui-pencil-renderer` skill with mode flag.

### Phase 2: Rendering (--lowfi or --highfi)

For each EI (--lowfi) or WF (--highfi):

1. **Read design specification**:
   - --lowfi: EI-XXX + Concept A/B/C + UC + UX Goal
   - --highfi: UI Blueprint + VD-XXX + WF-XXX + UC + EI + FR + UX Flow

2. **Open/create Pencil document**:
   - New doc if not exists
   - Apply foundation (neutral for low-fi, Visual Direction tokens for high-fi)

3. **Render frames**:
   - --lowfi: `<EI-XXX> / <Concept-A/B/C> / lowfi` per concept
   - --highfi: `<WF-XXX> / <Screen Name>` + states + variants

4. **Save screenshots** for review.

5. **Update state**:
   - `--lowfi` complete: `pencil.lowfi_status = "rendered"`
   - `--highfi` complete: `pencil.highfi_status = "rendered"`

### Phase 3: Review (--review)

1. Invoke `mobile-ui-master-skill` with `mode=review`.
2. Receive Review Gate score + findings (BLOCKER / HIGH / MEDIUM / LOW).
3. **If BLOCKER** → apply revisions, iterate (see `mobile-ui-pencil-renderer/references/revision-protocol.md`).
4. **If HIGH** → user decision: fix or USER OVERRIDE.
5. **If no BLOCKER** → `pencil.review_status = "passed"`, `pencil.approved_at = <ISO>` (after user Approve).

### Phase 4: Loop-back on Upstream Issues

If `mode=review` detects issue that cannot be fixed in Pencil:

| Issue | Loop-back |
|---|---|
| First Glance thesis sai | Experience Model — reopen EI allocation |
| Composition không realize EI | Wireframe — reopen UX Direction Gate |
| Behavior thiếu | UC + FR — update UC, derive FR |
| State transition thiếu | UX Flow — add state coverage |
| Visual language yếu | UI Design — revise VD-XXX |
| Chỉ visual polish | Pencil edit trực tiếp (no loop-back) |

**Stop rendering. Report loop-back request. Do NOT silently modify spec.**

## Pencil Naming Convention

All Pencil artifacts use canonical naming (from `project-docs-contract` §Pencil Naming Convention):

| Artifact | Pattern |
|---|---|
| Pre-selection Low-Fi | `EI-XXX / Concept-A / lowfi` |
| Approved Wireframe | `WF-XXX / Screen Name` |
| State | `WF-XXX / state-name` |
| Variant | `WF-XXX / variant-name` |
| Component | `COMP / Name` |
| Visual Direction | `VD-XXX / Mood Name` |

## Rules

- **Pencil MUST NOT allocate EI/WF/VD IDs** — workflow responsibilities.
- **Pencil MUST NOT modify upstream silently** — loop-back request if issue detected.
- **Pencil MUST invoke `mode=review`** after rendering.
- **Pencil MUST NOT invoke `mode=ui`** — `mode=ui` re-decides design.
- **Pencil naming MUST obey contract** — canonical patterns only.

## Next Steps (after /pencil-ui complete)

If `--review` passes:
```text
Visual Status of UI_Design.md → "Render-Validated"
Move to /ios-project-docs MyApp --continue (Step 9 Roadmap)
```

If `--review` fails:
```text
Apply revisions OR raise loop-back request
```

## Files

| File | Purpose |
|---|---|
| `skills/mobile-ui-pencil-renderer/SKILL.md` | Renderer skill (workflow contract) |
| `skills/mobile-ui-pencil-renderer/references/pencil-naming.md` | Pencil naming reference |
| `skills/mobile-ui-pencil-renderer/references/lowfi-rendering.md` | Low-Fi rendering protocol |
| `skills/mobile-ui-pencil-renderer/references/highfi-rendering.md` | High-Fi rendering protocol |
| `skills/mobile-ui-pencil-renderer/references/revision-protocol.md` | Revision loop workflow |
| `skills/mobile-ui-pencil-renderer/templates/pencil-review-report.md` | Review report template |
| `skills/mobile-ui-master-skill/SKILL.md §0.4` | `mode=review` invocation contract |
| `skills/mobile-ui-master-skill/SKILL.md §18.3` | Review Gate rubric |
| `skills/project-docs-contract/SKILL.md §Pencil Naming Convention` | Canonical naming rules |
| `skills/project-docs-contract/SKILL.md §Pencil Handoff Rules` | Responsibility split |
| `skills/project-docs-contract/SKILL.md §Loop-back Rules` | Loop-back cases |
