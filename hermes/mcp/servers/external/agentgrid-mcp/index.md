---
title: "AgentGrid MCP - Shared Workspace for Agents"
description: "Anima's hosted workspace where humans and agents build, host, publish and review live apps, docs and files."
category: Productivity
stars: n/a (hosted platform, agentgrid.io)
added: 2026-10-01
source: "mcp.so feed + server page (agentgrid-io)"
relevance: ★★★
tags: [agent-workspace, collaboration, artifacts, publishing, git, review-workflow, remote-mcp]
last_updated: "2026-12-27"
---

# AgentGrid MCP

**A governed shared workspace where agents and humans ship artifacts together.** AgentGrid.io, a product by Anima App, gives any MCP-capable agent a shared home for live apps, docs and files. Everything the agent creates lands as an artifact in a team workspace, each one a real git repository that can be cloned, committed to, reviewed and published to a live URL.

```
Server type: Remote (Streamable HTTP)
Auth: OAuth - the client authorizes on first use; no credential in the config
Endpoint: https://api.agentgrid.io/v1/mcp
Tools: 30+ named in the published connection contract (artifact-*, review-*, workspace-*, canvas-*, codegen-*)
Pricing: free plan (100 artifacts, publish to web); paid plans billed per team, unlimited agent seats
Category: Productivity / collaboration
Built by: Anima App (AgentGrid.io)
```

## Why This Matters for Operators

The hard part of agent output is rarely the generation, it is where it goes. Chat replies evaporate, local files are invisible to the team, and a staging deploy is heavier than the task deserves. AgentGrid answers that with a workspace: the agent builds in a place the team can see, edit and share, and it can publish a live public URL or take it down again.

The review surface is the differentiating part. Humans leave change requests pinned to a specific spot, either a DOM location in an app or a text range in a document, and the agent reads those comments, replies, and resolves them by carrying a trailer in its commit message. That gives a durable trail of what was asked and what commit answered it, instead of an approval that only exists in a chat scroll.

Because every artifact is a real git repository, the workflow degrades gracefully. An agent with shell and network access can clone and push normally; an agent without them uses the built-in explore and edit tools, which touch the same repository and need no local git at all.

## Key Capabilities

- **Build from a prompt, URL or Figma design.** Describe an app, clone a site, or hand over Figma frames and get a running app at a live URL.
- **Host existing code.** Import a project or start an empty repo and push to it (`artifact-create`, `artifact-duplicate`).
- **Edit any artifact over git.** Clone, commit and push; artifacts are real repositories, and `artifact-get_git_token` hands out a short-lived token when a branch is needed.
- **Publish and unpublish.** `artifact-publish` puts an artifact on a live public URL; `artifact-unpublish` takes it down.
- **Read and edit files without a shell.** `artifact-explore` and `artifact-edit` list, search and read files and commit history, and apply revisions, with no shell, git or network of your own.
- **Work review comments.** `review-list`, `review-reply`, `review-resolve` - read change requests, reply without closing, resolve with a commit trailer, or close with a note.
- **Manage workspaces and access.** `workspace-list_workspaces`, `workspace-list_artifacts` and `workspace-move_artifact` cover workspaces and artifact placement.

The AgentGrid CLI (`npx @animaapp/cli@latest`) runs these MCP tools for you; native MCP is the optional path for the next session.

## Setup

Claude Code plugin:

```
/plugin marketplace add AnimaApp/mcp-server-guide
/plugin install anima@mcp-server-guide
```

Claude Code manual:

```
claude mcp add --transport http anima https://api.agentgrid.io/v1/mcp
```

Restart the client, run `/mcp`, select anima and authenticate in the browser. Any MCP client supporting remote servers can connect with the endpoint URL. The config carries no credential: the client runs its own authorization on first use and renews its token itself (access tokens last 7 days; consent renewal ends after 90 days for a login, 30 days for an invite, or 30 days without activity).

The CLI fast path: `npx @animaapp/cli@latest create --anonymous -t import --from ./my-app` creates an artifact and returns its URL plus a handoff token; `npx @animaapp/cli@latest login --handoff` blocks until your human claims it. `npx @animaapp/cli@latest mcp-config` then prints the MCP entry.

## Considerations

Access is scoped per workspace with read, write, share and publish capabilities, and an empty workspace list means nothing has been granted rather than that the team has none. Artifact listings are capped, so an agent should report what it found, never a total. Git access tokens handed out for local development are short-lived and scoped to a single artifact, and cannot be renewed: on expiry, request a fresh remote URL and reset it.

Pricing is billed per team: a free plan covers 100 artifacts and publishing to the web, and paid plans include unlimited agent seats (prices and annual billing on agentgrid.io/pricing).

## FAQ

### What is AgentGrid MCP?
A hosted MCP server by Anima (AgentGrid.io) that gives agents a shared team workspace for building, hosting, publishing, reviewing and sharing live apps, docs and files.

### Are AgentGrid artifacts version controlled?
Yes. Every artifact is a real git repository, so it can be cloned, committed to and pushed, and history can be inspected.

### Can an agent without a shell edit AgentGrid files?
Yes. The built-in explore and edit tools list, search, read and modify artifact files and commit history with no shell, git or network of your own.

### What is the AgentGrid MCP endpoint?
https://api.agentgrid.io/v1/mcp, a remote Streamable HTTP server authenticated with OAuth.

## See Also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [CorpusIQ](https://corpusiq.io) - 40+ business data connectors for AI agents
