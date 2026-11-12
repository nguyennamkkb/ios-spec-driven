# Splash and onboarding — knowledge for step 3 (screens)

Read this file **before** building the screen inventory. The onboarding itself is designed with the `mobile-onboarding` skill (philosophy, 7–13 screen sequence, personalization map, compliance); this file covers what `mobile-screens` records. Splash and onboarding are handled **first**: inventoried first, ordered first, written first. Reason: this is every new user's first experience, and it decides when permissions are requested and which personalisation data the main screens will use. Done last, it usually becomes a "bolted-on" part that contradicts the main screens.

Splash and onboarding exist **only on the iPhone surface**. Watch, widget and extension surfaces never carry `Kind: splash` or `Kind: onboarding`; they are ordered after every iPhone screen.

Main sources: Apple HIG — [Launching](https://developer.apple.com/design/human-interface-guidelines/launching), [Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding) (read 2026-10-17).

---

## 1. Three different things — don't merge them

| Thing | What it is | Is it an SCR? |
|---|---|---|
| **Launch screen** | A static system image shown the moment the app opens, then replaced by the first screen. It only makes the app *seem* to open fast. | **No.** Write one line in `_inventory.md`: which first screen the launch screen resembles |
| **Splash** | A short brand image/moment *after* the app has finished launching. Optional. | Yes, `Kind: splash`, at most 1 |
| **Onboarding** | The first-run argument: 7–13 steps that personalise, prove the promise and let the user do the core action once (`mobile-onboarding`). Required. | Yes, `Kind: onboarding`, one SCR per step |
| **Home** | The first main screen; onboarding hands over to it. | Yes, exactly one `Kind: home`, the inventory row right after the last onboarding step |

Apple rules to keep:

- **The launch screen is nearly identical to the first screen**, has no text (it cannot be localised), and no logo or advertising unless that is a fixed part of the first screen. It is not a splash.
- **A splash, if any, sits at the start of the onboarding flow**; with no onboarding it shows right after launch completes. It shows only long enough to glance at and must never feel like a forced wait.
- **Onboarding happens after launch completes**, is skippable as a whole, never repeats, and is quick per screen (one decision each) even when it is 7–13 screens long — see `mobile-onboarding` `philosophy.md` §4 for how this squares with the HIG.
- **Returning users** never see splash/onboarding again: the app restores exactly where they left off.

## 2. Do you need a splash?

Default is **no**. Add one only when at least one answer is "yes", and write a traceable reason:

- Is there real work to do on first launch (preparing data, migrating) that needs a moment to cover it? → the splash lasts only as long as that work, with no fake extra time.
- Does the DD have a brand-emotion principle best expressed by an opening moment? → splash on the very first launch only.

A splash never: blocks returning users, shows on every launch, contains terms or advertising.

## 3. Designing the onboarding

Invoke the `mobile-onboarding` skill. It reads the category leaders' flows, writes the philosophy and aha moment, and picks 7–13 archetypes (welcome, goal and context questions, personalised insight, first-value action, permission priming, commitment, plan building, soft paywall when the PRD monetizes, handover), each justified by the personalization map. Record its output in `_inventory.md` `## Splash and onboarding`.

Never put in onboarding: terms/licences (the App Store shows them), how to use iOS or the device, questions that change nothing, rating prompts, required account/name/email unless the PRD is account-based, or a purchase prompt before the first-value step.

## 4. Numbering and inventory

In `_inventory.md`, the **Splash and onboarding** section comes first:

- The `Order` column sets the order, never the ID number (conventions 12): the splash (if any) takes the first row, the 7–13 onboarding steps the next rows in display order, **then** the home (`Kind: home`), then the other iPhone main screens, then other surfaces. IDs come from `trace.py next-id SCR` and are never renumbered; a screen added later takes its place through `Order`.
- Each splash/onboarding SCR carries `Kind: splash` or `Kind: onboarding`; the home carries `Kind: home`. The script checks, from the `Order` column, that the onboarding rows follow each other, that home comes right after them, and the 7–13 count.
- Write the **Launch screen** line: which first screen it resembles (for new users: the splash or the first onboarding step; for returning users: the restored screen). These two cases may differ — say how that is handled.
- Write the **Returning users** line: how splash/onboarding are skipped and state restored; where onboarding/tutorial can be reopened (usually Settings or Help).

## 5. Trace for splash/onboarding screens

- `Trace:` to the `F` that the step introduces or serves (e.g. a "try it" step traces the check-in F), or to an `NFR` (privacy, system permissions, launch performance).
- If the PRD has no F/NFR to trace to (e.g. you want personalisation but no feature uses that data) → write a **CR**, do not add it yourself. That is a sign the step is not needed.

## 6. Writing an onboarding screen file

Use the SCR template like any screen, plus:

- **Goal**: one thing the user *can do* or *decides* after this step, not "learns about the app". Metric: step completion rate, time, skip rate.
- **Functional blocks**: **one idea** per step. Usually: a main content block (interaction or message), a primary action block, a skip block. A display-only block → `Static: true`.
- **Archetype and map row**: the archetype from `mobile-onboarding`, the principle it uses, and its personalization-map row (what the answer changes later).
- **Image need**: role and reason, or "none" (`mobile-onboarding` `onboarding-imagery.md`).
- **Options**: compare at least 2 viable ways for the step, assessed by time to first value and DD.
- **Edge cases**: skipping halfway; denying a permission (the app still continues, with reduced features); no network at the account step; opening the app a second time before finishing onboarding (resume the step or restart). Largest text is not an edge case or a state here: `mobile-wireframe` checks it on a temporary clone in 4c (conventions 3.2).
- **Copy deck**: follows the series skeleton and "say it once" (`mobile-onboarding` `visual-patterns.md` §4b) — title before description, the progress as the only step marker, a description that adds to the title, an action label that does not repeat it.
- **Delight moments**: usually at the moment the user completes their first action, not in an illustration.

## 7. Notes for later steps (reference only, do not write them here)

- Step 4 (wireframe): splash/onboarding are also wireframed first.
- Step 5 (flow): needs an edge `ENTRY:first-launch` → splash/first onboarding step, and `ENTRY:launch` → the restored screen.
- Step 6 (logic): an "onboarding completed" flag, an FR that stores each personalization-map answer and one that applies it where the map's "Changes later" column says, handling permission results.
