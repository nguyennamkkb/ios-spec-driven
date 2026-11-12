# Reading the spec to build SwiftUI code

The spec describes behaviour in neutral words (`glossary.md`). This file says how to turn it into Swift and SwiftUI. It adds to the rules of `SKILL.md`; it does not replace them.

## Read order

1. `spec/01-prd.md` — confirm `platforms:` contains `ios` (or is absent: default `ios`); note the minimum OS `NFR`, the targets, the releases.
2. `spec/02-design-direction.md` and `02-components.md` — tokens `TOK` (with Figma variable ids) and components `CMP`.
3. The screen being built: `03-screens/SCR-NN-*.md`, `04-wireframes/WF-SCR-NN-*.md`, the edges `FL.E` in `05-flows.md` that name it, the `FR` entries of its blocks in `06-logic/`, and the phase in `07-roadmap.md` that schedules it.
4. Figma: the screen's section (`Figma:` node id) for appearance; behaviour comes from the spec. A disagreement is a change request.

## Neutral term → iOS

| Spec term | iOS |
|---|---|
| `phone` | the app target |
| `wearable` | watchOS app target |
| `widget` | WidgetKit extension |
| `ongoing-activity` | Live Activity |
| `modal` / `modal-full` | `sheet` / `fullScreenCover` |
| `push`, `pop`, `tab`, `replace`, `dismiss`, `open-app` | `references/navigation.md` router functions |
| `shared-storage` | App Group container |
| `permission-manifest` | `Info.plist` usage strings and entitlements |
| `min-touch-target` | 44 px (the profile's value) |
| `text-scaling` | Dynamic Type |
| `screen-reader` | VoiceOver labels and traits |
| `reduced-motion` | Reduce Motion variant per motion kind |
| Text roles (`display` … `caption-s`) | the text styles in `profiles/ios.md` §4 |

`px` in the spec is a logical unit: 1 px in a 1× Figma frame is 1 pt.

## Per screen

- **States.** One preview and one `ViewState` case per row of the screen's `## States` table; no invented state.
- **Blocks.** Each functional block `SCR-NN.BNN` becomes a subview named for its function; an action's result (`→ SCR-NN`, `→ FBK-NN`, `→ data:`) is the ViewModel's or router's behaviour, nothing more.
- **Copy.** Quoted verbatim from `## Copy`; the `area.screen.element` keys are the localization keys.
- **Capability.** A block that names a permission gets its `Info.plist` usage string (text from `system.permission.<name>`) and the priming and denial behaviour the spec states.
- **Images and tokens** come from Figma, never from screenshots: tokens from variables and styles, images exported as PNG 1x/2x/3x under the names of `04-wireframes/_assets.md`; check no export is empty.

## Not building

Anything outside the declared targets and the roadmap phase in progress. Record gaps as change requests.
