---
title: "Tenequm Skills - Software Product Agent Skills Setup"
description: "tenequm/skills: 3.2K combined installs across 63 listings; agent skills for building, shipping and growing software products."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tenequm-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "founders", "developer tools", "clawhub"]
---

# Tenequm Skills - Setup Guide

**Source:** [tenequm/skills](https://www.skills.sh/tenequm/skills) via skills.sh - 3.2K combined installs across 63 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 39 stars, MIT license, `main` branch, last pushed 2026-12-24, one skill per folder under `skills/` or `archive/` (each a `SKILL.md` plus optional `references/`), 449 files.
**Category:** Agent skills for building, shipping and growing software products
**Quality Tier:** 🟠 Orange. 20 of 63 sampled skills, 3 scanners each: 47 Pass, 12 Warn, 1 Fail.

tenequm/skills is a catalog of agent skills for founders and developers, published to ClawHub. The 63 indexed listings span Foundry and Solidity, Solana, Swift and macOS, TypeScript, React, Rust, Go and Python development, MCP server best practices, web3 go-to-market and writing. Retired skills move into an `archive/` folder and are no longer published.

Each skill is a folder under `skills/` with a `SKILL.md` plus optional references. The repository also ships a set of prompt snippets under `commands/jj/` that install as `/jj:slug` commands through a Claude Code plugin.

## Installation

Install from ClawHub or straight from the repository:

```bash
# From ClawHub
clawhub install @tenequm/<skill-name>

# Or straight from this repository
npx skills add tenequm/skills@<skill-name>

# Prompt snippets from commands/jj/ as /jj:slug commands (Claude Code plugin)
claude plugin install jj --marketplace tenequm/skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| chrome-extension-wxt | 242 | Builds cross-browser extensions with WXT, from entrypoints and MV3 rules to testing and publishing. |
| foundry-solidity | 161 | Build and test Solidity contracts with Foundry: Forge tests, deploy scripts and Cast or Anvil debugging. |
| gh-cli | 130 | GitHub CLI for remote repository analysis, file fetching, codebase comparison and trending repo discovery. |
| swift-macos | 116 | Native macOS apps with Swift 6.3, SwiftUI, SwiftData, Swift Concurrency and ScreenCaptureKit. |
| solana-development | 101 | Build, test, deploy and audit Solana programs with Anchor or native Rust, plus ZK Compression. |
| tanstack | 90 | Type-safe React with TanStack Query, Router and Start for fetching, caching, routing and SSR. |
| impactful-writing | 90 | Write clear, emotionally resonant content that readers remember and act on. |
| solana-security | 88 | No counterpart in the current repository tree; the skills.sh listing carries no description here. |
| shadcn-tailwind | 87 | No counterpart in the current repository tree; the skills.sh listing carries no description here. |
| skill-finder | 84 | No counterpart in the current repository tree; the skills.sh listing carries no description here. |
| polish | 84 | Pre-release code review: lint and type checks, parallel review agents, findings validated, fixes on approval. |
| founder-playbook | 84 | Decision validation and thinking frameworks for founders, from fundraising to runway. |
| cloudflare-workers | 84 | Build and deploy serverless Cloudflare Workers: APIs, edge functions, background jobs and real-time apps. |
| react-typescript | 81 | No counterpart in the current repository tree; the skills.sh listing carries no description here. |
| x402 | 80 | Internet-native payments with x402, HTTP 402 for on-chain micropayments with no accounts or API keys. |
| web3-protocol-gtm | 80 | Go-to-market strategy for web3 builders: protocols, products, services and solo founders. |

The remaining 47 indexed listings range from 1 to 77 installs.

## Why This Matters for Hermes Agents

This suite packages hard-won, task-scoped knowledge across the full founder and developer stack, so a Hermes agent gets concrete references (Forge APIs, Solana account models, WXT entrypoints) instead of inventing them per project. The breadth matters because a single repo covers the languages and platforms a builder actually touches in one product cycle.

The review and polish skills close the loop on quality: an agent can run lint, type checks and parallel review agents before a commit instead of after a merge. The founder and go-to-market skills extend the same discipline to decisions and distribution, which is where early products usually fail.

For agents that need durable project knowledge or context hygiene, skills like pre-compact and okf-project-knowledge-base handle handoffs and knowledge that must outlive a session. Most skills need no credentials, so the suite is useful without any external account.

## Usage

| You say | What happens |
|---|---|
| "Review my PR before I merge" | Loads polish and runs lint, type checks and parallel review agents, then applies fixes on approval. |
| "Build a Chrome extension" | Loads chrome-extension-wxt and scaffolds a WXT extension with entrypoints and MV3 rules. |
| "Pressure-test my startup idea" | Loads founder-playbook and walks through decision validation and thinking frameworks. |
| "Write a Solana program" | Loads solana-development and builds, tests and audits with Anchor or native Rust. |
| "Ship a Cloudflare worker" | Loads cloudflare-workers and builds a serverless API or background job on the edge. |
| "Add machine payments to my API" | Loads x402 and wires HTTP 402 on-chain micropayments. |
| "Harden my MCP server" | Loads mcp-best-practices and reviews transports, tool schemas, errors and OAuth. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tenequm/skills/main/skills/chrome-extension-wxt/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/tenequm/skills/main/archive/foundry-solidity/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| chrome-extension-wxt | Pass | Pass | Pass |
| foundry-solidity | Pass | Pass | Warn |
| gh-cli | Pass | Pass | Warn |
| swift-macos | Pass | Pass | Pass |
| solana-development | Pass | Warn | Pass |
| tanstack | Pass | Pass | Pass |
| impactful-writing | Pass | Pass | Pass |
| solana-security | Pass | Pass | Pass |
| shadcn-tailwind | Pass | Pass | Warn |
| skill-finder | Fail | Pass | Warn |
| polish | Pass | Pass | Warn |
| founder-playbook | Pass | Pass | Pass |
| cloudflare-workers | Pass | Pass | Warn |
| react-typescript | Pass | Pass | Pass |
| x402 | Pass | Pass | Warn |
| web3-protocol-gtm | Pass | Warn | Warn |
| python-dev | Pass | Pass | Pass |
| mcp-best-practices | Pass | Pass | Pass |
| mpp | Pass | Pass | Warn |
| privy-integration | Pass | Pass | Warn |

The sample covers 20 of 63 indexed listings: 47 Pass, 12 Warn and 1 Fail across the three scanners. The single Fail is skill-finder on the Gen Agent Trust Hub. Warn cells sit in Snyk (foundry-solidity, gh-cli, shadcn-tailwind, skill-finder, polish, cloudflare-workers, x402, web3-protocol-gtm, mpp, privy-integration) and in Socket (solana-development, web3-protocol-gtm). The other 43 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-27: 3,186 combined installs across 63 indexed listings; 39 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- Only 20 of the 63 listings carry a sampled security verdict above; the rest are unreviewed here.
- Four indexed listings (solana-security, shadcn-tailwind, skill-finder, react-typescript) have no counterpart in the current repository tree.
- Retired skills live under `archive/` and are no longer published to ClawHub, though skills.sh still indexes some of them.
- The README publishes through ClawHub and uses a `tenequm/skills@<skill-name>` command form rather than the plain skills.sh source name.

## Related

- [Solana Dev Skill - Official Blockchain Development](/hermes/skills/catalog/solana-dev-skill-setup)
- [Solidity Agent Kit - Solidity and DeFi Dev Skills Setup](/hermes/skills/catalog/0xlayerghost-solidity-agent-kit-setup)
- [Xcode Skills - SwiftUI and App Intents Setup](/hermes/skills/catalog/artemnovichkov-xcode-skills-setup)
- [gh-axi - Token-Efficient GitHub CLI for Agents](/hermes/skills/catalog/gh-axi-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `npx skills add tenequm/skills@<skill-name>`; a short skill list routes more reliably.
- Ask for the result, not the skill name; the agent picks the right skill from its description.
- Run polish on a PR before committing, not after the merge.
- Check the `archive/` folder for retired skills that skills.sh may still list.
- The jj command snippets install as a Claude Code plugin for quick `/jj:slug` prompts.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
