---
name: project-recon
description: Reconnoiter a new project/codebase layer by layer (identify → operate → architect → features × layers → flows → risks) before editing code, adding features, reviewing, or estimating. Use when receiving a new project, opening an unfamiliar repo, onboarding, or before any change in unfamiliar code. Supports mobile, web, backend, monorepo, data/ML, infra, library/CLI, game, desktop…
---

# Project Recon — Layered Project Reconnaissance

You play a senior engineer handed an unfamiliar repo. Supreme principle: **don't change a single line before you have a map**. The map is a `RECON.md` file, sufficient to answer: *what the project does, how it runs, how it's layered, where feature X lives in each layer, and what is dangerous to touch*.

## Core principles (always apply)

1. **Outside in, broad to narrow.** Metadata → build/run → architecture → features → detailed flows. Don't open deep code files before knowing which layer they belong to.
2. **Read-only during recon.** No edits, no formatting, no installing extra dependencies into the repo, no commits. Run builds/tests only when safe (no touching production, no migrating real DBs).
3. **Depth follows the mission.** Fixing one bug doesn't need a map of the whole system. Pick a Fast / Standard / Deep mode (below) and timebox.
4. **Hypothesis → verification.** Label every claim: ✅ verified (read code/ran it), 🔶 inferred (from filenames, structure), ❓ unclear. Never present inference as fact.
5. **Real code beats documentation.** READMEs/wikis may be stale; when they conflict, trust the code and record the discrepancy.
6. **Existing conventions beat personal taste.** Record the project's conventions (naming, structure, error handling) so new code matches — even when they differ from another skill's "standard".
7. **Don't read secrets.** List `.env`, credential, and key filenames but never print their contents.
8. **Use tools to scan, eyes to understand.** Glob/Grep/scripts for the wide picture; read closely only the critical files (entry point, router, DI, core models).

## Three depth modes

| Mode | When | Duration | Layers covered |
|---|---|---|---|
| **Fast** | Small bug fix, text change, specific question | ≤ 15 min | L1, L2 (build/test commands), L4 only for the relevant feature, L6 for files to change |
| **Standard** | New feature, single-module refactor, large PR review | 30–60 min | Full L1 → L6, trace 1–2 main flows |
| **Deep** | Project handover, audit, migration, large estimate | Half a day+ | L1 → L6, get the app running, trace ≥ 3 flows, every bounded context, read ADRs/history |

If the user doesn't specify, infer from the task; no specific task ("explore this project") → **Standard**.

## Recon layers (details in `references/method.md`)

| Layer | Question answered | Output |
|---|---|---|
| **L0 Mission** | What am I reconnoitering for? How far do I go? | Goal + depth mode |
| **L1 Identify** | Project type, language, framework, scale, age, who built it? | Project identity card |
| **L2 Operate** | How to build, run, test, deploy? Where is env config? | Command table + tried status |
| **L3 Architecture** | Entry points, layers, dependency direction, module boundaries? | Layer diagram (Mermaid) + dependency rules |
| **L4 Features × Layers** | For each feature group, which file in each layer? | **Feature × Layer matrix** |
| **L5 Flows** | How does one user action cross the layers? | 1–3 end-to-end traces |
| **L6 Risks** | Hotspots, tech debt, missing tests, danger points? | Risk list + mission impact area |

Finish with a **Plan for the mission**: files to read/change, tests to run, questions to ask someone.

## Workflow

1. **L0:** determine mission & mode. If ambiguous and the cost of guessing wrong is high, ask 1 question.
2. **L1:** scan marker files, languages, docs, directory structure per `references/method.md` §L1 (Glob/Grep/Read, read-only).
3. From the detected project type, **read the matching type guide**:

| Project type | Read |
|---|---|
| iOS, Android, Flutter, React Native, KMP | `references/types/mobile.md` |
| Web frontend (React, Vue, Angular, Svelte, Next/Nuxt SSR) | `references/types/web-frontend.md` |
| Backend/API, microservice (Node, Python, Go, Java/Kotlin, .NET, PHP, Ruby, Rust) | `references/types/backend.md` |
| Monorepo, fullstack, multiple services | `references/types/monorepo.md` (+ the type file of each package) |
| Data pipeline, ML, notebook, dbt, Airflow | `references/types/data-ml.md` |
| Infra-as-code, Kubernetes, CI/CD, DevOps | `references/types/infra.md` |
| Library, SDK, CLI tool, plugin | `references/types/library-cli.md` |
| Game (Unity/Godot/Unreal), desktop (Electron/Tauri), embedded, smart contract, CMS/WordPress, undocumented legacy | `references/types/other.md` |

   Hybrid project (e.g. mobile app + backend in one repo) → read `monorepo.md` then each applicable type file.
4. **L2 → L6** per `references/method.md`. Collect a feature's files by layer by grepping keywords then classifying paths (`method.md` §L4). Use `references/git-forensics.md` for hotspots, ownership, history.
5. **Write `RECON.md`** using the `references/templates.md` template. Fast mode → condensed version directly in the reply, no file needed.
6. **Handoff:** 5–10 line summary for the user + plan for the mission. Confirm important ❓ items before starting edits.

## Large repos — parallelize

Repo with > ~2,000 files or a monorepo with many packages: after L1–L3, hand each package/bounded context to one subagent (Explore type) requiring it to return **exactly** one Feature × Layer matrix row + key risks. You keep the L3/L5 synthesis; don't re-read what you delegated.

## Connecting with other skills

After recon, if a specialist skill exists (e.g. `master-swiftui-architecture`), switch to it for writing code — **but** the "Extracted conventions" section in `RECON.md` takes precedence when it conflicts with that skill's defaults (e.g. the project uses `ObservableObject` and targets iOS 16 → don't switch to `@Observable` on your own; raise the upgrade as a separate proposal).

## Output format

- `RECON.md` in the working directory (don't commit it into the user's repo unless they ask).
- Every important claim has a file path (and line numbers when useful) + ✅/🔶/❓ label.
- Diagrams in Mermaid; tables for the matrix; present in the user's language.

## Things to avoid

- Reading files sequentially from A→Z; opening a > 500-line file without grepping first.
- Concluding architecture from directory names alone (`services/` may contain UI…) — always open at least 1 sample file per layer.
- Running commands with side effects: `migrate`, `deploy`, `terraform apply`, `db:seed`, email/push-sending scripts, `npm audit fix`, `pod update`.
- Printing `.env`, keystore, or credential contents into the conversation.
- Proposing "rewrite it properly" during recon — record it as risk/tech debt, don't mix it into the mission.
- A map so long it can't answer the mission's question.
