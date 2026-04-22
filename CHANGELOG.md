# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.1] - 2025-01-22

### Added
- **Enhanced PRD Market Research** (project-docs-prd skill)
  - New "Option B" AI-Assisted Discovery for users without clear direction
  - Global market opportunities research with IAP business model suggestions
  - Propose 2-3 directions with target user, problem, core action, IAP strategy

### Enhanced
- **Comprehensive Market Research Phase (Phase 2)**
  - Strict data freshness: Only 2025-2026 data (January 2025 to current)
  - Minimum 18 sources across 6 categories (was 14)
  - New "Data Range" column in Evidence Table with format `[2025-01 to 2026-XX]`
  - Data Quality Priority: Real-time app store > Platform estimates > Media > Community

### Improved
- **Academic & Industry Reports**: Queries now target 2025-2026 reports with `after:2024-12-31` filter
- **News & Tech Blogs**: All queries use date filters, publication dates verified
- **App Store Intelligence**: Enhanced Sensor Tower, AppMagic, Apptopia integration
- **Community & Social**: Reddit, HN, Product Hunt filtered for 2025-2026 content

### Data Sources
- Sensor Tower: Blog, reports, market indices, download/revenue estimates
- AppMagic: Public top charts, live rankings, market research
- Apptopia: Public charts, trending, market data/statistical models
- AppTweak: ASO insights, keyword rankings
- Direct app store analysis: iOS App Store, Google Play

## [2.0.0] - 2025-01-XX

### Major Release
- Complete architecture refactor: Agents → Skills-based workflow
- Only 1 agent remains (spec-uiux-analyzer)
- All 3 commands use skill-based workflows: /project-docs, /spec, /execute
- Total 35+ skills across all layers
- 11 document templates created

### Migration
- 16 old agents removed (project-docs: 9, spec: 6, execution: 4)
- 29 new skills created
- Commands updated: project-docs.md, spec.md, execute.md
- Enhanced contracts: project-docs-contract, spec-creation-contract, execution-contract

### Stats
- 5182 insertions(+), 6409 deletions(-)
- 72 files changed

## [1.x.x] - Earlier versions
- Initial implementation
- 3-orchestrator architecture (project-docs, spec, execution)
- Agent-based workflow