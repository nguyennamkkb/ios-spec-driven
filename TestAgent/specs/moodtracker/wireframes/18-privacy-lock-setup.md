# WF-018 — Privacy Lock Setup

**Screen**: `WF-018`

**Design System**: VD-001 (derive) · Archetype: Action · Density: Light

## §A. Upstream Anchor + Direction Restate

| WF | Owner FS | Source UC | Source EI | Owner F | Archetype |
|----|----------|-----------|-----------|---------|-----------|
| WF-018 | FS-023 | UC-012 | EI-008 | F-033 | Action |

- **First Glance restate (Concept-A Thumb Instrument):** The instrument wins Today with one unambiguous action. WF-018 transfers that to trust: the lock switch with its armed/disarmed state label dominates per EI-008 (every control exposes its options with the consequence visible — lock states preview their effect) — the lock state must read instantly, with no ambiguous unlocked flash.
- **Scan Trace mapping (direction attention law → this screen):** instrument + CTA > quiet strip > tab bar > gear maps to: lock switch + biometric method (#1) > verification test-lock (#2) > auto-lock timing (#3) > fallback path, revealed only when hardware is absent (#4). Pushed from Settings (or nudged once from Today); the 3-tab root (PRD §7.2) is untouched.
- **Screen Value Contract restate:** Arm the biometric lock, prove it with a 10-second lock-now test, and tune auto-lock timing — a trust ceremony needing focus, where an untested lock breeds the exact anxiety it should cure (PRD §8 position 23; Privacy & Security group).

## §B. Divergent Composition Concepts

Supporting screen (FS-023 counter-hypothesis rejects one-tap lock without verification; security users verify, and the test converts doubt into trust) → 2 structurally distinct concepts.

**Concept 1 — Ceremony ledger.**
Structural axes: composition = single-scroll ledger (switch + method → verification test card → timing options); interaction = flip switch (OS ceremony binds the method), tap test-lock to background the app, tap timing option; hierarchy = arming first, proof second, tuning third; disclosure = all-at-once with the fallback path progressive (hardware-absent only); navigation = pushed screen, Back abandons half-enrolled setup cleanly; mental-model = trust ceremony in three beats.

**Concept 2 — Guarded two-beat.**
Structural axes: composition = arming block dominating (switch + method + state label), verification + timing deferred into a second section that reads as the follow-through; interaction = arm first, the test and timing present themselves as the attached proof; hierarchy = the arming decision carries the screen, everything else validates it; disclosure = layered (verification section emphasizes only after arming); navigation = pushed screen with the same clean-abandon rule; mental-model = guard posted, then guard proven.

## §C. Low-Fi Structural Evidence

- **Concept 1 substance:** distinct in composition (three-beat ledger) and disclosure (fallback progressive-only); neutrally described — switches labeled, method per device (Face ID / Touch ID), timing with effect lines, no fear copy; faithful to EI-008 (lock states preview their effect via the lock-now test) and UC-012 (biometric lock + auto-lock on background). No imagery hero on this screen.
- **Concept 2 substance:** distinct in hierarchy (arming dominates, proof follows) and mental-model (post-then-prove); neutral — the same switch, ceremony, test, and timing options, re-weighted, no behavior added; faithful to FS-023 §5 (toggle, enroll, test, delay, disable-with-auth) and §7 fail-secure rules. No imagery hero on this screen.
- **Shared fidelity:** both keep half-enrolled setup discarding without effect on Back, biometric-unavailable fallback to the device-passcode path (never a dead end), and disable requiring one authentication with fail-secure armed-on-failure.

## §D. Functional Prototype Sprint

**Function Visibility Matrix (from FS-023 §8):**

| Element | Visibility | Rationale carried into prototype |
|---------|-----------|---------------------------------|
| Lock switch + method | IMMEDIATE | the arming decision is the central question |
| Verification test | CONTEXTUAL | proof attaches to the armed state it validates, after arming |
| Auto-lock timing | SECONDARY | delay tuning supports the lock without competing with it |
| Fallback path | PROGRESSIVE | reveals only when hardware is absent |

**Prototyped candidates:** Concept 1 and Concept 2 (both prototyped; Light density keeps the cost low).

**State sequence:** P0 resting content (switch + verification + timing with current states labeled, rendered synchronously — ceremony states are OS-owned so no app skeleton: sub-second render shows nothing) → P1 OS enrollment ceremony on toggle (OS-owned sheet) → P2 test-lock backgrounds the app, unlock demanded on return → P3 enroll/auth failure inline retry with lock state never ambiguous (armed or not, shown).

**Task path (Concept 1, tappable path):**

1. Arrive from WF-011 Settings privacy row (or the once-only first-lock nudge from WF-005 Today overflow) — switch, method, test, and timing render with states labeled.
2. Flip the app-lock toggle ≥44pt with state label (tap; single-pointer native; requires a device passcode/biometrics path) → OS ceremony binds the method → lock armed, subtitle updates.
3. Tap test-lock ≥44pt (tap; armed only) → app backgrounds via OS transition → unlock demanded on return (the consequence previewed, not described).
4. Tap a timing option ≥44pt — immediate / 1 min / 5 min with battery-vs-exposure effect lines (tap) → delay persists.
5. Flip toggle off (tap; armed only) → authenticate once to confirm identity → disarmed; auth-failed → fail-secure, stays armed with message and retry.
6. Biometric-less device → passcode fallback path inline with plain explanation (tap) — never a dead end.
7. Tap Back (tap) → WF-011 Settings; incomplete setup abandons cleanly.

**Gesture / single-pointer equivalence:** no swipe, pinch, long-press, or drag exists — toggle flips, test, timing, and Back are all taps, so pointer equivalence is native. The OS ceremony and OS unlock chrome are OS-owned.

**Risks:** ambiguous lock state after failed ceremony (mitigation: toggle stays off until success; state label always armed-or-not); half-enrolled biometrics lingering (mitigation: discard without effect on Back); test-lock trapping content behind the lock gate (mitigation: no content trapped; return unlock is OS chrome).

## §E. Prototype Comparison + State Matrix

- **Concept 1 critique:** strongest ceremony readability (three beats in order); verification card competes mildly with timing on short screens.
- **Concept 2 critique:** strongest arming dominance (the decision carries the screen); deferred proof risks being skipped by users who arm-and-leave.
- **Remove 30% result:** removing timing keeps both prototypes completable (arm → test → done) but loses the exposure tradeoff; removing the test instead breaks the screen's reason to exist per the counter-hypothesis — test stays, timing compresses to one-line options.
- **Power User result:** a power user arms, tests, and sets 1-minute delay in under a minute on either prototype; a VoiceOver power user hears switch state + method + test availability before timing — both pass.
- **Comparison + recommendation:** recommend Concept 1 ceremony ledger. The trust ceremony reads as three explicit beats; proof stays co-visible with arming so arm-and-leave users still meet the test.

**7-state table:**

| State | WF-018 rendering |
|-------|------------------|
| First Visit | switch off, method per device, test described but inert until armed, timing at defaults |
| Returning | current armed/disarmed state labeled instantly; timing shows persisted delay |
| Error | enroll/auth failure → inline retry ceremony; lock state never ambiguous |
| Loading | none persisted (ceremony states OS-owned; rows render synchronously) |
| Empty | not applicable as data-Empty — control surface renders regardless of state |
| Success | armed + subtitle updated (or disarmed after auth); test-lock proves it on return |
| Disabled | biometric-unavailable → passcode fallback path with plain explanation, not a block |

**touch target audit (44–48 ladder, traced to the platform ladder):** toggle and method rows ≥44pt with state labels; test-lock ≥44pt; timing option rows ≥44pt; fallback path ≥44pt; Back ≥44pt. Build target 44pt throughout; absolute floor 24px honored — smaller visuals (toggle thumb, method glyphs) live inside ≥44pt rows, never as standalone targets. 8pt minimum spacing.

**Layout note (Light):** single-column ledger; no variant required beyond the AX stacking hold — method notes and effect lines wrap, options stack vertically; test state clears the home-indicator area.

## §F. UX Direction Gate

**Decision: Approve Concept 1 ceremony ledger.** Key choices with research laws: (1) switch-with-state-label first — Gestalt figure-ground, armed-or-not reads instantly with no ambiguous flash; (2) lock-now test attached to the armed state — the 10-second proof converts doubt into felt certainty, the counter-hypothesis anchor; (3) timing SECONDARY with per-option effect lines — Hick's law, three delays with stated tradeoffs, never silent defaults; (4) ≥44pt targets, 4.5:1 body / 3:1 large+UI contrast — Apple HIG + WCAG AA via `_app-wide-patterns.md §1.8` and `§1.3`; (5) fail-secure on disable-auth failure — error-prevention, the safe state survives the failure. No choice rests on bare judgment.
Archive: §B — two concepts compared, ceremony ledger approved. §C — substance checks passed, no imagery hero. §D — both candidates prototyped, tap-only path with OS-ceremony recovery intact. §E — ledger recommended after Remove-30% and Power-User passes.

## §G. Approved Wireframe

**Screen value sentence:** The user arms the app lock, proves it with a lock-now test, and tunes when it engages — then returns knowing the state at a glance.
**Primary meaning and action:** The meaning is a trust ceremony; the actions are Toggle app lock (verb-labeled with armed/disarmed state), Test lock now, and Set auto-lock delay.
**Minimum evidence visible now:** Lock toggle + biometric method row (Face ID / Touch ID per device), test-lock control, immediate / 1 min / 5 min timing options with effect lines, fallback path when hardware is absent.
**Supporting and deferred information:** Fallback behavior note (hardware-absent only); OS ceremony and OS unlock chrome (OS-owned, never restyled); disable-auth failure message (failure only).
**Dominant information carrier:** Labeled switch + method rows using ${type.headline} for the lock state and ${type.body} for method and effect lines on ${surface.card} over ${surface.page}.
**Grouping map and relationship type:** Three meaning groups (≤4 cap held): arming cluster + verification cluster + timing cluster; relationship is arm-then-prove — ceremony order, proof attached.
**Container inventory with justification:** Pushed trust screen over the 3-tab root: [Component: Nav Bar §1] standard with Back; [Component: Standard Card §4.1] arming and verification sections; [Component: List Row §7.1] method, fallback, and timing rows; [Component: Switch §9.1] lock toggle with state label; [Component: Radio §9.3] timing options; [Component: Inline Error §8.3] enroll/auth failure retry.
**Open-space role:** Open space separates arming (decision) from verification (proof) so the test reads as the consequence of arming, not a parallel option.
**Overload / long-content strategy:** Single ledger scrolls within 16pt margins; timing compresses to one-line options before the test is cut (Remove-30% rule); fallback reveals only on biometric-less devices.
**Empty-state value and next action:** No data-Empty exists (control surface always renders); the nearest edge is first-visit disarmed → next action is flip the toggle, with the method row explaining the path.
**Visual Hierarchy #1 → #4 (eye-priority order):** #1 lock switch + method → #2 verification test → #3 auto-lock timing → #4 fallback path (when present).
**Content Zones Map (A/B/C/D):** Action archetype — Zone A arming decision (switch + method), Zone B proof engagement (test-lock), Zone C timing discovery, Zone D utility (Back + fallback).
**ASCII layout with component references:**
```
+--------------------------------------+
| Nav Bar: Back | Privacy lock         |  [Nav Bar]
| App lock toggle (labeled: Off/On)    |  [Switch]
| Method row: Face ID + note           |  [List Row]
+--------------------------------------+
| Verification card:                   |
| [Test lock now] (>=44pt)             |  [Standard Card]
+--------------------------------------+
| Auto-lock: Immediate / 1 min / 5 min |  [Radio rows]
| Fallback path (if no biometrics)     |  [List Row]
+--------------------------------------+
```
**Component list citing _common-components.md §X.Y:** [Component: Nav Bar §1], [Component: Standard Card §4.1], [Component: List Row §7.1], [Component: Switch §9.1], [Component: Radio §9.3], [Component: Inline Error §8.3].
**Layout variants (≥1 for Medium/Dense):** Single-column holds at all widths; AX variant wraps method notes and effect lines with zero truncation (documented though Light density requires none).
Meaning-group cap note: three groups maximum held (arming / verification / timing).
Thumb-zone note: toggle and test-lock sit in the upper-middle reading flow with timing below; fallback is Back (incomplete setup abandons cleanly) — primary arming action reachable one-handed, no top-only commit.
Link-color note: a single app-wide action color marks only the toggle-on state, test-lock, and fallback route; state labels and effect lines never borrow it.
A11y notes: touch target floor 44pt per `_app-wide-patterns.md §1.8` (24px absolute floor honored; thumbs/glyphs inside rows only); body 4.5:1 and large/UI 3:1 per `_app-wide-patterns.md §1.3`; VoiceOver switch state + method + test before timing per `_app-wide-patterns.md §1.1`; Dynamic Type to 200% with wrapping per `_app-wide-patterns.md §1.2`; no app animation (OS transitions only), static under Reduce Motion per `_app-wide-patterns.md §1.4`.
Entry: WF-011 Settings privacy row, once-only first-lock nudge from WF-005 Today overflow — matching FS-023 §2. Exit: enable/verify → WF-011 Settings with lock-state subtitle updated; Back → WF-011 Settings with incomplete setup abandoned cleanly — matching FS-023 §2.
Source cites: UC-012 (Face ID / Touch ID lock + auto-lock on background) · EI-008 (every control exposes its options with the consequence visible — lock states preview their effect) · F-033 (toggle + enroll + test + disable) with F-034 timing carried on the delay options.
touch target row: toggle + method rows ≥44pt labeled; test-lock ≥44pt; timing rows ≥44pt; fallback ≥44pt; Back ≥44pt; 8pt spacing minimum.
