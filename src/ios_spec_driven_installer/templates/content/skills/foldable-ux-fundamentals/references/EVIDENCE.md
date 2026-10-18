# Evidence & sources — foldable-ux-fundamentals

Accessed 2026-09-25. Notes: `research/05-iphone-duo/notes/web-foldable-postures.md`,
`research/05-iphone-duo/transcripts/` (6 Tech Talks 2026), `research/02-ipad/`.

## Android
- **Learn about foldables (Android):** postures *flat / folded / tabletop / book / cover*; half-open ⇒
  tabletop (folded sideways) or book (folded vertically); **continuity** (preserving text, keyboard, scroll, media);
  two layouts that **complement each other**; multitasking (split-screen, desktop windowing).
- **Postures and orientation (Android):** tabletop ⇒ separate media/controls; **avoid the hinge**;
  cover ⇒ edge-to-edge, avoid the cutout; don't lock portrait.
- **Adaptive app quality — foldables:** `Foldables_Postures` (tabletop/book), `Foldables_Camera`
  (preview folded/unfolded, front/back), `Foldables_Multitasking_Scenarios` (PiP, attachments),
  `Foldables_Multi-Instance`.
- **Tablet & large screen support:** the app may stop/restart when switching displays ⇒ **saving UI state** is required
  to avoid losing form data.

## Apple (iPhone Duo)
- **HIG Designing for iPhone Duo:** poses (6), reserved regions (outer camera, inner camera, fold),
  displacement, split view, arrangement (split/overlay), vertical controls, asymmetric safe area.
- **Tech Talks 111461–111466:** prepare (SDK 27/27.1), raise the bar (vertical bars),
  strike a pose (folding phone/phone), leverage scenes (hinge, scene accessory),
  camera (2 front cameras, direction coordinator), design (poses, 2 size classes).
- Sizes: inner **669×951 pt** (1878×2670 px @3x) · outer **466×678 pt** (1398×2034 px @3x).

## Related
- Touch targets, states, a11y gestures: `mobile-ux-fundamentals`.
- Tablet/large-screen once unfolded: `tablet-ux-fundamentals`.
- Apple-specific: `apple-design-iphone-duo`.
