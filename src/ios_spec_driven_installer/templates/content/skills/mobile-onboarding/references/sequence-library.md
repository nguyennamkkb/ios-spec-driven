# Sequence library

Archetypes for a 7–13 screen onboarding. Pick, order and justify; never pad. Each chosen archetype becomes one `SCR` with `Kind: onboarding`, numbered in the order below unless a reason is written.

## 1. Archetypes

| # | Archetype | Job | Principle | Collects | Changes later (map) | Image need | Required? |
|---|---|---|---|---|---|---|---|
| A1 | Welcome / promise | State one outcome the app can keep; "Get started" (+ "Sign in" only when the PRD has accounts) | First impression, clear promise | — | — | hero (full-bleed or inset) | **yes** |
| A2 | Goal question | The user picks their main goal (single choice) | Commitment & consistency — a low-cost first yes | goal | plan, Home first state, paywall headline | spot or none | **yes** |
| A3 | Context question | Current habit, frequency, pain | Personalisation | context | insight wording, defaults | none | **yes** |
| A4 | Second context question | Level, available time, constraints | Personalisation | context | plan intensity, reminder default | none | optional |
| A5 | Attribution | "How did you hear about us?" | Measurement (Adapty case ≈ +10 %) | channel | analytics only — state it | none | optional, place late |
| A6 | Personalised insight | Reflect the answers back with one true, sourced statement | Feeling understood; proof | — | — | illustration | **yes** |
| A7 | Social proof | Real, dated, sourced numbers or reviews | Social proof | — | — | evidence (screenshot-free) | optional |
| A8 | First-value action | The user does the core action once (interactive) | Learn by doing (`platform-guidelines`, NN/g) | the first real entry | Home opens on this data | none — the UI is the hero | **yes** |
| A9 | Permission priming | One pre-alert screen right before the system alert the next step needs | Permission priming (`platform-guidelines` Privacy) | consent via the system alert | the feature it unlocks | spot | only if a feature needs it |
| A10 | Commitment | The user sets a target (time, frequency) | Commitment, goal gradient | target | reminders, plan, progress | spot | optional |
| A11 | Plan building | 3–6 s listing the real inputs being used | Labor illusion (only real work) | — | the plan shown next | illustration | optional (yes when a plan exists) |
| A12 | Soft paywall | What the user gets, price, trial length, post-trial price, restore, a visible close | Value before purchase (`platform-guidelines`, `store-review` rules on subscriptions) | purchase or close | entitlement | hero or none | **yes when the PRD monetizes** |
| A13 | Handover | The plan or seeded Home, one line on what happens next | Goal gradient — the finish line | — | Home first state | none | optional (Home can be the handover) |

## 2. Minimum 7-screen set

A1 Welcome → A2 Goal → A3 Context → A6 Insight → A8 First value → A11 Plan building → A12 Paywall (or A13 Handover when the app does not monetize) → **Home**.

Add A4, A5, A7, A9, A10 up to 13 only when the map shows what each one changes.

## 3. Ordering rules

1. **Value before asks.** The first-value action (A8) comes before any permission (A9) and before the paywall (A12).
2. **Asks grow in cost.** Taps first (A2–A4), then a real action (A8), then a target (A10), then money (A12).
3. **A permission sits next to its use.** A9 directly precedes the step or screen that needs it; no permission at launch unless the app cannot work without it.
4. **The paywall is last but one.** After it, the user lands on Home (or A13) whether they subscribe or close.
5. **One decision per screen.** A screen that asks two questions becomes two screens or loses one.

## 4. Category variants

| Category | Emphasis | Typical length |
|---|---|---|
| Habit, health, mood, fitness | Goal + context + insight + first entry + plan + reminder priming + paywall | 9–13 |
| Learning | Goal + level + a first mini-lesson as the first value + commitment + paywall | 9–12 |
| Finance | Goal + context + one safe first action (categorise one expense, set one budget) + privacy promise + paywall | 8–11 |
| Productivity / utility | Promise + one context question + the core action done once + optional integration priming + paywall or handover | 7–8 (each screen must still pass the map) |
| Content / social | Interests (feeds the first view) + a first follow or save + notification priming + handover | 7–10 |

These ranges are planning guides, not quotas; the rule in `philosophy.md` section 5 decides.

## 5. Progress and skipping

- Show the progress from A2 onward, as a designed pattern (bar or segments) or as text "Step x of N" — one of the two for the whole flow, never both (`visual-patterns.md` §4b); N is the real number of remaining steps, and a branch that shortens the flow moves the bar forward, never back.
- Every question screen has "Skip" with a sensible default stated in the map; the whole flow can be left (and is never shown again once skipped or finished).
- A9 pre-alert screens are the exception: one "Continue" that opens the system alert, no cancel (the user declines in the system alert).
