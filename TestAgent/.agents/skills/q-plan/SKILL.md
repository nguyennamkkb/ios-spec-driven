---
name: q-plan
description: Plan a fix or feature integration for an iOS SwiftUI project at one of 4 levels (L1–L4), with plan length proportional to task size and risk. Use before coding a change, or when the user invokes /q-plan (optionally with L1–L4 to force a level).
---

# q-plan

A plan contains only what the coding agent **cannot infer by reading the code**: decisions, signatures, order, constraints, and done criteria. Its length scales with the size and risk of the task.

## Workflow

1. Read the request and only the relevant code files.
2. If something is ambiguous **in a way that changes the design** → ask at most 3 questions, then stop and wait. Minor ambiguity → pick a reasonable option and record it under Decisions.
3. Choose a level from the table below. If the user specified L1–L4, use that level.
4. Read that level's template in `references/` and fill it in.
5. Output the plan as described in the "Output" column.

## Choosing a level

| Level | When | Template | Max | Output |
|---|---|---|---|---|
| L1 Quick | 1–2 files, obvious approach, no new types | `references/l1-quick.md` | 10 lines | Chat |
| L2 Lite | 2–5 files, 1–3 decisions to settle, or new public types/functions | `references/l2-lite.md` | 30 lines | Chat |
| L3 Standard | More than 5 files, touches shared areas (navigation, networking, persistence, auth), or another agent will implement it | `references/l3-standard.md` | 60 lines | File |
| L4 Full | Large or unclear feature that needs slicing, or a weaker model will implement complex logic | `references/l4-full.md` | 60 lines/slice + skeleton | File + skeleton |

- Torn between two levels → pick the **lower** one.
- Go up one level if mistakes are hard to undo: data migration/deletion, public API changes, changes to models persisted on users' devices.
- The first line of every plan is: `Level: Lx — <one-clause reason>`.

**File output (L3, L4):** save to `.plans/<yyyyMMdd>-<slug>.md`. In chat, show only Level, Goal, Decisions (max 8 lines), and the file path.

**Language:** write the plan in the language the user used in the request; keep code identifiers and paths unchanged.

## Writing rules (all levels)

- Each file appears **once** in the whole plan.
- Paths are relative to the project root; types, functions and variables go in backticks.
- Follow the existing architecture (MVVM, injection style, naming). Point to an existing file to imitate instead of re-describing it.
- No rationale unless a decision is non-obvious (max 1 sentence).
- No code, except signatures (L2+) and skeletons (L4).
- Edge cases: only those introduced by this change. Do not list generic errors (offline, nil, decoding) if the project already handles them centrally.
- Omit any section with no content; never write "None".
- Over the line limit → merge points or raise the level; never cut done criteria.

## Skeleton (L4 only)

Create or edit real files in the project, matching the agreed signatures:
- Function bodies contain numbered step comments plus `fatalError("TODO q-plan")` so the project still builds.
- Write step comments only for functions with real logic: branching, async, error handling, order-sensitive work. Obvious functions get only the TODO.
- Comments say **what** to do, not near-code; max 6 steps per function.
- The build must pass after the skeleton is created.
- Step comments are the only comments allowed in the project's code, and they are temporary: they disappear with `fatalError("TODO q-plan")` when the body is filled.

## Executing L3/L4 plans

When the plan is implemented by subagents, follow `references/slice-execution.md` (lead + logic + UI lanes, file ownership, gates, spec upkeep).

## Constraints for the implementing agent

Listed in the Constraints section of L3/L4 plans; the implementing agent follows them for L2 as well:
- Follow the Order; build after each step and fix errors immediately.
- Do not change agreed signatures; do not edit files outside the plan. If needed → stop and ask.
- Only fill in function bodies; delete each body's step comments together with its `fatalError("TODO q-plan")`. Write no other comments.
- When done, compare the diff against the plan and report any deviations.
