# Onboarding philosophy and evidence

Why a 7–13 screen onboarding can be the right call, which mechanisms make it work, and where the platform guidelines draw the line. Every number below carries its source; vendor data is labelled as such and is observational, not a controlled experiment. Sources were read on 2026-10-18 — re-check them before quoting in a pitch.

## 1. What the onboarding is for

Onboarding is the product's first argument, not a manual. By the time the user reaches Home they should:

1. **Believe** one specific promise the app can keep ("you'll see what moves your mood within two weeks").
2. **Feel** that the app already knows something about them (their goal, their context) — because their answers visibly changed what they see.
3. **Have done** the core action once (the "aha" moment), so Home opens on their own data, not an empty shell.

Everything that does not serve one of the three is cut.

## 2. Evidence for longer, personalised flows

| Finding | Source | Weight |
|---|---|---|
| Multi-page onboarding paywalls converted 12.41 % vs 9.07 % for single-page (a 37 % lift) across 40M+ paywall opens, Feb–May 2026 | Superwall, superwall.com/solutions/onboarding-flow-optimization | Vendor, observational — no recommended length; judge drop-off as well as conversion |
| Health & fitness flows can reach 25–30 screens *when every screen ties to a real user problem*; utility apps need 3–5; every question must change a later screen (recommendation, branch or paywall copy) | Adapty, adapty.io/blog/how-to-personalize-onboarding-and-paywalls-in-your-mobile-app/ | Vendor blog |
| Adding "How did you hear about us?" to a health & fitness flow raised conversion by about 10 % (one case) | Adapty Professional Services, same article | Vendor case |
| 82 % of trial starts happen on install day; median download-to-paid 12.11 % (hard paywall) vs 2.18 % (freemium); a short onboarding quiz is named as a lever for trial starts | RevenueCat, State of Subscription Apps 2025 | Vendor report, large sample |
| Flows that include a paywall average 17.2 steps (median 14) vs 12.4 (median 10) without | Lazyweb, 129 flows | Third party, correlational, no outcome data |
| Noom runs up to 113 screens (10–15 min) using progressive commitment, personalisation, a "fake loader that does real work", dated social proof, progress indicators — and countdown urgency | RevenueCat teardown, revenuecat.com/blog/growth/web-to-app-onboarding-funnel | Teardown; the countdown is a pattern this skill **bans** (see compliance) |

**What the evidence does not say:** that longer is always better. It says personalisation that changes the product converts, and that the first session is where trials start. For a utility app the 7 screens must still each earn their place (section 5).

## 3. Mechanisms (and the research behind them)

| Mechanism | Research | Use in the flow | Misuse to avoid |
|---|---|---|---|
| Commitment and consistency (foot-in-the-door) | Freedman & Fraser 1966, *JPSP* 4(2):195–202 | Start with small, easy questions; larger asks (goal, reminder, paywall) come later | Escalating asks that feel like a trap |
| Endowed progress | Nunes & Drèze 2006, *J. Consumer Research* 32(4):504–512 | A progress indicator that starts partly filled only when the user has actually done something | Fake progress, a bar that jumps backwards |
| Goal gradient | Kivetz, Urminsky & Zheng 2006, *J. Marketing Research* 43(1):39–58 | Visible, honest progress; the last steps are the quickest | Padding the end with extra asks |
| Labor illusion | Buell & Norton 2011, *Management Science* 57(9):1564–1579 | A short "building your plan" step that lists the real inputs being used | A fake delay that computes nothing |
| Permission priming | Appcues, appcues.com/blog/mobile-permission-priming; the `platform-guidelines` on privacy | One pre-alert screen right before the feature that needs it, stating the benefit | Bundling permissions upfront; a pre-alert with its own "Not now" |
| Learn by doing | NN/g, nngroup.com/articles/mobile-tutorials/ — deck tutorials: 91 % task success vs 94 % for people who skipped, rated harder, not faster | An interactive first-value step instead of feature slides | "How it works" carousels |

## 4. The platform guidelines' position, and how to reconcile it

`platform-guidelines` *Onboarding* (developer.apple.com/design/human-interface-guidelines/onboarding):

- "if onboarding is necessary, design a flow that's fast, fun, and optional."
- "if you try to teach too much, people can feel overwhelmed."
- "Teach through interactivity."
- "Postpone nonessential setup flows or customization steps."
- "Prefer letting people experience your app or game before prompting them for ratings or purchases."
- "If you let people skip the tutorial… don't present it again on subsequent launches."

A 7–13 screen flow is compatible with this only when:

1. **It is not a tutorial.** Screens ask, personalise, prove and let the user act — they do not explain features.
2. **Every question visibly changes the product** (the personalization map), so nothing is "nonessential setup".
3. **It is skippable** as a whole, with sensible defaults, and never shown again once skipped or finished.
4. **The user experiences value before any purchase prompt** (the first-value step precedes the paywall).
5. **Progress is honest** and the pace is quick: one decision per screen, answers in one tap where possible.

## 5. When a screen earns its place

A screen stays only if it does one of these and the map can show it:

- collects an answer that changes a later screen, the plan, Home's first state or the paywall copy;
- proves the promise (an insight drawn from the answers, real and dated social proof);
- lets the user do the core action once;
- primes a permission the next step genuinely needs;
- closes the loop (plan building, paywall after value, handover).

Count the screens that pass. Fewer than 7 → the app needs more personalisation or proof, not filler; ask the user which belief the flow is missing. More than 13 → merge questions that change the same output.
