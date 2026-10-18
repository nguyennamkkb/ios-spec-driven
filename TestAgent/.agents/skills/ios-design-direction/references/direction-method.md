# Direction method

How to produce style directions that genuinely differ, choose one, and keep the decision trail. Everything here is product-level: it shapes how the whole app reads and behaves, and it never describes a specific screen — screens are `ios-screens`' job, layout is `ios-wireframe`'s.

## 1. Locked vs free

| Locked (never changed by a direction) | Free (what a direction decides) |
|---|---|
| Features, priorities and releases (`01-prd`) | Mental model the app presents |
| Targets and their limits | Gesture vocabulary and signature gestures |
| NFRs: accessibility, privacy, performance | Information pacing |
| iOS platform conventions users rely on (Back, sheets, system gestures) | Motion personality |
| | Visual personality (the levers in section 6) |

A direction that needs a locked item to change is not a direction — it is a `CR` against the PRD.

## 2. Divergence quota

Propose **at least 3 directions** that differ in **structure**, on at least two of these axes:

- **Mental model** — object-centric · outcome-centric · guided / coach · ambient · workspace / canvas
- **Gesture vocabulary** — the tap / swipe / hold / drag repertoire plus 1–2 signature gestures the direction depends on (for example touch-and-hold to confirm, drag along an arc to rate)
- **Information pacing** — context-first · outcome-first · progressive disclosure
- **Motion personality** — snappy · fluid · theatrical · utilitarian
- **Navigation model** — tab · drill-down · hub-and-spoke · gesture-first. The concrete structure is decided later by `ios-flow`; here a direction only states which model it bets on.

**Not a difference:** color, gradient, glass, corner radius, card vs list styling. Three palettes on the same structure are one direction — regenerate.

## 3. Anti-default checklist (every direction)

- [ ] It does not start from a template (tab bar + list-detail, onboarding carousel, generic dashboard) unless it names 2 rejected alternatives and why they lost.
- [ ] It describes the entry path: cold start → first value, and whether splash / onboarding are needed and why.
- [ ] Each pattern choice names the alternative considered and why it lost.
- [ ] It is not a restyle of another direction.
- [ ] It does not copy a competitor's screen inventory; it derives from the PRD features.
- [ ] It names its **structural bet**: what it assumes users want, and what it sacrifices.
- [ ] It names **≥ 1 quantified anti-goal** — a measurable prohibition ("at most 2 type families", "no gradient on any surface behind text", "≤ 1 accent color per view"). "Modern, minimal, smooth" fits every app and proves nothing; reject it.
- [ ] It cites its research: `informed-by: references/visual-research/<batch>/ANALYSIS.md#Gx` and ≥ 1 `MKT` (or an `Assumption:` competitor line when `market: skipped`).

Any unchecked box → regenerate the direction.

## 4. Direction card

```markdown
#### Direction <letter> · <name that describes the idea, not an adjective>
informed-by: references/visual-research/b1-direction-<slug>/ANALYSIS.md#G1

- Mental model:
- Gesture vocabulary (signature gestures):
- Information pacing:
- Motion personality:
- Navigation bet:
- Entry path (cold start → first value):
- Structural bet (assumes / sacrifices):
- Anti-goal(s):
- Personality levers: density … · geometry … · contrast … · typography … · imagery … · whitespace … · layering … · motion …
- Fits best: PER-..
- Serves best / worst: F-.. / F-..
- On other targets: <how it carries to watch / widget / extension, or "iPhone only">
- Risk:
```

## 5. Identity Statement

One paragraph for the chosen direction answering: *"If a user saw this app with the logo hidden, what would they recognise as unlike any competitor?"* Then three signatures, one per axis:

1. **Visual signature** — a compositional or stylistic device.
2. **Interaction signature** — a gesture, transition or feedback pattern.
3. **Structural signature** — a persistent information device (running context bar, ambient progress, living summary).

Each signature must be feasible in SwiftUI and stay within HIG basics: a signature is never a non-standard navigation or a hidden gesture with no visible alternative.

## 6. Personality levers

Tune the chosen direction after the structure is set:

| Lever | Range |
|---|---|
| Density | sparse ↔ dense |
| Geometry | soft ↔ precise |
| Contrast | quiet ↔ dramatic |
| Typography | neutral ↔ expressive |
| Imagery | functional ↔ immersive |
| Whitespace | compact ↔ spacious |
| Layering | flat ↔ dimensional |
| Motion | restrained ↔ expressive |

Levers refine a direction; they never create one.

## 7. Stress test (before presenting)

Invoke the `mobile-ui-master` skill with `mode=review target=concept` on the directions, and answer for each:

- Does it still work if imagery is slow or missing?
- Does it survive 30–50 % longer copy and the largest Dynamic Type sizes?
- Does it hold at compact width (iPhone SE class) and in dark mode?
- Are loading, empty and error states still coherent with the mental model?
- Does its elegance depend on a custom gesture with no visible alternative?
- Is engineering effort proportional to user value?
- Does it carry to every declared target without breaking (tinted widgets, small watch faces)?

Drop or repair a direction that fails. Present only complete directions, without scores.

## 8. Selection and prune

The user chooses; never choose for them. Record in `## 2. Visual positioning`:

```markdown
**Chosen direction:** <name> — chosen by the user on YYYY-MM-DD. Reason: <user's why>
```

In the same turn:

1. Move every losing direction to the **Directions archive** table — one row each: name, why it was rejected, why the winner wins.
2. Delete the losers' full cards. Only the winner's card stays.
3. An idea from a loser may be adopted later only with a cite to its archive row.

A file holding more than one full direction card after selection is incomplete.
