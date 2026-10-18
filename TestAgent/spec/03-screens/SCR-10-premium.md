---
spec: 03-screens/SCR-10-premium
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-10 · Premium
Trace: F-07
Kind: main
Surface: iphone
Status: active

## Goal

Decide about the subscription, start the trial or restore a purchase.
Success metric: the free tier and the price are both readable in ≤ 20 seconds, and a purchase or a restore completes in ≤ 3 actions without leaving the screen.
First Glance: the user's current standing and what stays free must win before the price, because the category's complaint is billing rather than capability (MKT-08) — a person who suspects a trap reads the boundary before the offer.
Value contract: "what you already record stays free and no entry is ever removed by this decision; premium adds the surfaces away from the app and the depth; here are the price, the trial and the way out, in words."

## Usage context

- Persona: PER-02 (deciding on depth before a session or a trip); PER-01 (curious after a first useful week, or after seeing the widget on someone else's phone).
- Moment and mood: between two meetings, phone face-up, twenty seconds (PER-02); or on the sofa after a week that finally said something, curious but wary of subscriptions.
- Comes from: SCR-03 and SCR-07 (a locked surface, a history that stops at 90 days), SCR-09 (export locked), SCR-11 (restore or plan), and the widget explainer.
- Surface context: iPhone in hand; the decision can also arrive cold from a store link, with no previous screen behind it.

## Functional blocks

### SCR-10.B01 · Where you stand, and what stays free
Trace: F-07
Status: active

- Function: state the current plan in one line and the free tier in words on the same reading, so a free user knows the app is not being taken away and a subscriber knows what is being paid for.
- Data: the plan state ("free", "trial until 25 Oct", "premium until 18 Oct 2027", "renews 18 Oct"); the free limits in words — unlimited check-ins, ten tags, 90 days of history, one driver per week, in-app entry only; the entries already recorded ("1,140 entries, none of them affected by this decision").
- Actions: read only; a subscriber is handed the manage path in B05 instead of an offer.

### SCR-10.B02 · What premium adds, each beside what stays free
Trace: F-07
Status: active

- Function: name each addition together with the free tier it replaces or extends, so the comparison is honest in both directions.
- Data: six additions in words, each with its free counterpart — a check-in away from the app (Home Screen and Lock Screen, the evening Live Activity, Siri and Shortcuts) against "the check-in inside the app"; the Apple Watch app; all of the history against "90 days"; every driver against "one driver a week"; the monthly report; the export and the therapist summary. Each line names where the addition appears in the app (SCR-03, SCR-07, SCR-08, SCR-09), so a claim can be checked after purchase.
- Actions: read only; no addition can be opened from here before it is owned.

### SCR-10.B03 · The offer: two prices, one commit, the trial stated as days
Trace: F-07
Status: active

- Function: state both prices and the trial as a sequence of days, then offer exactly one commit whose own words name the charge that follows; the other price stays visible as a labelled alternative.
- Data: "$29.99 per year" and "$3.99 per month", with the annual price also stated as its monthly equivalent and labelled as such ("about $2.50 a month"); the trial day by day in words — "today: the trial starts and nothing is charged · the day before it ends: a reminder names the date and the price that follows · the last day: the subscription starts at $29.99 per year · any day before that: cancel and nothing is charged". The trial's length is a store setting, so it is stated as an end date ("free until 25 Oct") and never as a countdown (CR-02).
- Actions: start the trial (the commit); switch to the monthly price before committing, which rewrites the commit's words; read B05 without leaving.

### SCR-10.B04 · Restore a purchase
Trace: F-07
Status: active

- Function: recover the entitlement on a reinstalled app or a second device from the same reading as the offer, and say what restoring does to the record.
- Data: the restore state ("checking your Apple Account", "restored: premium until 18 Oct 2027", "nothing found for this Apple Account"); the line "a reinstall never removed your entries — they come back from your iCloud private database", with their count ("1,140 entries").
- Actions: restore; retry after a failure; take the manage path when something was found.

### SCR-10.B05 · The terms and the way out
Trace: F-07
Status: active
Static: true

- Function: put the exit before the entry, in words, so the commit is not the first time the conditions are read.
- Data: "cancel any time in your Apple Account's subscriptions; cancelling keeps every entry and only returns the app to the free limits"; the manage path named in words ("Settings → your name → Subscriptions"); "no ads, no third-party tracking, nothing leaving your iCloud private database" (NFR-02, NFR-10).
- Actions: none here — the manage path belongs to the system; these words are read before committing.

## Implementation options

### Pattern research

informed-by: references/visual-research/b6-pattern-onboarding-paywall/ANALYSIS.md#Group-C

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b6 KEEP 24 | the offer shown with its terms and a way back to a previous purchase | restore and cancel-anytime inside the offer, never only behind another screen | an offer without the exit terms | yes — DD-05 and MKT-08: the terms are words beside the price |
| b6 KEEP 25 | the trial spelled out day by day until the first charge | the timeline as words that end with the date of the first charge | a countdown that pressures | yes — DD-04 and DD-07: the trial is stated, never used as a clock |
| b6 KEEP 27 | a short feature list with two prices and one commit | two labelled prices with the annual one named, and one commit | a wall of locked rows | yes — DD-02: exactly one commit carries the accent |

### Block SCR-10.B03

| Criterion | Option A: one commit, the other price beside it | Option B: two commits, one per price |
|---|---|---|
| Steps for the main task | 2 — read the price, commit | 3 — read both prices, choose one, commit |
| Fit with DD-02 | yes — one accent, on one commit; the alternative price is a labelled choice that rewrites the commit's words | no — two commit controls compete for the one accent |
| Fit with DD-06 | yes — one decision, with the trial read before it | partly — two offers ask for a comparison and a decision at the same moment |
| Informed by | b6 KEEP 25 + KEEP 27 | b6 KEEP 27 read as a price picker |
| Risk / build cost | the annual is the default, which can read as a nudge; answered because the commit names the charge and the monthly line is visible before it | no nudge risk, but two store sheets and two sets of states to keep correct |
| Accessibility | one target, whose label states the price and the trial's end, so VoiceOver reads the whole decision as one element | two adjacent targets with near-identical labels — the hardest case for VoiceOver and for a motor-impaired tap |

**Choice:** A — DD-02 allows exactly one accented commit, and MKT-08 says the category fails when a person cannot tell what they will be charged. One commit whose own words name the price and the last day of the trial is understood in one reading; two competing offers are not. The nudge risk is answered by B05, which states the exit before the commit, and by the visible monthly price.

## Delight moments

- Starting the trial, the confirmation names the date of the first charge and repeats that no entry is affected, and no celebration follows — the user feels told the truth rather than sold to (DD-05).
- Restoring on a reinstalled app brings the premium surfaces back and states that no entry was ever at risk — the person who feared losing a year of records feels the fear was anticipated (DD-07).

## Edge cases

- First visit, almost no data: the additions are stated as what they will do with the record the user is still building, and B01 names the real count ("4 entries") so the offer never implies a pattern already exists.
- Lapsed subscription: every entry stays readable within the free limits (90 days); anything older stays in the store and returns with the next purchase — nothing is deleted (NFR-10).
- A failed purchase: a status line in words with the store's reason, a retry, and the statement that nothing was charged; the commit keeps its label and its price.
- Restore on a reinstalled app: the entitlement comes from the Apple Account and the entries from the iCloud private database; when the store answers "nothing found", the screen says which Apple Account was checked and offers the two prices instead of a dead end.
- No network: prices cannot be confirmed, so the screen says so in words, keeps B01 and B05 readable, and offers a retry — it never shows a price it cannot confirm (MKT-08).
- Already subscribed or trialing: B01 states the standing and B05 the manage path; B03 and B04 are absent rather than shown disabled without a reason.
- Ask to Buy or a pending purchase: the state says approval is pending and the premium surfaces stay as they were until the store answers.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-05 | The free limits, both prices, the trial and the exit are words (B01, B02, B03, B05); no value is carried by a badge or an icon |
| DD-02 | Exactly one accented commit, chosen in the B03 option A comparison; the alternative price is a labelled line that rewrites the commit, never a second accent |
| DD-08 | Grouping by `space.step` and tone, with no bordered container and no second floating layer; the only overlay is the store's own purchase surface |
| DD-07 | B01 states that no entry is affected and B05 states what cancelling keeps; the trial is a date, never a countdown |
| DD-06 | One decision per reading: the standing, the additions, the offer, the restore, the terms are separate readings |

- Anti-goals respected: no chart without a sentence — the screen carries no chart, and every addition is a sentence; at most 1 question per screen — the screen asks nothing about the user and offers one decision; at most 2 type families — system type throughout, and the sentence role is not used; at most 1 accent colour per view — the commit only, and the offer is explicitly not an accent surface (DD-02's Don't); no numeral without a label — "$29.99 per year", "$3.99 per month", "90 days of history", "1,140 entries"; no gradient anywhere — no material, gradient or promotional illustration, because the offer must read as a document; mood never carried by colour alone — no mood appears on this screen.
- Signature motifs used: the accent on the commit is the one borrowed signature. The serif sentence, the today tint, the dot row and the page shape are not used — none belongs to a decision about a plan, and borrowing them would make an offer look like a reading.
- Verdict: on direction

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` a finished batch); every pattern row states whether it fits the direction
- ✅ Direction check cites the governing DDs (DD-05, DD-02, DD-08, DD-06, DD-07), every anti-goal of the chosen direction and the signature motifs; verdict "on direction"
- ✅ `Surface:` is iphone and matches `_inventory.md`
- ✅ (Splash/onboarding) Not applicable — this screen is a main iPhone screen
- ✅ (Non-iPhone surface) Not applicable — `Surface: iphone`
- ✅ Every block has `Trace:` to F-07, matching `_inventory.md`
- ✅ Blocks ordered by value (standing and free tier, additions, offer, restore, terms), each with data and actions
- ✅ Comparison of 2 options with a choice and a DD-based reason
- ✅ Delight moments traced to DD
- ✅ Edge cases: first time, failed purchase, restore on a reinstall, no network, lapsed subscription, pending purchase
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond `01-prd` F-07 — the monthly report and the export are named because F-07 defines the paid boundary, not because this screen adds them

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
