# Screen ↔ UC Coverage

> **Cross-cutting matrices** maintained by `project-docs-uc` agent after all domain files exist.
> Read this file once per session — it gives whole-project view without loading every domain file.

> **Maintenance rule**: Every domain PM updates their rows when adding/changing UCs or screens in their domain file. The orchestrator re-aggregates this file as the last step.

---

## §1 UC → Screen Matrix

| UC ID | UC Name | Domain File | Screens Involved | Primary Screen | Entry | Exit |
|-------|---------|-------------|-------------------|----------------|-------|------|
| UC-001 | [name from §2 of domain file] | use-cases/0N-[slug].md | WF-XXX, WF-XXX | WF-XXX | [entry trigger] | [exit screen] |
| UC-002 | ... | ... | ... | ... | ... | ... |

**Rules:**
- Every UC must map to at least 1 screen in the Primary Screen column.
- Primary Screen = the screen where the user performs the main action.
- Entry / Exit reference the screen or trigger (e.g., "push notification", "deep link", "tab tap").

---

## §2 Screen → UC Coverage

| Screen (WF-XXX) | Screen Name | UCs Covered | Primary UC | Secondary UCs | Archetype | Density |
|------------------|-------------|-------------|------------|----------------|-----------|---------|
| WF-001 | Splash | (system) | — | — | Consumption | Light |
| WF-002 | Onboarding | UC-XXX | UC-XXX | UC-XXX, UC-XXX | Discovery | Light |
| WF-XXX | [name] | UC-XXX, UC-XXX | UC-XXX | UC-XXX | [archetype] | [density] |

**Rules:**
- Every screen from PRD §8 Screen Inventory must appear here.
- Every screen must cover at least 1 UC. Orphan screens = quality gate failure.
- Primary UC = the main UC this screen exists to serve.
- Secondary UCs = other UCs that pass through this screen.

---

## §3 Screen-Intent Summary

Quick-reference for wireframe designers. Drives layout decisions.

| Screen (WF-XXX) | Screen Name | Archetype | Density | User Intent (1st person) | Primary Action | Key UCs |
|------------------|-------------|-----------|---------|--------------------------|----------------|---------|
| WF-001 | Splash | Consumption | Light | "Launch app quickly" | Wait | System |
| WF-002 | Onboarding | Discovery | Light | "Learn what this app does" | Complete onboarding | UC-XXX |
| WF-XXX | [name] | [archetype] | [density] | "..." | [action] | UC-XXX, UC-XXX |

**Rules:**
- Archetype = one of: Discovery / Action / Consumption / Management / Social.
- Density = Dense (6+ zones) / Medium (3-5) / Light (1-2).
- Primary Action = ONE main thing the user must do (becomes CTA in wireframe).
- Key UCs = which UCs from domain files are served by this screen.

---

## §4 Use Case Priorities (consolidated)

### §4.1 Must-Have (MVP)

| ID | UC Name | Priority | Complexity | Effort | Primary Screen | Domain File |
|----|---------|----------|------------|--------|----------------|-------------|
| UC-XXX | [name] | High | Medium | X days | WF-XXX | use-cases/0N-[slug].md |

### §4.2 Should-Have (Post-MVP)

| ID | UC Name | Priority | Complexity | Effort | Primary Screen | Domain File |
|----|---------|----------|------------|--------|----------------|-------------|

### §4.3 Nice-to-Have (Future)

| ID | UC Name | Priority | Complexity | Effort | Primary Screen | Domain File |
|----|---------|----------|------------|--------|----------------|-------------|

---

**File Version**: 1.0
**Last Updated**: 2026
**Maintainer**: `project-docs-uc` orchestrator + each domain PM