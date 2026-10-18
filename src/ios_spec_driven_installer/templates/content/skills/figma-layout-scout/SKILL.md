---
name: figma-layout-scout
description: Scout one or more Figma nodes, cross-check them against the current SwiftUI code and the user's intent, and write a design-vs-code delta report (spec/references/figma/<slug>/). Use when the user shares Figma node links and asks what differs from the app, what to apply, or whether the design is ready to build — never edits app code.
---

# Figma Layout Scout

Scout 1+ Figma nodes, cross-check against current code + user intent, distill into `spec/references/figma/<slug>/`. Read + write docs only, never touch app code.

## Input

- 1+ Figma link in the form `.../design/<fileKey>/...?node-id=NNNNN-MMMMM`.
- Requested slug (<5 words) + user intent (what to apply, what to keep).

## Procedure

1. Parse link: `fileKey` + `nodeId` (`17405-106467` → `17405:106467`).
2. Use the Figma MCP server's `get_figma_data` tool (Framelink) — read its parameter docs before the first call — then fetch each node (1 call per node, parallel batches).
3. Extract per node: name + W×H + layer tree (type/name/node ID/measurements) + verbatim text + color/token + position (y, padding, gap). Every measurement carries its node ID; if unreadable write "undetermined", never guess.
4. Read the code under review (relevant files, using `grep`/`read` on the needed regions). Every match/mismatch note carries `file:line` + the code value.
5. Write `spec/references/figma/<slug>/`:
   - `README.md`: source, nodes, screen under review, user intent, verdict table (design × code × conclusion) + a section rating readiness as source of truth.
   - `<node>.md` per node: concise spec + code cross-check + delta + questions for the designer + mermaid diagram linking elements + button-layout section (left/right/above/below, gap).
6. Decide deltas per user intent (apply/keep/drop); don't add design of your own.

## Rules

- Never edit app source files; only create files under `spec/references/figma/`.
- When `spec/02-design-direction.md` exists, map each Figma color/type/spacing value to its `TOK`; values with no matching `TOK` are listed as deltas, never as new tokens.
- Verbatim Figma text; distinguish real text vs placeholder.
- No Figma MCP/read access → STOP, report BLOCKED verbatim, never invent specs.
