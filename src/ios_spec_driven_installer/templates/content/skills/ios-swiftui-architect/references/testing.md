# Testing that catches logic and UI bugs

Goal: a test fails exactly when the user would see the bug. Read this before writing tests for a bug fix, a canvas/gesture screen, a layout rule, or any UI test.

## 1. Rules

1. **Assert what the user sees, not a proxy.** Counting accessibility elements, checking that a model property was set or that a view exists does not prove anything was drawn or moved. A sticker element with a broken image source still has an accessibility label, so a count test passes while the screen shows an empty frame. Assert on the drawn pixels, the element's on-screen frame, or the value the user reads.
2. **Red first, for the right reason.** Every bug gets a test that fails before the fix. Prove it: temporarily revert the fix, run the one test, read the failure message (it must name the symptom, e.g. "difference 0.0"), restore the fix, run again.
3. **Push decisions out of `body` into pure functions, then unit-test them.** A view that decides *which* image to draw, *which* zones to show or *where* a control sits hides the bug from unit tests. Make it a computed property or a static function on a `nonisolated` value type (`element.imageFile`, `zoneOutlines(for:)`, `sliderCenterY(...)`) and test that.
4. **Test invariants over all reference data, not one sample.** When data comes from a table (devices, packs, locales), loop over every row: "no two drawn zones overlap on any device", "every bundled sticker resolves to an image".
5. **One reason per test, named as the behaviour:** `testDraggingFromInsideTheLayerMovesIt`, not `testDrag2`.
6. **Never delete a failing test to get green.** Fix the code, or fix the test when the test itself is wrong (and say why).

## 2. Which layer catches what

| Bug kind | Layer | Assertion |
|---|---|---|
| State machine (select → manipulate → selected, undo) | Swift Testing on the ViewModel | state after each intent |
| Geometry, hit-testing, snapping, clamping | Swift Testing on pure helpers | exact numbers with a tolerance |
| Which source/asset/zone/variant is chosen | Swift Testing on the extracted function | the chosen value, plus an invariant over all data |
| Something is not drawn / drawn blank | UI test | pixel difference inside the element's frame |
| A gesture does nothing (inside, outside, handle, pinch, rotate) | UI test | element frame before vs after |
| Two things should line up | UI test | `abs(a.frame.midY - b.frame.midY) <= 2` |
| Controls overlap or move with the keyboard | UI test | frames before the keyboard opens and after **each** way it closes (Done, Return, tap outside, panel switch); one path passing proves nothing about the others |

Unit tests run in seconds on every change; UI tests take ~30–40 s each, so run only the suites of the screens a change touched.

## 3. UI-test harness

Keep shared helpers in one file in the UI-test target (`<App>UITests/<Area>UITestSupport.swift`) as an `XCTestCase` extension:

```swift
import XCTest

extension XCTestCase {
    @MainActor
    func launchEditor(hideTips: Bool = true) -> XCUIApplication {
        let app = XCUIApplication()
        if hideTips {
            app.launchArguments.append("-hideTips")
        }
        app.launch()
        openSampleEditor(app)
        return app
    }

    @MainActor
    func canvasElement(_ app: XCUIApplication, labelContaining text: String) -> XCUIElement {
        app.descendants(matching: .any)
            .matching(NSPredicate(format: "label CONTAINS %@", text))
            .firstMatch
    }

    @MainActor
    func attachScreenshot(_ app: XCUIApplication, name: String) {
        let attachment = XCTAttachment(screenshot: app.screenshot())
        attachment.name = name
        attachment.lifetime = .keepAlways
        add(attachment)
    }

    func meanPixelDifference(_ first: XCUIScreenshot, _ second: XCUIScreenshot, in rect: CGRect) -> Double {
        guard let a = pixels(of: first, in: rect), let b = pixels(of: second, in: rect), a.count == b.count, !a.isEmpty else { return 0 }
        var total = 0
        for index in a.indices {
            total += abs(Int(a[index]) - Int(b[index]))
        }
        return Double(total) / Double(a.count) / 255
    }

    private func pixels(of screenshot: XCUIScreenshot, in rect: CGRect) -> [UInt8]? {
        let image = screenshot.image
        guard let cgImage = image.cgImage else { return nil }
        let scale = image.scale
        let crop = CGRect(x: rect.minX * scale, y: rect.minY * scale, width: rect.width * scale, height: rect.height * scale).integral
        guard let cropped = cgImage.cropping(to: crop) else { return nil }
        var buffer = [UInt8](repeating: 0, count: cropped.width * cropped.height * 4)
        let drawn = buffer.withUnsafeMutableBytes { raw -> Bool in
            guard let context = CGContext(data: raw.baseAddress, width: cropped.width, height: cropped.height, bitsPerComponent: 8, bytesPerRow: cropped.width * 4, space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue) else { return false }
            context.draw(cropped, in: CGRect(x: 0, y: 0, width: cropped.width, height: cropped.height))
            return true
        }
        return drawn ? buffer : nil
    }
}
```

Harness rules:
- **Deterministic start.** Drive to the screen through a DEBUG seed (sample project, fixed device) and launch arguments read only under `#if DEBUG` in the `App` init — e.g. `-hideTips` → `Tips.hideAllTipsForTesting()` before `Tips.configure()`. Popovers, onboarding and permission sheets must not appear by chance.
- **Find elements by content, never by a loose substring.** `label CONTAINS[c] "sticker"` also matches the canvas element "Sticker, sun…" and the test taps the wrong thing. Use the exact button label (`app.buttons["Sun sticker"]`) or a unique content id inside the label.
- **Give canvas content an accessibility label that carries its identity** (`"<Kind>, <content id>. Actions: …"`), so tests can find a specific element and read its frame.
- **Attach a screenshot only on failure**, before the assertion, with a name; read it from the result bundle (§5).
- Use `continueAfterFailure = false`; a short `sleep(1)` after a gesture is acceptable, prefer `waitForExistence` everywhere else.

## 4. Test recipes

**Drawn, not just present** — capture with and without the element and compare its inner area (inset 25 % to skip the selection border and handles):

```swift
let frame = heart.frame
let inner = frame.insetBy(dx: frame.width * 0.25, dy: frame.height * 0.25)
let withSticker = app.screenshot()
app.buttons["Delete"].tap()
sleep(1)
let difference = meanPixelDifference(withSticker, app.screenshot(), in: inner)
XCTAssertGreaterThan(difference, 0.03, "the sticker frame is on the canvas but its image is not drawn (difference \(difference))")
```

**Gesture matrix** — one test per entry point, each comparing `frame` before/after:
- drag from the element's centre (`coordinate(withNormalizedOffset: 0.5, 0.5)` + `press(forDuration: 0.15, thenDragTo:)`);
- drag from empty canvas while the element is selected;
- drag a corner handle and the rotate handle;
- `pinch(withScale:velocity:)` and `rotate(_:withVelocity:)` on the element;
- tap empty canvas deselects; double-tap opens editing.

**Alignment** — find both elements, assert the centres within 2 pt, attach a screenshot when off.

## 5. Gesture and layout pitfalls that tests exposed

- **Modifier order decides hit-testing.** `.allowsHitTesting(false)` only covers what is above it in the chain. Modifiers that add their own views — `.popoverTip`, `.overlay`, `.background`, `.sheet` anchors — placed *after* it are hit-testable again. A `popoverTip` anchor sized to the selected element swallowed every touch on it, so "drag inside" failed while "drag outside" worked. Put `.allowsHitTesting(false)` last on decorative anchors.
- **A SwiftUI gesture over a `UIViewRepresentable` blocks the UIKit recognizers below it.** Adding a `DragGesture` on top of a canvas that uses UIKit pan/pinch/rotate breaks pinch, rotate and double-tap on that area. Fix the touch path, don't add a second gesture system.
- **Layers in different coordinate spaces.** A layer with `.ignoresSafeArea()` and a layer inside the safe area have different origins; aligning them by fixed padding drifts per device. Measure with `onGeometryChange { $0.frame(in: .global) }` and position in one space.
- **Never align with a magic number** (`.padding(.top, 80)`). Derive the position from the thing it must line up with, clamped between measured limits.
- **Data tables drift from the design.** When the design draws regions that must not overlap, encode that as an invariant test over the data.

## 6. Running and reading results

- Build and test only through the project's runner (`xcodebuild-runner`). Run one UI suite at a time with `--only-testing <Target>/<Class>`; reproduce a failing suite test by test before blaming code.
- A run is finished when the log prints XCTest's `Test Suite 'Selected tests' passed|failed`, Swift Testing's `Test run with N tests … passed|failed`, or `** TEST … **`. xcodebuild can hang after that line (seen with a simulator whose build number it cannot parse); the runner stops it after a short grace and takes the result from the line. A log that stops growing for minutes with the simulator on its home screen is a hang, not a slow test.
- Failure screenshots: `xcrun xcresulttool export attachments --path <bundle>.xcresult --output-path <dir>`, then open the PNGs.

## 7. Bug-fix checklist

1. Reproduce: write the UI or unit test that shows the symptom; run it; it fails with a message naming the symptom.
2. Find the cause from the failure (screenshot, frames), not from guessing; extract the decision into a pure function when possible.
3. Fix; add the unit test for the extracted function and an invariant over all data where it applies.
4. Prove red→green: revert the fix once, see the test fail, restore.
5. Run the unit target and the UI suites of the touched screens; report the exact counts.
