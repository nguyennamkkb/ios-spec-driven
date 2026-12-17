# Guide to splitting and specifying screens

## 1. Grouping features into screens

Ask in this order:

1. **What is the user trying to achieve right now?** Each different answer is a candidate screen.
2. **Which F are used together, in the same mood?** Group them.
3. **Which F need full attention** (long input, an important decision)? Split them out, usually as a sheet or a pushed screen.
4. **Which system screens are mandatory?** Onboarding, permission requests, settings, biometric lock, a global error screen, and a paywall reachable after onboarding when the PRD sells a plan.

A sensible size, not counting splash and the 7–13 onboarding screens: a small app has 8–15 phone main screens. Fewer than 6 usually means cramming; more than 20 usually means splitting by feature.

## 2. Order of value for blocks

Order blocks by asking: "If the user only has time to do one thing on this screen, what is it?" That block is `B01`. This order feeds the visual hierarchy in the wireframe, so it needs a reason.

## 3. Comparing options

Template:

| Criterion | Option A: <name> | Option B: <name> |
|---|---|---|
| Steps for the main task | | |
| Fit with DD-xx | | |
| Risk / build cost | | |
| Accessibility | | |

**Choice:** <A/B> — because <reason tracing DD, MKT or PER>.

Example for the "log a mood" block in a mood tracker: A = pick a level on a 5-step scale, then add tags; B = one continuous drag picks the level, tags are an optional step. Both options are viable; they differ in speed and in data detail.

## 4. Delight moments

Describe them as **behaviour + feeling**, not visuals:

- Good: "After saving, the streak goes up by one with a light haptic; no fireworks because of DD-02 (calm)."
- Bad: "Orange confetti flies in from the top corner."

## 5. Banned words in screen files

Position: top, bottom, left, right, corner, centre, header, footer, sidebar.
Shapes: card, grid, list cell, bubble, pill, banner, tab bar (except when talking about navigation in the flow step).
Specs: any size number, colour code, font name.

These belong to the wireframe and the design direction. Writing them here locks the wireframe agent into a layout nobody has weighed yet.

## 6. Non-phone surfaces

Plan these only for targets declared in `01-prd` `targets:`. Each surface is its own `SCR` with `Surface:` set, ordered after every phone screen in the inventory. Trace each block to the F that carries the matching `Target:`. The banned-words rule in section 5 still applies. Use the platform skills named in SKILL.md for the platform rules.

### 6.1 Widgets (`Surface: widget`)

- **One SCR per widget kind** (a kind is one entry in the widget gallery, e.g. "Today's mood" and "Weekly streak" are two SCRs). Sizes of the same kind stay in one SCR.
- **Functional blocks = the data shown.** One block per piece of information (today's entry, streak count, next reminder) plus one block per interactive action (buttons or toggles that act without opening the app, when the profile supports them) if the PRD asks for it.
- **Supported families**: list them in Usage context (`systemSmall`, `systemMedium`, `systemLarge`, `accessoryCircular`, `accessoryRectangular`, `accessoryInline` for Lock Screen / StandBy) and say which blocks survive in the smallest family. Order of value decides what drops first.
- **Timeline and refresh**: state when the content changes (time-based, after the user logs something in the app, on a server event) and how fresh it must be. The system rations reloads, so a widget that needs second-by-second updates is a sign the feature belongs elsewhere.
- **Tap targets that deep-link**: every tap opens the phone app at a specific place. Name the destination SCR for the whole widget and for each tappable block; the flow step turns these into `Nav: open-app` edges.
- **Edge cases**: app never opened (no data yet), stale data, data locked behind Face ID, privacy redaction on the Lock Screen. The `placeholder` state (conventions 3.2) is always in `## States`.
- **`ongoing-activity` surfaces** are a widget surface too (`Surface: widget`), one SCR per activity type. Describe the start/end trigger (which F starts it, what ends it), the data shown in each presentation the profile defines for the activity (for example lock-screen and compact forms) as separate blocks, update frequency, and the maximum duration. Only plan one when an F describes an ongoing, time-bound event.

### 6.2 Wearable (`Surface: wearable`)

- **Glanceable goal**: the Goal sentence describes something done in a few seconds after a wrist raise. The metric is usually time-to-done (≤ 5 seconds) or taps (≤ 2).
- **Short sessions**: few blocks (1–3), one primary action per screen, no long input; dictation or preset choices instead of typing.
- **Complications**: plan each complication as a block on the watch SCR that owns its data (or a separate SCR when it has its own goal), listing the families it supports and the deep-link target.
- **Independence**: state what works without the phone nearby and what waits for sync. Edge cases include a disconnected phone and a first launch before the phone app has synced data.

### 6.3 App extensions (`Surface: extension:<kind>`)

- **Host constraints**: the extension runs inside another app (share sheet, notification, keyboard, Safari) with tight memory and time limits and no access to most app UI. State the host and what the user is in the middle of.
- **Minimal blocks**: usually one input/confirm block and one result block. Anything that needs more belongs in the app.
- **Hand-off to the app**: name the moment the extension opens the app (or saves to the shared `shared-storage` for the app to pick up later) and the destination SCR.
- Kinds: `share` (receive content from another app), `action` (transform content in place), `notification` (custom notification content/actions), `quick-action` (actions the system or an assistant can start), `keyboard` (custom keyboard), `web-extension` (extends the browser). Which kinds exist is decided by the selected profiles.
