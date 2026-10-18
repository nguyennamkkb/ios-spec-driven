# Sources — mobile-ux-fundamentals

Platform: **Cross-platform mobile (iOS / Android / mobile web)** · Research set: `../../../research/07-mobile-ux/`

| Skill document | Contents |
|---|---|
| [`TOUCH-AND-TARGETS.md`](TOUCH-AND-TARGETS.md) | Touch areas: WCAG 2.5.8/2.5.5, Apple 44pt, Material 48dp, sizes by position |
| [`INTERACTION-STATES.md`](INTERACTION-STATES.md) | States: enabled/disabled/hover/focus/pressed/dragged, state layer |
| [`HIERARCHY.md`](HIERARCHY.md) | Primary/secondary/tertiary/ghost/danger, one primary per view |
| [`PRESENTATION.md`](PRESENTATION.md) | Picking sheet / dialog / snackbar / toast / banner / inline |
| [`STATE-LIFECYCLE.md`](STATE-LIFECYCLE.md) | idle · loading · empty · error · partial · offline; skeleton rules |
| [`FEEDBACK-AND-TIMING.md`](FEEDBACK-AND-TIMING.md) | 0.1/1/10 s thresholds, first load, frame budget, waiting controls |
| [`GESTURES-AND-A11Y.md`](GESTURES-AND-A11Y.md) | WCAG 2.5.1 / 2.5.7 / 2.5.2 + mobile a11y checklist |
| [`EVIDENCE.md`](EVIDENCE.md) | Evidence & citations for every number |

## Source-data map (in repo)

- `../../../research/07-mobile-ux/notes/` — web source notes (WCAG, Material, Carbon, NN/g, Hoober…)
- `../../../research/07-mobile-ux/DIGEST.md` — raw per-source summaries
- `../../../research/07-mobile-ux/CHECKLIST.md` — device / process / spec checklists
- `../../../research/OVERVIEW.md` — overview of Apple platforms

## Origins

W3C WCAG 2.2 · Apple Human Interface Guidelines · Material Design 3 · IBM Carbon Design System ·
Nielsen Norman Group · Steven Hoober (ergonomics/thumb zone) · industry practice.
Accessed 2026-09-25 via web search; distilled — no verbatim excerpts.

## Relationship to platform skills

- `apple-design-iphone` · `apple-design-ipad` · `apple-design-watch` · `apple-design-widget` ·
  `apple-design-iphone-duo` — **Apple-specific** rules (HIG, APIs, system behavior).
- **This skill** is the shared **foundation layer** (ergonomics, states, hierarchy, presentation, a11y),
  used to argue with numbers and to cross-check designs on any mobile platform.
