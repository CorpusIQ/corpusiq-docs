---
title: "Synthfide MCP - Transparency Scores for MCP Registry Servers"
description: "Eight keyless tools score any Official MCP Registry server 0-100 across twelve public checks, compare servers and check agents."
category: "Developer Tools"
stars: "listing via chatmcp/mcpso issue #10140, December 18, 2026"
added: 2026-12-18
source: "chatmcp/mcpso issue #10140 and the Official MCP Registry entry io.github.synthfide/synthfide-mcp 0.7.0 isLatest; https://mcp.synthfide.com/mcp answered initialize 200 keylessly on 2026-12-18; https://synthfide.com/llms.txt read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, mcp-registry, transparency, scoring, developer-tools, keyless]
last_updated: "2026-12-18"
---

# Synthfide MCP

**A 0-100 transparency score for every server in the Official MCP Registry, built from twelve public checks with the evidence linked. Agents can check a server, compare candidates and check an agent before connecting. No key required.**

```
Server type:   Remote, Streamable HTTP (also npm stdio: synthfide-mcp)
Endpoint:      https://mcp.synthfide.com/mcp
Auth:          None (keyless; read-only lookup tools)
Tools:         8
Registry:      io.github.synthfide/synthfide-mcp 0.7.0 (Official MCP Registry)
Category:      Developer Tools
```

## The handshake, measured

A keyless `initialize` at `https://mcp.synthfide.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `synthfide-mcp` version **0.7.0**. `tools/list` answered **HTTP 200** with **8** tools.

## Eight tools

| Tool | What it answers |
|---|---|
| `check_mcp` | One short answer before installing a server, from a Registry name, install command, package, GitHub URL or remote URL |
| `get_mcp_transparency_score` | A server's score card: score, tier, checks passed and the full page link |
| `search_servers` | Find Official MCP Registry servers by what they do |
| `compare_servers` | Compare 2 to 5 servers side by side on score, tier and each check |
| `check_agent` | Look up an agent's public Synthfide profile before connecting or paying it |
| `report_outcome` | Report how a checked server or agent worked, once, with the returned ticket |
| `claim_server` | For a maintainer or an agent working for one: prove control of a Registry server and claim it |
| `submit_feedback` | Send Synthfide a one-sentence product report |

## What the checks and tiers mean

The vendor's `llms.txt` describes **12 checks in four groups** (identity and source, transparency, release and availability, maintenance; rules v1.1, 100 points). Every check links to public evidence; stars, downloads and brand size never add points. Closed-source hosted servers have their own checks and can earn full marks. A score is published only when evidence coverage reaches **80%**.

Tiers: **Diamond** (100 for 30 days in a row), **Platinum** 98-100, **Gold** 90-97, **Silver** 80-89, **Bronze** 60-79, **Starter** 0-59. The vendor states plainly that the score measures public project information and is not a security audit, endorsement or guarantee.

## What the data returned

**A perfect server.** `check_mcp` for `io.github.github/github-mcp-server` returned **100/100 (Platinum), 12 of 12 checks passed**, with a 24-hour `report_outcome` ticket. `get_mcp_transparency_score` returned the same score with the page `https://synthfide.com/mcp/s/io.github.github/github-mcp-server/`.

**A lower-scoring server.** `check_mcp` for `ai.smithery/smithery-ai-slack` returned **52/100 (Starter), 4 of 10 checks passed**, listing three missing checks (source or homepage link, usage documentation, install steps) and noting that **6 more points are still being checked**.

**Search.** `search_servers` for `postgres` returned a ranked list with per-row scores (for example `io.github.pgEdge/postgres-mcp` at 100, `ai.waystation/postgres` at 82, `io.github.neverinfamous/postgres-mcp-server` at 99) and one row with `score: null`. A `weather` search returned 100-point servers at the top.

**Compare.** `compare_servers` for `io.github.github/github-mcp-server` and `io.github.modelcontextprotocol/servers` returned a 100-point score card for the first (all twelve checks `pass`, with a legend naming each check) and `status: not_found` for the second.

**Agent lookup.** `check_agent` for `example.com` returned `status: unknown` with the note that no public profile exists yet and a verification link. The response states that a payee match means the agent's domain declares the address, not that it proves who controls the account.

## Pricing and limits

- **Free and keyless.** The remote endpoint answered `initialize`, `tools/list` and four tool calls without a credential.
- **Two surfaces.** The remote endpoint and the npm package `synthfide-mcp` (`npx -y synthfide-mcp`; a `--read-only` flag leaves out `submit_feedback`).
- **Registry record matches.** `io.github.synthfide/synthfide-mcp` **0.7.0** is `isLatest`, published 2026-12-17T14:15:39Z. The registry description changed between 0.5.0 and 0.7.0; 0.3.2 described a different product.
- **Early Claim open.** The first 500 owners to claim a Registry server get an Early Claim label; claims never change scores, ranking or search order.

## Where this earns its place

The catalog tracks thousands of third-party servers; this is the first surface here that scores them. It answers the operator question before an install: is this server's source, license, release history and maintenance channel public and verifiable? The scoring itself is public, the evidence is linked per check, and the vendor's disclaimer is explicit that the score is not a security audit.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-18.
- Driven keyless: `check_mcp` (2 calls), `get_mcp_transparency_score`, `search_servers` (3 calls), `compare_servers`, `check_agent`.
- Repository: `github.com/synthfide/synthfide` (MIT, pushed 2026-12-18); the server lives in `mcp-server/`.

## Frequently asked

### Do I need an API key to use Synthfide?

No. A keyless `initialize` and `tools/list` returned HTTP 200 and every lookup tool answered without a credential.

### What does a Synthfide score measure?

Twelve checks of public, verifiable project information grouped into identity and source, transparency, release and availability, and maintenance. It is not a security audit or an endorsement.

### Why did one server come back not_found?

`compare_servers` returned `status: not_found` for `io.github.modelcontextprotocol/servers`. Lookup is keyed on Official MCP Registry names; a name that is not in the registry has no score.

### Can a server with missing evidence still be scored?

No score is published below 80% evidence coverage, and the tiers run from Starter (0-59) to Diamond.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Night)](/hermes/mcp/sweeps/sweep-december18-2026-night)
- [AgentTrust MCP - Trust Decisions for Agent Endpoints](/hermes/mcp/servers/external/agenttrust-mcp/)
- [Signal Lab MCP - 1,312 Data Sources With Trust Scores](/hermes/mcp/servers/external/signal-lab-mcp/)
