# Release v2.0.1

## Release Notes

### 🎯 What's New

**Enhanced PRD Market Research**
The `project-docs-prd` skill now features comprehensive, data-fresh market research capabilities with strict 2025-2026 data requirements.

### ✨ New Features

#### 1. AI-Assisted Discovery (Option B)
For users who don't have a clear direction:
- AI researches global market opportunities
- Proposes 2-3 viable directions based on:
  - Market gaps and opportunities
  - IAP business model viability
  - Target user segments
  - Core action feasibility
- User selects preferred direction, then proceeds to Phase 2

#### 2. Comprehensive Market Research (Phase 2)
**Data Freshness Guarantee**: Only 2025-2026 data

| Category | Minimum Sources | Key Platforms |
|----------|----------------|---------------|
| Academic/Industry | 2 | McKinsey, Deloitte, Statista |
| News/Tech | 3 | TechCrunch, The Verge, ProductHunt |
| App Store Intelligence | 4 | **Sensor Tower**, **AppMagic**, **Apptopia**, AppTweak |
| Community | 3 | Reddit, Hacker News, Discord |
| User Reviews | 3 | App Store, Google Play, G2 |
| Company Intel | 3 | Crunchbase, LinkedIn, company blogs |
| **Total** | **18** | 25+ stretch goal |

**Data Quality Priority**:
1. ✅ Real-time app store data (reviews, rankings)
2. 📊 Established platforms (Sensor Tower, AppMagic, Apptopia)
3. 📰 Reputable tech media
4. 💬 Community feedback
5. 📚 Academic research

### 🔍 Key Data Sources

**Sensor Tower** (Public Data):
- Download/revenue estimates
- Market indices
- Ad performance insights
- Industry reports

**AppMagic** (Public Data):
- Live store rankings
- Top charts
- Market research reports

**Apptopia** (Public Data):
- Market data/statistical models
- Trending pages
- Benchmark data

**Direct Store Analysis**:
- iOS App Store: Real-time reviews, rankings, features
- Google Play: Download ranges, ratings

### 📝 Evidence Table Format

Updated with "Data Range" column:

| Claim | Source Type | Source | URL | Date | **Data Range** |
|-------|-------------|--------|-----|------|----------------|
| ... | News/App Store/... | ... | ... | ... | `[2025-01 to 2026-01]` |

### 📊 Competitor Analysis Template

For each of 3-5 competitors:
1. **Product Overview**: Features, positioning, pricing
2. **User Feedback Themes**: Top 3 praises, top 3 complaints
3. **Market Position**: Downloads, ratings, update recency
4. **Differentiation**: Unique value props
5. **Weaknesses**: Exploitable gaps

### 🛠️ Installation

```bash
# Install from git
pip install git+https://github.com/nguyennamkkb/ios-spec-driven.git

# Or upgrade
pip install --upgrade git+https://github.com/nguyennamkkb/ios-spec-driven.git

# Verify version
ios-spec-driven --version  # Should show 2.0.1
```

### 📦 What's Changed

**Files Modified**:
- `pyproject.toml`: Version bump 2.0.0 → 2.0.1
- `src/ios_spec_driven_installer/templates/content/skills/project-docs-prd/SKILL.md`: Enhanced Phase 1 & 2
- `CHANGELOG.md`: Added (new file)

**Commits**: 1
- `release: v2.0.1 - Enhanced PRD market research with 2025-2026 data freshness`

### 🙏 Credits

Thanks to user feedback driving this enhanced market research feature.

---

**Full Changelog**: [v2.0.0...v2.0.1](https://github.com/nguyennamkkb/ios-spec-driven/compare/v2.0.0...v2.0.1)