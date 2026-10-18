---
spec: 04-wireframes/WF-SCR-10
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-10-premium@0.1
updated: 2026-10-18
---

# WF-SCR-10 · Wireframe Premium
Trace: SCR-10, DD-05
Status: active

## References

- Screen: SCR-10 — decide about the subscription, start the trial or restore a purchase
- Surface: iphone
- Governing principles: DD-05 (the standing, the limits, both prices, the trial and the exit are words), DD-02 (exactly one accent, on the commit), DD-07 (nothing a decision removes; the trial is a date, never a countdown), DD-08 (tone groups, no bordered container, one floating layer)
- Option chosen in step 3: one commit with the other price beside it (B03 option A) — the monthly price is a labelled alternative that rewrites the commit's own words

## Layout regions

### R1 · Where you stand, and what stays free

- Blocks: SCR-10.B01
- Priority: primary — a person who suspects a trap reads the boundary before the offer, so this reading wins the first glance
- Surface: L1 tonal (`TOK-19`) — the standing and the free limits are one statement that must hold together as the screen's first object; the rest of the page stays at L0
- Relation: visible without scrolling at the default size and above every other region, so the standing wins the first glance; it keeps its place while the rest scrolls
- Principle: DD-07

### R2 · What premium adds, each beside what stays free

- Blocks: SCR-10.B02
- Priority: secondary — six additions, each read next to the free version it replaces, so the comparison is honest in both directions
- Surface: L0 none — each addition is a word with its free counterpart underneath, separated by `TOK-14`; no locked rows and no border, because a lock is the shape this screen answers
- Relation: sits directly under R1 and before the terms and the offer; each line names where the addition appears in the app so a claim can be checked after purchase
- Principle: DD-05

### R3 · The terms and the way out

- Blocks: SCR-10.B05
- Priority: tertiary — light in weight, but read before the offer: the exit is never behind another screen and is never set as fine print
- Surface: L0 none — the terms are words at `TOK-12`, at the same size as a value rather than at caption size, because fine print is exactly the failure this region answers (MKT-08)
- Relation: sited between the additions and the offer so the conditions are read before the commit is reached; it does not collapse, fold or hide behind a disclosure control
- Principle: DD-05

### R4 · The offer: two prices, one commit, the trial as days

- Blocks: SCR-10.B03
- Priority: primary — this is the screen's one decision and the only region that carries an accent
- Surface: L0 none — two labelled prices and one accented commit `TOK-05`, with the trial stated as a sequence of days in `TOK-13`; no promotional material, no gradient and no card around the offer
- Relation: sited after the standing, the additions and the terms, so at the default size the boundary and the exit are read before the commit is reached and the accent never wins the first glance — which R1 must win (the standing); the monthly price sits visible beside the annual one and never as a second commit
- Principle: DD-02

### R5 · Restore a purchase

- Blocks: SCR-10.B04
- Priority: secondary — the recovery path for a reinstall or a second device, read from the same page as the offer
- Surface: L0 none — a state line in words and one plain control at full target size; no accent, since the commit is the only accented control
- Relation: directly after the offer; when something is found, the region hands off to the manage path instead of offering a second decision
- Principle: DD-07

## Content slots

- **plan-state** · text · source: the store entitlement · "free", "trial until 25 Oct", "premium until 18 Oct 2027", "renews 18 Oct" · type `TOK-12` · color `TOK-03` on `TOK-19` · overflow: never truncates
- **free-limits** · text · source: the tier definition · "unlimited check-ins · ten tags · 90 days of history · one driver a week · entry inside the app" — at most 110 characters · type `TOK-12` · color `TOK-03` on `TOK-19` · overflow: wraps to three lines; the 90 days and the one-driver limits never drop
- **entries-safe-line** · text · source: the local record · "1,140 entries, none of them affected by this decision" · type `TOK-13` · color `TOK-04` on `TOK-19` · overflow: never truncates
- **addition-line** · text pair · source: the tier · the addition in `TOK-12` ("check-in away from the app — Home Screen, Lock Screen, Siri and Shortcuts") with its free counterpart in `TOK-13` ("free: the check-in inside the app") and the place it appears ("week insight", "days") · color `TOK-03` / `TOK-04` · overflow: the free counterpart never drops, because it is the honesty of the comparison
- **annual-price** · text · source: the store's price for the year · "$29.99 per year" with "about $2.50 a month" labelled as the equivalent · type `TOK-12` · color `TOK-03` · overflow: never truncates; the label "per year" never drops
- **monthly-price** · control · source: the store's price for the month · "$3.99 per month", at a full-size target · type `TOK-12` · color `TOK-03`, selection `TOK-18` · overflow: never truncates
- **trial-days** · text · source: the store's trial configuration, always stated as an end date (CR-02) · "today: the trial starts and nothing is charged · the day before it ends: a reminder names the date and the price that follows · the last day: the subscription starts at $29.99 per year · any day before that: cancel and nothing is charged" · type `TOK-13` · color `TOK-04` · overflow: each day is its own line and no line is dropped; a countdown is never shown in any state. Read-only: the trial is read, never acted on
- **commit** · control · source: the two prices and the trial's end · its own label names the charge and the date ("Start the free trial until 25 Oct, then $29.99 a year at the yearly price") · type `TOK-12` · colour `TOK-05` (the only accent on the screen) · shape `TOK-15` for the control's corner family · overflow: the label wraps to two lines; the price and the date are never dropped
- **restore-state** · text · source: the Apple Account check · "checking your Apple Account", "restored: premium until 18 Oct 2027", "nothing found for this Apple Account" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **restore** · control · source: fixed copy · "Restore a purchase" · type `TOK-12` · color `TOK-03` with a full-size target · overflow: not applicable
- **restore-entries-line** · text · source: the record and the iCloud private database · "a reinstall never removed your entries — they come back from your iCloud private database · 1,140 entries" · type `TOK-13` · color `TOK-04` · overflow: two lines maximum
- **cancel-terms** · text · source: fixed copy under NFR-10 · "cancel any time in your Apple Account's subscriptions; cancelling keeps every entry and only returns the app to the free limits" — at most 130 characters · type `TOK-12` · color `TOK-03` · overflow: three lines maximum, never truncated
- **manage-path** · text · source: the system's convention, named as a convention · "Settings → your name → Subscriptions" · type `TOK-12` · color `TOK-03` · overflow: never truncates
- **privacy-line** · text · source: fixed copy under NFR-02 · "no ads, no third-party tracking, nothing leaving your iCloud private database" · type `TOK-13` · color `TOK-04` · overflow: two lines maximum

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| monthly-price | tap | makes the monthly price the current one and rewrites the commit's own words to name that charge; the annual price stays visible as the labelled alternative | `TOK-28` haptic.select | two prices, one commit and one accent (DD-02) |
| annual-price | tap | returns the annual price to the commit's words | `TOK-28` | the choice is reversible before anything is charged (DD-05) |
| commit | tap | opens the store's own purchase surface (the system draws it; this wireframe does not) | `TOK-29` haptic.success on completion, `TOK-26` motion.transition while it presents | the commit's own words are the price (DD-05) |
| restore | tap | checks the Apple Account and states the result in words; nothing on the screen changes until the store answers | `TOK-26` | a purchase is recoverable from the same reading as the offer (MKT-08) |
| manage-path | tap | opens the system Settings app at the app's page, named as the system convention it is | none | the exit is a named path, not a hunt (DD-05) |

## States

### WF-SCR-10.S-default · The standing, the offer and the way out

- R1 reads the plan, the free limits and the entry count; R2 lists the additions with their free counterparts; R3 reads the terms; R4 holds both prices, the trial days and the one accented commit; R5 offers restore with the line about the entries
- When the app is already trialing or subscribed, R1 states the standing and R3 carries the manage path; R4 and R5 are absent rather than shown disabled without a reason

### WF-SCR-10.S-loading · A purchase or a restore is in flight

- Regions that change: R4 or R5, and R1 only when the store answers
- Replacement content: the control keeps its label and its price beside a progress indicator, so the price is never replaced by a spinner alone; when the store reports that a purchase is waiting for approval (Ask to Buy), the same treatment states in words that approval is pending and the premium surfaces stay as they were; R5 states "checking your Apple Account" while it checks
- What the user does next: nothing is required; the page stays readable and the terms stay visible

### WF-SCR-10.S-success · The trial or the subscription has started

- Regions that change: R1, R4 and R5
- Replacement content: R1's plan state becomes the new standing ("trial until 25 Oct"); R4 is replaced by a confirmation stating the date of the first charge and repeating that no entry is affected, with the manage path in words; R5 is replaced by the manage path
- What the user does next: read the confirmation and leave, or open the manage path; nothing celebrates and no second confirmation is asked (DD-02)

### WF-SCR-10.S-error · The purchase failed, or nothing was found to restore

- Regions that change: R4 or R5, with R1 untouched
- Replacement content: one line in words with the store's own reason, a retry, and the statement that nothing was charged; the commit keeps its label and its price and is never left disabled without a reason; when a restore finds nothing, R5 names which Apple Account was checked and R4 keeps the two prices, so the state is not a dead end
- What the user does next: retry the commit or the restore; the record in R1 is untouched and no entry was affected

### WF-SCR-10.S-offline · The prices cannot be confirmed

- Regions that change: R4
- Replacement content: R4 states that the prices cannot be confirmed without a network and offers a retry; no price and no date is shown, so a figure the store has not confirmed is never displayed (MKT-08); R1, R2 and R3 stay readable
- What the user does next: retry, or read the free limits and the terms and return later; nothing is bought and nothing is lost

## Adaptivity

- Largest Dynamic Type: the commit's label wraps to two lines and keeps the price and the date; the trial's four day-lines stack at their full length and none is dropped; the free limits and the free counterparts grow line by line; R1's plan state and entry count stay on one line each
- Smallest supported screen: R2's free counterparts drop to one line each and the addition lines shorten to the addition itself; the standing, the free limits' 90 days, the terms, both prices and the commit stay
- Dark mode: every slot follows its `TOK` pair; R1's tonal object uses the inverted `TOK-19` value; the accent keeps its contrast as a filled control against the page ground in both appearances
- VoiceOver: reading order R1 → R2 → R3 → R4 → R5, so the terms are read before the offer; the commit reads as one element naming the trial's end and the price that follows; both prices read as labelled values with their period; each addition reads as the addition followed by its free counterpart; the trial lines read in sequence and never as a countdown; the restore state reads as words
- Reduce Motion: the store surface presents as a cross-fade instead of a directional transition, and the in-flight treatment keeps the label beside the progress; the accent never animates

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-05 | The plan, the free limits, each addition beside its free counterpart, both prices, the trial as days, the cancellation terms and the manage path are all words; no value is carried by a badge, an icon or a badge-like label |
| DD-02 | Exactly one control carries `TOK-05` — the commit — and the alternative price is a labelled choice that rewrites the commit's words rather than a second accented control; no surface on the screen is accented for emphasis |
| DD-07 | R1 states that no entry is affected and R3 states what cancelling keeps; the trial is a date and never a countdown; a lapsed subscription removes nothing, and R5 states that a reinstall never removed an entry |
| DD-08 | R1 is the screen's one tonal grouping and no bordered container exists anywhere; the only floating layer is the store's own purchase surface (one layer at a time, `TOK-20`), and the terms are never set as fine print chrome |
| DD-06 | One decision per reading: the standing, the additions, the terms, the offer and the restore are five separate readings in that order, and no region asks the user to compare two offers side by side |

- Anti-goals respected: no chart without a sentence — the screen carries no chart and every addition is a sentence · at most 1 question per screen — the screen asks nothing about the user and offers one decision · at most 2 type families — system type throughout, and the serif sentence role is not used · at most 1 accent colour per view — the commit alone; the offer is explicitly not an accent surface (DD-02's Don't), and the accent is not reached before the standing, the additions and the terms are read · no numeral without a label — "$29.99 per year", "$3.99 per month", "about $2.50 a month", "90 days of history", "1,140 entries", "ten tags" · no gradient anywhere — no material, gradient or promotional illustration, because the offer must read as a document · mood never carried by colour alone — no mood appears on this screen at all
- Signature motifs used: the accent on the commit is the one borrowed signature · the serif sentence, the today tint, the dot row and the page shape are not used — none belongs to a decision about a plan, and borrowing them would make an offer look like a reading
- Anti-slop scan (style vocabulary section 5): no gradient or glow, no glass for decoration, no badge or eyebrow label, no promotional illustration, no equal-weight card stack, no one-off radius — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — 1 HIGH fixed: with the commit accented it would have won the first glance over the standing, so R4's relation now states that the offer is sited behind the standing, the additions and the terms and the accent never leads; 2 MEDIUM fixed: `free-limits` and `trial-days` were listed as tap rows although both are read-only words, and they no longer appear as controls. Also fixed: both prices keep full-size targets
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-10 and to DD-05, DD-02, DD-07, DD-08, DD-06
- ✅ Meets section 6 of onboarding-wireframes.md: not applicable — this is a main iPhone screen, and R0 belongs to `WF-SCR-01` alone
- ✅ Every SCR-10.Bxx block sits in exactly one region (B01 in R1, B02 in R2, B05 in R3, B03 in R4, B04 in R5); no element outside a block
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states its edge cases require (purchase or restore in flight including a pending approval, a started trial, a failed purchase and a restore that found nothing, unconfirmable prices)
- ✅ Adaptivity complete for iPhone (Dynamic Type, smallest screen, dark mode, VoiceOver, Reduce Motion)
- ✅ Slots are sized to real data (two prices with their periods, a four-line trial stated as days, six additions with their free counterparts, "1,140 entries")
- ✅ No ASCII, no coordinates, no pixel or point sizes, no colour codes, no "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
