# ANALYSIS · b6-pattern-onboarding-paywall

Functional cards read from `images/contact_sheet.png` on 2026-10-18. These study **how a screen does its job**, not its style; no layout, value or colour is taken from them.

## KEEP 01 — b6_01_361765782577284830.jpg — https://www.pinterest.com/pin/361765782577284830/ — collected 2026-10-18
Serves: SCR-01 onboarding
Job pattern: one idea, one illustration and one action per step
Blocks: single message with illustration; single action; skip
Interaction: tap the action; skip is always reachable
States shown: first, skipped
Steal: one idea per page and a visible way past it
Avoid: a slide deck of feature tours
Fits direction: yes — DD-03 (one question per screen); the illustration must stay subordinate

## KEEP 10 — b6_10_PodFinder-_Onboarding_Screens_for_WorkPo.jpg — https://www.pinterest.com/pin/1000080661001276850/ — collected 2026-10-18
Serves: SCR-01 onboarding
Job pattern: one question whose answers are illustrated rows, with a default
Blocks: question; illustrated option rows; continue
Interaction: tap an option; continue without choosing is allowed
States shown: chosen, default
Steal: options carry a word and a picture, and skipping costs nothing
Avoid: a required quiz
Fits direction: partly — DD-05 yes; our onboarding does not need personalisation, so this is kept as the shape of an optional question

## KEEP 12 — b6_12_This_Airlearn_onboarding_animation_uses_.jpg — https://www.pinterest.com/pin/1110770695652482045/ — collected 2026-10-18
Serves: SCR-12 widget how-to
Job pattern: numbered steps plus a preview of the result
Blocks: steps 1–2; preview; action
Interaction: follow the steps; the action opens the add-widget flow
States shown: before, after
Steal: preview the outcome before the user does the work
Avoid: steps longer than two
Fits direction: yes — DD-05; supports F-06 without a feature tour

## MAYBE 13 — b6_13_App_permission_screen.jpg — https://www.pinterest.com/pin/820288519643775669/ — collected 2026-10-18
Serves: SCR-02
Job pattern: permissions listed with a reason each, in one place
Blocks: permission rows; continue
Interaction: continue
States shown: granted, denied
Steal: the reason-per-row structure
Avoid: a dark palette and a toggle list as the only control
Fits direction: partly — structure yes, palette out of scope

## KEEP 15 — b6_15_Tiimo.jpg — https://www.pinterest.com/pin/574279390008644153/ — collected 2026-10-18
Serves: SCR-02 onboarding permission
Job pattern: ask for notifications while showing what the reminder will look like and when it lands
Blocks: reminder preview; time choice; allow / not now
Interaction: choose an hour; allow or decline
States shown: allow, not now, later in settings
Steal: show the actual notification and the hour the user picked
Avoid: asking without showing the reminder
Fits direction: yes — DD-03, DD-06 (one decision on the screen)

## KEEP 16 — b6_16_103019910222682285.jpg — https://www.pinterest.com/pin/103019910222682285/ — collected 2026-10-18
Serves: SCR-02 onboarding permission
Job pattern: one screen listing what is being asked and why, with Skip and Continue visible
Blocks: permission rows with reasons; skip; continue
Interaction: continue or skip; the app works either way
States shown: granted, skipped
Steal: a reason beside every permission
Avoid: a wall of requests with no reason
Fits direction: yes — DD-06; the app must still work when skipped (F-01 does not need notifications)

## KEEP 24 — b6_24_App_Location_And_Contact_Permissions_scr.jpg — https://www.pinterest.com/pin/528328600030267894/ — collected 2026-10-18
Serves: SCR-10 premium
Job pattern: the offer shown with its terms and the way back to a previous purchase
Blocks: offer; price; restore; cancel-anytime line
Interaction: start the trial, or restore
States shown: available, subscribed, restored
Steal: restore and cancel-anytime are part of the offer, not hidden in settings
Avoid: an offer without the exit terms
Fits direction: yes — DD-05, and MKT-08 directly

## KEEP 25 — b6_25_Fitness_App_Paywall_UI_Wellness_Subscrip.jpg — https://www.pinterest.com/pin/599823244171215780/ — collected 2026-10-18
Serves: SCR-10 premium
Job pattern: the trial spelled out as a day-by-day timeline
Blocks: timeline of the trial; the price after it; single action
Interaction: read the timeline; start the trial
States shown: not subscribed, trialing
Steal: explain the trial honestly instead of counting down in secret
Avoid: a timer that pressures
Fits direction: yes — DD-04 (say it in words) and MKT-08

## KEEP 27 — b6_27_Paywall_Subscription_UI_from_Loóna_iOS_A.jpg — https://www.pinterest.com/pin/1027454102508811992/ — collected 2026-10-18
Serves: SCR-10 premium
Job pattern: a short feature list with two prices and one commit
Blocks: feature list; monthly and annual prices; commit
Interaction: choose a price; commit
States shown: idle, chosen
Steal: two prices with the annual one named, one commit
Avoid: a wall of locked rows
Fits direction: yes — DD-02 (one accent on commit)

## MAYBE 31 — b6_31_Digital_Minimalist.jpg — https://www.pinterest.com/pin/918875130229162700/ — collected 2026-10-18
Serves: SCR-11 settings
Job pattern: settings grouped, with security as its own group
Blocks: grouped rows; a security row
Interaction: toggle a security row
States shown: on, off
Steal: grouping by purpose, security kept together
Avoid: mixing security into general preferences
Fits direction: yes — DD-01 (grouping by spacing and section, not by borders)

## GROUPING — 3 groups
- **Group A "One idea per step"** (members 01, 10, 12) — thesis: an onboarding step carries one idea and one action, with the way past it always visible.
- **Group B "Ask with the consequence shown"** (members 15, 16, 13) — thesis: a permission is requested together with what it will produce (the reminder, its hour) and the app keeps working when it is skipped.
- **Group C "The offer with its terms"** (members 24, 25, 27) — thesis: the paywall states the price, the trial timeline, restore and cancel-anytime, then offers exactly one commit.
Verdict: take **Group A** for the shape of SCR-01 (one idea, one action, skip always visible), **Group B** for SCR-02 (the reminder preview plus the hour, with Skip) and **Group C** for SCR-10. SCR-01's *content* is the first check-in, which is why the check-in pattern comes from b4 Group A rather than from an onboarding slide; 31 is taken as the settings grouping device for SCR-11.
