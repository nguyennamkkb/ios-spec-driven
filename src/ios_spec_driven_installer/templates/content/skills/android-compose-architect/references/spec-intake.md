# Reading the spec to build Android code

The spec describes behaviour in neutral words (`glossary.md`). This file says how to turn it into Kotlin and Compose. Values marked (verify) were not exercised on a shipped project yet; confirm them against the current Android documentation before relying on them.

## Read order

1. `spec/01-prd.md` — confirm `platforms:` contains `android`; note the minimum API level `NFR`, the targets, the releases.
2. `spec/02-design-direction.md` and `02-components.md` — the tokens `TOK` (with their Figma variable ids) and components `CMP`.
3. The screen being built: `03-screens/SCR-NN-*.md`, `04-wireframes/WF-SCR-NN-*.md`, the edges `FL.E` in `05-flows.md` that name it, the `FR` entries of its blocks in `06-logic/`, and the phase in `07-roadmap.md` that schedules it.
4. Figma: the screen's section (`Figma:` node id) for appearance — colour, type, layout, drawn states. Behaviour comes from the spec. A disagreement is a change request.

## Neutral term → Android

| Spec term | Android |
|---|---|
| `phone` | the app module |
| `wearable` | Wear OS module |
| `widget` | App Widget with Jetpack Glance |
| `ongoing-activity` | ongoing notification |
| `modal` / `modal-full` | modal bottom sheet or dialog / full-screen dialog |
| `push`, `pop`, `tab`, `replace`, `dismiss` | the navigation host operations of `references/structure.md` |
| `open-app` | an intent into the app, with the `handoff-payload` as extras |
| `shared-storage` | a database or DataStore the widget and wearable read |
| `permission-manifest` | manifest declarations plus run-time requests |
| `min-touch-target` | 48 px (the profile's value) |
| `text-scaling` | text in `sp`; layouts survive the largest font scale |
| `screen-reader` | TalkBack: `contentDescription` and semantics from the spec's labels |
| `reduced-motion` | read the animation scale and replace motion with the spec's variant |
| Text roles (`display` … `caption-s`) | the typography styles in `profiles/android.md` §4 |

`px` in the spec is a logical unit: 1 px in a 1× Figma frame is 1 dp. Text is `sp`.

## Per screen

- **States.** `UiState` has one case per row of the screen's `## States` table. `loading` shows the placeholder layout the wireframe draws, not a spinner invented in code.
- **Blocks.** Each functional block `SCR-NN.BNN` becomes a composable named for its function; its actions are lambdas on the screen, handled in the ViewModel. An action's `→ SCR-NN`, `→ FBK-NN` or `→ data:` result is the ViewModel's behaviour; do not add results the block does not state.
- **Copy.** Strings are quoted verbatim from `## Copy`; keys become resource names.
- **Access.** `Access: plus-locked` blocks render the locked state the spec describes and route taps as specified.
- **Capability.** A block that names a permission or capability gets its manifest entry and a run-time request flow that follows the spec's priming and denial behaviour.
- **Haptics and motion.** Use the haptic kind and `motion.*` token the delight moment names; give every motion its `reduced-motion` variant.
- **Images.** Export from Figma at the densities the project uses (or as vector when the asset is a drawable); names from `04-wireframes/_assets.md`. Check no export is empty (a hidden instance exports blank — export its main component).

## Tokens

Read variables and styles from Figma (`get_design_system`) into the theme files: colour roles with light and dark schemes, typography from the text roles, spacing and shape scales. Never add a token that has no Figma variable; never hard-code a value a token covers.

## Navigation

One navigation host. Routes are a sealed type or typed objects, one per screen. Each `FL.E` becomes a named navigator function; `Nav` values map through `profiles/android.md` §9. A `modal-full` or `replace` destination always has an edge out.

## Tests

One ViewModel test per `AC`. Name tests after the `FR` id. UI tests only for the screens a change touched.

## Not building

Anything outside the declared targets and the roadmap phase in progress. Record gaps as change requests.
