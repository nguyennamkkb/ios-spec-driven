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
- State updated: `pencil.lowfi_status = "rendered"`

## UX Direction Gate handoff

After Low-Fi rendering, invoke `mobile-ui-master-skill` with `mode=review` (or use Wireframe Gate scoring) to score each concept. Gate evaluates:

- Concept rationale (text)
- Low-Fi render evidence (visual composition)

Direction with highest score = recommendation. User may override with explicit reason.
