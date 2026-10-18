# Output templates

## 1. RECON.md (Standard/Deep mode)

Labels: ✅ verified · 🔶 inferred · ❓ unclear. Every important claim includes a file path.

````markdown
# RECON — <Project name>
> Date: YYYY-MM-DD · Mode: Standard · Commit: <short hash> · Recon by: Claude

## 0. Mission
- Goal: <1 sentence>
- Suspected scope: <screens/endpoints/modules>
- Constraints: <can't run app, no DB…>

## 1. Identity
| Item | Value |
|---|---|
| Type | Mobile iOS (SwiftUI) ✅ |
| Language / framework | Swift 5.10, SwiftUI, Combine ✅ |
| Target / runtime | iOS 16 ✅ (`project.pbxproj`) |
| Scale | ~420 Swift files, 3 SPM modules |
| Age / activity | 2021-03 → 2026-10, 6 active contributors in 12 months |
| Deploy | Fastlane → TestFlight 🔶 |
| Available docs | README (setup section stale), docs/adr/ (4 ADRs) |

## 2. Operate
| Task | Command | Source | Tried |
|---|---|---|---|
| Install | `bundle install && pod install` | README | ✅ |
| Build | `xcodebuild -scheme App-Dev build` | CI | ✅ |
| Test | `xcodebuild test -scheme App-Dev` | CI | ✅ 212 pass, 3 skip |
| Lint | `swiftlint` | `.swiftlint.yml` | ✅ |
| Deploy | `fastlane beta` | Fastfile | — (don't run) |

Environments: Dev / Staging / Prod via `Config/*.xcconfig`; required vars: `API_BASE_URL`, `SENTRY_DSN`.

## 3. Architecture
Type: MVVM + Coordinator, organized by feature ✅. Composition root: `App/DependencyContainer.swift` ✅

```mermaid
flowchart TD
  V[Views] --> VM[ViewModels]
  VM --> S[Services]
  S --> R[Repositories]
  R --> API[(REST)] & DB[(CoreData)]
  C[Coordinators] --> V
  DI[DependencyContainer] -.-> VM & S & R
```

Dependency rules (intended → actual):
- Views must not call Services directly → violation in `ProfileView.swift:88` 🔶
- …

## 4. Feature × Layer matrix
| Feature | UI | State | Domain | Data | Test | Notes |
|---|---|---|---|---|---|---|
| | | | | | | |

## 5. Main flows
### 5.1 <Flow name>
```
[UI] …            path:line
[State] …
[Data] …
```

## 6. Risks & hotspots
| # | Risk | Level | Evidence |
|---|---|---|---|
| 1 | `CartViewModel` 1,200 lines, changed 48 times/12 months | High | git hotspot |

## 7. Extracted conventions (new code must follow)
- Naming: …
- Error handling: …
- State/async: …
- Tests: …
- New file structure: …

## 8. Open questions ❓
1. …

## 9. Plan for the mission
- Change: …
- Read for reference: …
- Verify: …
- Impact area: …
````

## 2. Condensed version (Fast mode — reply directly in conversation)

```markdown
**Project:** <type · stack · target>  **Build/Test:** `…` / `…`
**Relevant feature:** UI `…` → State `…` → Data `…` (tests: `…`)
**Conventions to follow:** …
**Risks:** …
**Plan:** change `…`, run `…`. **Need to ask:** …
```

## 3. Delegating to a subagent (large repo)

```text
Reconnoiter package `<path>` of project <name> (<stack>), READ-ONLY.
Return exactly the following format, nothing more:
1. Package role (1 sentence).
2. Entry/public API (≤5 items, with paths).
3. Matrix rows: | Feature | UI | State | Domain | Data | Test | (max 8 rows)
4. What this package depends on / is depended on by (per imports).
5. Top 3 risks, each with path:line evidence.
Mark ✅ for what you verified by reading code, 🔶 for inference.
```
