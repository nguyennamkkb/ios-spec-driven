# Postures & continuity

> Sources: Android foldables (postures, continuity, multi-window), Apple iPhone Duo (poses, Tech Talks).

## 1. Postures

| Posture | Description | Used for | Notes |
|---|---|---|---|
| **Folded** | Folded, using the outer display | Quick, one-handed tasks | Compact; 1 pane; bottom/side nav |
| **Flat** (unfolded) | Opened flat | 2 panes, media, work | Medium/large; rail/drawer; multi-window |
| **Tabletop** | Folded sideways, propped like a tent | Video calls/playback, controls | Media/content on the **top half**, controls on the **bottom half** |
| **Book** | Folded vertically like a book | Reading long content | Split **left/right**; crease is the divider |
| **Tent / propped** | Propped on its edge | Hands-free | Upper region for distant content, lower for controls |
| **Cover** (flip) | Outer display with near-square ratio | Focused use case | Edge-to-edge; avoid the camera cutout |

## 2. Continuity — required

The app **may stop/restart** on display/posture changes ⇒ it must restore:
- **Typed text** in fields.
- **Keyboard** (state).
- **Scroll position**.
- **Media playback** (resume from where it stopped).
- **Selection / navigation path**.

The two layouts must **complement each other**: the small display shows an image + description ⇒ the large display **keeps them** and adds specs/reviews.

## 3. Multi-window & multi-instance

- Large foldables support **split-screen** and (on some devices) **desktop windowing**.
- **Multi-instance:** multiple windows of the same app; **PiP** in both folded/unfolded; attachments may open in their own window.
- **Don't lock portrait** — it letterboxes on the large display.

## 4. Hinge/fold awareness

- Identify the fold/hinge region; **avoid** placing critical content/controls there.
- **Scrollable content may** span across it.
- Some platforms expose the hinge **angle/state** (for interactive effects), but **layout** should rely on
  size class / region APIs, not on the angle.

## 5. Checklist

- [ ] Support every posture (folded, flat, tabletop, book, cover).
- [ ] Full state restoration (text/keyboard/scroll/media/selection).
- [ ] Two layouts that complement, not contradict.
- [ ] Multi-window/multi-instance/PiP; no portrait lock.
- [ ] Avoid the crease; scrollable content not displaced.
- [ ] Test: posture × portrait/landscape × multi-window.
