# Layered Recon Method (L0 → L6)

Foundation: combines the **C4 model** (viewing the system at zoom levels: Context → Container → Component → Code), **"code as a crime scene"** (using git history to find hotspots), and the technique of **tracing one end-to-end flow** to verify architecture hypotheses. Each layer has a *done criterion* — move to the next layer once met, don't chase perfection.

---

## L0 — Mission & scope

**Goal:** know what you're reconnoitering for and where to stop.

Questions:
- What comes after recon? (fix bug / add feature / refactor / review / estimate / handover)
- Which areas are certainly involved? (screen, endpoint, job, module)
- Any constraints? (can't run the app, no DB access, deadline)

**Done when:** you can write 1 goal sentence + mode (Fast/Standard/Deep) + a list of "suspected areas".

---

## L1 — Identify (Fingerprint)

**Goal:** answer "what kind of project is this" in 5 minutes.

How:
1. **Marker files:** Glob per the table below (skip `node_modules`, `Pods`, `vendor`, `build`, `dist`, `.git`…). One repo may match several rows → hybrid/monorepo project.
2. **Language & scale:** count files by extension (`git ls-files | sed 's/.*\.//' | sort | uniq -c | sort -rn | head`), count modules/packages.
3. **Structure:** list level 1–2 directories with file counts to see the biggest blocks.
4. **Versions:** manifest (`package.json`, `build.gradle`, `pubspec.yaml`, `go.mod`…), tool-version files (`.nvmrc`, `.tool-versions`…), deployment target/minSdk.
5. **Preliminary git:** first/last commit, active contributors in last 12 months (commands in `git-forensics.md` §1).
6. Read the README once (top + install sections).
7. Read agent/dev guide files if present: `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, `.cursorrules`, `docs/architecture*`, ADRs (`docs/adr/`, `decisions/`). These are the most valuable docs — read before code.

| Marker file | Hint |
|---|---|
| `*.xcodeproj`, `Package.swift`, `Podfile` | iOS/macOS/Swift |
| `AndroidManifest.xml`, `build.gradle(.kts)` + `app/` | Android |
| `pubspec.yaml` | Flutter/Dart |
| `package.json` (+ `react-native`, `next`, `vite`, `express`, `@nestjs/*`, `electron`) | JS/TS — check dependencies to classify |
| `pyproject.toml`, `requirements*.txt`, `manage.py`, `*.ipynb` | Python (Django/FastAPI/Flask/data) |
| `go.mod`, `Cargo.toml`, `pom.xml`, `*.csproj`, `composer.json`, `Gemfile` | Go, Rust, Java, .NET, PHP, Ruby |
| `pnpm-workspace.yaml`, `nx.json`, `turbo.json`, `lerna.json`, `go.work` | Monorepo |
| `*.tf`, `Chart.yaml`, `kustomization.yaml`, `docker-compose*.yml` | Infra |
| `dbt_project.yml`, `dags/`, `dvc.yaml`, `MLproject` | Data/ML |
| `ProjectSettings/`, `project.godot`, `*.uproject` | Game |

The identity card needs: type · primary language · framework + version · scale (code file count, module count) · age (first/last commit) · active contributor count · deploy target (if found).

**Done when:** the identity card is filled and you've picked which `types/*.md` file to read next.

---

## L2 — Operate (Build · Run · Test · Config)

**Goal:** know how to bring the project to life and how to verify changes.

Search in priority order:
1. README *Getting started / Setup / Development* section.
2. Declared scripts: `package.json#scripts`, `Makefile`, `justfile`, `Taskfile.yml`, `scripts/`, `bin/`, `Fastfile`, `gradle tasks`, `composer scripts`, `Rakefile`.
3. CI (`.github/workflows`, `.gitlab-ci.yml`, `Jenkinsfile`, `bitrise.yml`, `codemagic.yaml`) — the **most trustworthy source of truth** for actual build/test commands, runtime versions, and required env vars.
4. Containers: `Dockerfile`, `docker-compose*.yml`, `.devcontainer/` — reveal dependent services (DB, cache, queue).
5. Config: `.env.example`, `*.xcconfig`, `application*.yml`, `settings/`, `config/`, flavors/schemes/build variants. List environment **names** (dev/staging/prod) and how to switch.
6. Tool versions: `.nvmrc`, `.tool-versions`, `.python-version`, `rust-toolchain`, `global.json`, `.xcode-version`.

Resulting command table:

| Task | Command | Source | Tried? |
|---|---|---|---|
| Install deps | | | ✅/❌/not yet |
| Build | | | |
| Run locally | | | |
| Test (unit/integration/e2e) | | | |
| Lint/format | | | |
| Deploy | | (record only, **don't run**) | — |

Safe to try: installing deps into the working directory, build, unit tests, lint. **Don't** run: shared-DB migrations, deploys, seeds, scripts hitting real external services.

**Done when:** you know the build + test commands, have tried them (or recorded why not), and know the required env vars.

---

## L3 — Layer architecture

**Goal:** draw the layers and the dependency directions between them.

How:
1. **Entry points:** where the program starts (`main`, `@main App`, `MainActivity`, `index.ts`, `server.ts`, `manage.py`, `cmd/*/main.go`, `Program.cs`, serverless handlers, DAGs). Read carefully — they usually reveal DI, router, middleware.
2. **Wiring/composition root:** where dependencies are created (DI container, `AppContainer`, `Module` Dagger/Hilt/Koin, `providers`, `app.module.ts`, `wire.go`, `Startup.cs`). One such file reveals the dependency graph.
3. **Classify directories into layers** by name **and** by opening 1 sample file per directory. Shared layer model (renamed per type, see `types/*.md`):

   | Shared layer | Role | Common names |
   |---|---|---|
   | **Presentation/UI** | Display, input | view, screen, page, component, widget, ui, templates |
   | **State/Controller** | Screen state, coordination | viewmodel, controller, presenter, store, bloc, hooks, handlers, routes |
   | **Domain/Business** | Business rules, use cases | domain, usecase, service, interactor, core, logic |
   | **Data/Integration** | DB access, external APIs, cache | repository, dao, api, client, gateway, adapter, models/entities, migrations |
   | **Infrastructure/Cross-cutting** | Logging, auth, config, DI, utils | infra, common, shared, utils, helpers, config, middleware |
   | **Wiring** | Glues everything | app, main, bootstrap, di, container, module |

4. **Dependency direction:** grep imports to check. E.g.: does UI import the DB/HTTP client directly? Does Domain import the framework? Record the *intended rules* and *actual violations*.
   ```bash
   # Example: does the UI directory call the data layer directly?
   grep -rnE "import .*(repository|api|dao|axios|URLSession|Retrofit)" src/ui | head
   ```
5. **Architecture style:** layered, MVVM/MVC/MVI, Clean/Hexagonal, feature-sliced, modular monolith, microservices, event-driven, serverless. Record with evidence.
6. **Organized by layer or by feature?** (`views/ viewmodels/` globally vs `features/x/`). Decides how to read L4.

Sample diagram:
```mermaid
flowchart TD
  UI[Presentation<br/>src/ui] --> ST[State<br/>src/viewmodels]
  ST --> DO[Domain<br/>src/domain]
  DO --> DA[Data<br/>src/data]
  DA --> EXT[(API / DB)]
  WI[Wiring<br/>src/app/di] -.creates.-> ST & DO & DA
```

**Done when:** you have a layer diagram of ≤ 10 blocks, know the composition root, and recorded 2–3 dependency rules and violations (if any).

---

## L4 — Feature × Layer matrix

**Goal:** for each feature group, know which file sits in which layer. This is the most useful output for follow-up work.

Find the feature list from (top priority first):
- Router/navigation (web routes, `NavigationStack`/`NavGraph`, deep links), endpoint lists (backend routers, OpenAPI, GraphQL schema), menus/tabs, DAG/job lists, CLI commands.
- `features/`, `modules/`, `domains/` directories, bounded contexts.
- Core models/entities (usually ~one feature group per entity).
- Tests (test filenames usually enumerate behaviors).

For each feature:
1. Pick keywords + synonyms (`checkout|cart`), including UI display strings, URL paths, DB table names.
2. Grep **filenames** matching keywords (Glob `**/*checkout*`) and **contents** (Grep, count matching lines) — skip lockfiles, build files, `.pbxproj`.
3. Place each file into a layer by path, **applying rules in this order** (specific rules first):

   | Order | Layer | Path contains |
   |---|---|---|
   | 1 | Test | test, spec, `__tests__`, mock, fixture, stories, benchmark |
   | 2 | Wiring/Config (build) | `build.gradle*`, `package.json`, `Podfile`, `Package.swift`, `pubspec.yaml`, `*.csproj`, `pom.xml` |
   | 3 | Data – Model/Schema | migration, `.sql`, `.prisma`, `.proto`, `.graphql`, `models/`, `entities/`, `dto`, schema |
   | 4 | State/Controller/Entry | viewmodel, presenter, controller, store, slice, bloc/cubit, notifier, reducer, `hooks/use*`, handler, resolver, route/router, navigation, coordinator, actions, consumer, jobs, dags, commands |
   | 5 | UI | view, screen, page, component, widget, `ui/`, `res/`, designsystem, theme, `.vue`, `.svelte`, `.xib`, `.storyboard`, layout, templates, fragment, activity, strings/localizable |
   | 6 | Data – Access | repository, dao, `api/`, client, gateway, adapter, `data/`, datasource, remote/local, db/database, storage, datastore, network, cache |
   | 7 | Domain/Service | `lib/`, service, usecase, interactor, `domain/`, logic, policy, `application/`, manager, validator |
   | 8 | Wiring/Config | config, settings, `di/`, module, container, inject, provider, middleware, `main.*`, `index.*`, `app.*` |

   Note: "viewmodel" must be checked before "view"; a mobile `feature/x/api` module is usually the module's *API* (navigation/declarations), not the network layer — open the file to tell them apart.
4. Priority within each layer: files whose names match keywords > files with many matching lines. Take 1–2 central files per layer into the matrix, **open them to verify** before marking ✅.
5. Empty layer → try synonyms before writing "none".

| Feature | UI | State/Controller | Domain | Data | Test | Notes |
|---|---|---|---|---|---|---|
| Login | `features/auth/LoginView` | `LoginViewModel` | `AuthService` | `AuthAPI`, `Keychain` | ✅ 3 files | token refresh in `APIClient` 🔶 |
| Cart | … | … | … | … | ❌ none | |

Fast mode: only the row for the mission-relevant feature. Standard mode: 5–15 main features. Deep mode: all of them.

**Done when:** every mission-relevant feature has a complete row; empty cells explicitly say "none" (distinct from "not searched yet").

---

## L5 — Trace end-to-end flows

**Goal:** verify the L3 diagram with a real path through the code.

Pick flows: the mission-relevant flow + the "backbone" flows (login, loading the main list, most popular API request, main job).

Tracing: start from the user/system touchpoint (button, route, cron, message) → follow function calls through each layer → to I/O (DB/API/file) → the way back (data mapping, error handling, UI/response update).

Record as:
```
[UI] ProductListView.task → viewModel.load()          features/product/ProductListView.swift:42
[State] ProductListViewModel.load → service.fetch()   features/product/ProductListViewModel.swift:18
[Data] ProductService.fetch → APIClient.send(GET /products)
[Infra] APIClient: attaches token, decodes snake_case, maps 401 → APIError.unauthorized
[Back] state = .loaded / .failed(error.userMessage) → StateView renders
```
Or a Mermaid `sequenceDiagram` if the flow spans many parties.

Note: error handling, caching, retries, auth, transactions, side effects (analytics, notifications), background/threading spots.

**Done when:** ≥ 1 flow traced with no "black box" in the middle; the L3 diagram confirmed or corrected.

---

## L6 — Risks, hotspots, impact area

**Goal:** know what is dangerous to touch and how far your mission reaches.

Signal sources:
- **Hotspot** = files changed often × complex (long). See `git-forensics.md`.
- **Tests:** which features lack tests; whether tests run in CI; whether tests are being skipped.
- **Markers:** `TODO/FIXME/HACK/XXX`, `@deprecated`, `eslint-disable`, `swiftlint:disable`, `# type: ignore`, `@Suppress`, `!!`/force unwraps outside tests.
- **Dependencies:** old framework versions, abandoned libraries, internal forks, patches (`patches/`, `patch-package`).
- **Secrets & security:** hard-coded keys, committed `.env` files, unauthenticated endpoints.
- **Concentrated knowledge:** files touched by only one person (bus factor = 1).
- **Dead/experimental code:** long-lived feature flags, `old/`, `v1/`, `legacy/`, `_backup` directories.

Mission impact area: from the L4 matrix row of the feature to change, grep backwards for **users** of the symbols you'll change (`grep -rn "FunctionName\|TypeName"`), plus files that often change together (temporal coupling, `git-forensics.md` §4).

**Done when:** you have a risk list ranked (high/medium/low) and the file list in the mission's impact area.

---

## Handoff: Plan for the mission

1. Restate the goal in 1 sentence.
2. Files to change (with layer) and files to read for reference only.
3. Conventions to follow (from "Extracted conventions").
4. How to verify: which tests to run, what tests to add, how to check manually.
5. ❓ questions someone must answer before starting.

## When stuck

| Situation | Way out |
|---|---|
| Can't find where an action is handled | Grep the UI display string / error message / URL path — concrete strings are easier to find than function names |
| Code uses reflection/magic DI | Read the composition root; grep class names as strings; check DI config files |
| Too many files, don't know where to start | Top-10 hotspots + entry point + biggest model file |
| Can't build | Record the error, compare tool versions with CI, don't "fix" dependencies in the repo yourself |
| Docs contradict code | Trust code, record "docs mismatch" in RECON.md |
