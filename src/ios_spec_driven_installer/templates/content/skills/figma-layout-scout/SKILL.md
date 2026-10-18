---
name: figma-layout-scout
description: Scout Figma nodes against code and user intent into figma-scout docs
---

# Figma Layout Scout

Scout 1+ Figma nodes, cross-check against current code + user intent, distill into `agent-docs/figma-scout/<slug>/`. Read + write docs only, never touch app code.

## Input

- 1+ Figma link in the form `.../design/<fileKey>/...?node-id=NNNNN-MMMMM`.
- Requested slug (<5 words) + user intent (what to apply, what to keep).

## Procedure

1. Parse link: `fileKey` + `nodeId` (`17405-106467` → `17405:106467`).
2. Read tool docs `xd://mcp__figma_get_figma_data` before the first call, then fetch each node (1 call per node, parallel batches).
3. Extract per node: name + W×H + layer tree (type/name/node ID/measurements) + verbatim text + color/token + position (y, padding, gap). Every measurement carries its node ID; if unreadable write "undetermined", never guess.
4. Read the code under review (relevant files, using `grep`/`read` on the needed regions). Every match/mismatch note carries `file:line` + the code value.
5. Write `agent-docs/figma-scout/<slug>/`:
   - `README.md`: source, nodes, screen under review, user intent, verdict table (design × code × conclusion) + a section rating readiness as source of truth.
   - `<node>.md` per node: concise spec + code cross-check + delta + questions for the designer + mermaid diagram linking elements + button-layout section (left/right/above/below, gap).
6. Decide deltas per user intent (apply/keep/drop); don't add design of your own.

## Rules

- Never edit app source files; only create files under `agent-docs/figma-scout/`.
- Verbatim Figma text; distinguish real text vs placeholder.
- No Figma MCP/read access → STOP, report BLOCKED verbatim, never invent specs.
