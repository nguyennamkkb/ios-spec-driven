# Low-Fi Rendering Protocol

**When**: `--lowfi` mode, BEFORE UX Direction Gate (Step 5 of Wireframe Exploration)

## Goal

Test **composition** (structure, scan, density, hierarchy) — NOT visual polish.

If visual polish is removed, does composition still work? That is the test.

## Setup

- **Neutral foundation** — no color system, no glass/gradient, no shadow detail.
- **Basic typography hierarchy** — display / heading / body / caption with one weight each.
- **Minimal icon language** — placeholder boxes for icons.
- **Minimal decoration** — no illustration, no imagery (use grayscale blocks).

## Per-EI rendering rules

| EI Class | Concepts | Justification needed? |
|---|---|---|
| Core | all 3 (A/B/C) | No (mandated) |
| Supporting | 2 (structurally distinct) | No (mandated) |
| Commodity | skip with justification | Yes |

**Commodity skip justification examples:**
- Native convention (e.g., standard login form, share sheet) — no meaningful structural alternative.
- System-level pattern (e.g., permission alert) — design space already constrained by platform.

## Per-frame content

Each Low-Fi frame shows:

```text
[WF Concept Frame — EI-XXX / Concept-A / lowfi]

Source:
  UC: UC-XXX
  EI: EI-XXX

First Glance anchor: <one-line perceptual thesis>
Scan trace: <5 numbered points>
Composition:
  - Hero region (zone A)
  - Engagement region (zone B)
  - Discovery region (zone C)
  - Utility region (zone D)
Content zones:
  - <list of content blocks with size hints>
Interaction:
  - Tap <element>
  - Swipe <direction>
  - Confirm at <zone>
Density:
  - Estimated content density (sparse / medium / dense)
  - Reachability (one-hand / two-hand)
```

## Quality bar

After rendering, self-check each frame:

- [ ] First Glance clear (in 1-2 seconds)
- [ ] Scan trace coherent (no competing focal points)
- [ ] Density realistic (not overcrowded)
- [ ] Reachability acceptable (one-hand usable if relevant)
- [ ] No premature visual styling
- [ ] Naming follows contract (`EI-XXX / Concept-A / lowfi`)

## Output

- Pencil document with all rendered concepts
- Screenshots saved for UX Direction Gate review
- `pencil/Pencil_Manifest.md` updated with one evidence row per required concept
- State updated: `pencil.lowfi_status = "rendered"`, `pencil.review_target = "lowfi"`

## UX Direction Gate handoff

After Low-Fi rendering, invoke `mobile-ui-master-skill` with `mode=review`, target `lowfi`, to validate that the neutral evidence is complete and usable. On pass set `lowfi_status = "reviewed"` and `lowfi_review_status = "passed"`; do not set aggregate `review_status` or `approved_at`.

Then resume Project Docs Step 5. It selects Functional Prototype candidates and persists their Function Visibility Matrix + state sequences before the next Pencil handoff. Do not run the UX Direction Gate yet.

- Core EI prototypes the top two reviewed Low-Fi directions.
- Supporting EI prototypes the winner only when interaction is non-trivial/contextual/state-heavy/progressive/gesture-based.
- Commodity EI may skip with justification.

After Functional Prototype evidence passes its target check, Step 5 runs stress tests, comparison, and the existing weighted UX Direction Gate.
