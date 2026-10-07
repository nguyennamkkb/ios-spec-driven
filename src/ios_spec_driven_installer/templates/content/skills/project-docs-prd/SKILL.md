---
name: project-docs-prd
description: Create PRD.md through interactive discovery and market research. Use when creating PRD, conducting market analysis, defining product strategy.
---

# Required Skills & Files

Before executing this skill, you MUST read these files and invoke these skills:

1. `{{IDE_CONFIG_DIR}}doc-templates/PRD.md` — PRD template
2. Invoke the `project-docs-lifecycle` skill for Lifecycle (dir setup, file safety, user confirmation).
3. Invoke the `project-docs-contract` skill for Workflow contract.
## Non-Negotiable Rules

- **Ask discovery questions first.** No research before the user answers.
- **Wait for answers.** Do not guess or fill in answers yourself.
- **No invented data.** Every number, ranking, and market claim needs a real source. If you cannot find one, say so.
- **28 sources MINIMUM.** Do not stop research until you have at least 28 unique sources. Target 35-50.
- **User has high quota.** Use web search extensively. Do not conserve searches.
- **Each competitor needs 5-8 sources.** App Store + Sensor Tower + AppMagic + Apptopia + reviews + community minimum.
- **Count your sources before finishing.** If you have fewer than 28, continue researching.
- Write files only under `specs/[project-name]/`.

# Create PRD.md

## When to Use

- User invokes the `ios-project-docs` skill, step 1
- Need to define product strategy before any other project doc
- All 14 PRD sections (per template) need to be filled

## Objective

Create a PRD.md through interactive discovery and market research. Every claim must be backed by verifiable sources. No fabricated data.

**Overview split (S1):** the former embedded overview content now lives in the standalone `Overview.md` (`doc-templates/Overview.md`). For `size = medium|large`, also produce `specs/[project-name]/Overview.md` (vision summary, architecture direction, tech stack, execution notes); for `size = small`, skip `Overview.md` after user confirmation. Downstream skills read PRD + `Overview.md` for architecture/NFR context.

## Prerequisites

- User is available to answer discovery questions
- Web search and fetch tools are accessible. **No WebSearch tool?** Use the bundled fallback: `bash {{IDE_CONFIG_DIR}}skills/project-docs-prd/scripts/ddg.sh "query"` (prints `URL | title` per line, one per result). Same 28-source minimum applies.

---

## Workflow

### Phase 1: Discovery

Ask the user these 5 questions. **Wait for all answers before proceeding.**

#### Option A: User Knows Their Goals (Default)

If the user has clear answers, ask:

1. **Target users** who are they and what do they care about?
2. **Problem** what pain point are you solving?
3. **Core action** what is the one thing users must accomplish?
4. **Success metrics** how will you know this worked?
5. **Similar apps** what existing apps do you admire or compete with?

#### Option B: User Needs AI-Assisted Discovery (Optional)

**If the user is unsure or hasn't defined their goals**, offer this option:

```
You mentioned you're not sure about the specifics.
Would you like me to suggest a direction based on:
- Global market opportunities in [broad category if mentioned]
- High-potential IAP (In-App Purchase) business models
- Proven app categories with strong monetization

I can research and propose:
✓ Target user segments with highest LTV (Lifetime Value)
✓ Problem spaces with unmet demand
✓ Core actions that drive engagement + revenue
✓ Success metrics tied to IAP conversion
✓ Similar successful apps with strong monetization

Would you like me to proceed with AI-assisted discovery? [Yes/No]
```

**If user selects "Yes":**
1. Use `WebSearch` to identify high-opportunity app categories
2. Focus on: Global markets (US, EU, APAC), IAP-friendly niches
3. Propose 2-3 specific directions with:
   - Target user persona + demographics
   - Problem statement + market gap
   - Core action + engagement loop
   - IAP monetization strategy
   - 2-3 successful competitor examples
4. Present options and let user choose
5. **Then proceed to Phase 2** with the selected direction

**If user selects "No":**
- Ask them to clarify at least the broad category
- Or suggest postponing PRD creation until goals are clearer

#### Discovery Rules

- **Option A**: Wait for user answers. Do not guess.
- **Option B**: Research first, propose options, let user choose.
- Do not skip ahead. The direction (user-defined or AI-proposed) drives everything that follows.

#### Question 6: Project Size (MANDATORY — affects all 7 steps)

After the 5 discovery questions are answered, ask:

> **Q6**: "Based on your answers, which project size fits best?
> - **Small** (1–2 features, 1 developer, MVP/prototype, ~12–18 UCs, ≥12 screens, 1–2 phases)
> - **Medium** (3–7 features, small team, production-ready, ~20–35 UCs, ≥25 screens, 2–4 phases)
> - **Large** (8+ features, multi-team, complex domain, ~35+ UCs, ≥40 screens, 4+ phases)"

**Recommend** based on discovery answers. **Default**: Medium if user is unsure.

**Save size to `.project-docs-state.json`** at project root:
```json
{
  "project": "<project-name>",
  "size": "small|medium|large",
  "size_confirmed_at": "<ISO timestamp>",
  "current_step": 1,
  "completed_steps": [],
  "checklists": { "...": "pending" }
}
```

If template is not yet at project root, copy from `{{IDE_CONFIG_DIR}}doc-templates/project-docs-state.json.template`.

**Size affects downstream steps (1–7)**:

| Size | Thresholds (override per project) |
|------|------------------------------------|
| Small | Evidence Table ≥14 sources, ≥12 screens, **1–2 phases**, **skip Overview.md**, **no sub-spec rule**, 1–2 features |
| Medium | Evidence Table ≥28 sources, ≥25 screens, **2–4 phases**, **full sub-spec rule**, 3–7 features |
| Large | Evidence Table ≥35 sources, ≥40 screens, **4+ phases**, **mandatory sub-spec rule**, 8+ features |

The Checklist section at end of `PRD.md` template reads `.project-docs-state.json` to apply per-size thresholds. Override at the project's own risk.

### Phase 2: Comprehensive Market Research (Multi-Stage with Checkpoints)

**Objective**: Gather rich competitive intelligence from **MINIMUM 28-30 distinct sources**, targeting **35-50 sources** for thorough coverage.

**CRITICAL**: This phase is divided into **3 sub-phases with checkpoints** to prevent timeout and context overflow.

#### Phase 2A: Market Intelligence & Competitor Identification (Checkpoint 1)

**Goal**: Identify market landscape and find 5 competitors with App Store links

**Tasks**:
1. Academic & Industry Reports (4-6 sources)
2. News & Tech Articles (5-8 sources)
3. Market Intelligence Platforms research (identify category trends)
4. **Identify TOP 5 competitors with verified App Store links**

**Checkpoint 1 Output**:
```
📊 Phase 2A Complete:
- Academic/Industry sources: [X]
- News/Tech sources: [X]
- Market intelligence sources: [X]
- Competitors identified: [5 with App Store links]
- Total sources so far: [X]

Ready to proceed to Phase 2B (Deep Dive Competitors 1-3)?
```

**Wait for user confirmation before proceeding.**

#### Phase 2B: Deep Dive Competitors 1-3 (Checkpoint 2)

**Goal**: Comprehensive research on first 3 competitors

**For EACH of Competitors 1-3**:
1. App Store analysis (reviews, ratings, features)
2. Sensor Tower research (if accessible, else fallback)
3. Additional intelligence platforms (AppMagic, Apptopia, AppTweak)
4. User reviews deep-dive (App Store + Google Play + Reddit)
5. Community discussions (Reddit, HN, Product Hunt)

**Checkpoint 2 Output**:
```
📊 Phase 2B Complete:
- Competitor 1 sources: [X]
- Competitor 2 sources: [X]
- Competitor 3 sources: [X]
- Total sources so far: [X]

Ready to proceed to Phase 2C (Competitors 4-5 + Final Research)?
```

**Wait for user confirmation before proceeding.**

#### Phase 2C: Deep Dive Competitors 4-5 + Final Research (Checkpoint 3)

**Goal**: Complete remaining competitors and gather company intel

**Tasks**:
1. Deep dive Competitors 4-5 (same process as 2B)
2. Company & Product Research (4-6 sources across all competitors)
3. Additional community intelligence (fill gaps)
4. Final source count verification

**Checkpoint 3 Output**:
```
📊 Phase 2C Complete:
- Competitor 4 sources: [X]
- Competitor 5 sources: [X]
- Company intel sources: [X]
- TOTAL SOURCES: [X]

✅ Research phase complete. Ready to write PRD.
```

**Proceed to Phase 3 (Write PRD).**

#### Research Strategy (Within Each Sub-Phase)

**CRITICAL INSTRUCTIONS:**
- **DO NOT stop early** - 28 sources is the bare minimum
- **User has high quota** - use web search extensively
- **Each search query should return multiple sources** - explore all results, not just the first
- **For each competitor, gather 5-8 sources minimum**
- **If you reach 20 sources and think you're done, YOU ARE NOT** - continue to 28+ minimum
- **Quality AND quantity matter** - aim for 35-50 total sources

Execute searches across ALL these channels. Do NOT stop at first results.

**2.1 Academic & Industry Reports (MINIMUM 4 sources - TARGET 6-8)**
**Priority: Data from January 2025 to current month 2026**
- Use `WebSearch` with queries like:
  - `"[product category] market analysis 2025" OR "[product category] market analysis 2026" filetype:pdf`
  - `"[product category] trends 2025" OR "[product category] trends 2026" site:mcKinsey.com OR site:deloitte.com OR site:pwc.com`
  - `"[competitor name]" report 2025 OR 2026 site:statista.com`
  - `"mobile app trends [category]" after:2024-12-31`
  - `"[category] market size 2025" OR "2026" site:mordorintelligence.com OR site:precedenceresearch.com`
  - `"[category] industry report 2025" OR "2026" site:researchandmarkets.com`
  - `"[category] CAGR 2025" OR "2026" market forecast`
  - `"digital [category] market" 2025 OR 2026 growth trends`
- Target: Industry whitepapers, research reports, trend analyses
- **DO NOT stop at 2-3 reports** - find at least 4, ideally 6-8
- **Filter**: ONLY use sources from 2025 to current month 2026; exclude older data unless absolutely necessary
- **Note publication dates**: Always record exact publication date in Evidence Table
- **Date validation**: Check PDF metadata or article date to confirm data is from 2025 or 2026

**2.2 News & Tech Blogs (MINIMUM 5 sources - TARGET 8-10)**
**Priority: Data from January 2025 to current month 2026 ONLY**
- Use `WebSearch` with strict time filters:
  - `"[competitor] app review" site:techcrunch.com OR site:theverge.com after:2024-12-31`
  - `"[competitor] funding" OR "[competitor] launch" after:2024-12-31`
  - `"[problem space] startup" site:producthunt.com after:2024-12-31`
  - `"[category] apps comparison" after:2024-12-31`
  - `"[category] market trends" 2025 OR 2026`
  - `"[competitor] update" OR "new features" site:9to5mac.com OR site:macrumors.com after:2024-12-31`
  - `"best [category] apps 2025" OR "2026" site:theverge.com OR site:arstechnica.com`
  - `"[category] app trends" site:venturebeat.com OR site:techcrunch.com after:2024-12-31`
- Use `WebFetch` on promising URLs
- **DO NOT stop at 3-4 articles** - find at least 5, ideally 8-10
- **Date verification**: Check article publication date before using
- **Exclusion**: Reject articles from 2024 or earlier unless critical historical context
- **Note**: Articles must be dated between 2025-01-01 and current month 2026

**2.3 Market Intelligence Platforms (REQUIRED)**

**Use these platforms to research the market and category before identifying competitors:**

**Public Intelligence Platforms** (HIGHLY PREFERRED - target 3-5 platforms):

| Platform | Data Available | Access Method | Recency | Paywall Risk |
|----------|---------------|---------------|---------|--------------|
| **Sensor Tower** | Blog posts, reports, market indices, download/revenue estimates, ad performance insights | `WebSearch`: `site:sensortower.com "[app name]" OR "[category] market" after:2024` | Reports from 2025-2026 | Medium (blog posts free, detailed data paid) |
| **AppMagic** | Public top charts, live store rankings, market research reports | `WebSearch`: `site:appmagic.com top charts "[category]" 2025` | Live rankings + 2025-2026 reports | Medium (top charts free, analytics paid) |
| **Apptopia** | Public top charts, trending pages, blog with data model explanations | `WebSearch`: `site:apptopia.com "[app name]" market data 2025` | Current data + 2025 analysis | Medium (blog free, data paid) |
| **AppTweak** | ASO insights, keyword rankings, market intelligence | `WebSearch`: `site:apptweak.com "[category]" insights 2025 OR 2026` | Current rankings + trends | High (most data behind paywall) |
| **data.ai** (App Annie) | Market estimates via Sensor Tower acquisition | `WebSearch`: `site:data.ai OR site:appannie.com "[category]" report 2025` | 2025-2026 reports | High (enterprise-focused) |

**Paywall Handling Strategy**:
1. **First attempt**: Use `WebSearch` to find public blog posts, reports, and press releases from these platforms
2. **If paywall blocked**: Search for third-party articles citing these platforms:
   - `"according to Sensor Tower" "[app name]" 2025`
   - `"Sensor Tower data shows" "[category]" 2025`
   - `"AppMagic report" "[app name]" downloads 2025`
3. **Fallback sources** (if all intelligence platforms blocked):
   - Direct App Store rankings and reviews (always accessible)
   - Tech news articles citing platform data
   - Company press releases with download/revenue figures
   - Reddit/HN discussions with user-reported metrics
4. **Documentation**: In Evidence Table, note: `Source: TechCrunch citing Sensor Tower data` (not direct access)

**Search Query Templates** (prioritize 2025-2026):
```
"[app name]" download estimates sensortower 2025
"[app name]" revenue data apptopia 2025
"[category] apps" market analysis appmagic 2025 OR 2026
"[competitor]" ranking app store "[country]" 2025
"[category]" mobile market report 2025 filetype:pdf
```

**Extract Metrics** (with data freshness indicators):
- Download estimates (ranges: 1K+, 10K+, 100K+, 1M+, 10M+) — **note: estimate date**
- Revenue estimates (if public) — **note: report publication date**
- Category rankings (Top 10, Top 50, Top 100) — **note: ranking date**
- User ratings (average, count) — **note: current as of [date]**
- Update frequency (last update date, version history)
- Featured status (Editor's Choice, Top Charts) — **note: observation date**

**Data Freshness Rule (STRICT)**:
- **Valid date range**: January 1, 2025 to current month 2026 only
- **App store data** (reviews, rankings, downloads): Real-time ✅ — always current
- **Third-party estimates** (Sensor Tower, AppMagic, Apptopia): Must be from 2025-2026 reports
- **News/Articles**: Must be dated 2025-2026; reject 2024 or earlier
- **Always include data collection date** in Evidence Table with format: `Collected: YYYY-MM-DD`

**2.4 Identify Top 5 Competitors**

**After gathering market intelligence, identify exactly 5 competitors for deep research.**

1. From market research across all channels (Academic, News, Intelligence Platforms), identify the **TOP 5 competitors** in the category
2. For each competitor, find the **official iOS App Store link**:
   - Format: `https://apps.apple.com/app/[app-name]/id[app-id]`
   - Use WebSearch: `"[app name] site:apps.apple.com"` or `"[app name] app store link"`
3. Verify each link by visiting the App Store page
4. List all 5 competitors with their App Store links in your working notes

**Do NOT proceed to the next step until you have confirmed App Store links for all 5 competitors.**

**2.5 Deep Research Each Competitor**

**For EACH of the 5 competitors**, perform the following research:

**Step A: App Store Analysis** (visit each App Store link):
- App description, features, screenshots, preview videos
- User reviews: analyze 20-30 most recent (mix of 1-star, 3-star, 5-star)
- Rating, download count, price
- Last update date, version history, supported devices
- Capture: `Collected: YYYY-MM-DD`

**Step B: Sensor Tower Deep Research** (WebSearch for EACH competitor):
```
"[app name]" sensortower 2025 OR 2026
"[app name]" revenue estimates 2025
"[app name]" download estimates 2025
"[app name]" user demographics 2025
site:sensortower.com "[app name]" 2025
```

**Step C: Additional Intelligence Platforms** (WebSearch):
```
"[app name]" site:appmagic.com 2025
"[app name]" site:apptopia.com 2025
"[app name]" top charts rankings 2025
```

**Extract for Competitor Matrix:**
| Data Point | Source | Notes |
|------------|--------|-------|
| App Name | App Store | Exact name as displayed |
| Link | App Store | Full URL to App Store page |
| Downloads | Sensor Tower / App Store | Range: 1K+, 10K+, 100K+, 1M+, 10M+ |
| Rating | App Store | Stars + number of ratings |
| Price | App Store | Current price or Free + IAP |
| Revenue | Sensor Tower | Monthly revenue estimates if available |
| Strengths | Reviews + Research | Top 3 most praised features |
| Weaknesses | Reviews + Research | Top 3 common complaints |

**Data Freshness Rule (STRICT)**:
- **Valid date range**: January 1, 2025 to current month 2026 only
- **App Store data**: Real-time ✅ — always current
- **Sensor Tower estimates**: Must be from 2025-2026 reports
- **Always include data collection date**: `Collected: YYYY-MM-DD`

**2.6 Community & Social Intelligence (MINIMUM 5 sources - TARGET 8-12)**
**Priority: ONLY discussions from January 2025 to current month 2026**

**SEARCH EXTENSIVELY - DO NOT STOP AT FIRST FEW RESULTS:**

**General Tech Communities**:
- **Reddit** (`site:reddit.com`):
  - Subreddits: r/ios, r/android, r/startups, r/SideProject, r/Entrepreneur, r/Marketing
  - Search: `"[app name]" OR "[competitor]" OR "[problem space]" after:2024-12-31`
  - **Strict filter**: Sort by "New" and only use posts from 2025-2026
  - Check post timestamp: must be between 2025-01-01 and current month 2026
  - Extract: pain points, feature requests, complaints, praise
  - **Reject**: Any posts from 2024 or earlier

- **Hacker News** (`site:news.ycombinator.com`):
  - Check "Ask HN" threads, "Show HN" launches
  - Search: `"[competitor]" OR "[category] app"`
  - **Filter by date**: Only stories from 2025-2026 (check "past" filter)

- **Product Hunt** (`producthunt.com`):
  - Search launches in relevant categories
  - **Filter by "Newest" for 2025-2026 launches ONLY**
  - Check launch date: must be between 2025-01-01 and current month 2026
  - Read comments for user reactions
  - Check "Upcoming" section for pre-launch competitors

**Game-Specific Communities** (if applicable):
- **TouchArcade** (`toucharcade.com`): iOS game reviews — filter by 2025-2026
- **Pocket Gamer** (`pocketgamer.com`): Mobile game news — filter by 2025-2026
- **Reddit gaming**: r/iOSGaming, r/AndroidGaming, r/gamedev — posts from 2025-2026 only
- **Discord**: Current active discussions (real-time, no date filter needed)

**Developer & Publisher Communities**:
- **Indie Hackers** (`indiehacker.com`): Search for 2025-2026 product stories ONLY
- **Dev.to** (`dev.to`): Recent articles from 2025-2026
- **Medium** (`medium.com`): Company blogs, announcements — 2025-2026 posts ONLY

**Social Media (if accessible)**:
- **Twitter/X**: Search for 2025-2026 complaints/praise
  - Query: `"[app name]" OR "[competitor]" since:2025-01-01 until:2026-12-31`
- **LinkedIn**: Company updates, product launches from 2025-2026
  - Check post date: must be within valid range

**2.7 User Reviews Deep-Dive (MINIMUM 5 sources - TARGET 10-15)**
- Extract reviews from:
  - App Store (iOS): Read 20-30 reviews (1-star, 3-star, 5-star) - **REQUIRED for each competitor**
  - Google Play: Same analysis - **REQUIRED for each competitor**
  - G2 Crowd / Capterra (for B2B)
  - Trustpilot
  - Reddit review threads
  - YouTube review videos (check comments)
- Use `WebSearch`:
  - `"[app name]" "user review" "pros and cons"`
  - `"[app name]" review site:reddit.com after:2024-12-31`
  - `"[app name]" vs "[competitor]" review after:2024-12-31`
  - `"[app name]" worth it site:reddit.com after:2024-12-31`

**CRITICAL**: For 5 competitors, this means **minimum 10 review sources** (2 per competitor: App Store + Google Play), ideally 15+ with additional platforms

**Review Analysis Template**:
For each competitor, document:
- **Top 3 praises** (most mentioned positive points)
- **Top 3 complaints** (recurring negative feedback)
- **Feature requests** (what users want that doesn't exist)
- **Comparison mentions** (users comparing to other apps)

**2.8 Company & Product Research (MINIMUM 4 sources - TARGET 6-8)**
- **Company websites**: About pages, blogs, press releases
- **LinkedIn**: Company size, funding announcements, key hires
- **Crunchbase**: Funding history, investor info
- **Pitchbook**: (if accessible) Valuation data
- **Company blogs**: Product updates, feature announcements
- **Press releases**: Official announcements, partnerships
- **Investor reports**: If publicly traded or disclosed

**Search queries**:
- `"[company name]" funding site:crunchbase.com`
- `"[company name]" site:linkedin.com/company`
- `"[app name]" press release 2025 OR 2026`
- `"[company name]" blog product update 2025`

**DO NOT stop at 2-3 sources** - find at least 4, ideally 6-8

#### Minimum Source Requirements (STRICT - DO NOT STOP EARLY)

| Category | Minimum Sources | Priority Platforms | Paywall Handling |
|----------|-----------------|------------------|------------------|
| Academic/Industry Reports | 4 | McKinsey, Deloitte, Statista, Mordor Intelligence, Precedence Research, industry whitepapers | Most have free summaries |
| News/Tech Articles | 5 | TechCrunch, The Verge, ArsTechnica, VentureBeat, 9to5Mac, MacRumors | Generally accessible |
| App Store Data | 5 | Direct App Store (REQUIRED), Sensor Tower (preferred), AppMagic (preferred), Apptopia (preferred), AppTweak, data.ai | Use fallback if paywall |
| Community Discussions | 5 | Reddit (multiple subreddits), Hacker News, Product Hunt, Discord (for games), Indie Hackers | Always accessible |
| User Reviews | 5 | App Store (REQUIRED), Google Play (REQUIRED), G2/Capterra, Trustpilot, Reddit reviews | Always accessible |
| Company Intel | 4 | Crunchbase (free tier), LinkedIn, company blogs, press releases, investor reports | Mix of free/paid |
| **TOTAL** | **28** | **HARD MINIMUM - NOT A SUGGESTION** | — |

**CRITICAL RULES:**
- **28 sources is the MINIMUM, not the target**
- **Target: 35-50 sources for thorough coverage**
- **DO NOT stop at 18-20 sources** - that is insufficient
- **Each competitor requires 5-8 sources minimum** (App Store + intelligence platforms + reviews + community)
- **If intelligence platforms are paywalled, use fallback strategy** (see section 2.3)
- **If you find fewer than 28 sources, you MUST continue searching**
- **User has high quota - use it fully**
- **Track source count in Evidence Table summary row**

**Data Quality Priority** (from highest to lowest reliability):
1. **Direct app store data** (iOS App Store, Google Play) - Primary source
2. **Established intelligence platforms** (Sensor Tower, AppMagic, Apptopia) - Industry standard
3. **Company official sources** (blogs, press releases, investor reports) - Verified by company
4. **Reputable tech media** (TechCrunch, The Verge) - Editorial oversight
5. **Community feedback** (Reddit, HN) - User sentiment, unverified claims
6. **Academic/Research** - Methodology-dependent

**Important**: When using third-party estimates (Sensor Tower, AppMagic, etc.), always note in Evidence Table that these are estimates, not official figures.

#### Evidence Table Format (STRICT)

**Required columns** (must match PRD.md template):

| Claim | Source Type | Source | URL | Date | Data Range |
|-------|-------------|--------|-----|------|------------|
| [Specific claim from PRD] | [Academic/News/App Store/Community/Company/Intelligence Platform] | [Publication/Platform name] | [Full URL] | [YYYY-MM-DD] | [2025-01 to 2026-XX] |

**Example rows**:
```markdown
| Digital Legacy market $25.6B in 2026 | Industry Report | Mordor Intelligence | https://... | 2026-03-15 | 2026 |
| Eternem has 50K+ downloads | App Store | Apple App Store | https://apps.apple.com/... | 2026-05-14 | Current |
| Users complain about FutureMe paywall | Community | Reddit r/futureme | https://reddit.com/... | 2025-01-20 | 2025-01 |
| Sensor Tower estimates 1M+ downloads | Intelligence Platform (cited) | TechCrunch citing Sensor Tower | https://techcrunch.com/... | 2025-11-10 | 2025-Q4 |
```

**Summary row** (REQUIRED at end of table):
```markdown
| **TOTAL UNIQUE SOURCES** | — | **[COUNT]** | — | — | **2025-01 to 2026-[CURRENT MONTH]** |
```

**Data Range Requirements:**
- **Acceptable**: January 1, 2025 to current month 2026
- **Exclusion**: Any data from 2024 or earlier (unless explicitly marked as "Historical Context")
- **Date format**: Use `YYYY-MM-DD` for precision

**Every factual claim in the PRD must have a row here.** If you cannot find a source from 2025-2026, label the claim "unverified" and flag it for the user.

#### Competitor Analysis Template

For each of **exactly 5** competitors, gather:

1. **App Store Link** (REQUIRED - verify before proceeding):
   - Full URL to iOS App Store page
   - Format: `https://apps.apple.com/app/[name]/id[number]`

2. **Product Overview**: Core features, positioning, pricing

3. **User Feedback Themes**: Top 3 praises, top 3 complaints

4. **Market Position**: Downloads estimate (Sensor Tower), rating, update recency

5. **Sensor Tower Data** (REQUIRED for each competitor):
   - Revenue estimates
   - Download trends
   - User demographics
   - Use WebSearch: `"[app name]" sensortower 2025`

6. **Differentiation**: What makes them unique

7. **Weaknesses**: Gaps you can exploit

Document in a Competitor Matrix before writing PRD.

### Phase 3: Write PRD

Create the PRD at `specs/[project-name]/PRD.md`.

For `size = medium|large`, also create `specs/[project-name]/Overview.md` from `doc-templates/Overview.md` (vision summary, architecture direction, tech stack, execution notes). For `size = small`, skip `Overview.md` after user confirmation.

Reference the template structure from `doc-templates/PRD.md` for section layout.

#### PRD Sections

The PRD includes all 14 sections covering:
- Executive Summary, User Research, Competitive Analysis
- Product Vision, Features & Scope, User Flows
- Technical Specifications, Screen Inventory, Business Model
- Success Metrics, Risks, Out of Scope, Timeline, Appendix

Replace `[project-name]` with the actual project directory name.

### Phase 4: Source Count Verification and Checklist

#### Phase 4.1: Verify Evidence Table

Check that Evidence Table has:
1. **Summary row** at the end: `| **TOTAL UNIQUE SOURCES** | — | **[COUNT]** | — | — | **2025-01 to 2026-[MONTH]** |`
2. **All 6 columns**: Claim | Source Type | Source | URL | Date | Data Range
3. **No duplicate URLs** (same source cited multiple times is OK, but count as 1; normalize case and strip case-only/tracking query params before comparing)

#### Phase 4.2: Count Your Sources

Before proceeding, verify source count:
- **If < 28 sources**: STOP and return to Phase 2C - you have not met the minimum
- **If 28-34 sources**: Acceptable but consider finding more
- **If 35-50 sources**: Excellent coverage
- **If 50+ sources**: Outstanding thoroughness

#### Phase 4.3: Checklist

1. Run the `## Checklist` section at end of `{{IDE_CONFIG_DIR}}doc-templates/PRD.md` template — self-verify every item before declaring complete
2. Resolve any unchecked **[REQUIRED]** items (ask user; missing info → `DEFERRED`, never invent)
3. Follow `project-docs-lifecycle` to present the draft for user confirmation before marking complete

#### Phase 4.4: Present Source Count to User

When presenting the PRD, include:
```
📊 Research Coverage Summary:
- Total unique sources: [X] (from Evidence Table summary row)
- Academic/Industry reports: [X]
- News/Tech articles: [X]
- App Store data: [X]
- Intelligence platforms: [X] (note if paywalled/fallback used)
- Community discussions: [X]
- User reviews: [X]
- Company intel: [X]

Paywall Limitations (if any):
- [Platform name]: Used fallback via [method]
```

---

## Validation

Validation is performed by the `## Checklist` section at end of `{{IDE_CONFIG_DIR}}doc-templates/PRD.md` template — read and self-verify every item before declaring the document complete.

---

## Error Handling

- **User answers ambiguous in Phase 1**: ask clarifying questions. Do not proceed.
- **Source count < 28 after Phase 2C**: loop back to Phase 2A and find more sources. Do not stop.
- **App Store link unverified for any of 5 competitors**: do not proceed until all 5 verified.
- **Evidence Table missing summary row or 6 columns**: fix and re-verify.
- **Checklist incomplete**: revise, re-run checklist. Do NOT proceed to Overview step with unchecked REQUIRED items.

---

## Output Contract

- File: `specs/[project-name]/PRD.md`
- For `size = medium|large`: also `specs/[project-name]/Overview.md`
- All 14 sections (per template) filled
- Evidence Table with ≥28 unique sources, summary row, 6 columns
- Competitor Matrix with 5 competitors (App Store links verified)
- Data Range 2025-01 to current month 2026
