---
name: project-docs-prd
description: Create PRD.md (and, for medium/large, Overview.md) through interactive discovery and sourced market research — 14 sections, a ≥28-source evidence table, and competitor analysis. Use when starting a project doc set, defining product strategy, sizing the project (small/medium/large), or running competitive market analysis.
---

# Create PRD.md

## When to Use

- User invokes the `ios-project-docs` skill, step 1
- Need to define product strategy before any other project doc
- All 14 PRD sections (per template) need to be filled

## Objective

Create a PRD.md through interactive discovery and market research. Every claim must be backed by verifiable sources. No fabricated data.

**Overview split (S1):** the former embedded overview content now lives in the standalone `Overview.md` (`skills/project-docs-prd/references/Overview.md`). For `size = medium|large`, also produce `specs/[project-name]/Overview.md` (vision summary, architecture direction, tech stack, execution notes); for `size = small`, skip `Overview.md` after user confirmation. Downstream skills read PRD + `Overview.md` for architecture/NFR context.

## Prerequisites

- User is available to answer discovery questions
- Web search and fetch tools are accessible. **No WebSearch tool?** Use the bundled fallback: `bash {{IDE_CONFIG_DIR}}skills/project-docs-prd/scripts/ddg.sh "query"` (prints `URL | title` per line, one per result). Same 28-source minimum applies.
- Lifecycle + contract: invoke the `project-docs-lifecycle` skill for Lifecycle (dir setup, file safety, user confirmation) and the `project-docs-contract` skill for Workflow contract. Shared rules live there and are not restated here.

## Non-Negotiable Rules

- **Ask discovery questions first.** No research before the user answers.
- **Wait for answers.** Do not guess or fill in answers yourself.
- **No invented data.** Every number, ranking, and market claim needs a real source. If you cannot find one, say so.
- **28 sources MINIMUM.** Do not stop research until you have at least 28 unique sources. Target 35-50.
- **User has high quota.** Use web search extensively. Do not conserve searches.
- **Each competitor needs 5-8 sources.** App Store + Sensor Tower + AppMagic + Apptopia + reviews + community minimum.
- **Count your sources before finishing.** If you have fewer than 28, continue researching.

---

## Workflow

### P1: Discovery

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

#### Question 6: Project Size (MANDATORY — affects all later stages)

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

If template is not yet at project root, copy from `{{IDE_CONFIG_DIR}}skills/project-docs-contract/references/project-docs-state.json.template`.

**Size affects downstream stages (2–8)**:

| Size | Thresholds (override per project) |
|------|------------------------------------|
| Small | Evidence Table ≥14 sources, ≥12 screens, **1–2 phases**, **skip Overview.md**, **no sub-spec rule**, 1–2 features |
| Medium | Evidence Table ≥28 sources, ≥25 screens, **2–4 phases**, **full sub-spec rule**, 3–7 features |
| Large | Evidence Table ≥35 sources, ≥40 screens, **4+ phases**, **mandatory sub-spec rule**, 8+ features |

The Checklist section at end of `PRD.md` template reads `.project-docs-state.json` to apply per-size thresholds. Override at the project's own risk.

### P2: Comprehensive Market Research (Multi-Stage with Checkpoints)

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

**CRITICAL INSTRUCTIONS: DO NOT stop early** — 28 sources is the bare minimum, target 35-50. **5-8 sources per competitor**; each query should return multiple sources — explore all results, not just the first. **If you reach 20 sources and think you're done, YOU ARE NOT.** Execute searches across ALL channels below.

**2.1 Academic & Industry Reports (MINIMUM 4 sources - TARGET 6-8). Priority: data from January 2025 to current month 2026.** Query industry whitepapers and trend analyses (`WebSearch`: `"[product category] market analysis 2025" OR "[product category] market analysis 2026" filetype:pdf`, consultant sites, Statista, market-size/CAGR forecasts). **DO NOT stop at 2-3 reports.** Record exact publication date per source; only 2025–2026 data counts.

**2.2 News & Tech Blogs (MINIMUM 5 sources - TARGET 8-10). Priority: January 2025 to current month 2026 ONLY** with strict time filters (`after:2024-12-31`): competitor reviews/launches/funding, category comparisons, best-of lists. Verify each article's publication date before using; reject 2024 or earlier unless critical historical context.

**2.3 Market Intelligence Platforms (REQUIRED).** Research the market and category on public intelligence platforms (HIGHLY PREFERRED — target 3–5 platforms: **Sensor Tower**, **AppMagic**, **Apptopia**, **AppTweak**, **data.ai** via `WebSearch` such as `"[app name]" download estimates sensortower 2025`, `"[category] apps" market analysis appmagic 2025 OR 2026`). **Paywall handling:** first try public blog posts/reports; if blocked, search third-party articles citing the platform (`"according to Sensor Tower" "[app name]" 2025`); final fallback is direct App Store data + tech press + company releases + community metrics. In the Evidence Table, note cited-not-direct access as `Source: TechCrunch citing Sensor Tower data`.

**Extract metrics** (with data freshness indicators): Download estimates (1K+–10M+ ranges) — **note: estimate date**; Revenue estimates (if public) — **note: report publication date**; Category rankings — **note: ranking date**; User ratings — **note: current as of [date]**; Update frequency + version history; Featured status — **note: observation date**.

**Data Freshness Rule (STRICT)** — single rule for all channels. **Valid date range**: January 1, 2025 to current month 2026 only. **App store data**: Real-time ✅ — always current. **Third-party estimates** (Sensor Tower, AppMagic, Apptopia): 2025-2026 reports only. **News/Articles**: 2025-2026; reject 2024 or earlier. **Always include data collection date** in Evidence Table as `Collected: YYYY-MM-DD`.

**2.4 Identify Top 5 Competitors.** From research across all channels, identify exactly 5 competitors and find each official iOS App Store link (`https://apps.apple.com/app/[app-name]/id[app-id]` via `"[app name] site:apps.apple.com"`). Verify each link by visiting the page. **Do NOT proceed to the next step until you have confirmed App Store links for all 5 competitors.**

**2.5 Deep Research Each Competitor.** For EACH of the 5 competitors: **Step A: App Store Analysis** — description, features, screenshots, 20-30 recent reviews (mix of 1-star, 3-star, 5-star), rating, price, last update, supported devices; capture `Collected: YYYY-MM-DD`. **Step B: Sensor Tower Deep Research** (`"[app name]" sensortower 2025 OR 2026`, revenue/download/demographics queries). **Step C: Additional Intelligence Platforms** (`"[app name]" site:appmagic.com 2025`, apptopia, top-chart rankings).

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

**2.6 Community & Social Intelligence (MINIMUM 5 sources - TARGET 8-12). Priority: ONLY discussions from January 2025 to current month 2026.** Cover general tech communities — Reddit (`site:reddit.com`, subreddits r/ios, r/android, r/startups, r/SideProject, r/Entrepreneur, r/Marketing, sorted by New, timestamp 2025-01-01 to current month 2026), Hacker News, Product Hunt (2025–2026 launches only) — plus game-specific (TouchArcade, Pocket Gamer, r/iOSGaming), developer (Indie Hackers, Dev.to, Medium, 2025–2026 only), and social (Twitter/X `since:2025-01-01`, LinkedIn) where accessible. Extract pain points, feature requests, complaints, praise; reject pre-2025 posts.

**2.7 User Reviews Deep-Dive (MINIMUM 5 sources - TARGET 10-15).** App Store (iOS) 20–30 reviews (1-star, 3-star, 5-star) — **REQUIRED for each competitor** — plus Google Play — **REQUIRED for each competitor** — plus G2/Capterra, Trustpilot, Reddit threads, YouTube review comments (`"[app name]" "user review" "pros and cons"`, `"[app name]" vs "[competitor]" review after:2024-12-31`).

**CRITICAL**: For 5 competitors, this means **minimum 10 review sources** (2 per competitor: App Store + Google Play), ideally 15+ with additional platforms

**Review Analysis Template**: for each competitor, document **Top 3 praises** (most mentioned positive points), **Top 3 complaints** (recurring negative feedback), **Feature requests** (what users want that doesn't exist), **Comparison mentions** (users comparing to other apps).

**2.8 Company & Product Research (MINIMUM 4 sources - TARGET 6-8).** Company websites, blogs, press releases; LinkedIn; Crunchbase (`"[company name]" funding site:crunchbase.com`); investor reports (`"[app name]" press release 2025 OR 2026`). **DO NOT stop at 2-3 sources** - find at least 4, ideally 6-8.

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

**CRITICAL RULES: 28 sources is the MINIMUM, not the target** — target 35-50; **DO NOT stop at 18-20 sources**. **Each competitor requires 5-8 sources minimum**; paywalled platforms → fallback strategy (see section 2.3). **Fewer than 28 → MUST continue searching. User has high quota - use it fully.** Track source count in Evidence Table summary row.

**Data Quality Priority** (highest → lowest): Direct app store data > Established intelligence platforms (Sensor Tower, AppMagic, Apptopia) > Company official sources > Reputable tech media (TechCrunch, The Verge) > Community feedback (Reddit, HN) > Academic/Research. **Important**: third-party estimates are estimates, not official figures — note so in the Evidence Table.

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

**Data Range Requirements:** **Acceptable**: January 1, 2025 to current month 2026. **Exclusion**: 2024 or earlier (unless marked "Historical Context"). **Date format**: `YYYY-MM-DD`.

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
6. **Differentiation**: What makes them unique (value/capability gaps only — never visual treatment: no colors, tones, layouts; visual differentiation belongs to Design Direction §§1–3)
7. **Weaknesses**: Gaps you can exploit

Document in a Competitor Matrix before writing PRD.

### P3: Write PRD

Create the PRD at `specs/[project-name]/PRD.md`.

For `size = medium|large`, also create `specs/[project-name]/Overview.md` from `skills/project-docs-prd/references/Overview.md` (vision summary, architecture direction, tech stack, execution notes). For `size = small`, skip `Overview.md` after user confirmation.

Reference the template structure from `skills/project-docs-prd/references/PRD.md` for section layout.

#### PRD Sections

The PRD includes all 14 sections covering: Executive Summary, User Research, Competitive Analysis, Product Vision, Features & Scope, User Flows, Technical Specifications, Screen Inventory, Business Model, Success Metrics, Risks, Out of Scope, Timeline, Appendix. Replace `[project-name]` with the actual project directory name.

### P4: Source Count Verification and Checklist

#### Phase 4.1: Verify Evidence Table

Check that Evidence Table has:
1. **Summary row** at the end: `| **TOTAL UNIQUE SOURCES** | — | **[COUNT]** | — | — | **2025-01 to 2026-[MONTH]** |`
2. **All 6 columns**: Claim | Source Type | Source | URL | Date | Data Range
3. **No duplicate URLs** (same source cited multiple times is OK, but count as 1; normalize case and strip case-only/tracking query params before comparing)

#### Phase 4.2: Count Your Sources

Before proceeding, verify source count:
- **If < 28 sources**: STOP and return to Phase 2C - you have not met the minimum
- **If 28-34 sources**: Acceptable but consider finding more; **If 35-50 sources**: Excellent coverage; **If 50+ sources**: Outstanding thoroughness

#### Phase 4.3: Checklist

See `## Checklist` below (template `## Checklist` run + **[REQUIRED]** resolution + `project-docs-lifecycle` confirmation).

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

## State writes (this skill owns)

- `size`, `size_confirmed_at`, `project`, `current_step`, `completed_steps` in `.project-docs-state.json` (Q6; copy from `{{IDE_CONFIG_DIR}}skills/project-docs-contract/references/project-docs-state.json.template` when absent)
- `checklists.prd` outcome via the `## Checklist` run in `{{IDE_CONFIG_DIR}}skills/project-docs-prd/references/PRD.md`
- Never set another block's keys

## Checklist

1. Run the `## Checklist` section at end of `{{IDE_CONFIG_DIR}}skills/project-docs-prd/references/PRD.md` template — self-verify every item before declaring complete
2. Resolve any unchecked **[REQUIRED]** items (ask user; missing info → `DEFERRED`, never invent)
3. Follow `project-docs-lifecycle` to present the draft for user confirmation before marking complete

Gate commands live in P4 (Phase 4.1 Evidence Table checks, Phase 4.2 source-count gates) — run verbatim.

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
