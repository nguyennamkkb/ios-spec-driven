---
name: swiftui-layout
description: Implementation mindset and rules for stable SwiftUI layout on any screen — no overflow, no stretching, no jumps, no overlap, correct safe area, keyboard, Dynamic Type, iPad and rotation; covers background images, toolbars, auto-hide chrome, floating overlays, zoom and pan, and free-form canvases. Use when building or reviewing any SwiftUI screen or component, fixing layout bugs (overflow, clipping, overlap, safe area, keyboard, layout jump, touch target, Dynamic Type, iPad), or calling /swiftui-layout.
---

# SwiftUI Layout

Goal: every screen is **right at the reference size** and **stays right when anything changes** — long strings, large text, small devices, iPad, rotation, the keyboard, empty or huge data, RTL locales, loading and error states.

Default target: iOS 17+. Mark any iOS 18+ API explicitly.

This skill covers layout only. Architecture (MVVM…) and detailed animation belong to other skills when the project has them.

## 1. Implementation mindset

Do not start with code. Every screen goes through these steps, in order.

1. **Read the source.** Take measurements, states, copy and behaviour from the design and the spec. Every value in code has a source: a project token, a component constant, or a design measurement. No source → ask; never invent.
2. **Split into layers** (section 3): background, full-bleed canvas, chrome, overlay. Decide which layers may extend past the safe area.
3. **Pick one sizing strategy per region:**
   | Strategy | When | How |
   |---|---|---|
   | Hug | labels, buttons, chips | content decides, plus `minHeight` |
   | Fill | main region, content column | `frame(maxWidth/maxHeight: .infinity)` |
   | Fixed | icons, avatars, standard components | `frame(width:height:)` from tokens, plus `clipped` |
   | Proportional | artwork, canvas, spacing proportional to the design | `aspectRatio(.fit)` or `unit = width / referenceWidth` |
   | Scroll | content that can outgrow its container | `ScrollView`, or `ViewThatFits` → `ScrollView` |
4. **List the variables** of the screen and choose a behaviour for each: string length, Dynamic Type up to AX5, width 320–1366 pt, rotation, keyboard, item count, locale and RTL, loading, error, empty. A variable with no behaviour is a bug waiting to happen.
5. **Build outside-in:** layer frames → regions → components → content. At every step, name who applies the safe area and the padding.
6. **Place overlays with pure geometry.** Menu, toast and tooltip positions come from a pure function `(size, target, safe rect, reserved rects) → CGRect` with unit tests, not from scattered hand-tuned `offset`s.
7. **Stress-test** with the matrix in section 9, then self-review against sections 4 and 8.

## 2. Layout model

1. The parent **proposes** a size to the child.
2. The child **chooses** its own size — it may choose larger than proposed. This is the root of every overflow.
3. The parent **places** the child.

Consequences:
- Stacks size to their children. One oversized child makes the whole stack oversized.
- **Layout-affecting modifiers** (change real size or position): `frame`, `padding`, `fixedSize`, `layoutPriority`, `aspectRatio`, `position`, `safeAreaInset`, and inserting or removing views with `if`.
- **Drawing-only modifiers** (change only what is drawn): `offset`, `scaleEffect`, `rotationEffect`, `opacity`, `overlay`, `background`, `clipped`, `mask`, `shadow`, `blur`. `overlay` and `background` take the base view's size and never grow it.
- **Modifier order is semantics:** `padding().background()` ≠ `background().padding()`; `frame().clipped()` ≠ `clipped().frame()`. Read a chain from the inside out.
- Show/hide, drag, zoom and effects use drawing-only modifiers. Use layout-affecting ones only when other views should actually move.

## 3. Layer architecture

| Layer | Contents | Safe area | Hit testing |
|---|---|---|---|
| Background | colour, gradient, glow, background image | `.ignoresSafeArea()` | no (`allowsHitTesting(false)`) |
| Full-bleed canvas | main photo or video, drawing surface | `.ignoresSafeArea()`, placed in `.background` | yes, through its own gestures |
| Chrome | top bar, bottom bar, dock, buttons | **inside** the safe area | yes |
| Overlay | toast, floating menu, banner, tooltip | positioned to avoid the chrome | yes |

Rules:
- `.ignoresSafeArea()` goes only on the background or the canvas, **never** on the stack that holds the chrome.
- The safe area is applied **once**, at one level. Before adding safe-area padding, read the parent chain (container, tab, sheet, navigation) to see whether a level already applies it. Applying it twice doubles the inset.
- An overlay must know the space the chrome occupies — read it from the chrome component's constant or measure it with `onGeometryChange`. Never copy the number.

## 4. Hard rules (a violation is a bug)

### Images
- [ ] Any `Image` that scales has `.resizable()`.
- [ ] `scaledToFill` / `aspectRatio(contentMode: .fill)` always comes with a bounding frame and `.clipped()`.
- [ ] A cropped image has `.contentShape(Rectangle())` so the hit area matches what is visible.
- [ ] A background image lives in `.background { }` or the background layer; it never sizes the stack that holds content.
- [ ] Decorative images have `.accessibilityHidden(true)`; background images have `.allowsHitTesting(false)`.

### Sizing
- [ ] No `UIScreen.main.bounds`. Use `containerRelativeFrame`, `onGeometryChange` (back-deployed to iOS 16), or a `GeometryReader` inside `.background` / `.overlay`.
- [ ] No fixed `frame(width:)` / `minWidth` that can exceed the narrowest width (320 pt). Prefer `maxWidth`.
- [ ] Labels affected by Dynamic Type use `minHeight`, never a fixed `height`. Sizes that follow the text size use `@ScaledMetric`.
- [ ] No `.fixedSize()` on a container with dynamic content; use it only on buttons or short labels that must keep their width.
- [ ] Every number comes from a token or a named `private static let`. No unexplained literals.

### Horizontal rows
- [ ] Each `HStack` has **one** flexible element. The ends (Cancel/Done buttons, icons) get `.fixedSize()`. Never let several `maxWidth: .infinity` compete.
- [ ] Text in an `HStack` has a long-string strategy: `lineLimit` + `truncationMode`, `layoutPriority`, or a layout switch with `ViewThatFits` / `AnyLayout`.
- [ ] A row of N items of ≥ 44 pt that can exceed 320 pt uses `ScrollView(.horizontal)` at **every** size, not `Spacer` distribution.

### Text
- [ ] `.fixedSize(horizontal: false, vertical: true)` only where a parent can cap the height and the text gets truncated — never as a blanket rule.
- [ ] Constantly changing numbers (clock, counter, price): `.monospacedDigit()`.
- [ ] Screens with long copy, or that must show everything at AX5, have a scroll path.

### Touch
- [ ] Every hit area is ≥ 44×44 pt. The visible shape may be smaller: use a second frame plus `contentShape` (pattern 5.5).
- [ ] No hit area is cut by a parent's `.clipped()` or blocked by a decorative layer on top.
- [ ] Handles that must be touched are never inside a rotated or scaled container; compute each handle's position and place it on its own.

### Show/hide and identity
- [ ] To **keep the space**: `.opacity` with `.allowsHitTesting` and `.accessibilityHidden`. To **collapse the space**: `if` with `.transition` and an animation. Choose deliberately.
- [ ] No `.if(condition) { }` extension (it changes identity and resets state). Put the condition in the modifier's value: `.padding(compact ? a : b)`.
- [ ] Switching between two layouts while keeping child state: `AnyLayout`, not `if/else`.
- [ ] A loading button keeps its size: paint the label `.clear` and put the `ProgressView` in an `.overlay`.

### Scroll, keyboard, sheets
- [ ] No `.frame(maxHeight: .infinity)` on children of `LazyVStack` / `List`.
- [ ] The last row of a list never sits under the bottom bar: `safeAreaInset(edge: .bottom)` or `contentMargins`.
- [ ] Keyboard: pin the top bar with `.ignoresSafeArea(.keyboard)`; only the input row follows the keyboard. Lists with inputs use `.scrollDismissesKeyboard(.interactively)`.
- [ ] A sheet's smallest detent never hides its own controls; long sheet content scrolls.

### Gestures
- [ ] Tap and long-press are separate gestures. To observe a touch without taking it, use `.simultaneousGesture`.
- [ ] A container gesture never swallows a child button's tap.
- [ ] When the container size changes mid-gesture (rotation, iPad resizing), cancel the gesture.

## 5. Standard patterns

### 5.1 Screen with a full-bleed background
```swift
VStack(spacing: 0) {
    header
    Spacer(minLength: 0)
    footer
}
.frame(maxWidth: .infinity, maxHeight: .infinity)
.background {
    Image("background")
        .resizable()
        .scaledToFill()
        .ignoresSafeArea()
        .allowsHitTesting(false)
        .accessibilityHidden(true)
}
```

### 5.2 Image in a fixed frame
```swift
Image(uiImage: photo)
    .resizable()
    .scaledToFill()
    .frame(width: side, height: side)
    .clipped()
    .contentShape(Rectangle())
```

### 5.3 Row with two fixed ends
```swift
HStack(spacing: gap) {
    cancelButton.fixedSize()
    Spacer(minLength: 0)
    Text(title)
        .lineLimit(1)
        .truncationMode(.tail)
        .layoutPriority(1)
    Spacer(minLength: 0)
    doneButton.fixedSize()
}
```

### 5.4 Not enough room → change the layout
```swift
ViewThatFits(in: .vertical) {
    content
    ScrollView { content }
        .scrollBounceBehavior(.basedOnSize)
}
```
```swift
@Environment(\.dynamicTypeSize) private var typeSize

let layout = typeSize.isAccessibilitySize
    ? AnyLayout(VStackLayout(alignment: .leading, spacing: gap))
    : AnyLayout(HStackLayout(spacing: gap))
layout { icon; label; value }
```
At AX sizes: drop secondary labels, reduce columns, stack vertically. Never shrink the text.

### 5.5 Hit area larger than the visible shape
```swift
label
    .padding(.horizontal, horizontalPadding)
    .frame(minHeight: visualHeight)
    .background(fill, in: Capsule())
    .frame(minWidth: touchTarget, minHeight: touchTarget)
    .contentShape(Rectangle())
```

### 5.6 Top and bottom bars
```swift
content
    .safeAreaInset(edge: .top) { topBar }
    .safeAreaInset(edge: .bottom) { bottomBar }
```
Content makes room on its own and is never covered. Small corner elements: `.overlay(alignment: .topTrailing) { badge }`.

### 5.7 Readable column on iPad
```swift
@Environment(\.horizontalSizeClass) private var sizeClass

content
    .frame(maxWidth: sizeClass == .regular ? readableWidth : nil)
    .frame(maxWidth: .infinity)
```
Collections: on iPhone a horizontal shelf (`containerRelativeFrame(.horizontal, count:spacing:)` with `scrollTargetBehavior(.viewAligned)`); on iPad `LazyVGrid(columns: [GridItem(.adaptive(minimum:))])`.

### 5.8 Auto-hide without jumps
```swift
@State private var chromeVisible = true
@State private var interaction = 0
@Environment(\.accessibilityVoiceOverEnabled) private var voiceOver
@Environment(\.accessibilityReduceMotion) private var reduceMotion

content
    .overlay(alignment: .bottom) {
        toolbar
            .opacity(chromeVisible ? 1 : 0)
            .offset(y: chromeVisible || reduceMotion ? 0 : hideDistance)
            .allowsHitTesting(chromeVisible)
            .accessibilityHidden(!chromeVisible)
    }
    .animation(chromeAnimation, value: chromeVisible)
    .simultaneousGesture(TapGesture().onEnded {
        chromeVisible = true
        interaction += 1
    })
    .task(id: interaction) {
        guard !voiceOver else { return }
        do {
            try await Task.sleep(for: hideDelay)
            chromeVisible = false
        } catch {}
    }
```
- `do/catch` is required. With `try?`, a cancelled task falls through to `chromeVisible = false` and hides the toolbar right after the tap.
- Content should keep room for the toolbar even when hidden → `safeAreaInset`. Content should run under the toolbar → `overlay`.
- Never auto-hide controls while VoiceOver is running. Under Reduce Motion, fade only — no slide.
- Hide on scroll: `onScrollGeometryChange` (iOS 18). Hide system chrome: `.toolbar(.hidden, for: .navigationBar)`, `.statusBarHidden()`, `.persistentSystemOverlays(.hidden)`.

### 5.9 Floating overlay (menu, tooltip): measure, then place
```swift
@State private var menuSize: CGSize = .zero

menu
    .fixedSize()
    .onGeometryChange(for: CGSize.self) { $0.size } action: { menuSize = $0 }
    .position(MenuPlacement.center(menu: menuSize, target: targetRect, safe: safeRect, reserved: chromeRect))
    .opacity(menuSize == .zero ? 0 : 1)
```
- `MenuPlacement` is a pure function: prefer above the target, fall back below, clamp to `safeRect`, subtract the chrome's `reserved` rect. It has unit tests.
- Stay invisible until measured so the first frame never flashes at (0,0).

### 5.10 Zoom and pan inside a viewport
```swift
@State private var viewport: CGSize = .zero
@State private var scale: CGFloat = 1
@State private var offset: CGSize = .zero
@GestureState private var pinch: CGFloat = 1
@GestureState private var drag: CGSize = .zero

var body: some View {
    let liveScale = clampScale(scale * pinch)
    let liveOffset = clampOffset(CGSize(width: offset.width + drag.width, height: offset.height + drag.height), scale: liveScale)
    content
        .scaleEffect(liveScale)
        .offset(liveOffset)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .clipped()
        .contentShape(Rectangle())
        .onGeometryChange(for: CGSize.self) { $0.size } action: { viewport = $0 }
        .gesture(
            SimultaneousGesture(
                MagnifyGesture()
                    .updating($pinch) { value, state, _ in state = value.magnification }
                    .onEnded { value in
                        scale = clampScale(scale * value.magnification)
                        offset = clampOffset(offset, scale: scale)
                    },
                DragGesture()
                    .updating($drag) { value, state, _ in state = value.translation }
                    .onEnded { value in
                        offset = clampOffset(CGSize(width: offset.width + value.translation.width, height: offset.height + value.translation.height), scale: scale)
                    }
            )
        )
}

private func clampScale(_ value: CGFloat) -> CGFloat {
    min(max(value, minScale), maxScale)
}

private func clampOffset(_ value: CGSize, scale: CGFloat) -> CGSize {
    let maxX = max(0, (scale - 1) * viewport.width / 2)
    let maxY = max(0, (scale - 1) * viewport.height / 2)
    return CGSize(width: min(max(value.width, -maxX), maxX), height: min(max(value.height, -maxY), maxY))
}
```
- Committed values live in `@State`, in-flight values in `@GestureState`, so releasing never jumps.
- Clamp **both scale and offset**. The formula above assumes content that fills the viewport.
- `scaleEffect` before `offset` keeps the translation unscaled. Pick one order and keep it across the project.
- Zoom around the fingers: keep the `anchor` at the centre and compensate in `offset` from `startLocation`. Changing the `anchor` between gestures makes the committed scale jump.
- Pan, pinch and rotate that must run together reliably: bridge `UIGestureRecognizer`s through `UIViewRepresentable` (a valid exception, section 10).

### 5.11 Free-form canvas (stickers, text, editors)
```swift
Color.clear
    .aspectRatio(canvasRatio, contentMode: .fit)
    .overlay {
        GeometryReader { proxy in
            let size = proxy.size
            ZStack(alignment: .topLeading) {
                ForEach(items) { item in
                    let side = item.relativeWidth * size.width
                    ItemView(item: item)
                        .frame(width: side, height: side / item.aspect)
                        .rotationEffect(item.rotation)
                        .position(x: item.x * size.width, y: item.y * size.height)
                }
            }
        }
    }
    .clipped()
    .environment(\.layoutDirection, .leftToRight)
```
- A fixed-ratio frame from `aspectRatio(.fit)` never overflows. The `GeometryReader` inside it has the real size from the first frame — no zero-size frame.
- Store **both position and size** relative to the canvas (0–1; sizes relative to the width). Derive font sizes from the canvas width too. Results stay right on every device, on rotation and on export.
- `.position` is always the last modifier, after `frame`, rotation and scale.
- While dragging, add a temporary `.offset`; convert to relative coordinates in `onEnded`.
- Pin the canvas to `.leftToRight`: relative coordinates must not flip under RTL.
- Many elements: make the element view `Equatable` with `.equatable()`, and decode images off the main thread in `.task(id:)`.

### 5.12 Artwork that keeps the design's proportions
```swift
.background {
    GeometryReader { proxy in
        let scale = min(proxy.size.width / reference.width, proxy.size.height / reference.height)
        artwork
            .frame(width: reference.width, height: reference.height)
            .scaleEffect(scale, anchor: .top)
            .frame(width: proxy.size.width, height: proxy.size.height, alignment: .top)
            .clipped()
    }
    .ignoresSafeArea()
    .accessibilityHidden(true)
}
```
Only for illustrations or decorative compositions drawn as a picture. Real content (text, buttons) keeps native layout so Dynamic Type works. Spacing that must keep the design's proportion: `designValue * proxy.size.width / referenceWidth`.

## 6. Accessibility and motion in layout
- Scope animations: `.animation(_:value:)` or `withAnimation`, never value-less `.animation(_:)`.
- Reduce Motion: transitions become `.opacity` — no slide, no scale. Reduce Transparency: blurred glass becomes a solid fill.
- Children jumping while their container animates: add `.geometryGroup()`.
- Group meaningful content with `.accessibilityElement(children: .combine)`. Headings get `.isHeader`; selected items get `.isSelected`.
- Free-form canvas elements get an `accessibilityLabel`, `accessibilityActions`, and a reading order (`accessibilitySortPriority`) that follows the layer order.

## 7. Quick diagnosis

| Symptom | Usual cause | Fix |
|---|---|---|
| Whole screen wider than the device, content off-centre | a `scaledToFill` image sizes the stack | move the image into `.background`, add `clipped` |
| Content under the notch or Dynamic Island | `.ignoresSafeArea` on the chrome stack | only on the background or canvas |
| Double gap at the bottom | safe area applied at two levels | read the parent chain, keep one level |
| Toast or menu covers the toolbar | the overlay ignores the chrome's space | subtract the chrome rect (pattern 5.9) |
| View pushed off the trailing edge | long text, or several `maxWidth: .infinity` | one flexible element, `fixedSize` ends |
| Last item of a row clipped on small devices | `Spacer` distribution, total > 320 pt | `ScrollView(.horizontal)` |
| Text cut at AX sizes | fixed `height`, no scroll path | `minHeight`, `ViewThatFits`, `ScrollView` |
| Content stuck top-leading | `GeometryReader` wrapping normal content | `onGeometryChange` or a reader in `.background` |
| Layout jumps on show/hide | `if` where the space should be kept | `.opacity` with `allowsHitTesting` |
| State resets, TextField loses focus | identity change (`if/else`, `.id()`, `.if`) | modifier values, or `AnyLayout` |
| Loading button shrinks | label replaced by `ProgressView` | `.clear` label plus `overlay` |
| Button not tappable | a decorative or overflowing layer on top | `.allowsHitTesting(false)`, `contentShape` |
| Tap swallowed by long-press | one combined gesture | two separate gestures |
| Handles hard to hit after rotating | handles inside a rotated container | position each handle individually |
| Top bar rides up with the keyboard | the whole view avoids the keyboard | pin the top bar with `.ignoresSafeArea(.keyboard)` |
| Overlay flashes at (0,0) | size used before it is measured | stay invisible until measured |
| Zoom jumps on release | state overwritten in `onChanged` | `@State` plus `@GestureState` |
| Image can be dragged out of the frame | offset not clamped | `clampOffset` |
| Stickers misplaced or mis-sized on another device | absolute coordinates or sizes | store relative to the canvas |
| Auto-hide fires right after a tap | `try? Task.sleep` swallows cancellation | `do/catch` |

## 8. Review and audit

1. **Read the parent chain before judging.** Padding or safe area may live in a container, tab, sheet or navigation. Blaming a child for its parent's inset is the most common false positive.
2. Check every rule in section 4 and list violations in this exact shape:
   `file:line | class (overflow / overlap / touch / scroll / design mismatch / inconsistency) | what is wrong, with numbers | what is right, with its source (token, design, spec) | severity (blocker / major / minor)`
3. One row per root cause; list the affected screens in that row.
4. The fix is the smallest change that satisfies the source. No redesign, no rewriting unrelated code.
5. A specific symptom → section 7. Unsure of the cause → debug first: add `.border(.red)` to one layer at a time (the layer whose border crosses the screen edge is the culprit); suspected identity change → `let _ = Self._printChanges()` in `body`.
6. What reading cannot settle (keyboard, sheet insets, detents) is marked "needs a run", not guessed.

## 9. Test matrix (always mention at hand-off)

Every screen has a `#Preview` for:
- Devices: the smallest (320–375 pt), the largest, iPad if supported.
- Dynamic Type: default and `.dynamicTypeSize(.accessibility5)`.
- Appearance: Light and Dark.
- Data: empty, one item, very many items, very long strings, very wide and very tall images.
- States: loading, error, locked or disabled.
- Orientation: portrait and landscape.
- Keyboard open (screens with text input).
- RTL: `.environment(\.layoutDirection, .rightToLeft)`.

Pure geometry functions (overlay placement, canvas frame, offset clamping) have unit tests at the edges: a narrow safe rect, a target touching the edge, a zero size.

## 10. Valid exceptions (state the reason when used)
- `GeometryReader` wrapping a whole screen: only for screens with a full-bleed canvas or that must keep the design's proportions by width; never for an ordinary content screen.
- UIKit bridging: for simultaneous multi-touch gestures, key commands, or anything SwiftUI has no equivalent for; never to patch a layout bug.
- Fixed font sizes (`.system(size:)`): only in artwork that imitates something else (for example a lock-screen clock), and only when that block locks `dynamicTypeSize` and is hidden from accessibility.

## 11. Do not
- Impose an architecture — this skill is about layout only.
- Invent values. No source → ask.
- Fix a bug by adding manual padding or offset before finding the level that causes it.
- Guess the cause. Debug per section 8 before fixing.
