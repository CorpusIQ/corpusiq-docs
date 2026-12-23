---
title: "Taskade MCP - Official AI Workspace Connector"
description: "Official Taskade MCP server for projects, tasks, AI agents, automations and Taskade Genesis apps. Hosted with OAuth sign-in, or a local npm package."

category: Productivity
stars: n/a (new listing)
added: 2026-09-11
source: "chatmcp/mcpso GitHub issue #4061"
relevance: ★★★
tags: [taskade, workspace, project-management, tasks, ai-agents, productivity, remote-mcp]
last_updated: "2026-12-23"
---

# Taskade MCP

**Official MCP server (Streamable HTTP with OAuth 2.0 PKCE, or local npm package)** - Taskade's first-party Workspace MCP. It hands your AI client the workspace: create and triage tasks, manage projects, create and prompt AI agents, create and run automations, and edit Taskade Genesis apps, all against the same Taskade workspace your team already uses.

```
Server type: Remote hosted (OAuth 2.0 PKCE) + local npm package
Auth: OAuth 2.0 PKCE (hosted); TASKADE_API_KEY (local)
Endpoint: https://www.taskade.com/mcp
Tools: public list at https://www.taskade.com/.well-known/mcp/tools.json
Plans: every Taskade plan, Free included
Category: Productivity
Built by: Taskade
```

## Tools

| Group | What the agent can call |
|---|---|
| Workspaces & projects | List workspaces and folders. Create, read, copy, rename and complete projects |
| Tasks | Full task lifecycle - create, update, assign, due dates, status |
| AI agents | Create, update and prompt Taskade AI agents, and attach projects or media as their knowledge |
| Agent chat | Chat with Taskade agents and pull conversation context |
| Automations | Create, edit, run and switch automations, and read their runs |
| Taskade Genesis apps | Read and edit app files, and send a build request to Taskade EVE |
| Search | Find projects by their text and read one project as text |
| Templates, media & sharing | Template library, media handling and sharing controls |

## Connection

1. Hosted: open https://www.taskade.com/mcp and complete the OAuth 2.0 PKCE flow once (Claude, Cursor, Claude Code, Windsurf, Zed). An unauthenticated initialize returns 401 by design.
2. One command from a terminal: `npx @taskade/cli plug` lists the AI clients on your computer and the command to connect each one to the hosted server. `npx @taskade/cli doctor` shows why a connection fails and changes nothing. Source: https://github.com/taskade/cli (MIT, Node.js 18 or later).
3. Local, for a client that runs only stdio servers: `npx -y @taskade/mcp-server` with a personal access token in TASKADE_API_KEY.
4. Registry identifier io.github.taskade/mcp-server; a Glama listing covers the same package.

## Verification (Sep 11, 2026 night sweep)

Hosted endpoint live-verified: anonymous initialize at https://www.taskade.com/mcp returns HTTP 401 Unauthorized, matching the documented OAuth 2.0 PKCE design (401-by-design liveness class). The npm package @taskade/mcp-server and repo taskade/mcp both resolve; the README documents the 62-tool surface and per-client quick starts. Submission reviewed from chatmcp/mcpso issue #4061 (official resubmission after prior PR #512 closed without merge).

## See Also

- [Taskfolk MCP - Project Management for Teams and AI Agents](/hermes/mcp/servers/external/taskfolk-mcp)
- [ConnectMachine MCP - Digital Business Cards and Contact CRM for Agents](/hermes/mcp/servers/external/connectmachine-mcp)
