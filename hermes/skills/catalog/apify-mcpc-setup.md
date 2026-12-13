---
title: "Apify mcpc - Universal MCP CLI Client Setup"
description: "Setup guide for apify/mcpc: 1.1K combined installs across 2 indexed listings; a universal MCP CLI client mapping MCP operations to shell commands."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/apify-mcpc-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "mcp", "cli", "automation"]
---

# Apify mcpc - Setup Guide

**Source:** [apify/mcpc](https://www.skills.sh/apify/mcpc) via skills.sh - 1.1K combined installs across 2 indexed listings; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 1,133 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-13. The two agent skills live under `skills/<name>/SKILL.md` (`mcpc`, `record-demo`); the CLI is built in `src/` and published to npm as `@apify/mcpc`.

**Category:** MCP CLI client (universal shell interface to Model Context Protocol servers)

**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 0 Warn, 2 Fail.

apify/mcpc is a command-line client for the Model Context Protocol that maps MCP operations to intuitive shell commands. It exposes tools, resources, prompts, completions, tasks, and skills over both stdio and Streamable HTTP, supporting protocol versions 2024-10-07 through 2026-07-28, with persistent sessions, OAuth 2.1 (DCR, CIMD, client credentials, and enterprise ID-JAG), OS-keychain credential storage, `--json` code mode, grep for tool discovery, a proxy for AI sandboxes, and experimental x402 payments.

The skills.sh index lists 2 skills from this repo: the mcpc self-describing guide (1,107 installs) and record-demo (14 installs), the VHS workflow used to regenerate the demo GIFs.

## Installation

```bash
# Homebrew (macOS and Linux, brings its own Node.js)
brew install mcpc

# Nix (from nixpkgs unstable)
nix profile install nixpkgs#mcpc

# npm or Bun (after installing Node.js or Bun)
npm install -g @apify/mcpc
bun install -g @apify/mcpc
```

The built-in agent skill needs no setup: `mcpc help` points agents to `mcpc help --skill`, which prints a valid `SKILL.md` for the installed version. To persist it as a loadable skill (for Claude Code or any agent that reads `SKILL.md` files), redirect it into a skills directory:

```bash
mkdir -p ~/.claude/skills/mcpc
mcpc help --skill > ~/.claude/skills/mcpc/SKILL.md
```

That copy is a snapshot; re-run it after upgrading mcpc to refresh it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mcpc | 1,107 | Work with MCP servers from the shell: connect a persistent session, then list and call tools, read resources, get prompts, and run async tasks; use `--json` for scripting. |
| record-demo | 14 | Record or regenerate the mcpc demo GIFs with VHS; always prompts for a short-lived, low-permission TEST token before the authenticated step. |

All 2 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

mcpc gives a Hermes agent the full MCP protocol through a single shell call, a materially different pattern from wiring up dozens of MCP tools as prompt-time function calls. Instead of injecting tool definitions and results into context repeatedly, an agent can connect a persistent session, use grep to discover the right tool, list its schema, and call it, pulling only what it needs into context. This maps directly to the code-mode and progressive-discovery practices that cut token waste and improve accuracy.

The credential story is the differentiator for autonomous work: OAuth 2.1 with DCR, CIMD, client credentials, and enterprise ID-JAG, all stored in the OS keychain, plus a proxy mode that exposes a session without leaking the underlying tokens to untrusted code. That lets a human authenticate once and hand a sandboxed agent access to pre-authorized servers only. For a Hermes agent that reaches out to MCP servers, mcpc is a lightweight, no-LLM client that complements rather than replaces the host's own tool layer.

## Usage

| You say | What happens |
|---|---|
| "Connect to an MCP server" | mcpc connect <server> @name starts a persistent session. |
| "What tools does this server have?" | mcpc @name tools-list lists tools with names and summaries. |
| "Call the search tool" | mcpc @name tools-call search query:="..." invokes the tool with arguments. |
| "Find the right tool for the job" | mcpc grep "..." searches tools and instructions across sessions. |
| "Log in to a remote server" | mcpc login <server> opens the OAuth 2.1 browser flow and saves a profile. |
| "Sandbox my agent's MCP access" | mcpc connect ... --proxy 8080 exposes the session without leaking credentials. |
| "Script this in JSON" | mcpc --json outputs a single JSON object for jq pipelines. |

## Verification

Confirm the binary installed and that the built-in skill resolves, then fetch the shipped SKILL.md to review before adopting:

```bash
mcpc --version
mcpc help --skill
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/apify/mcpc/main/skills/mcpc/SKILL.md
```

The curl probe returns 200. Review the fetched SKILL.md before using it as a drop-in skill.

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mcpc | Pass | Pass | Fail |
| record-demo | Pass | Pass | Fail |

## Limitations

- Snapshot data, verified Dec 13, 2026: 1,121 combined installs across 2 indexed listings; 1,133 GitHub stars; Apache-2.0; last pushed 2026-12-13. Counts drift over time.
- Both listings carry a Snyk Fail verdict; review the Snyk findings on skills.sh before adopting.
- The repo has two indexed listings only: mcpc (1,107) is the self-describing CLI guide, and record-demo (14) is the internal VHS demo workflow.
- x402 agentic payments are experimental and opt-in; they are under active development and may change.
- These skills are about operating mcpc itself; they are not a library of general-purpose MCP servers or connectors.

## Related

- [Agentic MCP - Agent-MCP Integration Setup](/hermes/skills/catalog/agentic-mcp-setup)
- [Build MCP Server - Anthropic Official Setup Guide](/hermes/skills/catalog/build-mcp-server-setup)
- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `mcpc grep` for progressive tool discovery instead of loading every tool schema up front; it saves tokens.
- Run `mcpc connect` with no argument to auto-discover standard MCP config files, but review each before naming it explicitly.
- Authenticate once with `mcpc login`, then hand sandboxed agents a proxy session (`--proxy 8080`) so tokens stay out of untrusted code.
- Use `--json` and pipe to `jq` for scripting; JSON output follows the MCP specification strictly.
- Treat MCP servers like shells: least-privilege tokens, trusted servers only, and audit tools before calling them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
