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

## Toolkit Skills (invoke by name)

- Invoke the `ios-spec` skill to start, resume or check the iOS spec — it routes to the right step. The spec is written by the `ios-*` skills, one per step, in this order: `ios-prd` → `ios-design-direction` → `ios-screens` → `ios-wireframe` → `ios-flow` → `ios-logic` → `ios-roadmap`. `ios-prd` first offers optional market research (`spec/00-market.md`), then writes the PRD with iPhone as the base target plus optional watchOS, widget and app-extension targets. `ios-design-direction` reads the Figma file with the user's first screens through the figma-agent MCP (it stops without one) and turns it into foundations, components and principles; `ios-wireframe` draws every screen and state in that file and syncs the node ids back into the spec. Screens and wireframes follow splash → a 7–13 screen onboarding designed with `ios-onboarding` → home → inner screens, and every image is art-directed with `ios-app-imagery` (surface, concept, composition, checks) and prompted with `generating-oneshot-image-prompts`. Each step writes into `spec/` in English and refuses to run until the previous step is `approved`. `ios-trace` checks IDs and traceability throughout.
- Invoke the `project-recon` skill to map an unfamiliar codebase into RECON.md (what it does, how it runs, layering, flows, risks) before editing, adding features, or estimating.
- Invoke the `ios-swiftui-architect` skill to design and write iOS SwiftUI code (MVVM, iOS 17/18/26) or review SwiftUI code.
- Always invoke skills by name; read a skill's SKILL.md file directly only when the harness has no skill invocation.
