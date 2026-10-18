---
spec: 03-screens/SCR-11-settings
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
  - 03-screens/_inventory@0.1
updated: 2026-10-18
---

# SCR-11 · Settings
Trace: F-05, F-07, F-08
Kind: main
Surface: iphone
Status: active

## Goal

Set the reminder hour, manage tags, control privacy, data and HealthKit.
Success metric: the reminder hour is changed in ≤ 3 actions and a tag is renamed or added in ≤ 4, with the permission and the premium consequence readable on the same view as the control.
First Glance: the reminder must win, because the reminder is the one habit the product depends on (F-05, KPI-02) and the reason most people open this screen; privacy and data follow as words that can be trusted without opening anything.
Value contract: "every control states its consequence in one line, and switching anything off never removes an entry."

## Usage context

- Persona: PER-01 (the reminder hour, usually once; the tag list after a month); PER-02 (HealthKit, the plan and restore, the export path before a session).
- Moment and mood: the evening after a missed reminder, mildly annoyed at the app rather than at themselves; or a calm Sunday with the phone in hand, tidying tags.
- Comes from: SCR-03 (the reminder line and the privacy line), SCR-10 (restore and plan), a notification whose hour no longer fits, and the system Settings app after a permission was denied.
- Surface context: iPhone in hand, one-handed, usually a single errand.

## Functional blocks

### SCR-11.B01 · The reminder, with its consequence and its hour
Trace: F-05
Status: active

- Function: one reminder at the user's own hour, shown with the words it will send and the state of the permission, so the decision is complete before the switch is touched; a denied permission is explained here, and the app keeps working when the reminder is skipped.
- Data: the hour ("21:30"); the days ("every day"); the reminder's own text ("how did today feel?" with the rough-day action); the permission state ("on", "off in iOS", "not asked yet"); and the one-line consequence ("without it the app still records — you just have to open it").
- Actions: change the hour; turn the reminder on or off; when the permission was denied, follow the system path named in words ("Settings → MoodTracker → Notifications"); read the reminder's words before granting anything.

### SCR-11.B02 · Tags the sentence reads
Trace: F-02, F-07
Status: active

- Function: manage the tag list the weekly sentence draws its drivers from — add a tag, rename one, retire one that no longer applies, bring a retired one back — and show the free limit and what premium changes about it.
- Data: the tags with realistic names ("sleep under 6h", "work after 20:00", "run", "family", "alcohol", "commute", "deadline", "sick", "therapy day"); the count ("9 of 10 free tags"); and beside each tag the number of entries it appears in ("work after 20:00 · 34 entries"), so its usefulness is visible before it is retired.
- Actions: add, rename, retire, bring back; at the limit, the add action names the limit in words and links to SCR-10; retiring states that past entries keep their history and only future check-ins lose the tag.

### SCR-11.B03 · HealthKit: what is written and what is read
Trace: F-08
Status: active

- Function: one switch for HealthKit with the exact direction of the exchange in words — check-ins written as state-of-mind samples with their tags, and sleep plus activity read as context; a declined permission is a state of this block, not an error.
- Data: the switch state; what is written (mood as valence, the tags, the time of the check-in) and what is read (last night's sleep, the day's activity); the line "Health keeps its own copy — turning this off stops future writes and never removes what is already there" (NFR-03).
- Actions: turn on or off; read what will be written before the system asks; when access was declined, follow the system path named in words.

### SCR-11.B04 · Privacy: analytics and where the data lives
Trace: NFR-03
Status: active

- Function: hold the privacy controls in one purpose group, with security as its own group so the lock is never mixed into general preferences, and state in words that there is no server, no ads and no third-party tracking.
- Data: the analytics switch and both of its states ("on — first-party events only, no cross-app tracking, no identifiers" / "off"); one line about the store ("entries are written with complete data protection and live in your iCloud private database"); and the security group, which today carries only the store protection statement — the app lock (F-11) is v1.2 and this version shows nothing it cannot do.
- Actions: turn analytics off or on; nothing in the security group pretends to exist yet.

### SCR-11.B05 · Your data: delete everything
Trace: NFR-03
Status: active

- Function: one deletion path that states exactly what it removes and where, so a person can leave without a support request; the deletion also reaches the iCloud private database.
- Data: the counts ("1,140 entries with 312 notes", "9 tags"); the two-step confirmation ("this removes 1,140 entries from this phone and from your iCloud private database and cannot be undone"); the statement that the subscription is separate and is cancelled in the store, not here.
- Actions: export before deleting (opens SCR-09, premium); delete everything; cancel the deletion.

### SCR-11.B06 · Plan and restore
Trace: F-07
Status: active

- Function: show the current plan and give restore a second home outside the offer screen, so a reinstalled app can be recovered without hunting; the manage path is stated in words.
- Data: the plan ("premium until 18 Oct 2027", "free", "trial until 25 Oct"); the restore state ("checking your Apple Account", "restored", "nothing found for this Apple Account"); the manage path ("Settings → your name → Subscriptions"); the line "restoring never changes an entry".
- Actions: restore; open SCR-10 for the prices; read the manage path.

### SCR-11.B07 · How checking in works
Trace: F-01
Status: active

- Function: reopen the explanation the first run gave — the one question, the rough-day action and what the app does with the answers — so a returning user finds it again without repeating onboarding.
- Data: the same words as SCR-01 and SCR-02, including the reminder explanation; nothing new is promised here.
- Actions: open it; close it and return to the group it was opened from; the entry is labelled with words, never an icon alone (DD-05).

### SCR-11.B08 · Ways in: adding the widget
Trace: F-06
Status: active
Static: true

- Function: explain how the widget is added — two numbered steps and a preview of what it will show — so the premium surface can be judged before it is bought; the explainer is the one SCR-12's how-to content, opened from here.
- Data: step one "touch and hold the Home Screen until it jiggles"; step two "choose the MoodTracker widget and place it"; the preview "today's mark and a way to add today's entry"; the note that the widget is premium and that the Lock Screen and the evening Live Activity use the same data.
- Actions: none in the explainer; the group offers SCR-10 when the widget is not owned.

## Implementation options

### Pattern research

informed-by: references/visual-research/b6-pattern-onboarding-paywall/ANALYSIS.md#Group-B, references/visual-research/b6-pattern-onboarding-paywall/ANALYSIS.md#Group-A

| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b6 KEEP 15 | ask for the reminder while showing the reminder and the hour it lands | the hour and the reminder's own words on the same reading as the switch | asking for a permission without showing what it produces | yes — DD-05: the consequence is words beside the control |
| b6 KEEP 16 | what is asked and why, with the way past it always available | a reason beside every permission, and the app working when it is skipped | a wall of requests with no reason | yes — DD-03, DD-06: one permission, one consequence |
| b6 MAYBE 31 | settings grouped by purpose, with security as its own group | grouping by purpose, security kept together | mixing security into general preferences | yes — DD-01: grouping by spacing and section, not by borders |
| b6 KEEP 12 | a numbered explainer with a preview of the result | two steps and a preview when the widget is explained | an explainer longer than two steps | yes — DD-05: the outcome is shown before the work |

### Block SCR-11.B01

| Criterion | Option A: one reminder decision, hour and consequence in place | Option B: a switch that opens a focused hour step |
|---|---|---|
| Steps for the main task | 2 — read the consequence, move the hour | 3 — reach the switch, open the hour step, choose, return |
| Fit with DD-05 | yes — the hour, the reminder's words and the permission state are all words beside the control | partly — the consequence sits one step away from the control that changes it |
| Fit with DD-06 | yes — the reminder is one reading: what it is, when it lands, what happens without it | partly — the switch and the hour become two readings, and the permission state lives in only one |
| Informed by | b6 KEEP 15 + KEEP 16 | b6 MAYBE 31 read as an index |
| Risk / build cost | the group carries several lines of words and must not become a form; the wording is the work | small surfaces are cheap and conventional, but the permission state and the consequence get duplicated wherever they are explained |
| Accessibility | one group read in order, with the consequence read before the control and the hour as the second element | fewer elements per view, but the user must remember the consequence while the hour step covers everything |

**Choice:** A — DD-05 says a labelled word beats chrome, and DD-06 allows one reading per view. The reminder's real risk is a user who thinks the app will nag them, and that is answered by the consequence sitting beside the switch, not one step away. The cost — a group carrying words — is bounded to one line per consequence and no field beyond the hour.

## Delight moments

- The permission is requested here and only here, with the reminder's own words shown before the system question, so a "no" leaves the app whole and the user feels nothing was taken (DD-05).
- Retiring a tag reports how many entries carry it and says those entries keep their history — tidying up never feels like deleting a piece of the record (DD-07).

## Edge cases

- First visit with nothing configured: the reminder group states the default hour and that it is off until chosen, and that no permission has been requested yet when onboarding skipped it.
- No tags yet: the group says what a tag does for the weekly sentence (F-03) and offers the add action, instead of leaving an empty space.
- Notifications denied: the group states "off in iOS", names the system path, and keeps the app working; the reminder's words stay visible so the user can judge what was declined.
- HealthKit denied, or a phone with no sleep data: the switch states what is missing and that the check-in still records as before (SCR-04), with the system path named.
- Deleting everything: the confirmation names the entries, the notes and the tags, the iCloud private database, and the fact that it cannot be undone; the subscription is named as separate; afterwards the app returns to its pre-entry state rather than an empty list.
- A very long tag list (premium, 40 tags): the tags are searchable by name and the count is stated; the sentence reads only from the tags used in the period (SCR-08), so a long list never slows the reading.
- Error: a rename fails to save → the previous name stays with a status line and a retry; a deletion that fails names what remains on the phone and what is still in iCloud.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | Groups are separated by `space.step` and a section title, never by a container: B01–B08 stand on spacing, and the security group is its own purpose group (keep 31) rather than a bordered area |
| DD-08 | Tone groups the sections; a hairline appears only at the hour input and the tag-name input, because those are input boundaries — no other border on the screen |
| DD-05 | Every control states its consequence in words and every system path is named in words (B01, B03, B04, B06); no entry is icon-only |
| DD-06 | Each group answers one thing — the reminder, the tags, Health, privacy, the data, the plan, the explanation, the ways in |
| DD-07 | Retiring a tag and deleting data state what is kept; no counter of missed days, and the reminder states that a skipped night costs nothing |

- Anti-goals respected: no chart without a sentence — the screen carries no chart and no numbers outside a labelled line; at most 1 question per screen — the screen asks nothing about the user's mood, and each group holds one decision; at most 2 type families — system type throughout, and the sentence role is spent nowhere here; at most 1 accent colour per view — no accent is used as decoration, and a switch takes it only while it is the control being committed (DD-02), never a group title or a tag line; no numeral without a label — "21:30" with "reminder", "9 of 10 free tags", "34 entries", "1,140 entries"; no gradient anywhere — flat groups on the page ground; mood never carried by colour alone — no mood is shown, and permission and plan states are words.
- Signature motifs used: a hairline only at input boundaries (the hour, the tag name). The today tint is not used — no day is on this screen — and the serif sentence is not used, because a settings section title would spend the sentence role on something that is not the product.
- Verdict: on direction

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Pattern research cited (`informed-by:` a finished batch, two of its groups); every pattern row states whether it fits the direction
- ✅ Direction check cites the governing DDs (DD-01, DD-08, DD-05, DD-06, DD-07), every anti-goal of the chosen direction and the signature motifs; verdict "on direction"
- ✅ `Surface:` is iphone and matches `_inventory.md`
- ✅ (Splash/onboarding) Not applicable — this screen is a main iPhone screen
- ✅ (Non-iPhone surface) Not applicable — `Surface: iphone`
- ✅ Every block has `Trace:` to an F or NFR; the screen's main trace (F-05, F-07, F-08) matches `_inventory.md`, and B02 (F-02), B07 (F-01) and B08 (F-06) only reopen capabilities the inventory places elsewhere — no feature is added
- ✅ Blocks ordered by value (reminder, tags, Health, privacy, data, plan, explanation, ways in), each with data and actions
- ✅ Comparison of 2 options with a choice and a DD-based reason
- ✅ Delight moments traced to DD
- ✅ Edge cases: first visit, no tags yet, notifications denied, HealthKit denied, deletion, a very long tag list, error
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond `01-prd` — the security group states that the app lock (F-11) is not in this version, and the widget explainer is copy for F-06, not a surface

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
