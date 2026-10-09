# [Project Name] — Product Overview

> **Standalone companion to `PRD.md`.** Produced in Step 1 for `size = medium|large` (skipped when `small` after user confirmation). Holds vision, architecture direction, tech stack, and execution notes — split out of PRD so PRD stays requirements-focused.
> Downstream readers: FR (Step 6, NFR derivation), Roadmap (Step 8, phase grouping).

---

## §1. Vision Summary

### Vision Statement
[One sentence: what this app will become — must match PRD §4]

### Goals (pointer)
[Full Goals & KPIs table lives in PRD §4. List here only the 2–3 goals that drive architecture/sequencing decisions.]

- [Goal 1 + why it constrains the build]
- [Goal 2 + why it constrains the build]

### Success Criteria (pointer)
[Measurable success criteria live in PRD §1 Executive Summary. Repeat here only the criteria with technical implications (e.g., launch-time, offline, scale).]

---

## §2. Architecture Direction

### Key Architectural Decisions

| # | Decision | Rationale (Why X? Because Y.) | Trade-off |
|---|----------|-------------------------------|-----------|
| 1 | [Architecture choice, e.g., MVVM + Clean] | [Why this fits the product] | [What is sacrificed] |
| 2 | [State management, e.g., @Observable] | [Why] | [Trade-off] |
| 3 | [Modularity / offline-first / cloud-first] | [Why] | [Trade-off] |

### Tech Stack

- **Platform**: [iOS minimum version, devices, orientation — detail in PRD §7.1]
- **UI Framework**: [SwiftUI — detail in PRD §7.2]
- **Architecture Pattern**: [MVVM — see decisions above]
- **Backend**: [Firebase/Supabase/Custom API — detail in PRD §7.3]
- **Authentication / Database / Storage**: [choices — detail in PRD §7.3]
- **AI & ML** (if applicable): [model + integration summary — detail in PRD §7.4]
- **Third-Party Integrations**: [list — detail in PRD §7.5]

> Rule: this section is a SUMMARY. Full specifications stay in PRD §7. If a row here contradicts PRD §7, PRD §7 wins — fix this file, never the reverse.

---

## §3. Execution Notes

### Phasing Assumptions
[Which PRD §5 scope lands in which roadmap phase and why — 3–5 bullets. Full timeline in PRD §13.]

### Technical Risks (pointer)
[Full risk table lives in PRD §11. Repeat here only risks that change the build order.]

### Open Assumptions
- [Assumption 1 + who resolves it + by when]
- [Assumption 2 + who resolves it + by when]

---

## §4. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

- [ ] **[REQUIRED]** §1 Vision Statement matches PRD §4 verbatim in meaning (no drift) (§4)
- [ ] **[REQUIRED]** §2 has ≥ 3 architectural decisions, each with rationale + trade-off (§4)
- [ ] **[REQUIRED]** §2 Tech Stack rows all point to PRD §7 detail (no orphan claims) (§4)
- [ ] **[REQUIRED]** No contradiction with PRD §7 (PRD wins on conflict) (§4)
- [ ] **[REQUIRED]** §3 lists phasing assumptions + open assumptions with owners (§4)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere (§4)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** Functional Requirements (Step 6) will use §2 decisions to derive NFRs (§4)
- [ ] **[REQUIRED]** Roadmap (Step 8) will use §3 phasing assumptions for phase grouping (§4)
