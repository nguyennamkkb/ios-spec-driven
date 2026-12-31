<!-- ios-spec-driven:start -->
# AGENTS.md

## How to work

- **Reasoning:** state the goal, constraints, assumptions and unknowns, including any direction the user already set; if unclear or interpretations differ, surface them and ask — never pick silently.
- **Evidence:** gather evidence before deciding — read the spec/Figma/code, reproduce the bug, check logs and measurements; never decide on guesses.
- **Options:** when more than one approach is viable, list them with cost/risk/scope trade-offs, judged against the long-term direction (skip this for trivial changes).
- **Solution:** pick the best option, not the quickest: the one that fits the constraints, follows the long-term direction and the user's prior direction, and beats the alternatives on those criteria; the smallest reversible change wins only among options that meet that bar.
- **Execute & verify:** implement the chosen solution in slices, each with Done criteria; verify with build/tests — if evidence contradicts the solution, go back to Evidence instead of patching on guesses.

## Building from the spec

- **Never invent.** Every colour, size, spacing, radius, string and behaviour comes from Figma or `spec/`; still missing → ask or record a change request (`spec/00-change-requests.md`).
- **Figma vs spec** (conventions 13.2): appearance follows Figma, behaviour follows the spec; record disagreements as change requests.
- **Copy** is quoted verbatim from the screen's `## Copy`; its `area.screen.element` keys are the localization keys.
- **Tokens/images** come from Figma (`get_design_system`, `export_assets` PNG 1x/2x/3x into the catalogue named in `spec/04-screens/_assets.md`), never screenshots; never hard-code a value a token covers.
- **No comments** in new/edited Swift, except a `/q-plan` skeleton's step comments, deleted when its body is filled.
- **Build/test:** only with `xcodebuild-runner` (Android: the Gradle tasks in Project facts), UI tests only for touched screens.
- **Store page:** every app has a root `store-listing/` (layout: `mobile-release`); keep its text and images true to the app.
- **Xcode/git:** never add a target by editing `project.pbxproj` and never run a simulator unless asked; stage only your own paths.

## Toolkit Skills (invoke by name)

- `mobile-spec` — start/resume/check the spec; routes `mobile-prd` → `mobile-design-direction` → `mobile-wireframe` → `mobile-screens` → `mobile-flow` → `mobile-logic` → `mobile-roadmap`, with `mobile-trace` checking IDs/readiness throughout.
- `mobile-onboarding`, `mobile-app-imagery`, `asset-generator` — onboarding screens, in-app imagery, image prompts and cut-outs (`figma-ui-flow`/`figma-agent-tools` ship with figma-agent-UI).
- `figma-screen-reader` — map a Figma screen before coding it; `project-recon` — map an unfamiliar codebase into RECON.md.
- `master-swiftui-architecture` — iOS SwiftUI code; `android-compose-architect`, `master-android-architecture` — Android/Compose code.
- `revenuecat-purchases` for purchases; `mobile-release` before a release.
- `q-plan` before coding; `xcodebuild-runner` for builds/tests. Invoke skills by name; read a SKILL.md directly only if the harness cannot.
<!-- ios-spec-driven:end -->

## Project facts

<!-- Filled by mobile-spec when the spec hands over to code. A value still written as <…> is unknown: ask, never guess. -->

- Bundle id: `<com.example.app>` · App Group: `<group.com.example.app or none>` · Scheme: `<App>` · Unit-test target: `<AppTests>` · UI-test target: `<AppUITests>`
- Figma file and spec: the `figma:` line of `spec/02-design-direction.md`; the spec lives in `<spec/>`
- Token files: colour `<path>` · type `<path>` · spacing and radius `<path>` · motion `<path>`
- Asset catalogue: `<App/Resources/Assets.xcassets>`
- Localization: `<String Catalog path or strings files>` · areas `<common, onboarding, …>` · languages `<en, vi, ja, …>`
- UI tests per screen:

  | Changed area | UI tests |
  |---|---|
  | `<Screen name>` | `<Class/testName>` |
