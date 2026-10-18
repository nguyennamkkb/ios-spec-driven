# Evidence & sources — wearable-ux-fundamentals

Accessed 2026-09-25. Full notes: `research/03-watchos/notes/web-wearable-principles.md`,
`research/03-watchos/transcripts/` (12 lectures 2021–2026), `research/07-mobile-ux/notes/`.

## Foundational principles
- **Wear OS — UX design principles for wearables:** *design for critical tasks* (1–2 tasks) ·
  *optimize for the wrist* (seconds) · *better together* (split roles between watch/phone) · *always relevant* ·
  *works offline*. `developer.android.com/design/ui/wear/.../principles`
- **Wear OS — app principles:** focused · shallow & linear (≤ 2 levels) · vertical scroll ·
  show the time at the top · entry point icon + label · floating primary action · orienting labels · scrollbar.
- **Material 3 Expressive (Wear):** embrace round · motion/springs · shape morphing ·
  rich color (3 accents) · Roboto Flex.
- **Apple HIG — Designing for watchOS:** glanceable, single-screen; reduce depth; Digital Crown for
  scrolling; complications as entry points; notifications for acting without opening the app; apps work independently.

## Haptics & interaction (Apple)
- HIG *Playing haptics*: right type & right moment; no overuse.
- HIG *Always-On*: keep primary content, dim secondary content, avoid distracting changes.
- HIG *Digital Crown* / *Action button*: labels ≤ 3 words; always a touch alternative.

## Sizes & display
- Complication sizes (HIG): 42/44.5/47/50 pt (84/89/94/100 px @2x); 27/28.5/31/32 pt; 11/11.5 pt.
- Labels ≤ 3 words; 2–3 controls/row (HIG Layout).

## Related
- Touch areas, 0.1/1/10 s response thresholds, a11y gestures: see `mobile-ux-fundamentals`.
- Apple-specific (APIs, Smart Stack, RelevanceKit, sync): see `apple-design-watch`.
