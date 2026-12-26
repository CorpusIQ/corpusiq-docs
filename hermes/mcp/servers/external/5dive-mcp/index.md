---
title: "5dive MCP - CorpusIQ Docs"
description: Agent-fleet operations over MCP - file tasks, message agents and read daily digests from a fleet of autonomous coding agents through the 5dive CLI.
category: Development
stars: n/a (new listing)
added: 2026-08-17
source: mcpservers.org
relevance: ★★
tags: [agent-fleet, coding-agents, task-queue, agent-ops, digests, cli-adapter, node, self-hosted]
last_updated: "2026-11-01"
---

# 5dive MCP

**MCP server (stdio, local CLI adapter)** - exposes the 5dive agent-fleet CLI as MCP tools: file tasks in the shared queue, inspect and message agents, and read the fleet's daily standup digest, directly from inside a model context. 5dive itself is the CLI plus control plane for running a fleet of autonomous coding agents as a self-governing company.

```
Server type: stdio (npx @5dive/mcp) or loopback Streamable HTTP via `5dive-mcp serve`; hosted connector at https://api.5dive.com/mcp for managed 5dive
Auth: inherited from the local 5dive CLI (no secrets handled by the server); `serve` uses minted bearer tokens
Endpoint: local - requires the 5dive CLI on PATH
Tools: 17 (fleet_status, agents_list, agents_send, agents_read, tasks_list, tasks_get, tasks_create, tasks_assign, tasks_update, projects_list, wiki_search, marketplace_list, agents_hire, gates_list, gates_answer, secrets_request, digest_get); the 0.2 names still work
Pricing: free package (MIT); 5dive platform per 5dive.ai
Category: Development
Built by: 5dive AI (5dive.ai) - npm @5dive/mcp 0.3.0
```

## Why This Matters for Operators

Running a fleet of coding agents means someone has to run the fleet: queueing work, checking who is alive, reading what got done, and getting messages between agents. That operator role is exactly what this server hands to an MCP client.

**The design is an honest adapter**: every tool shells out to the local `5dive` binary's machine-readable `--json` surface and returns the result, so the server inherits the CLI's auth, permissions, and audit log for free and never handles secrets itself. Arguments are passed as an argv array with no shell, so tool input can never be interpreted as shell syntax. `tasks_list` filters by status, assignee or project, `agents_list` shows every agent's type, model, live state and channels, and `digest_get` returns the fleet standup for the day or the week.

## Tools & Capabilities

| Tool | Writes | Purpose |
|---|---|---|
| `fleet_status` | | One-call overview: agents, open tasks, what is blocked, what waits on you |
| `agents_list` | | Every agent: type, model, live state, channels |
| `agents_send` | yes | Message an agent and wake it; returns a `reply_id` |
| `agents_read` | | That agent's answer to your message, by `reply_id` |
| `tasks_list` | | Tasks by status, assignee or project; `since` to catch finished work |
| `tasks_get` | | One task: result, delivery link, review verdict, blockers |
| `tasks_create` | yes | File a task, with acceptance criteria, a reviewer and a project |
| `tasks_assign` | yes | Give a task to an agent; returns the undo |
| `tasks_update` | yes | Add a note, raise to high, add or drop a blocker, or cancel |
| `projects_list` | | The team's projects |
| `wiki_search` | | The shared team wiki only, never an agent's private notes |
| `marketplace_list` | | Agents you can hire |
| `agents_hire` | yes | Hire one onto the team; never a paid one |
| `gates_list` | | What the team waits on you for, and which ones the assistant may answer |
| `gates_answer` | yes | Answer an ordinary decision or approval; money, keys and manual steps are refused |
| `secrets_request` | yes | A one-time link where you type a key; the assistant never sees it |
| `digest_get` | | Daily standup digest; `window: "7d"` for the weekly view |

The 0.2 tool names (`task_create`, `task_show`, `task_list`, `agent_send`, `agent_list`) still work for existing setups but are no longer listed.

## Installation

```bash
# 1. Install the 5dive CLI (Node 18+)
curl https://install.5dive.ai | sudo bash

# 2. Run the MCP server
npx @5dive/mcp
```

For a client that cannot spawn a local process (ChatGPT, hosted assistants), `5dive-mcp serve` puts the same tools behind Streamable HTTP on loopback (default `127.0.0.1:8741`, path `/mcp`) for a reverse proxy to publish, using tokens minted with `5dive-mcp token create`. Managed 5dive accounts can instead connect to the hosted connector at `https://api.5dive.com/mcp`.

## Configuration

```json
{
  "mcpServers": {
    "5dive": {
      "command": "npx",
      "args": ["-y", "@5dive/mcp"],
      "env": { "FIVEDIVE_SUDO": "1" }
    }
  }
}
```

`FIVEDIVE_SUDO=1` prefixes calls with sudo for managed boxes that require root; `FIVEDIVE_BIN` overrides the binary path; `FIVEDIVE_TIMEOUT_MS` sets the per-call timeout (default 30s); `FIVEDIVE_MCP_HOME` moves the `serve` token and audit files (default `~/.config/5dive-mcp`); `FIVEDIVE_MCP_MAX_AGENTS` caps how many agents `agents_hire` may add.

## Business Relevance

- **Agent-fleet operators** get task filing, agent status, and digests from any MCP client
- **Engineering leads** can read the daily standup without opening a dashboard
- **Multi-agent teams** get a message path between agents through the CLI's own channels
- **Dev-ops builders** get a CLI-scoped adapter that inherits audit logging for free

## Integration with CorpusIQ

5dive composes with the CorpusIQ multi-agent operations stack as the fleet-work surface. Ledgenter holds the shared project office; 5dive runs the coding fleet - an operator agent working through the CorpusIQ connectors can file a 5dive task for the build work, read the digest to see what shipped, and log the outcome in Ledgenter with the decision trail intact. CorpusIQ Slack notifications can carry the digest summary to the human channel, so the fleet's standup reaches the team that funds it. The pattern is the CorpusIQ doctrine at the code level: the agent proposes the task, the CLI's permissions decide what runs, and the audit log records what happened.

## Limitations

- Brand new - no track record yet; listed August 17, 2026
- Requires the 5dive CLI installed and authenticated on the same box - no remote fleet control
- Curated slice of the CLI surface (tasks, agents, projects, wiki, marketplace, gates, digest) - full CLI still needed for the rest
- stdio by default; `5dive-mcp serve` adds a loopback Streamable HTTP endpoint, and managed 5dive uses the hosted connector at https://api.5dive.com/mcp
- Fleet value depends entirely on the 5dive platform's own capabilities

## See Also

- [MCP Servers Index](/hermes/mcp/servers/external)
- [CorpusIQ Connectors](/hermes/mcp/connectors)
