# Micro-interactions & haptics on wearables

> Sources: Apple HIG (Playing haptics, Digital Crown, Always-On, Action button),
> Wear OS (app principles), watch best practices.

## 1. Feedback is mandatory and very fast

- Every tap/crown input must get an **instant** (< 100 ms) response: visual + haptic.
- Feedback must be **semantically consistent** (success ≠ warning ≠ error).
- No "silent waiting" — the user must always know input was received.

## 2. Haptics

| Principle | Detail |
|---|---|
| Right moment | Confirm actions, important warnings, milestones in a workout session |
| Right type | Each feedback type has its own vibration pattern, which users learn |
| No overuse | Gratuitous/continuous vibration ⇒ signal loss + annoyance |
| Has a complement | Always a matching visual representation (never haptics-dependent) |
| In Always-On | Never distracting except for genuine alerts |

## 3. Crown / rotary

- The primary **scroll/adjust** axis, precise (doesn't cover the screen).
- Accompanied by a **light haptic** at detents so values can be "felt".
- **Always provide a touch alternative** (a11y + differing habits).

## 4. Secondary button (Action/Side button)

- Assigned **1 core function**, label ≤ 3 words.
- Let **the system teach** the user; don't repeat instructions.
- Instant feedback so users trust the press registered.

## 5. Always-On / dim

- When the wrist drops: **dim**, keep **primary content**, fade secondary content.
- **Avoid changes/animations** when Always-On toggles on/off.
- During workouts: primary metrics stay legible when dimmed.

## 6. Micro-interaction checklist

- [ ] Every tap gets feedback < 100 ms.
- [ ] Haptics of the right type at the right moment; with a visual representation.
- [ ] Crown has haptics + a touch alternative.
- [ ] Secondary button: core function, label ≤ 3 words.
- [ ] Always-On: correct dimming, non-distracting.
- [ ] Workout sessions: clear pace/ending via touch + vision.
