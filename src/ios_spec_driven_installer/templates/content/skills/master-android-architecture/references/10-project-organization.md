# 10 — Project Organization, Work Division, and Team Operations

## Table of contents
1. Android lead's role
2. Phase 0 — Discovery
3. Phase 1 — Walking skeleton
4. Phase 2 — Feature development
5. Breaking down work (with example)
6. Estimation
7. Staffing by team size
8. Working rhythm & Git
9. Working with backend, design, QA, PM
10. Risk management
11. Onboarding
12. Working solo
13. Document templates

---

## 1. Android lead's role
- Keep the architectural vision; write and review the foundation.
- Unblock the team faster than writing the code yourself.
- Turn vague requirements into clear tasks.
- Balance delivery speed against technical debt; explain trade-offs to the PM in business terms ("if we skip X, risk Y, and the cost to fix it later is Z").
- Record decisions so the team does not depend on the lead's memory.

## 2. Phase 0 — Discovery (1-2 weeks)
Mandatory questions to answer:
| Question | Affects |
|---|---|
| Who are the users, what devices do they use, what is their network like? | minSdk, offline support, performance |
| 3-7 main flows of the MVP? | Scope, modules |
| Is there iOS? Web? | KMP, API design |
| Is data created/edited offline by users? | Offline-first, conflicts |
| Payments? How does sign-in work? | Billing, Credential Manager, security |
| Data sensitivity level? | Security (09) |
| MVP deadline, budget, team size? | Level of modularization, process |
| How is success measured? | Analytics integration |

Outputs: user stories with acceptance criteria; non-functional requirements with numbers (cold start < Xs, crash-free > 99.5%); architecture diagram; module list; API contract (OpenAPI) agreed with the backend; the first ADR; risk list.

minSdk: choose based on the device distribution of the target market (Android Studio / Play Console data). minSdk 24-26 usually covers the vast majority; markets with many low-cost devices require performance measurement on weak devices.

## 3. Phase 1 — Walking skeleton (1-2 weeks)
Goal: every pipeline runs before any real feature exists.
- [ ] Repo, `.gitignore`, README, CLAUDE.md.
- [ ] Foundation modules + convention plugins + version catalog.
- [ ] CI: build, unit tests, lint, detekt on every PR.
- [ ] Build variants dev/staging/prod.
- [ ] Minimal design system (theme, 5 basic components, dark mode).
- [ ] Navigation skeleton + 1 screen that goes through every layer (Compose → ViewModel → Repository → Room + API/mock).
- [ ] DI, logging, crash reporting, analytics wrapper.
- [ ] Upload the first internal testing build (verify app signing and Play App Signing).

The first screen is **the template for the whole team** — review it most carefully, write full tests for it, and document the conventions.

## 4. Phase 2 — Feature development
Each feature goes through: clarify requirements → small design (if complex: one page describing state, API, and edge cases) → tasks → code + tests → review → QA → behind a feature flag → gradual enablement.

Definition of Done:
- [ ] Meets the acceptance criteria.
- [ ] CI is green and the review is approved.
- [ ] Unit tests for new ViewModel/Repository/logic.
- [ ] Loading, empty, error, and offline states are handled.
- [ ] Checked for rotation, process death (forms), large font, dark mode, large screens.
- [ ] Strings in resources; contentDescription complete.
- [ ] Analytics event (if in the spec).
- [ ] Behind a feature flag if not yet released.

## 5. Breaking down work
Principle: **vertical slices** (one user-visible behavior that passes through every layer), 0.5-2 days each, and demoable.

Example: "Book an appointment" (epic)
| # | Task | Estimate |
|---|---|---|
| 1 | Service list: show from API, Room cache, loading/error/empty | 1.5d |
| 2 | Pick date and time: calendar + free slots (fake data) | 1.5d |
| 3 | Connect real free-slot API + handle fully booked | 1d |
| 4 | Booking confirmation: send to API, prevent double-tap, idempotency key | 1d |
| 5 | Success screen + add to system calendar | 0.5d |
| 6 | List of booked appointments (offline-first) | 1.5d |
| 7 | Cancel appointment: optimistic update + sync + undo on error | 1d |
| 8 | Appointment reminder notifications (WorkManager/FCM) | 1d |
| 9 | Large screen: list-detail layout for the appointments list | 1d |

Wrong: splitting by layer ("do all the UI", "do all the API") → cannot be demoed, late integration, risk piles up at the end.

When the backend is not ready yet: use a fake data source built against the API contract → no blocking; keep the "connect real API" task separate.

## 6. Estimation
- Estimate in ranges (2-4 days) or relative story points; avoid promising a single number.
- Add time for review, testing, and fixes after QA (~30-50% of coding time).
- Unclear work → a time-boxed spike (0.5-1 day) before estimating.
- Track actual velocity over 2-3 sprints before forecasting.
- High-risk factors: new third-party SDKs, payments, camera/media, offline sync, background work.

## 7. Staffing by team size
**1 person**: do everything; prioritize a good foundation from the start.
**2-3 people**: the lead keeps the core + architecture + review; each person owns a feature.
**4-8 people**: lead + 1 senior who keeps the core/design system/build; the rest work by feature; one person rotates release duty.
**Multiple teams**:
- Platform team: build, CI, design system, core, tooling, performance.
- Feature teams organized by business flow (ordering, payments, accounts), each owning a group of modules and its metrics.
- CODEOWNERS requires review from the owning team.
- A weekly Android guild/chapter to align conventions.

Pair newcomers with experienced members for their first 2-3 tasks; the first task should be small but touch every layer.

## 8. Working rhythm & Git
- Sprints of 1-2 weeks: planning, short dailies (blockers are the focus), demos on real devices, retros with concrete actions.
- **Trunk-based**: short branches (< 2 days), small PRs (< 400 changed lines), frequent merges, unfinished features behind feature flags.
- Commit using Conventional Commits (`feat(booking): ...`) so the changelog can be generated automatically.
- PR: describe what and why; add screenshots or video for UI changes and how to test; self-review before submitting.
- Review within one working day; reviewers focus on correctness, risks, and maintainability; style is left to tools.
- 15-20% of capacity for technical debt, upgrades, and tooling.
- Fixed schedule: raise the target SDK in June-July; upgrade libraries quarterly.

## 9. Working with other parties
- **Backend**: API contract first; mock server generated from OpenAPI; agree on pagination, error codes, date/time formats, API versioning, and a mechanism to force app updates (minimum supported version).
- **Design**: agree on design tokens and components before drawing screens; require loading/empty/error/large-screen/dark states in the designs.
- **QA**: test plan derived from acceptance criteria; daily internal builds; device matrix (weak devices, large screens, oldest and newest Android versions).
- **PM**: report risks early; offer options with trade-offs instead of only "cannot be done".

## 10. Common risks & prevention
| Risk | Prevention |
|---|---|
| Backend is late | Fake data source built against the contract |
| Third-party SDK does not work as advertised | Early spike, wrap it behind an interface |
| Target SDK deadline | Fixed June-July schedule |
| One person holds all the critical parts | Cross-review, documentation, rotation |
| Late integration | Vertical slices, trunk-based |
| Rejected by Play | Compliance checklist (11) before each major release |

## 11. Onboarding
- Day 1: the build runs in < 1 hour thanks to the README + CLAUDE.md.
- Week 1: read the ADRs and architecture, complete one small task that touches every layer, with a mentor.
- Living documentation lives in the repo (`docs/`), not scattered around.

## 12. Working solo
Keep the structure, trim the ceremony:
- ADR → a 5-line note in `docs/decisions/`.
- Sprint → a weekly plan + one Kanban board.
- CI from day one (GitHub Actions).
- Few modules; push internal builds early and have 5-10 real users try them.

## 13. Templates
See `assets/checklists/adr-template.md` and `assets/checklists/pr-template.md`.
