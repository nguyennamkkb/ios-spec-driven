---
spec: 01-prd
version: 0.1
status: draft
market: researched
platforms: ios
monetization: free
targets: phone
built_from:
  - 00-market@X.Y
updated: YYYY-MM-DD
---

# PRD · <App name>

## 1. Overview

- Idea: <1–2 sentences>
- Problem: <whose problem, when it happens>
- Main user: <PER-01>
- Core differentiator: <1 sentence, cite MKT>
- Constraints: <timeline, monetization, backend, minimum operating-system version per platform>
- Core job: When <moment>, I want <progress>, so I can <outcome>
- Core loop: <trigger — F-xx> → <action — F-xx> → <reward — F-xx> → <reason to return — F-xx>
- Aha moment: <the first time the loop pays off for a new user>
- North star: <KPI-xx, or a metric with a target and window>

## 2. Target platforms

### phone (base target)

- Job for the user: <…>
- Features: <F-01, …>

<!-- One subsection per optional target in `targets:` (wearable, widget, extension:<kind>); delete this comment.
### Widget
- Job for the user: <…>
- Features: <F-xx>
- Platform limits that shape scope: <refresh budget, families, …>
-->

## 3. Personas

### PER-01 · <persona name>
Trace: MKT-01
Status: active

- Context:
- Goal:
- Pain:
- Moment of use: <when, where, which mood>

## 4. Features

| ID | Feature | Priority | Release | Role | Target | RICE |
|---|---|---|---|---|---|---|
| F-01 | | Must | MVP | core loop | phone | |

### F-01 · <feature name>
Trace: MKT-01, PER-01
Priority: Must
Release: MVP
Role: core loop
KPI: KPI-01
Status: active

- User value:
- Difference from competitors: <what a named competitor does, what we do differently>
- RICE: Reach … · Impact … · Confidence … · Effort … → score …

## 5. Non-functional requirements

### NFR-01 · Minimum operating-system version
Trace: PER-01
Status: active

<value and reason>

## 6. Release plan

| Release | Features | Targets | Hypothesis | Exit criteria |
|---|---|---|---|---|
| MVP | F-01 | phone | <what this release proves — KPI-xx> | <what a tester can verify> |

## 7. Out of scope

- <what we will not build> — reason: <…>

## 8. Value vocabulary

<!-- Every user-facing scale is defined once, here. Later files use exactly these words (conventions 10.9). -->

| Scale | Used by | Values in order (word — one plain line) | Stored value | No value / skipped | Count |
|---|---|---|---|---|---|
| <mood> | F-01 | <Low — "heavy and flat"> · <Even — "nothing pulled either way"> · … | <1 … 5> | <how a skipped or quick entry is stored and shown> | <5> |

## 9. Success criteria

<!-- One row per release at least. Target = a number, Window = how long it is measured. KPI = the KPI-xx when 00-market.md defines it, otherwise —. A release counts as successful when its rows are met. -->

| Release | Metric | Target | Window | KPI |
|---|---|---|---|---|
| MVP | <e.g. activated users who reach the aha moment> | <≥ N %> | <first 7 days> | <KPI-xx or —> |

## 10. Monetization

<!-- Keep this section only when `monetization:` is paid, freemium, subscription or iap; delete it for free or ads. The flow: value moment → offer → purchase → keep. -->

| Plan | Price | Trial | Unlocks | Moment |
|---|---|---|---|---|
| <name> | <price per period, Assumption: or MKT-xx> | <length or none> | <F-xx, F-xx> | <the value moment where the offer is shown, e.g. after the aha moment> |

Free gives: <F-xx …>. Plans give: <F-xx …>. After expiry or cancel: <what the user keeps, what locks>.

| Stage | Metric | Target | Window | KPI |
|---|---|---|---|---|
| paywall-view | <share of activated users who see the offer> | <N %> | <first 14 days> | <KPI-xx or —> |
| purchase | <share of offer viewers who buy> | <N %> | <first 14 days> | <KPI-xx or —> |
| renewal | <share who renew; subscription only, delete the row otherwise> | <N %> | <first renewal> | <KPI-xx or —> |

## Open questions

- <question for the user>

## Self-check

- ⬜ `targets:` starts with `phone`; each optional target has a subsection, a feature and an NFR
- ⬜ `market:` matches whether `00-market.md` exists
- ⬜ Every `PER` and `F` has a valid `Trace:`
- ⬜ Overview states the core job, a core loop whose every step names an `F`, the aha moment and the north star
- ⬜ Every `F` has `Priority:`, `Release:`, `Role:` and a concrete difference; every Must ships in `MVP` and is `core loop` or `table stakes`
- ⬜ Every release states a hypothesis; later releases deepen the loop before widening it
- ⬜ At most 8 `Must`, or the user agreed to more
- ⬜ NFRs cover the minimum operating-system version per platform, storage, privacy, accessibility, interface languages (12 unless the user chose fewer), third-party services (ads, purchases, analytics, or none); lock-state data protection stated per surface when widget/extension/watch targets exist
- ⬜ `## 8. Value vocabulary` defines every scale once; every example uses data the same release collects
- ⬜ `## 9. Success criteria` has a row (metric, numeric target, window) for every release
- ⬜ `monetization:` matches the product; when it sells, `## 10. Monetization` lists each plan with price, the `F` it unlocks and the offer moment, and the funnel has a numeric target for `paywall-view`, `purchase` (and `renewal` for a subscription); every `Access: plus` block belongs to a plan
- ⬜ The release plan lists every non-Won't feature exactly once
- ⬜ Every assumption is an `Assumption:` line (at most 3)
- ⬜ No vague words without evidence

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
