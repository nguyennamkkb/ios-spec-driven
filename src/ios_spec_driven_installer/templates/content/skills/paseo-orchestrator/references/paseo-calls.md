# Paseo calls the orchestrator uses

Verified on daemon 0.14.0 (macOS). CLI on PATH: `/Applications/Paseo.app/Contents/Resources/bin/paseo`. MCP tool names are the same operation with the `paseo_` prefix.

## Discovery

| Purpose | Call |
|---|---|
| this host and registered peers | `list_hosts` |
| profiles before routing | `list_profiles` |
| providers and their modes | `list_providers`, `inspect_provider <provider>` |
| models (only when ids are needed) | `list_models <provider>` / `paseo provider models <provider>` |
| everything running | `paseo ls --json`, `list_agents`, `list_workspaces` |

## Workspaces

```bash
paseo workspace create --isolation worktree --mode branch-off --new-branch plan/<slug> --base main --path <repo> --json
paseo workspace create --isolation local --path <dir> --background --json
paseo workspace ls --json
paseo workspace setup <workspace-id>          # approve + run paseo.json worktree.setup
paseo workspace rename <workspace-id> "<title>"
paseo workspace archive <workspace-id>        # deletes an owned worktree, archives its agents
```

`create_workspace` (MCP) accepts `mode: branch-off|checkout-branch|checkout-pr`, `branchName`, `baseBranch`, `branch`, `prNumber`, `projectId`, `worktreeSlug`, `background`, `serverId`.

`paseo.json` in the repo drives the rest:

```json
{ "worktree": { "setup": ["pod install"], "teardown": [] },
  "scripts": { "test": { "command": "bash …/xcodebuild-test.sh --scheme App" },
               "web":  { "command": "node mock/server.js", "type": "service", "port": 4000 } } }
```

Service scripts get a per-workspace port and env `HOST`, `PASEO_PORT`, `PASEO_URL`; `health` stays `null` — poll the URL.

## Agents

```bash
paseo run --provider <p>/<model> --mode <mode> --thinking high --title "<role>: <slice>" "<brief>"
paseo run --new-workspace worktree --worktree-mode branch-off --new-branch plan/<slug> --base main --provider … "<brief>"
paseo send <agent-id> "<message>"            # --behavior steer|interrupt
paseo inspect <agent-id> | paseo logs <agent-id> | paseo wait <agent-id>
paseo stop <agent-id>                        # interrupt the turn
paseo archive <agent-id> | paseo delete <agent-id>
```

MCP: `create_agent{title, provider, initialPrompt, workspaceId?, settings?, labels?, notifyOnFinish}`, `send_agent_prompt{agentId, prompt, activeTurnBehavior, notifyOnFinish}`, `get_agent_status`, `get_agent_activity{limit}`, `update_agent{name, labels, settings}`, `set_agent_mode`, `cancel_agent`, `archive_agent`, `kill_agent`.

- `settings` carries `modeId`, `thinkingOptionId`, `features`.
- `notifyOnFinish` defaults to `true` for calls made from an agent; the callback carries `<agent-response>`.
- Waking up: `paseo wait <id> --timeout <s>` returns ~0.05 s after the agent goes idle; a notification lands ~2 s after idle as `<paseo-system kind="agent-notification" event="finished" source-agent-id=… source-agent-title=…>`. Never `sleep` + poll.
- Messages are queued and delivered after ~2 s of quiet; cancelling inside that window drops them.
- `steer` merges into the running turn (agent-scoped default), `interrupt` aborts it (top-level default).

## Permissions

```bash
paseo permit ls --json
paseo permit allow <agent-short-id> <request-id>
```

For `kind: "question"` requests (unattended providers) the bare allow is reported as success **and** delivered as `denied`. Send the answer too:

```json
{ "behavior": "allow", "updatedInput": { "answers": { "Response": "Approve" } } }
```

The key is the request's `metadata.answerHeader`.

## Terminals and scripts

```bash
paseo terminal create [--cwd <dir>] [--name <name>] | ls | capture <id> | send <id> "<keys>" | kill <id>
paseo script ls|start|stop <name> [--workspace <id> | --cwd <dir>]
```

MCP: `create_terminal`, `list_terminals`, `capture_terminal{scrollback:true}`, `send_terminal_keys{keys,literal}`, `kill_terminal`, `list/start/stop_workspace_script`.

## Schedules and heartbeats

```bash
paseo schedule create --cron "30 6 * * 1-5" --provider <p>/<model> --cwd <dir> "<prompt>"
paseo schedule ls|inspect|pause|resume|run-once|logs|update|delete
paseo heartbeat create --cron "0 9 * * *" "<prompt>"; paseo heartbeat delete <id>
```

`run_schedule_once` counts against `maxRuns`. Heartbeats have no list surface in MCP; the CLI has `create|update|delete`.

## Git and the board are yours

Paseo has no git, merge or diff tool. Read the diff with `git -C <worktree> diff main...plan/<slug>`, merge from the main checkout, and record state with `board.py` (§ plan lifecycle in `paseo-orchestrator`).
