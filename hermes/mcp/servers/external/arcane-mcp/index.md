---
title: "Arcane MCP Server - Docker Management Platform Actions"
description: "Open-source MCP server for Arcane, the Docker management platform: 536 actions across 53 domains, with read-only, safe and confirm modes."
category: "DevOps"
stars: "0★ the MCP repository (created 2026-12-23); the Arcane platform it drives is 11,275★; self-hosted stdio or Streamable HTTP"
added: 2026-12-25
source: "chatmcp/mcpso issue #10724 (2026-12-25T17:36:48Z); the npm package @jmrp.io/arcane-mcp 3.0.0 installed and driven over stdio on 2026-12-25 from 18:02Z to 18:05Z (initialize, tools/list on three surfaces, resources/list, resources/templates/list, prompts/list, resources/read arcane://tools, arcane_find_action and five tools/call requests, and a read-only run); the repository github.com/jmrplens/arcane-mcp (MIT), its documentation docs.jmrp.io/arcane-mcp/ and the official registry record io.github.jmrplens/arcane-mcp 3.0.0 read the same hour; the upstream project github.com/getarcaneapp/arcane read the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday-supplement, docker, containers, devops, self-hosted, arcane, stdio, registry]
last_updated: "2026-12-25"
---

# Arcane MCP Server

**A Docker host stops being a terminal job once it holds the database, the queue and the reverse proxy. Arcane MCP Server puts the API of Arcane, a self-hosted Docker management platform, behind one MCP connection as 536 actions across 53 domains, and it refuses a destructive call until the caller confirms it.**

```text
Server type:   Local stdio or self-hosted Streamable HTTP
Package:       @jmrp.io/arcane-mcp 3.0.0 (npm), jmrplens-arcane-mcp (PyPI), ghcr.io/jmrplens/arcane-mcp, .mcpb extensions
serverInfo:    arcane-mcp 3.0.0
Auth:          ARCANE_URL and ARCANE_API_KEY (an Arcane API key carrying the permission each action needs)
Tools:         2 on the dynamic surface, 53 on the meta surface, 536 on the individual surface
Catalog:       536 actions over 53 domains (264 read-only, 272 mutating, 143 destructive)
Registry:      io.github.jmrplens/arcane-mcp 3.0.0
Repository:    https://github.com/jmrplens/arcane-mcp (MIT)
Documentation: https://docs.jmrp.io/arcane-mcp/
Platform:      https://github.com/getarcaneapp/arcane (11,275★, BSD-3-Clause, v3.5.0)
Listed via:    chatmcp/mcpso issue #10724 (2026-12-25T17:36:48Z)
```

## The probe, measured

The npm package `@jmrp.io/arcane-mcp` **3.0.0** was installed and driven over stdio on 2026-12-25 between 18:02Z and 18:05Z, pointed at an unreachable `ARCANE_URL`, so the handshake, the catalog and the safety gates were measured while no live Docker host was involved. `initialize` answered on protocol **2025-06-18** as **arcane-mcp** **3.0.0**, title "Arcane MCP Server", advertising tools, resources, prompts, logging and completions. `tools/list` returned **2** tools on the default dynamic surface, **53** on the meta surface and **536** on the individual surface, and the catalog resource `arcane://tools` reports `count` **536** over **53** domains. Seven resources and seven prompts are served, plus resource templates for a single environment, container, project or image.

## The three tool surfaces

| Surface | Tools | What it exposes | Client cost the README quotes |
|---|---|---|---|
| `dynamic` (default) | **2** | `arcane_find_action` and `arcane_execute_action` | about 900 tokens |
| `meta` | **53** | one tool per domain, each taking `action` and `params` | about 41k tokens |
| `individual` | **536** | one tool per action, e.g. `arcane_activity_cancel` | about 657k tokens |

The dynamic pair is the one to start on: `arcane_find_action` takes a plain-word query (`list containers`, `pull image`, `project logs`) and returns matching actions with their id, description, `mutating` and `destructive` flags and required Arcane permission; `arcane_execute_action` takes `action`, `params`, and a top-level `confirm` for destructive actions. The surface is chosen with `-tool-surface` or `ARCANE_MCP_TOOL_SURFACE`; the same server also runs as Streamable HTTP with `-http`.

## What the catalog holds

The 53 domains run from `container` (21 actions), `project` (31), `backup` (26), `passkey` (21), `environment` (19), `image` (18), `vulnerability` (15), `template` and `variable` (15 each), `volume` and `system` (14) to `git_repository` and `gitops` (13 each), `swarm` (13), `registry` (12), `s3_destination` (10), `podman_quadlet` (9), `updater` (8), `role` and `user` (8 and 7), `webhook` (5) and single-action tools such as `port.update`. Each action carries the permission it needs, so a scoped Arcane API key limits what an agent can see and do in the rows, not only at call time.

Measured on the live server:

- `arcane_find_action` with the query `container list` answered **"Found 389 action(s) for \"container list\". Showing the best 10 of 389 matches."**, led by `container.list`, `mutating: false`, access "Needs the Arcane permission containers:list in the environment it acts on."
- `arcane_execute_action` on `container.list` answered `isError: true` with the request it tried (`GET http://<host>/api/agents/0/containers`) and a hint naming the `ARCANE_URL` check, rather than a stack trace.
- `arcane_execute_action` on `container.delete` with no `confirm` answered **"container.delete is destructive (Delete container). Nothing was done. Repeat the call with confirm: true once the user has approved it."** With `confirm: true` it sent the `DELETE`.
- A wrong parameter returned **"invalid params for container.delete: validating root: unexpected additional properties [\"id\"]. Required: containerId. Accepted: containerId, environmentId, force, volumes."**
- An unknown action returned **"unknown action \"container.nonexistent\". Did you mean: container.get, container.list, container.attach, container.commit, container.counts?"**
- With `-read-only` the catalog counted **264** actions and every one reported `mutating: false`.

Seven prompts are shipped as step-by-step workflows: `backup_volume`, `cleanup_disk`, `diagnose_container`, `environment_overview`, `rollback_service`, `security_report` and `update_project_images`. The resources give current state as JSON (`arcane://environments`, `arcane://version`, and per-environment templates for containers, projects and images) and four Markdown playbooks: deploy a Compose project, diagnose an unhealthy container, update images safely, back up and restore a volume.

## Install

Arcane itself must be running, and an API key made in Arcane (Account page or System → API Keys) is the second value:

```bash
# Docker
docker run -i --rm -e ARCANE_URL -e ARCANE_API_KEY ghcr.io/jmrplens/arcane-mcp:latest

# npm, PyPI or a native binary
npx -y @jmrp.io/arcane-mcp
uvx --from jmrplens-arcane-mcp arcane-mcp
```

```json
{
  "mcpServers": {
    "arcane": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "-e", "ARCANE_URL", "-e", "ARCANE_API_KEY", "ghcr.io/jmrplens/arcane-mcp:latest"],
      "env": { "ARCANE_URL": "https://arcane.example.com", "ARCANE_API_KEY": "YOUR_ARCANE_API_KEY" }
    }
  }
}
```

The README also ships one-click installs for VS Code, Cursor, LM Studio and Kiro, and `.mcpb` extensions for Claude Desktop on macOS, Windows and Linux. In a container, `localhost` is the container itself, so `ARCANE_URL` must be the host name the Arcane API is reachable at from there.

## Why this earns its place

The catalog's Docker coverage was one guide, [Docker MCP Server](/hermes/mcp/servers/external/docker-mcp/) (QuantGeekDev, 494★), a stdio wrapper over the Docker CLI covering containers, images, networks, volumes and Swarm, plus two table rows without guides (Oriel, a safety-gated Docker and Colima driver, and Control Plane) and a read-only homelab dashboard. This is the first entry that documents a **Docker management platform's API** at action level:

- **Platform surface, not a CLI wrapper.** Registries, Git repositories, GitOps, templates, S3 backup destinations, volume and project backups, image vulnerability scans, environments with agents on other hosts, Podman pods and quadlets, roles, users, OIDC, passkeys and settings are all in the 536 actions. A container list is one of them.
- **A documented safety contract, measured.** Destructive actions need `confirm: true` and are refused without it; `-read-only` narrows the catalog from 536 actions to 264; `-safe-mode` previews mutating actions; `-exclude-tools` hides action ids, domains or tool names. Every action is annotated (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`).
- **A context-cost choice.** Dynamic at 2 tools and about 900 tokens, meta at 53 tools, individual at 536 - the README states the token cost per surface, which most servers leave a client to discover.
- **A real platform behind it.** Arcane (getarcaneapp/arcane) is BSD-3-Clause, 11,275★, v3.5.0 released 2026-12-24, with its own agents, GitOps and update automation; the MCP server is an independent community project (the README says it is not affiliated with or endorsed by Arcane).

## Recorded defects and caveats

- **Documented counts exceed measured counts.** The README and the docs page both say **549 actions in 55 domains**, and the README says the meta surface has **55 tools**; the v3.0.0 binary serves **536 actions over 53 domains**, meta lists **53 tools** and individual lists **536**. The README also quotes **557** Arcane v3.5.0 API operations for its parity claim. Recorded, not reconciled.
- **Parity claimed, not verified here.** The README says CI enforces 1:1 parity against every Arcane API route and that the last recorded e2e run covers all 549 actions against Arcane v3.5.0. No live Arcane host was in this pass, so that claim was read, not repeated as a measurement.
- **No hosted endpoint.** A client must run an Arcane server and hold an API key; nothing keyless or hosted was probed. The connection failure path was driven instead.
- **Young project.** The MCP repository was created 2026-12-23, had **0** stars and **0** forks at read, and pushed 2026-12-25T17:41:07Z; version 3.0.0 was published to the official registry on 2026-12-24T16:43:52Z. The author also publishes a 1,006-tool GitLab MCP server.
- **Fuzzy search returns more than one domain.** "container list" matched 389 actions across the catalog and the reply still said "best 10 of 389", so a caller should read the returned ids rather than trust the ranking.
- **Environment defaults hide in the text.** The `initialize` instructions note that `environmentId` defaults to the configured environment (`0`) in actions whose description says it defaults, and acts as a filter elsewhere; a multi-host deployment should pass it explicitly.
- **Filing and registry agree.** Issue #10724 names `io.github.jmrplens/arcane-mcp`, and the official registry returned that record at 3.0.0, status active.

## FAQ

### Do I need to run an Arcane server?

Yes. The server speaks to Arcane's API at `ARCANE_URL` with `ARCANE_API_KEY`, over stdio or its own Streamable HTTP listener. There is no hosted service and no keyless mode. Measured: with no Arcane reachable, `container.list` returned `isError: true` and a hint to check the URL.

### Which tool surface should a client use?

Start with the default `dynamic` surface: 2 tools and about 900 tokens of context, with the catalog searchable through `arcane_find_action`. Switch to `meta` (53 tools) when the client can afford about 41k tokens and the model should see every domain, and to `individual` (536 tools) only for a client that needs an explicit per-action schema.

### What happens when a destructive action is called without confirmation?

It is refused before any request reaches Arcane, with the message "Nothing was done. Repeat the call with confirm: true once the user has approved it." Measured on `container.delete`; with `confirm: true` the request was sent.

### Can a client be limited to read-only actions?

Yes. `-read-only` (or `ARCANE_MCP_READ_ONLY`) exposes only the 264 non-mutating actions: the catalog resource returned `count` 264 with zero `mutating` entries. `-safe-mode` previews mutating actions instead of running them, and scoped Arcane API keys add a second limit in Arcane itself.

### Is it free?

The MCP server is MIT-licensed and the Arcane platform is BSD-3-Clause; the Arcane site states "Always free. Forever." There is no price on either project page.

### Does it send my data anywhere?

The README states no telemetry and nothing stored, and that data moves only between the client, the server and the caller's Arcane. That is the vendor's statement; the only outbound call observed in this pass was the HTTP request to `ARCANE_URL`.

## Related guides

- [Docker MCP Server - Full Docker Management for AI Agents](/hermes/mcp/servers/external/docker-mcp/)
- [Kubernetes MCP Server](/hermes/mcp/servers/external/kubernetes-mcp-server/)
- [Devopness MCP - AI DevOps on Your Cloud, Any Stack, One](/hermes/mcp/servers/external/devopness-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
