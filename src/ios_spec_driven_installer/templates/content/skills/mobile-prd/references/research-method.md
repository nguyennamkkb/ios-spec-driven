# Research method and scoring

## 1. Finding sources

| Situation | Do |
|---|---|
| The agent has a web search tool | Use it; open every result you cite |
| No web search tool | `bash SKILL_DIR/scripts/ddg.sh "query"` → one line per result (the URL, a bar, the page title); open the page with your fetch tool or `curl -sL <url>` |
| No network at all | Ask the user to paste store listings, reviews or reports; every claim becomes `Assumption:` |

Useful queries: `"<category> app" site:apps.apple.com`, `"<competitor>" review reddit`, `"<competitor>" pricing`, `"<category> app" downloads <year>`.

**Freshness.** Prefer sources from the last 18 months. Older material is allowed only as background and says so in the insight text. Every `MKT` records `Collected: YYYY-MM-DD` (the day you read it); store data (ratings, price, last update) is only valid as of that date.

**Data quality order** (high → low): store listing and reviews > app-intelligence platforms (Sensor Tower, AppMagic, data.ai — often cited through press) > the company's own pages > reputable tech press > community threads (Reddit, Hacker News). Third-party download or revenue numbers are estimates; say so.

## 2. Choosing competitors

| Group | Count | How to find |
|---|---|---|
| Direct (same problem, same platform) | 3–5 | Main keywords in the store, category charts |
| Indirect (solves the problem another way) | 1–2 | Notes, journals, spreadsheets, built-in habits |
| Platform | 1 | What the platform vendor ships that could replace the app (built-in apps, system APIs) |

Do not pick a competitor just because it is famous. The competitors worth studying are the ones your persona **actually uses**.

## 3. Reading reviews and the feature matrix

- Favour 2–3 star reviews for pain points: people still use the app but have a specific reason to be annoyed.
- Read 4–5 star reviews for **why people stay** ("I open it every morning because…") and 1-star or "deleted it" reviews for **why they leave** (forgot it existed, nothing new after a week, too much to fill in). Staying and leaving reasons shape the core loop more than any feature request.
- Group reviews by theme; a theme repeated across ≥ 2 competitors is a strong `MKT`.
- Write it as *observation* → *consequence for the product*.

A good MKT:

```markdown
### MKT-03 · Users abandon apps because logging takes too many steps
Source: <review page link>
Collected: 2026-10-17
Status: active

2–3 star reviews of two competitors repeat that logging one entry takes several screens.
Consequence: logging speed is a competitive criterion; measure it in taps from app launch.
```

**Feature matrix.** List the jobs the category offers (log an entry, see a trend, get a reminder…) as rows and the competitors as columns. A row most competitors have is `saturated`: users expect it, so the product matches it and never competes on it — adding a better version of a saturated row rarely moves anyone. A row few have, or one users complain about in every app, is a `gap`: the place for a differentiator. A product built only from saturated rows has nothing left to grow into.

A bad MKT (forbidden): "The mental health app market is growing fast." — no source, no consequence for the product.

## 4. Business model and metrics

- **Monetization** options: free, paid upfront, freemium, subscription, IAP (consumable / non-consumable), ads. Choose the one the persona will accept — cite competitor prices (`MKT`) when you set a price point.
- **KPI** targets are numbers with a window: "D7 retention ≥ 25 % in the first 60 days", "≥ 4 % trial-to-paid conversion". Each traces to the `MKT` that makes the number reasonable (a benchmark, a competitor figure).
- List the analytics events each KPI needs (for example `entry_saved`, `paywall_shown`, `trial_started`). `mobile-logic` turns them into FRs only when the PRD has a feature or NFR that needs analytics.
- When a KPI should drive a feature decision, reference it from the feature: `KPI: KPI-02`.

## 5. RICE score for each F

| Part | Scale | Ask |
|---|---|---|
| Reach | 1–10 | What share of personas touch this feature each week? (10 = nearly all) |
| Impact | 0.25 / 0.5 / 1 / 2 / 3 | How much pain does it remove? Which MKT? |
| Confidence | 50% / 80% / 100% | How much evidence (sourced MKT) versus assumption? |
| Effort | person-weeks | Rough estimate for one developer |

Score = Reach × Impact × Confidence ÷ Effort. Use the score to **sort and argue** within a role, never to replace the user's decision. RICE favours cheap, broad features; it does not see whether a feature brings the user back, so the core loop and `Role:` decide what is Must, and RICE orders what is left.

## 6. Priority and release

- **Must**: without it the product does not solve the main persona's core problem. Ships in `MVP`.
- **Should**: clearly adds value; the product can launch without it. Usually `v1.1`.
- **Could**: nice if time allows. A later release.
- **Won't**: considered and rejected for this version (write the reason; later steps need it). `Release: none`.

Optional targets (watch, widget, extensions) rarely belong in `MVP` unless the core problem only happens away from the phone screen (for example a glanceable count that must be visible without opening the app).

## 7. Role and growth

| Role | Is | Rule |
|---|---|---|
| `core loop` | a step of trigger → action → reward → reason to return | Must; built first and best |
| `table stakes` | a `saturated` row users expect | Must only when its absence stops adoption; match the leaders, no more |
| `differentiator` | a `gap` the product wins on | one to three, deep rather than many |
| `expansion` | a later bet that widens the product | a later release, opened only when the hypothesis before it held |

Long-term growth comes from deepening the loop — more value per use, more reasons to return (history that gets more useful, insights from the user's own data, a better trigger) — before widening it with new areas. Each release row states the hypothesis it tests and the `KPI` that confirms it, so the next release is chosen from evidence rather than from the competitor list.
