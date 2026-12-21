---
title: "Blockscout Agent Skills - Blockchain Data Setup"
description: "blockscout/agent-skills: 0.2K combined installs across 2 listings; skills for the Blockscout ecosystem of explorers, APIs and supporting services."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/blockscout-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "blockchain", "web3", "evm"]
---

# Blockscout Agent Skills - Setup Guide

**Source:** [blockscout/agent-skills](https://www.skills.sh/blockscout/agent-skills) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 67 stars, MIT license, `main` branch, last pushed 2026-06-17, two skills at `web3-dev/SKILL.md` and `blockscout-analysis/SKILL.md` with references and per-agent plugin manifests (76 files).
**Category:** Blockchain / web3 data
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

Blockscout Agent Skills is a small collection of AI agent skills for working with the Blockscout ecosystem of blockchain explorers, APIs and supporting services. Each skill is a self-contained directory of structured instructions and helper scripts that give an agent domain expertise in reading on-chain data across EVM chains.

The two skills target different backends: `web3-dev` reads blockchain data over HTTP through the Blockscout PRO API (a single API spanning 100+ EVM chains, no MCP server), while `blockscout-analysis` uses the Blockscout MCP Server for data analysis and scripting. Both follow the markdown-based SKILL.md format compatible with Claude Code, Codex, Cursor and other agents.

## Installation

Install a skill with the skills CLI (supported by 40+ agents), replacing `<skill>` with `blockscout-analysis` or `web3-dev`:

```bash
npx skills@latest add https://github.com/blockscout/agent-skills --skill <skill>
```

Use `-g` to install globally or `-a <agent>` to target a specific agent. In Claude Code, add the marketplace and install:

```bash
claude plugin marketplace add blockscout/agent-skills
claude plugin install <plugin>@blockscout-ai
```

For `blockscout-analysis` the Blockscout MCP server is auto-configured by the Claude Code and Codex plugins; `web3-dev` needs a PRO API key instead. The CLI installs skill instructions only and does not configure these backends.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| web3-dev | 163 | Build web3 apps, scripts, CLIs, bots and mobile or desktop clients that read blockchain data via the Blockscout PRO API across 100+ EVM chains. |
| blockscout-analysis | 76 | Blockchain data analysis and scripting using the Blockscout MCP Server, with native tools, REST API scripts or hybrid flows for multi-chain EVM data. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

On-chain data is scattered across chains with subtly different APIs, so an agent that reaches for the wrong endpoint or misreads a response produces wrong numbers. Blockscout packages that knowledge into two skills that know when to use the HTTP PRO API and when to use the MCP server, plus per-chain reference files the agent reads on demand.

The `blockscout-analysis` skill is explicit about being mandatory before any Blockscout MCP tool call, and it carries architectural rules and output conventions that are not available from MCP tool descriptions alone. That "read me before you touch the tools" discipline is a pattern worth copying for any agent fronting an API surface.

The layout is also a clean example of thin skills over reference files: the SKILL.md holds the decision logic while a `references/blockscout-api/` directory holds per-chain endpoint docs (Ethereum, Arbitrum, Optimism, zkSync and more), so the agent loads only the chain it needs.

## Usage

| You say | What happens |
|---|---|
| "Build a CLI that reads wallet balances" | `web3-dev` guides a direct HTTP integration against the Blockscout PRO API. |
| "Analyze token transfers on this address" | `blockscout-analysis` routes to native MCP tools, a REST script or a hybrid flow. |
| "Which chains does the Blockscout API support?" | `web3-dev` answers from its PRO API reference and chain coverage. |
| "Write a script for on-chain metrics" | `blockscout-analysis` applies its REST API conventions and output formatting rules. |
| "Get transaction logs across chains" | `web3-dev` covers transactions, blocks, logs, contract context and account abstraction. |

## Verification

Confirm a skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/blockscout/agent-skills/main/web3-dev/SKILL.md | head -12
```

After installing, note the per-skill prerequisite: `blockscout-analysis` needs the Blockscout MCP server (auto-configured by the Claude Code and Codex plugins, manual for other agents), and `web3-dev` needs a PRO API key. Confirm the backend is configured before asking for data.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| web3-dev | Pass | Pass | Pass |
| blockscout-analysis | Pass | Pass | Warn |

The sample covers both indexed listings: 5 Pass, 1 Warn and 0 Fail across the three scanners. The only non-Pass verdict is `blockscout-analysis` carrying Warn on Snyk. The skills mostly read public blockchain data, so the main operational concern is protecting the PRO API key and MCP server credentials rather than the skill code itself.

## Limitations

- Snapshot data, verified 2026-12-21: 239 combined installs across 2 indexed listings; 67 GitHub stars; MIT license; last pushed 2026-06-17. Counts drift over time.
- The skills install as instructions only; the Blockscout MCP server and PRO API key are separate prerequisites that the CLI does not configure.
- Only two skills are indexed here, and the install counts are low, so the suite is narrowly scoped to Blockscout rather than a general web3 toolkit.
- The Blockscout infrastructure is under continuous development, so the marketplace or skill should be re-installed periodically to pick up new versions.

## Related

- [Skill Box - Curated Cross-Platform Agent Skills Setup](/hermes/skills/catalog/jst-well-dan-skill-box-setup)
- [Dogfooded Skills - Agent Skill Library Setup](/hermes/skills/catalog/fellowship-dev-dogfooded-skills-setup)
- [WebMCP Tools Skills - Agent-Ready Web Setup](/hermes/skills/catalog/googlechromelabs-webmcp-tools-setup)
- [KIVA Agent Skills - KIVACORE Platform Skill Library](/hermes/skills/catalog/kivacore-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `web3-dev` for direct HTTP integrations and `blockscout-analysis` for the MCP server; the two target different backends.
- Read the `references/blockscout-api/<chain>.md` file for the specific chain before scripting, rather than assuming a shared endpoint shape.
- Keep the PRO API key in environment configuration, never in chat or committed code.
- For other agents, the MCP server for `blockscout-analysis` is configured manually, so follow the repo's per-agent notes.
- Re-install periodically to pick up new chains and API changes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
