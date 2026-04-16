# OpenCode Agent Skills

Skills cho phép định nghĩa behavior tái sử dụng, được agents load khi cần via `skill` tool.

## Quick Reference

| Feature | Syntax |
|---------|--------|
| List skills | `<skill>` tool description |
| Load skill | `skill({ name: "<skill-name>" })` |
| Vị trí | `.opencode/skills/<name>/SKILL.md` |
| Naming | `^[a-z0-9]+(-[a-z0-9]+)*$` |

## Skill Structure

Mỗi skill cần:
1. Folder tên skill (lowercase, hyphenated)
2. File `SKILL.md` bên trong
3. Frontmatter với `name` và `description`

```
.opencode/skills/
├── git-release/SKILL.md
├── code-review/SKILL.md
└── ios-architecture/SKILL.md
```

## Frontmatter Fields

| Field | Required | Description |
|-------|----------|-------------|
| `name` | Yes | Tên skill (1-64 chars, lowercase) |
| `description` | Yes | Mô tả (1-1024 chars) |
| `license` | No | License identifier |
| `compatibility` | No | `opencode` hoặc `claude` |
| `metadata` | No | Custom key-value pairs |

## Ví dụ SKILL.md

```markdown
---
name: git-release
description: Create consistent releases and changelogs
license: MIT
compatibility: opencode
metadata:
  audience: maintainers
  workflow: github
---

## What I do
- Draft release notes from merged PRs
- Propose a version bump
- Provide copy-pasteable `gh release create` command

## When to use me
Use this when preparing a tagged release.
Ask clarifying questions if versioning scheme is unclear.
```

## Discovery Paths

OpenCode tìm skills theo thứ tự:

1. **Project config**: `.opencode/skills/<name>/SKILL.md`
2. **Global config**: `~/.config/opencode/skills/<name>/SKILL.md`
3. **Claude-compatible**: `.claude/skills/<name>/SKILL.md`
4. **Agent-compatible**: `.agents/skills/<name>/SKILL.md`

Discovery walk từ working directory lên đến git worktree root.

## Agent Tool Integration

### Available Skills List

Skills được liệt kê trong `<available_skills>` tool description:

```
<available_skills>
  <skill>
    <name>ios-architecture</name>
    <description>iOS architecture guidance (MVVM, VIPER, TCA)</description>
  </skill>
  <skill>
    <name>ios-components</name>
    <description>iOS UI components patterns and best practices</description>
  </skill>
</available_skills>
```

### Loading a Skill

```markdown
skill({ name: "ios-architecture" })
```

Agent gọi skill tool → OpenCode load SKILL.md → Skill content được inject vào context.

## Permissions

### Global Permissions (opencode.json)

```json
{
  "permission": {
    "skill": {
      "*": "allow",
      "pr-review": "allow",
      "internal-*": "deny",
      "experimental-*": "ask"
    }
  }
}
```

| Value | Behavior |
|-------|----------|
| `allow` | Skill load immediately |
| `deny` | Skill hidden, access rejected |
| `ask` | User prompted before loading |

### Per-Agent Override

**Custom agent** (frontmatter):
```markdown
---
permission:
  skill:
    "documents-*": "allow"
---
```

**Built-in agent** (opencode.json):
```json
{
  "agent": {
    "plan": {
      "permission": {
        "skill": {
          "internal-*": "allow"
        }
      }
    }
  }
}
```

## Disable Skill Tool

### Per Agent

**Custom agent**:
```markdown
---
tools:
  skill: false
---
```

**Built-in agent** (opencode.json):
```json
{
  "agent": {
    "plan": {
      "tools": {
        "skill": false
      }
    }
  }
}
```

Khi disabled, `<available_skills>` section bị omit.

## Skills trong dự án

### Contract Skills

```
skills/
├── project-docs-contract/SKILL.md
├── spec-creation-contract/SKILL.md
└── execution-contract/SKILL.md
```

Định nghĩa hợp đồng giữa orchestrator và subagents.

### iOS Skills

```
skills/
├── ios-architecture/SKILL.md
├── ios-components/SKILL.md
├── ios-ui-ux/SKILL.md
├── ios-debug/SKILL.md
├── mcp-xcode/SKILL.md
└── mcp-figma/SKILL.md
```

Cung cấp domain knowledge cho iOS development.

### Quality Gate Skills

```
skills/
├── quality-gate-prd/SKILL.md
├── quality-gate-overview/SKILL.md
├── quality-gate-use-cases/SKILL.md
├── quality-gate-functional-requirements/SKILL.md
├── quality-gate-wireframes/SKILL.md
└── quality-gate-ux-flows/SKILL.md
```

Validation checkpoints sau mỗi document creation.

### UI/UX Skills

```
skills/
├── ios-ui-ux/SKILL.md
├── ios-components/SKILL.md
├── uiux-analysis-contract/SKILL.md
└── quality-gate-wireframes/SKILL.md
```

## Naming Rules

| Rule | Regex |
|------|-------|
| Valid name | `^[a-z0-9]+(-[a-z0-9]+)*$` |
| Length | 1-64 characters |
| Separator | Single hyphen only |
| No start/end | Cannot start or end with `-` |
| No consecutive | No `--` |

**Valid**: `ios-architecture`, `quality-gate-prd`, `mcp-xcode`
**Invalid**: `ios_architecture`, `QualityGatePRD`, `ios--architecture`

## Troubleshooting

Skill không hiện?

1. Verify `SKILL.md` spelling (all caps)
2. Check frontmatter có `name` và `description`
3. Ensure unique names across all locations
4. Check permissions - skills with `deny` bị hidden

## Best Practices

1. **Descriptive descriptions**: 1-1024 chars, specific enough để agent chọn đúng
2. **Consistent naming**: lowercase, hyphenated
3. **Clear structure**: Use headers (`## What I do`, `## When to use me`)
4. **Include examples**: Show actual usage scenarios
5. **Set appropriate metadata**: audience, workflow context
