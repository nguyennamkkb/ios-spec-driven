# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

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

## Skill invocation (Human-decreed 2026-10-07)
When a skill says "Invoke skill X", invoke it through the harness skill mechanism — never substitute by reading X's SKILL.md file directly. Reading is not invoking: it bypasses the skill's context isolation and lifecycle. All fallback "read SKILL.md instead" clauses have been removed from skills; there is no read-instead path.

## Authoritative iOS spec pipeline (Human-decreed 2026-10-18, revised 2026-10-27)
The spec flow is exactly these steps in order, no more, no less:
`ios-prd` (optional market research `spec/00-market.md` → `spec/01-prd.md`) → `ios-design-direction` → `ios-screens` → `ios-wireframe` → `ios-flow` → `ios-logic` → `ios-roadmap`, with `ios-trace` checking IDs throughout and `ios-spec` as the entry point that starts, resumes and routes the chain.
Rules: iPhone is always the base target; watchOS, widget and app extensions are optional targets declared in the PRD. The design lives in one product Figma file worked through the figma-agent MCP and is mandatory and fail-closed: `ios-design-direction` reads either the product's drawn screens or a read-only reference file whose style it inherits (a reference lends appearance only, never content, screens or flow), clusters them into foundations the user confirms, draws the three proof screens itself — the user is never asked to pre-draw — and records `DD`/`TOK`/`CMP` with node and variable ids; it stops only when no file at all is connected. Appearance goes Figma → spec, behaviour goes spec → Figma, and the other side follows the same day; what Figma still has to draw is listed in `spec/00-figma-todo.md`. Every screen has one standard name used in the inventory, the screen file and Figma (`SCR-NN · <Name> · <State> · <Dark|Light>`), a state matrix and a copy deck; `ios-wireframe` runs 4a brief → 4b draw in Figma → 4c self-review → 4d sync node ids back into the spec. Every screen and wireframe carries a `## Direction check` against the approved design direction; drifting files, including subagent output, are redone. Screen order is splash (optional) → 7–13 onboarding screens (`ios-onboarding`) → one home → inner screens, read from the inventory's `Order` column; images are planned as `AST` assets exported from Figma or generated from prompts; an open CR blocks approval of every file it affects; every scale uses the PRD's value vocabulary. Skills and spec output are English only. Anything unused must not be mentioned (no dead references to skills/files/commands); every step's inputs come only from earlier steps; `tools/ios-spec-shared/` holds the masters of `spec-conventions.md` and `trace.py` (sync with `sync.sh`), and templates, skills and tests must match them.

## Commands

```bash
python3 -m pytest -q tests                                   # all tests (~7s)
python3 -m pytest -q tests/test_ios_spec_trace.py -k widget  # single test
bash tools/ios-spec-shared/sync.sh                           # after editing spec-conventions.md or trace.py
PYTHONPATH=src python3 -m ios_spec_driven_installer.cli install ./TestAgent --ide claude --force   # local install to try skills
```

## Architecture

This repo is a pip/uvx-installable Python CLI (`ios-spec-driven`, click + rich) that copies a set of agent skills into an iOS project. The product is the skill content; the Python code is only the installer.

- `src/ios_spec_driven_installer/installer.py` copies `templates/content/skills/*` into `.claude/`, `.opencode/`, `.trae/` or `.agents/` (`--ide`). For `.md` files it replaces `{{IDE_CONFIG_DIR}}` (and hardcoded `.claude/`) with the target directory. It then applies `templates/formats/<ide>/` (settings, CLAUDE.md/AGENTS.md, json config). `validate()` derives the expected file list from the templates, so adding or removing template files needs no installer change. Install never touches the user's `spec/` at the project root (`tests/test_installer_preserves_specs.py`).
- `templates/content/skills/ios-*` are the spec pipeline skills (see the pipeline rules above); the other skills (figma-*, swiftui-*, ios-swiftui-architect, etc.) ship alongside them as helpers.
- `tools/ios-spec-shared/` holds the masters: `spec-conventions.md` (the ID scheme `F`/`SCR`/`WF`/`FL`/`FR`/`PH`/`CR`…, the `spec/` file layout, required headings) and `trace.py` (stdlib-only checker: `scan`, `gate`, `next-id`, `context`, `mark-stale`). `sync.sh` copies both into every `ios-*` spec skill's `references/` and `scripts/`. Never edit the copies; `tests/test_ios_spec_trace.py` fails if they drift from the master, and it also checks that every skill template has the headings `trace.py` requires.
- `tests/test_shipped_references.py` enforces "no dead references": every `skills/...md` path named in shipped content must exist.
- `TestAgent/` is a local install target for trying skills by hand; root `/.claude/`, `/.opencode/` and `/.mcp.json` are gitignored test installs.
- `AGENTS.md` is kept identical to this file.
