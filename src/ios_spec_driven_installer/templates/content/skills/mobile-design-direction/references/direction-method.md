# Direction method

How to distil the design direction from the screens the user has already drawn in Figma, state it as rules that arbitrate, and keep the decision trail. Everything here is product-level: it shapes how the whole app reads and behaves, and it never describes a specific screen — screens are `mobile-screens`' job, layout is `mobile-wireframe`'s.

## 1. Locked vs free

| Locked (never changed by the direction) | Free (what the direction states) |
|---|---|
| Features, priorities and releases (`01-prd`) | Mental model the app presents |
| Targets and their limits | Gesture vocabulary and signature gestures |
| NFRs: accessibility, privacy, performance | Information pacing |
| Platform conventions users rely on (Back, `modal` layers, system gestures) | Motion personality |
| | Visual personality (the levers in section 5) |

A direction that needs a locked item to change is not a direction — it is a `CR` against the PRD.

## 2. From observation to principle

The drawn screens already hold the direction; this step names it. Work in three passes and keep them apart:

1. **Observe** — what the screens actually do, each line with the node ids where it shows: "every screen opens on one oversized number (`12:40`, `18:2`)", "no card has a border; groups are separated by 24 px of air (`12:51`, `20:7`)". Facts only, no judgement.
2. **Pattern** — an observation seen on **≥ 2 screens** is a pattern. One occurrence is an accident until the user says otherwise.
3. **Principle** — the user gives the *why* behind each pattern they keep and what it must never become. That becomes a `DD`: an arbitration sentence, Do and Don't, `Evidence:` with ≥ 2 node ids. A pattern the user disowns is listed as a fix in `00-figma-todo.md`, not turned into a principle.

Name the direction along the axes below; any axis the drawn screens do not show yet is an open question, never a guess:

- **Mental model** — object-centric · outcome-centric · guided / coach · ambient · workspace / canvas
- **Gesture vocabulary** — the tap / swipe / hold / drag repertoire plus 1–2 signature gestures
- **Information pacing** — context-first · outcome-first · progressive disclosure
- **Motion personality** — snappy · fluid · theatrical · utilitarian
- **Navigation model** — tab · drill-down · hub-and-spoke · gesture-first. The concrete structure is decided later by `mobile-flow`.

## 3. Anti-default check

- [ ] The direction is not a default theme: system blue, grey cards and 16 px everywhere are a choice only when the screens show it and the user confirms it.
- [ ] It names its **structural bet**: what it assumes users want, and what it sacrifices.
- [ ] It names **≥ 1 quantified anti-goal** — a measurable prohibition ("at most 2 type families", "no gradient behind text", "≤ 1 accent colour per view"). "Modern, minimal, smooth" fits every app and proves nothing.
- [ ] Positioning cites ≥ 1 `MKT` (or an `Assumption:` competitor line when `market: skipped`).

## 4. Identity Statement

One paragraph answering: *"If a user saw this app with the logo hidden, what would they recognise as unlike any competitor?"* Then three signatures, each pointing at the node ids where it already shows:

1. **Visual signature** — a compositional or stylistic device.
2. **Interaction signature** — a gesture, transition or feedback pattern.
3. **Structural signature** — a persistent information device (running context bar, ambient progress, living summary).

Each signature must be feasible with the native components of every selected platform and stay within `platform-guidelines` basics: a signature is never a non-standard navigation or a hidden gesture with no visible alternative.

## 5. Personality levers

Place the direction on each lever from what the screens show:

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

## 6. Interaction rules

The rules every later screen and Figma frame obeys. Each is stated once, with the node id of an example when one exists, or as a gap in `00-figma-todo.md`:

- **Tappable text** — how a text that acts looks different from one that only reads (weight, colour, chevron, underline).
- **Hit targets** — ≥ 44 × 44 px, also for icon-only and inline controls.
- **Navigation chrome** — which screens show a tab bar, a navigation bar, a back control, a close control; what a sheet's top edge carries.
- **Dismissal** — how a sheet, the keyboard and a dialog close (swipe, tap outside, a named control).
- **Paid lock** — when `01-prd` sells a paid plan: how a locked feature looks to a free user and what a tap does.

## 7. Stress test (before presenting)

Invoke the `mobile-ui-master` skill with `mode=review target=concept` on the drawn screens and the draft principles, and answer:

- Does it still work if imagery is slow or missing?
- Does it survive 30–50 % longer copy and the `largest-text` size?
- Does it hold at compact width (phone SE class) and in the second appearance?
- Are loading, empty and error states still coherent with the mental model?
- Does its elegance depend on a custom gesture with no visible alternative?
- Does it carry to every declared target (tinted widgets, small watch faces)?

Each failure becomes a `DD` Don't, an interaction rule, or a row in `00-figma-todo.md`.

## 8. Recording the decision

Record in `## 2. Visual positioning`:

```markdown
**Direction:** <name> — confirmed by the user on YYYY-MM-DD from <n> screens in <file name>. Reason: <user's why>
```

Patterns the user rejected are listed once under `### Rejected patterns` (pattern · node ids · why) so they are not re-derived later.
