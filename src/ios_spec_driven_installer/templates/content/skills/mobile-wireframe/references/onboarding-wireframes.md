# Splash and onboarding — knowledge for step 4 (wireframe)

Read this file **before** writing the first wireframe. `Kind: splash` and `Kind: onboarding` screens (phone surface only) take the first rows of the inventory's `Order`, so they are briefed and drawn **first**, in that order. Every rule of `wireframe-guide.md` still applies: no ASCII, no coordinates, no px/pt, no color codes — only regions, hierarchy, slots, interactions, states and adaptivity.

Main sources: the `platform-guidelines` of each selected platform for launching and onboarding (links in `profiles/<platform>.md`) (read 2026-10-17).

---

## 1. Launch screen (written in the wireframe of the first screen)

The launch screen has no wireframe file of its own. In the wireframe of the screen that `_inventory.md` names as "the launch screen resembles this screen", add a region **R0 · Launch screen** describing:

- **What it keeps**: only the *unchanging* parts of the first frame — the background (color token), the navigation bar / tab bar if the screen has one. No text (it cannot be localized). No logo unless the logo is a fixed part of that screen.
- **What it drops**: all dynamic content (data, text, numbers).
- **Mode matching**: light/dark following the system, and the current orientation.
- **Transition**: no "flash moment" when the launch screen is replaced by the real screen — background and bars must line up.

## 2. Splash

One moment, **one idea**:

- **Region**: R1 · Brand moment — primary, and the only region. No buttons, no long text, no terms.
- **Duration**: described by conditions, not a hard number — "ends as soon as data preparation finishes; if there is no real work, only long enough for a glance; never keeps the user waiting longer". If there is long work, state the behaviour when it runs too long (switch to `S-loading` with progress).
- **Motion**: reference the motion TOK and DD. A static version is required for **`reduced-motion`**.
- **`screen-reader`**: reads the app name once or nothing; never forces the user to listen through an introduction.
- **First launch only**: state whether the splash appears when the app is reopened (usually not).

## 3. Onboarding step — common frame

Each step is one idea, with a clear hierarchy, inside the series skeleton fixed in `_inventory.md` (`mobile-onboarding` `visual-patterns.md` §4b): the same region order, title above description, one alignment and one progress form on every step.

| Region | Priority | Content |
|---|---|---|
| Main content | primary | One try-it action, one question, or one message — not all three |
| Primary action | primary | One button to continue; the label says exactly what will happen ("Save my first mood", not "Next") — except a permission pre-alert, whose single button is "Continue" and opens the system alert (`platform-guidelines` Privacy) |
| Skip | secondary | Present on every question and content step, with its stated default; **absent** on a permission pre-alert (the user declines in the system alert) |
| Progress | tertiary | the skeleton's one form — a designed pattern (bar or segments) or text "Step x of N", never both — from the first question on; N is the real number of remaining steps and only moves forward; the only step marker on the screen |

Content slots need realistic limits: a short title (one line at the default text size), a description of at most 2 sentences. Give limits in characters, not in sizes.

Interactions:

- Continue with a button; swiping is only secondary — never make a hidden gesture the only way forward.
- There is a way back to the previous step (unless the previous step was an answered permission request).
- The primary action and Skip stay visible, even at the largest text size (the content scrolls; the actions are never pushed off screen).

## 4. By step type

**Try the main task** (type B): use the **same controls** as the main screen (reference the main screen's blocks) so the user does not learn things twice. State whether the try-it result is actually saved. The hook is the feedback when the task completes.

**Personalisation** (type C): every question has a default or can be skipped; state what each answer changes and on which screen. No more than 3 questions per step.

**Permission explanation** (type D): the app draws the explanation screen, the **system** draws the permission dialog — the wireframe does not describe the system dialog. These states are required:

- `S-default`: explains the concrete benefit to the user, with one "Continue" that opens the system dialog and no cancel or "later" (the user declines in the system dialog).
- `S-permission`: waiting for the user to answer the system dialog.
- `S-success`: allowed → continue.
- `S-error`: declined → **still continue**, say briefly which feature is limited and that it can be turned on again in Settings. Never a dead end.

**Account** (type E): `S-loading` while signing in, `S-error` with a way to retry, `S-offline` if the network is required; the platform account sign-in is the first option where the platform requires it.

## 5. Last step and handover to the app

- The last step ends on the first main screen, in the state that suits a new user (usually that screen's `S-empty` — reference the matching WF).
- If the user quits midway: state whether the next launch resumes the unfinished step or goes straight into the app (must match `_inventory.md`).

## 6. Additional self-check for splash/onboarding wireframes

- Splash: a single primary region, duration described by conditions, a `reduced-motion` version.
- Launch screen (R0) is described in the wireframe of the first screen: no text, matching background and bars.
- Each onboarding step holds one idea; the primary action has a specific label; Skip is always visible.
- The permission step has `S-default`, `S-permission`, `S-success`, `S-error`, and declining still continues.
- The primary action and Skip remain reachable at the largest text size; continuing does not rely on a swipe gesture alone.
- `screen-reader` reads the progress ("Step x of N") and a clear label for every control.
- Series review (4c, after the last onboarding step is drawn): `screenshot` every onboarding frame and compare them side by side — same region order, title above description, one alignment, one progress form in one place, Back / Skip / action in the same place; no step label beside the progress, no description restating the title, no note repeating what the screen shows. A drifting step is fixed before 4d.
