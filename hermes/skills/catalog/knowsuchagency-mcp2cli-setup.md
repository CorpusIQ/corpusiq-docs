---
title: "mcp2cli - MCP, OpenAPI and GraphQL CLI Setup"
description: "Setup guide for knowsuchagency/mcp2cli: 1.5K combined installs across 1 listing; turn any MCP, OpenAPI, or GraphQL server into a CLI at runtime."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/knowsuchagency-mcp2cli-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "mcp", "openapi", "graphql", "cli"]
---

# mcp2cli - Setup Guide

**Source:** [knowsuchagency/mcp2cli](https://www.skills.sh/knowsuchagency/mcp2cli) via skills.sh - 1.5K combined installs across 1 indexed listing; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 2,453 stars, MIT license, `main` branch, last pushed 2026-12-05. The skill lives at `skills/mcp2cli/SKILL.md`; the package source is under `src/mcp2cli` with a `pyproject.toml` and a `uv.lock`, plus a `tests/` suite.

**Category:** MCP, OpenAPI and GraphQL CLI access

**Quality Tier:** 🟡 Beta - 0 Fail cells, 2 Warn cells across 1 sampled verdict.

knowsuchagency/mcp2cli turns any MCP server, OpenAPI spec, or GraphQL endpoint into a command-line interface at runtime, with zero code generation. It exposes tools, endpoints, queries, and mutations as subcommands, so an agent can discover and call them without writing wrapper code.

The indexed skill teaches coding agents how to use the CLI to interact with an MCP server, OpenAPI/REST API, or GraphQL API from the command line, discover available tools and endpoints, call operations, and generate new skills from an API. The repository carries an MIT license, and the single sampled security verdict shows one Pass and two Warn cells.

## Installation

```sh
uvx mcp2cli --help
```

Or install globally:

```sh
uv tool install mcp2cli
```

Install the skill:

```sh
npx skills add knowsuchagency/mcp2cli --skill mcp2cli
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mcp2cli | 1,484 | Turn any MCP server, OpenAPI spec, or GraphQL endpoint into a CLI to discover and call tools, invoke API operations, or generate a new skill from an API. |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

Every turn an agent spends re-reading tool schemas is tokens spent on plumbing, not on the task. mcp2cli attacks that cost directly: it replaces the full tool list with a token-cheap, usage-ranked command surface, and its `--json` switch emits valid JSON on stdout for every command so scripts and agents can parse results reliably.

The CLI is source-agnostic in a way that matters for builders. The same command shape works across MCP HTTP/SSE, MCP stdio, OpenAPI, and GraphQL sources, and it handles OAuth (authorization code plus PKCE, and client credentials) with automatic token caching and refresh. Baked tools let an agent save connection settings under a name and later call them as `@name`, which removes repeated connection flags.

For Hermes agents, the practical wins are discovery without codegen, machine-readable output, persistent sessions that reuse one MCP connection across calls, and usage-aware ranking that keeps `--list` output small. The skill is the on-ramp that teaches the agent these patterns.

## Usage

| You say | What happens |
|---|---|
| "List the tools on this MCP server" | `mcp2cli --mcp <url> --list` shows a flattened, token-cheap tool list. |
| "Call the search tool on this server" | `mcp2cli --mcp <url> search --query "test"` invokes the tool. |
| "What endpoints does this API have?" | `mcp2cli --spec <openapi.json> --list` lists the OpenAPI commands. |
| "Create a skill for this API" | mcp2cli generates a skill from the OpenAPI spec or endpoint. |
| "Save these connection settings" | `mcp2cli bake create <name> ...` stores them for later `@name` calls. |
| "Use my OAuth login" | `mcp2cli --oauth` runs the authorization-code plus PKCE flow. |

## Verification

Confirm the skill landed in the agent skills directory after install, and probe the SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/knowsuchagency/mcp2cli/main/skills/mcp2cli/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mcp2cli | Warn | Pass | Warn |

The sample covers 1 of the 1 indexed listings.

## Limitations

- Snapshot data, verified Dec 12, 2026: 1,484 combined installs across 1 indexed listing; 2,453 GitHub stars; MIT license; last pushed 2026-12-05. Counts drift over time.
- The single sampled security verdict carries two Warn cells (Gen Agent Trust Hub and Snyk); re-check before production use.
- mcp2cli needs a uv or Python environment to run; it is not a standalone native binary.
- The OAuth authorization-code flow needs a browser on the same machine unless `--oauth-manual-callback` is used on headless hosts.
- The `--schema` flag works only for MCP sources; `--spec` and `--graphql` reject it.

## Related

- [MCP Use Setup - Fullstack MCP Framework for Hermes Agents](/hermes/skills/catalog/mcp-use-setup)
- [native-mcp - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/native-mcp-setup)
- [Build MCP Server - Anthropic Official Setup Guide](/hermes/skills/catalog/build-mcp-server-setup)
- [MCP Client - MCP Client Operations Setup](/hermes/skills/catalog/mcp-client-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `mcp2cli --list --top 10 --compact` on large servers to cut the tool list to about 20 tokens.
- Use `--json` for scripted or agent calls; it takes precedence over `--raw` and `--toon`.
- Bake frequently used connections with `mcp2cli bake create` so later calls are just `@name`.
- On a VPS or in a container, add `--oauth-manual-callback` when no browser can reach 127.0.0.1.
- Use named sessions (`--session-start`) to keep one MCP connection alive across calls.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
