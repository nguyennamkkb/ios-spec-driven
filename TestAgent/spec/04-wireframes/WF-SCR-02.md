---
spec: 04-wireframes/WF-SCR-02
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-02-reminder-hour@0.1
updated: 2026-10-18
---

# WF-SCR-02 · Wireframe Reminder hour
Trace: SCR-02, DD-06
Status: active

## References

- Screen: SCR-02 — choose the reminder hour and decide whether notifications are on
- Surface: iphone
- Governing principles: DD-06 (one decision per view), DD-05 (say the consequence in words), DD-03 (the question is the interface — one question here: when, and whether)
- Option chosen in step 3: show the reminder at the hour the user picks, then ask for notifications (option A), so the permission arrives with its consequence already visible

## Layout regions

### R1 · The reminder at my hour

- Blocks: SCR-02.B01
- Priority: primary — the hour and what it produces are the same decision
- Surface: L1 tonal for the preview only (`TOK-19`) — a preview of a system notification is an object that must read as "this is what you will get"; the hour control itself stays at L0 with its spacing
- Relation: visible without scrolling at the default size; the preview keeps its shape when the copy around it grows
- Principle: DD-05

### R2 · The decision

- Blocks: SCR-02.B02
- Priority: primary — the direction of the first run depends on this answer
- Surface: L0 none — one accented action and one plain alternative, separated by spacing, never by frames (DD-01, DD-02)
- Relation: directly after R1, because the decision must be taken while its consequence is on screen; it also carries this step's frame — the "Step 2 of 2" line and the way back, both owned by B02 — and it never scrolls away (the content above scrolls, R2 holds its place)
- Principle: DD-02

## Content slots

- **hour** · control · source: user input, defaulting to the hour the app already suggested · 24-hour value shown as a time, one hour of granularity · type `TOK-12` · color `TOK-03` · overflow: never truncates
- **reminder-preview** · composed preview · source: fixed copy plus the chosen hour · title at most 40 characters ("How did today feel?"), body at most 90 characters, the hour repeated · type `TOK-12` / `TOK-13` · color `TOK-03` / `TOK-04` on `TOK-19` · overflow: the body drops to one line first, the hour never drops
- **benefit-line** · text · source: fixed copy · at most 100 characters, naming the one thing reminders do ("One reminder at your hour, so a busy day still gets recorded.") · type `TOK-13` · color `TOK-04` · overflow: two lines maximum, then it is cut by the layout, never the hour
- **turn-on** · control · source: fixed copy · "Turn on reminders" · type `TOK-12` · colour `TOK-05` (the only accent) · overflow: not applicable
- **not-now** · control · source: fixed copy · "Not now" · type `TOK-12` · color `TOK-04` with a full-size target · overflow: not applicable
- **progress** · text · source: the onboarding state · "Step 2 of 2" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **back** · control · source: the onboarding state · returns to `WF-SCR-01` without clearing the entry already saved · type `TOK-12` · overflow: not applicable

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| hour | tap or drag | sets the reminder hour and updates the preview in place | `TOK-28` haptic.select on each hour change | the consequence follows the choice immediately (DD-06) |
| turn-on | tap | the system asks for notification permission (the system draws that dialog; this wireframe does not) | `TOK-29` haptic.success on grant | the permission arrives with its benefit already shown (b6 Group B) |
| not-now | tap | continues to `WF-SCR-03` with the hour remembered for later | none | declining costs nothing and is reversible in `SCR-11` (DD-07) |
| back | tap | returns to `WF-SCR-01`, keeping the saved entry | none | the way back exists because no permission was answered yet |

## States

### WF-SCR-02.S-default · The decision

- R1 shows the hour (the app's suggestion) with the reminder as it will look; R2 shows "Turn on reminders" accented and "Not now" plain, and carries the step's own frame — the "Step 2 of 2" line and the way back

### WF-SCR-02.S-permission · Waiting for the system dialog

- R2's actions are unavailable while the system dialog is up and R1 dims to `TOK-06` at reduced contrast, so the screen never invites a second tap behind the dialog

### WF-SCR-02.S-success · Reminders are on

- R2 is replaced by the confirmation line ("Reminders are on for <hour>") and the way on to `WF-SCR-03`; no second celebration beyond one haptic (DD-02)

### WF-SCR-02.S-error · Declined, and the app continues

- R2 states in one line what is limited ("No reminder for now — you can turn it on in Settings."), offers the way on, and keeps the step line and the way back
- The entry already saved in `WF-SCR-01` is never mentioned as at risk (DD-07)

## Adaptivity

- Largest Dynamic Type: R1's preview body drops to one line and the hour keeps its slot; R2's two actions stack and both remain reachable; R3 stays visible while the content above scrolls
- Smallest supported screen: the benefit line is dropped first, then the preview body; the hour, the preview's title and both actions stay
- Dark mode: the preview uses the inverted `TOK-19` value; no other region changes, as none draws its own ground
- VoiceOver: reading order R1 → R2 → R3; the hour control reads as an adjustable value with its current hour; the preview reads as a single element ("reminder at 21:00, how did today feel"); the progress reads "Step 2 of 2"
- Reduce Motion: no motion is used on this screen except `TOK-25` on the hour change; with Reduce Motion it becomes an opacity change

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-06 | One decision per view: R1 is the hour with its consequence, R2 is the single yes/no, and nothing else is asked here |
| DD-05 | The consequence is stated in words twice — the preview body and the benefit line — and the hour is always written as a time, never as a bare number |
| DD-02 | Only "Turn on reminders" carries `TOK-05`; "Not now" is plain text at full target size |
| DD-03 | The question is "when, and whether"; the app never asks for a permission before the hour is chosen |
| DD-07 | Declining is described as a limit with a route back, never as a loss; the entry from step 1 is untouched |
| DD-01 | R2 is grouped by spacing and type at L0; the single tonal surface belongs to the preview object, not to a wrapper around the actions |
| DD-08 | One surface with an interaction reason (the preview must read as a system object), everything else at L0 |

- Anti-goals respected: no chart · exactly one question, with its yes/no as the answer · two type families (`TOK-10` is not used here; `TOK-12`/`TOK-13` only) · one accent · no numeral without a label (the hour is a time with "Reminders on" beside it) · no gradient · no mood is shown on this screen at all, so colour cannot carry it
- Signature motifs used: none of the three signature motifs is appropriate here; the screen uses the shared spacing and type scale so that nothing looks like a special onboarding surface (stated rather than invented)
- Anti-slop scan: no card stack, no badge, no decorative illustration, no centred hero — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — 1 HIGH fixed (two states named a region `R3` that does not exist; the step line and the way back are owned by `R2`, as its region text says); no BLOCKER
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-02 and to DD-06, DD-05, DD-02
- ✅ Meets section 6 of onboarding-wireframes.md: one idea (the hour and its permission), a specific primary label ("Turn on reminders"), Skip present as "Not now", no R0 (this is not the screen the launch screen resembles)
- ✅ Every SCR-02.Bxx block sits in exactly one region (B01 in R1, B02 in R2, whose frame carries the step line and the way back); no element outside a block
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review slot; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has default, and permission / success / error as the permission step requires — declining still continues
- ✅ Adaptivity complete for iPhone
- ✅ No ASCII, coordinates, pixel or point sizes, colour codes or "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
