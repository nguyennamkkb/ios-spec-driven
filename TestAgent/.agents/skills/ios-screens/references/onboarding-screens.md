# Splash and onboarding — knowledge for step 3 (screens)

Read this file **before** building the screen inventory. Splash and onboarding are handled **first**: inventoried first, numbered first, written first. Reason: this is every new user's first experience, and it decides when permissions are requested and which personalisation data the main screens will use. Done last, it usually becomes a "bolted-on" part that contradicts the main screens.

Splash and onboarding exist **only on the iPhone surface**. Watch, widget and extension surfaces never carry `Kind: splash` or `Kind: onboarding`; they are numbered after every iPhone screen.

Main sources: Apple HIG — [Launching](https://developer.apple.com/design/human-interface-guidelines/launching), [Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding) (read 2026-10-17).

---

## 1. Three different things — don't merge them

| Thing | What it is | Is it an SCR? |
|---|---|---|
| **Launch screen** | A static system image shown the moment the app opens, then replaced by the first screen. It only makes the app *seem* to open fast. | **No.** Write one line in `_inventory.md`: which first screen the launch screen resembles |
| **Splash** | A short brand image/moment *after* the app has finished launching. Optional. | Yes, `Kind: splash`, at most 1 |
| **Onboarding** | A short sequence of steps that helps a new user get going quickly. Optional. | Yes, `Kind: onboarding`, one SCR per step |

Apple rules to keep:

- **The launch screen is nearly identical to the first screen**, has no text (it cannot be localised), and no logo or advertising unless that is a fixed part of the first screen. It is not a splash.
- **A splash, if any, sits at the start of the onboarding flow**; with no onboarding it shows right after launch completes. It shows only long enough to glance at and must never feel like a forced wait.
- **Onboarding happens after launch completes**, must be quick, pleasant and **skippable**.
- **Returning users** never see splash/onboarding again: the app restores exactly where they left off.

## 2. Do you need a splash?

Default is **no**. Add one only when at least one answer is "yes", and write a traceable reason:

- Is there real work to do on first launch (preparing data, migrating) that needs a moment to cover it? → the splash lasts only as long as that work, with no fake extra time.
- Does the DD have a brand-emotion principle best expressed by an opening moment? → splash on the very first launch only.

A splash never: blocks returning users, shows on every launch, contains terms or advertising.

## 3. Choosing the onboarding style

Choose **as little as possible**. Best of all, users understand the app by using it.

| Style | Use when | Typical steps |
|---|---|---|
| **A. No onboarding + contextual tips** | The main task explains itself | 0 onboarding SCRs; tips are a block on the main screen (TipKit) |
| **B. Try the main task** | The value lies in one action (e.g. logging a first mood) | 1–2 SCRs: do it for real, on real or safe data |
| **C. Short personalisation** | The answers **really change** the experience | 1 SCR, 1–3 questions, with defaults, skippable |
| **D. Explain permissions first** | The app **cannot work** without a permission (check-in reminder notifications, HealthKit…) | 1 SCR per permission group; request the rest when the user reaches the feature |
| **E. Account** | The PRD requires an account before use | Delay as long as possible; prefer Sign in with Apple |

Styles can be combined (e.g. B + D), but the total stays **at most 3–5 steps**. More than that needs a traceable reason and user approval.

Never put in onboarding: terms/licences (let the App Store show them), how to use iOS or the device, non-essential settings (set sensible defaults), rating or purchase prompts (wait until the user has experienced the app).

## 4. Numbering and inventory

In `_inventory.md`, the **Splash and onboarding** section comes first:

- `SCR-01` is the splash (if any), followed by the onboarding steps in display order, **then** the iPhone main screens, then other surfaces.
- Each splash/onboarding SCR carries `Kind: splash` or `Kind: onboarding`. The script checks that their numbers are lower than every iPhone main screen.
- Write the **Launch screen** line: which first screen it resembles (for new users: the splash or the first onboarding step; for returning users: the restored screen). These two cases may differ — say how that is handled.
- Write the **Returning users** line: how splash/onboarding are skipped and state restored; where onboarding/tutorial can be reopened (usually Settings or Help).

## 5. Trace for splash/onboarding screens

- `Trace:` to the `F` that the step introduces or serves (e.g. a "try it" step traces the check-in F), or to an `NFR` (privacy, system permissions, launch performance).
- If the PRD has no F/NFR to trace to (e.g. you want personalisation but no feature uses that data) → write a **CR**, do not add it yourself. That is a sign the step is not needed.

## 6. Writing an onboarding screen file

Use the SCR template like any screen, plus:

- **Goal**: one thing the user *can do* or *decides* after this step, not "learns about the app". Metric: step completion rate, time, skip rate.
- **Functional blocks**: **one idea** per step. Usually: a main content block (interaction or message), a primary action block, a skip block. A display-only block → `Static: true`.
- **Implementation options**: compare at least 2 ways for the most important step, e.g. "3-slide intro" versus "try the main task straight away" — assessed by time to first value and DD.
- **Edge cases**: skipping halfway; denying a permission (the app still continues, with reduced features); no network at the account step; opening the app a second time before finishing onboarding (resume the step or restart); the largest text size making content longer than the screen.
- **Delight moments**: usually at the moment the user completes their first action, not in an illustration.

## 7. Notes for later steps (reference only, do not write them here)

- Step 4 (wireframe): splash/onboarding are also wireframed first.
- Step 5 (flow): needs an edge `ENTRY:first-launch` → splash/first onboarding step, and `ENTRY:launch` → the restored screen.
- Step 6 (logic): an "onboarding completed" flag, storing personalisation choices, handling permission results.
