# Installation

## Generic coding agent

Copy the folder into the directory where your agent discovers skills.

Common examples:

```text
.skills/mobile-ui-pencil/
skills/mobile-ui-pencil/
.agent/skills/mobile-ui-pencil/
```

Use the location supported by your agent framework.

The entry file is:

```text
SKILL.md
```

## Recommended invocation

Ask the agent to explicitly apply the skill before editing a Pencil document:

```text
Use the Mobile UI Pencil skill.
Design the following iOS screen in Pencil.
Do not declare completion until geometry review and screenshot review both pass.
```

## Multi-agent mode

Recommended roles:

```text
Designer
- owns hierarchy, UX, grouping, visual direction

Layout Engineer
- owns frame tree, auto layout, sizing, alignment, safe-area behavior

Reviewer
- owns geometry audit, screenshot critique, scoring, and repair requests
```

The reviewer should not automatically approve the designer's first attempt.

## Pencil API compatibility

This skill intentionally does not hard-code one MCP command set.

See:

```text
references/pencil-runtime.md
```

Map the abstract capabilities there to the Pencil tool names available in the current environment.
