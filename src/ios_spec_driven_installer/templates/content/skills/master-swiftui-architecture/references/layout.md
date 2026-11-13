# SwiftUI Layout (reference)

Companion to the `swiftui-layout` skill. Read this when building or reviewing any SwiftUI screen or component inside an architect task; invoke the `swiftui-layout` skill for the full stress-test matrix and extended patterns.

Goal: every screen is **right at the reference size** and **stays right** when anything changes (long strings, large text, small devices, iPad, rotation, keyboard, empty/huge data, RTL, loading/error).

Default target: iOS 17+. Mark iOS 18+ APIs explicitly.

## 1. Implementation mindset

1. Read the source: measurements, states, copy and behaviour come from the design/spec. Every value has a source (token, component constant, design measurement). No source → ask; never invent.
2. Split into layers: background, full-bleed canvas, chrome, overlay. Decide which may extend past the safe area.
3. Pick one sizing strategy per region: **Hug** (labels/buttons/chips), **Fill** (main region/column), **Fixed** (icons/avatars), **Proportional** (artwork/canvas), **Scroll** (overflow).
4. List the screen's variables and a behaviour for each (string length, Dynamic Type up to AX5, width 320–1366 pt, rotation, keyboard, item count, locale/RTL, loading/error/empty).
5. Build outside-in: layer frames → regions → components → content. Name who applies safe area and padding at every step.
6. Place overlays with pure geometry: `(size, target, safe rect, reserved rects) → CGRect`, unit-tested. No scattered hand-tuned `offset`s.
7. Stress-test with the matrix in §9, then self-review against §§4 and 8.

## 2. Layout model

Parent proposes a size; child chooses its own (may exceed → root of every overflow); parent places. Stacks size to their children; one oversized child oversizes the stack.

## 3. Layer architecture

| Layer | Contents | Safe area | Hit testing |
|---|---|---|---|
| Background | colour, gradient, glow, background image | `.ignoresSafeArea()` | no |
| Canvas | image, drawing, map, camera | extends under chrome | yes (content) |
| Chrome | nav bar, toolbar, tab bar, FAB | respects safe area | yes |
| Overlay | menu, tooltip, toast, drag handle | relative to canvas/chrome | yes |

Rules: background never sizes content; canvas never pushes chrome; chrome never overlaps canvas content without an explicit reserved rect; overlays are positioned by a pure function.

## 4. Hard rules (a violation is a bug)

**Images:** `.resizable()` on any scaling image; `scaledToFill`/`.fill` needs a bounding frame + `.clipped()`; cropped image needs `.contentShape(Rectangle())`; background image in `.background`/background layer, never sizes the content stack; decorative `.accessibilityHidden(true)`, background `.allowsHitTesting(false)`.

**Sizing:** no `UIScreen.main.bounds` (use `containerRelativeFrame`/`onGeometryChange`/`GeometryReader` in `.background`/`.overlay`); no fixed `frame(width:)`/`minWidth` that can exceed 320 pt (prefer `maxWidth`); labels use `minHeight` never fixed `height`; `@ScaledMetric` for sizes following text; no `.fixedSize()` on dynamic containers; every number from a token or named `private static let`.

**Horizontal rows:** one flexible element per `HStack`; ends get `.fixedSize()`; text has a long-string strategy (`lineLimit`+`truncationMode`, `layoutPriority`, or `ViewThatFits`/`AnyLayout`); N items ≥44 pt that can exceed 320 pt use `ScrollView(.horizontal)` at every size.

**Text:** `.fixedSize(horizontal:false, vertical:true)` only where parent caps height; changing numbers use `.monospacedDigit()`; long-copy/AX5 screens need a scroll path.

**Touch:** hit areas ≥44×44 pt (visible may be smaller via second frame + `contentShape`); no hit area cut by `.clipped()` or blocked by a decorative layer; handles never inside rotated/scaled containers.

**Show/hide & identity:** keep space → `.opacity`+`allowsHitTesting`+`accessibilityHidden`; collapse → `if`+`.transition`+animation; no `.if(condition)` extension (put condition in the modifier value); switching layouts keeping state → `AnyLayout`; loading button keeps size (label `.clear`, `ProgressView` in `.overlay`).

**Scroll/keyboard/sheets:** no `.frame(maxHeight:.infinity)` on `LazyVStack`/`List` children; last row never under bottom bar (`safeAreaInset(edge:.bottom)`/`contentMargins`); keyboard: pin top bar with `.ignoresSafeArea(.keyboard)`, only input row follows; lists with inputs use `.scrollDismissesKeyboard(.interactively)`; sheet's smallest detent never hides its controls.

**Gestures:** separate tap/long-press; observe without taking via `.simultaneousGesture`; container gesture never swallows child tap; cancel gesture when container size changes mid-gesture.

## 5. Standard patterns (essentials)

- **Full-bleed background:** `ZStack` with background layer `.ignoresSafeArea()`, content in `VStack`.
- **Toolbar:** `.toolbar` with `.principal`/`.confirmationAction`; auto-hide chrome via opacity.
- **Floating overlay (menu/toast/tooltip):** pure `MenuPlacement` function; clamp to safe rect; subtract reserved rects.
- **Zoom & pan:** `MagnificationGesture`+`DragGesture` with state; cancel on size change.
- **Free-form canvas:** each handle positioned absolutely, never inside rotated/scaled containers.
- **Keyboard-aware input:** pin top bar, input row follows keyboard, list uses `.scrollDismissesKeyboard`.

## 6. Accessibility & motion

- Dynamic Type up to AX5: `minHeight`, `@ScaledMetric`, scroll path.
- RTL: use leading/trailing, not left/right.
- Motion: respect `accessibilityReduceMotion`; transitions should be meaningful.

## 7. Quick diagnosis

| Symptom | Likely cause |
|---|---|
| Overflow/clipping | child chose larger than proposed; missing `.clipped()` |
| Layout jump on show/hide | `if` where space should be kept → use `.opacity` |
| Keyboard covers input | input row not following keyboard; missing `.scrollDismissesKeyboard` |
| Bottom bar stuck at the old keyboard height after an input overlay closes | screen under the overlay still follows the keyboard → `.ignoresSafeArea(.keyboard)` on it; only the overlay's input row follows |
| Touch target too small | visible shape <44 pt without second frame |
| Handle unreachable | handle inside rotated/scaled container |
| Text truncation at AX5 | fixed height; missing scroll path |

## 8. Review & audit

Self-review every screen against §4 hard rules and §9 test matrix. State reason for any exception (§10).

## 9. Test matrix (mention at hand-off)

- Long strings, empty/huge data, Dynamic Type AX5, widths 320–1366 pt, rotation, keyboard open/close, RTL, loading/error states.
- Gesture/drawing behaviour → UI test asserting frames or pixels (`references/testing.md`).
- Decisions a view makes (which source, which regions, control position) → pure functions with unit tests.

## 10. Valid exceptions

State the reason when used (e.g. fixed height for a brand-locked component).

## 11. Do not

- Do not invent measurements; ask if no source.
- Do not use `UIScreen.main.bounds`.
- Do not use `.if(condition)` extensions.
- Do not place handles inside rotated/scaled containers.
- Do not let several `maxWidth:.infinity` compete in one row.

Full detail, extended patterns and the complete stress-test matrix: invoke the `swiftui-layout` skill.
path: src/ios_spec_driven_installer/templates/content/skills/master-swiftui-architecture/references/layout.md