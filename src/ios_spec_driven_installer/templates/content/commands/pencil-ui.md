---
description: Render Pencil Concept Board, Low-Fi, Functional Prototype, or High-Fi evidence and run target-specific review. Separate resumable pipeline from /ios-project-docs.
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
---

# COMMAND: Pencil UI Rendering & Review

Render the current Project Docs handoff into Pencil visual artifacts and validate fidelity. This is a **separate, resumable pipeline** from `/ios-project-docs`: Concept Board consumes persisted Step 3B product directions; Low-Fi consumes persisted Step 3C concepts; Functional Prototype consumes persisted Step 3D function/state reasoning; High-Fi consumes the approved Step 3G UI Blueprint.

## Philosophy

```text
Project Docs = reasoning + specification
Pencil       = visual execution
Review       = fidelity validation
```

Pencil does NOT decide UX. Pencil materializes design intent that was reasoned earlier.

## Options (parse from $ARGUMENTS)

- `--concept`: Render Concept Sprint product directions as rough concept boards (1–2 key screens per direction). Structure-level fidelity; run Concept Gate §18.6.
- `--lowfi`: Render divergent concepts (A/B/C) BEFORE UX Direction Gate. Neutral foundation, no visual polish.
- `--prototype`: Render Step 3D prototype candidates as neutral state sequences before UX Direction Gate.
- `--highfi`: Render approved WF with Visual Direction Contract applied. All states + variants.
- `--review`: Validate rendered Pencil artifact via `mobile-ui-master` `mode=review`. Detect First Glance inversion, hierarchy disruption, state indistinguishability.
- `<project-name>` (positional arg): project directory name
- `--auto`: auto-detect mode from state (default if no flag specified)

**Examples**:
```
/pencil-ui MyApp --concept
/pencil-ui MyApp --lowfi
/pencil-ui MyApp --prototype
/pencil-ui MyApp --highfi
/pencil-ui MyApp --review
/pencil-ui MyApp            # auto-detect from state
```

## State Detection (auto mode)

If no flag is specified, read the `pencil` block in `.project-docs-state.json`:

```text
phase=concept + concept_status=requested|in_progress → invoke --concept
phase=concept + concept_status=rendered              → invoke --review with review_target=concept
phase=lowfi  + lowfi_status=requested|in_progress → invoke --lowfi
phase=lowfi  + lowfi_status=rendered              → invoke --review with review_target=lowfi
phase=prototype + prototype_status=requested|in_progress → invoke --prototype
phase=prototype + prototype_status=rendered              → invoke --review with review_target=prototype
phase=highfi + highfi_status=requested|in_progress → invoke --highfi
phase=highfi + highfi_status=rendered              → invoke --review with review_target=highfi
phase=complete + review_status=passed + approved_at → all done (no-op)
phase=idle                                             → return control to /ios-project-docs
```

Never jump from a passed Concept or Low-Fi review to direction selection, UX Direction Gate, or High-Fi. Project Docs must first resume Step 3, record the user-selected `concept_direction`, specify/render/review Functional Prototypes where required, run stress tests + UX Direction Gate, allocate WF-XXX, and complete 3G–3H.

## Workflow

### Phase 1: Setup (all modes)

1. Read `.project-docs-state.json` and verify prerequisites for the requested target only:
   - Concept: PRD, UC, and EI approved; product directions persisted in `Prototype_Concept.md`; Step 3B handoff requested.
   - Low-Fi: PRD, UC, and EI approved; canonical concept §B persisted; Step 3C handoff requested.
   - Prototype: reviewed Low-Fi evidence plus canonical Function Visibility Matrix and state sequences in wireframe §D; Step 3D prototype handoff requested.
   - High-Fi: PRD, UC, EI, WF, UI Blueprint approved and Prototype Concept direction recorded; Step 3H handoff requested.
   - Review: corresponding render status is `rendered` and manifest evidence exists.
2. Check `pencil` block — determine current status.
3. Verify a Pencil runtime: Pencil MCP when supplied by the host, otherwise the installed `pencil-design` CLI adapter.
4. Invoke `mobile-ui-pencil-renderer` skill with mode flag and target.

### Phase 2: Rendering (--concept, --lowfi, --prototype, or --highfi)

For each product direction (`--concept`), each EI (`--lowfi` / `--prototype`), or each WF (`--highfi`):

1. **Read design specification selectively for the current domain/frame**:
   - --concept: approved PRD (research + competitors) + UC Goal Flows + EI classes + persisted directions in `Prototype_Concept.md`.
   - --lowfi: matching EI-XXX + persisted Concept A/B/C in `wireframes/0N-[slug].md §B` + source UC/UX Goal.
   - --prototype: matching EI/UC + reviewed Low-Fi evidence + persisted prototype candidates, Function Visibility Matrix, and state sequence in §D.
   - --highfi: matching UI spec + VD subset + WF-XXX + source EI/UC + relevant FR/UX Flow.

2. **Open/create Pencil document**:
   - New doc if not exists
   - Apply foundation (rough/neutral for concept boards and low-fi, Visual Direction tokens for high-fi)

3. **Render frames**:
   - --concept: `PROJECT / <Concept-A/B/C> / board` per direction (1–2 key screens each)
   - --lowfi: `<EI-XXX> / <Concept-A/B/C> / lowfi` per concept
   - --prototype: `<EI-XXX> / <Prototype-A/B> / <P0/P1/...>` per specified state
   - --highfi: `<WF-XXX> / <Screen Name>` + states + variants

4. **Save screenshots** for review.

5. **Update state**:
   - At start: target status = `in_progress`.
   - `--concept` complete: `pencil.concept_status = "rendered"`, `review_target = "concept"`.
   - `--lowfi` complete: `pencil.lowfi_status = "rendered"`, `review_target = "lowfi"`.
   - `--prototype` complete: `pencil.prototype_status = "rendered"`, `review_target = "prototype"`.
   - `--highfi` complete: `pencil.highfi_status = "rendered"`, `review_target = "highfi"`.
   - Add evidence paths and Pencil frame names to `pencil/Pencil_Manifest.md`.

### Phase 3: Review (--review)

1. Resolve `review_target` from state (`concept`, `lowfi`, `prototype`, or `highfi`) and invoke `mobile-ui-master` with `mode=review` using the target-specific input set.
2. Receive Review Gate score + findings (BLOCKER / HIGH / MEDIUM / LOW).
3. **If BLOCKER** → apply revisions, iterate (see `mobile-ui-pencil-renderer/references/revision-protocol.md`).
4. **If HIGH** → user decision: fix or USER OVERRIDE.
5. **If no BLOCKER**:
   - Concept: set `concept_status = "reviewed"`, `concept_review_status = "passed"`; keep aggregate `review_status = "pending"` and `approved_at = null`; return to `/ios-project-docs --continue` for direction selection (records `concept_direction`).
   - Low-Fi: set `lowfi_status = "reviewed"`, `lowfi_review_status = "passed"`; keep aggregate `review_status = "pending"` and `approved_at = null`; return to `/ios-project-docs --continue` for UX Direction Gate.
   - Prototype: set `prototype_status = "reviewed"`, `prototype_review_status = "passed"`; keep aggregate `review_status = "pending"` and `approved_at = null`; return to Step 3E for stress tests, comparison, and UX Direction Gate.
   - High-Fi: set `highfi_status = "reviewed"`, `highfi_review_status = "passed"`; after explicit user approval set aggregate `review_status = "passed"`, `approved_at = <ISO>`, `phase = "complete"`, clear `handoff_step`/`review_target`, update manifest, and change only `UI_Design.md` Visual Status metadata to `Render-Validated`.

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
| Concept Sprint board | `PROJECT / Concept-A / board` |
| Pre-selection Low-Fi | `EI-XXX / Concept-A / lowfi` |
| Functional Prototype state | `EI-XXX / Prototype-A / P0` |
| Approved Wireframe | `WF-XXX / Screen Name` |
| State | `WF-XXX / state-name` |
| Variant | `WF-XXX / variant-name` |
| Component | `COMP / Name` |
| Visual Direction | `VD-XXX / Mood Name` |

## Rules

- **Pencil MUST NOT allocate EI/WF/VD IDs** — workflow responsibilities.
- **Pencil MUST NOT modify upstream silently** — loop-back request if issue detected.
- **The only direct upstream write allowed** is the metadata-only `UI_Design.md` Visual Status transition after final High-Fi approval.
- **Pencil MUST invoke `mode=review`** after rendering.
- **Pencil MUST NOT invoke `mode=ui`** — `mode=ui` re-decides design.
- **Pencil naming MUST obey contract** — canonical patterns only.

## Next Steps (after /pencil-ui complete)

If `--review` passes:
```text
Visual Status of UI_Design.md → "Render-Validated"
Move to /ios-project-docs MyApp --continue (Step 6 Roadmap)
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
| `skills/mobile-ui-pencil-renderer/references/concept-rendering.md` | Concept board rendering protocol |
 `skills/mobile-ui-pencil-renderer/references/lowfi-rendering.md` | Low-Fi rendering protocol |
| `skills/mobile-ui-pencil-renderer/references/prototype-rendering.md` | Functional Prototype state-sequence protocol |
| `skills/mobile-ui-pencil-renderer/references/highfi-rendering.md` | High-Fi rendering protocol |
| `skills/mobile-ui-pencil-renderer/references/revision-protocol.md` | Revision loop workflow |
| `skills/mobile-ui-pencil-renderer/templates/pencil-review-report.md` | Review report template |
| `skills/mobile-ui-master/SKILL.md §0.4` | `mode=review` invocation contract |
| `skills/mobile-ui-master/SKILL.md §18.3` | Review Gate rubric |
| `skills/mobile-ui-master/SKILL.md §18.6` | Concept Gate rubric |
| `skills/project-docs-contract/SKILL.md §Pencil Naming Convention` | Canonical naming rules |
| `skills/project-docs-contract/SKILL.md §Pencil Handoff Rules` | Responsibility split |
| `skills/project-docs-contract/SKILL.md §Loop-back Rules` | Loop-back cases |
