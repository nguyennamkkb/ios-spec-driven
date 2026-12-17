<!-- ios-spec-driven:start -->
# CLAUDE.md

Behavioral guidelines to reduce common LLM coding mistakes. Merge with project-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

---

**These guidelines are working if:** fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.

## Building from the spec

- **Never invent.** Every colour, size, spacing, radius, string and behaviour has a source in Figma or `spec/`. Missing → read more of both; still missing → record a change request (`spec/00-change-requests.md`) or ask.
- **Figma vs spec** (spec conventions 13.2): appearance (colour, type, layout, drawn states) follows Figma; behaviour (flows, edge cases, errors, haptics, Reduce Motion, accessibility) follows the spec. Every disagreement is recorded as a change request; the user accepts or rejects it.
- **Copy** is quoted verbatim from the screen's `## Copy`; its `area.screen.element` keys are the localization keys.
- **Tokens and images come from Figma**, never from screenshots: tokens from its variables and styles (`get_design_system`) into the project's token files; images with `export_assets` as PNG 1x/2x/3x into the asset catalogue under the names of `spec/04-screens/_assets.md`. Check that no export is empty — a hidden instance exports blank, so export its main component. Never hard-code a value a token covers; add a token only when a matching Figma variable exists.
- **No comments in code** — no `//`, `///`, `/* */` or `// MARK:` in new or edited Swift. The only exception is a `/q-plan` skeleton's step comments, deleted with `fatalError("TODO q-plan")` when the body is filled.
- **Plans:** implement `/q-plan` plans one slice at a time; a slice starts only when the previous one meets its Done criteria. With subagents: the lead writes a compiling skeleton and owns the shared files, the spec and the change requests; one agent takes models, services, ViewModels and tests (plus a DEBUG `preview(...)` factory per ViewModel), one takes views, components, Figma assets and previews; no two agents edit the same file; the lead reviews the whole diff against Figma and the spec before committing.
- **Build and test** only with the `xcodebuild-runner` skill. Routine verification is the build plus unit tests; UI tests run only for the screens a change touched (map in Project facts), the whole UI bundle only after a large plan or on request.
- **Xcode project:** never add a target by hand-editing `project.pbxproj`; the user creates targets in Xcode. Do not run the app on a simulator unless asked.
- **Git:** stage only your own paths; leave another session's uncommitted files alone.

## Toolkit Skills (invoke by name)

- Invoke the `mobile-spec` skill to start, resume or check the mobile spec (iOS or Android) — it routes to the right step. The spec is written by the `mobile-*` skills, one per step, in this order: `mobile-prd` → `mobile-design-direction` → `mobile-wireframe` → `mobile-screens` → `mobile-flow` → `mobile-logic` → `mobile-roadmap`. `mobile-prd` first offers optional market research (`spec/00-market.md`), then writes the PRD with the phone as the base target plus optional wearable, widget and app-extension targets, and the platforms (`ios`, `android`) it is built for. `mobile-design-direction` reads the product's Figma file — or, when nothing of the product is drawn yet, a read-only reference file whose style it inherits — through the figma-agent MCP (it stops only without a file), and turns it into foundations, components and the three proof screens it draws itself; `mobile-wireframe` writes one semantic document per screen; `mobile-screens` draws every screen and state in that file and syncs the node ids back into those documents. Screens and wireframes follow splash → a 7–13 screen onboarding designed with `mobile-onboarding` → home → inner screens, and every image is art-directed with `mobile-app-imagery` (surface, concept, composition, checks) and prompted with `asset-generator`. Each step writes into `spec/` in English and refuses to run until the previous step is `approved`. `mobile-trace` checks IDs and traceability throughout, and its `trace.py ready` command answers the one question that matters before code: does this spec cover every feature, state, action, edge, requirement and data entity, with every logic group mapped in mermaid (`## Logic diagram`, an ID on every box) and every file approved. `NOT READY` lists what is missing.
- **Figma design skill set.** `figma-ui-flow` (how to read a Figma file and draw in it: page order, file standards, build loop, quality bar), `figma-agent-tools` (how to call every figma-agent tool) and `asset-generator` (Part A image prompts in the confirmed style, Part B cut-out art and background removal) ship with the figma-agent-UI project, not with this toolkit — install them from there. Steps 2 (`mobile-design-direction`) and 3 (`mobile-wireframe`) invoke all three before their first figma-agent call, skipping any already loaded in this session; later steps invoke the ones they name.
- Invoke the `figma-screen-reader` skill before coding a screen or state from Figma — it reads the screen read-only through figma-agent and returns a platform-neutral screen map (regions, layout, tokens, components, copy, assets, states).
- Invoke the `project-recon` skill to map an unfamiliar codebase into RECON.md (what it does, how it runs, layering, flows, risks) before editing, adding features, or estimating.
- Invoke the `master-swiftui-architecture` skill to design and write iOS SwiftUI code (MVVM, iOS 17/18/26) or review SwiftUI code.
- Invoke the `android-compose-architect` skill to design and write Android code (Kotlin, Jetpack Compose, MVVM) from the spec, or review Compose code. The `platforms:` key of `spec/01-prd.md` says which architect skill builds the spec; there is no Android build runner skill yet, so record the project's own Gradle tasks in Project facts.
- Invoke the `master-android-architecture` skill for Android architecture depth: modules, data and migrations, crash prevention, performance, security, release, code review and debugging.
- Invoke the `q-plan` skill before coding a change, and the `xcodebuild-runner` skill for every build and test.
- Always invoke skills by name; read a skill's SKILL.md file directly only when the harness has no skill invocation.
<!-- ios-spec-driven:end -->

## Project facts

<!-- Filled by mobile-spec when the spec hands over to code. A value still written as <…> is unknown: ask, never guess. -->

- Bundle id: `<com.example.app>` · App Group: `<group.com.example.app or none>` · Scheme: `<App>` · Unit-test target: `<AppTests>` · UI-test target: `<AppUITests>`
- Figma file and spec: the `figma:` line of `spec/02-design-direction.md`; the spec lives in `<spec/>`
- Token files: colour `<path>` · type `<path>` · spacing and radius `<path>` · motion `<path>`
- Asset catalogue: `<App/Resources/Assets.xcassets>`
- Localization: `<String Catalog path or strings files>` · areas `<common, onboarding, …>`
- UI tests per screen:

  | Changed area | UI tests |
  |---|---|
  | `<Screen name>` | `<Class/testName>` |
