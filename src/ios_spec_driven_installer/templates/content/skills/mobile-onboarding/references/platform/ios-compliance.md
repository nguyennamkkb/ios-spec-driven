# Compliance: Apple guidelines and dark-pattern bans

Quotes read on 2026-10-18 from developer.apple.com (`platform-guidelines`) and the store listing Review Guidelines. Re-check before release; Apple updates both.

## 1. Human Interface Guidelines

**Onboarding** — "design a flow that's fast, fun, and optional" · "Teach through interactivity" · "Postpone nonessential setup flows or customization steps" · "Avoid displaying licensing details within your onboarding flow" · "Prefer letting people experience your app or game before prompting them for ratings or purchases" · "If you let people skip the tutorial… don't present it again on subsequent launches."

**Launching** — the launch screen "isn't part of an onboarding experience or a splash screen" · "Avoid including text on your launch screen" · "Don't advertise."

**Privacy — pre-alert screens** —
- "Include only one button and make it clear that it opens the system alert… Use a term like 'Continue' or 'Next'."
- "don't provide a way for people to leave the screen or window without viewing the system alert — like offering an option to close or cancel."
- "Avoid requesting permission at launch unless the data or resource is required for your app to function."
- App Tracking Transparency: no incentives, no "Allow" wording on your screen, no image of the alert, no arrows to its buttons — breaking these "will lead to rejection".

## 2. store listing Review Guidelines

| Rule | Quote / requirement | What the onboarding must do |
|---|---|---|
| 3.1.2(a) | "Apps that attempt to scam users… trick users into purchasing a subscription under false pretenses or engage in bait-and-switch… will be removed." | No fake discounts, no hidden recurring charge |
| 3.1.2(c) | "Before asking a customer to subscribe, you should clearly describe what the user will get for the price." | The paywall lists what is included |
| 3.1.1 | Trials must "clearly identify its duration, the content or services that will no longer be accessible when the trial ends, and any downstream charges." | Trial length, what ends, and the post-trial price are on the paywall |
| 2.3.1(a) | Misleading marketing or "promoting a false price" is grounds for removal | Prices shown are the real store prices |
| 5.1.1(ii) | "Paid functionality must not be dependent on or require a user to grant access to this data… Ensure your purpose strings clearly and completely describe your use of the data." | No permission is a condition of the paywall; purpose strings are specific |
| 5.1.1(iv) | "must not attempt to manipulate, trick, or force people to consent… provide alternative solutions for users who don't grant consent." | Declining a permission leaves a working path |
| 5.1.1(v) | Apps without significant account-based features must "let people use it without a login" | Account creation is optional unless the PRD says the product is account-based |
| 5.1.1(x) | Name and email requests must be "optional for the user." | Never require them in onboarding |
| 5.1.2(i) | Apps "may not require users to enable system functionalities (such as push notifications…)." | Notifications are optional |
| 4.5.4 | Marketing pushes need explicit opt-in "via consent language displayed in your app's UI." | Reminder opt-in ≠ marketing opt-in; ask separately if both exist |
| 3.2.2(x) | Apps must not force users to rate or review | No rating prompt in onboarding |

## 3. Banned patterns

- Fake countdowns, "only today" prices or discounts that do not genuinely expire.
- Invented or undated statistics; social proof without a source.
- A progress bar that lies (jumps backwards, pads the end).
- Questions whose answers change nothing (remove them).
- A "plan building" step that computes nothing.
- Required name, email, account, permission or rating.
- A paywall without a visible close (soft paywall rule of this toolkit), or one that hides the trial's end and post-trial price.
- Pre-alert screens with their own "Not now" / close, or permission requests bundled at launch.
- Text baked into onboarding images (cannot be localised or resized).

## 4. Paywall checklist (A12)

- [ ] What is included, in words, matching the PRD's paid boundary.
- [ ] Price per period as the store reports it; the annual plan's monthly equivalent only if also true.
- [ ] Trial length stated as an end date when the store configures it; what stops at the end; the post-trial price.
- [ ] Restore purchases and the terms / privacy links.
- [ ] A visible close that leads to Home with the free tier.
- [ ] The user has already completed the first-value step (A8).
