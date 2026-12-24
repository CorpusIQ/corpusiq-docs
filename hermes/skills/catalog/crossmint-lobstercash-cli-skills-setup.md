---
title: "Lobstercash CLI Skills - Agent Payments Setup"
description: "crossmint/lobstercash-cli-skills: 0.2K combined installs across 1 listing; a payment skill giving agents a Solana wallet and virtual cards."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/crossmint-lobstercash-cli-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "payments", "solana", "crypto"]
---

# Lobstercash CLI Skills - Setup Guide

**Source:** [crossmint/lobstercash-cli-skills](https://www.skills.sh/crossmint/lobstercash-cli-skills) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, main branch, last pushed 2026-05-11, single skill at skills/SKILL.md with references/ and evals/, 16 files.
**Category:** Agent payments and crypto (Solana wallet, virtual cards, x402)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

Lobstercash (crossmint/lobstercash-cli-skills) is a CLI that gives AI agents payment tools: a blockchain wallet on Solana, virtual credit cards for buying anything online, and x402 protocol support for paying APIs, with guardrails and appropriate human controls. It is maintained by Crossmint and is agent-framework agnostic.

The single indexed skill, lobstercash, is an instruction layer over that CLI. It points agents at a decision tree in skills/SKILL.md and a set of reference files covering setup, balances, sends, card requests, and transaction flows, so an agent reads the skill before doing anything financial.

## Installation

The README carries no npx skills add line. The skills.sh listing command is:

```bash
npx skills add crossmint/lobstercash-cli-skills
```

The README's own install path targets the CLI package:

```bash
npm install @crossmint/lobster-cli
```

The quick start then walks a human-approved flow: run lobstercash setup to create a wallet and open a consent URL, check the balance, and send USDC. Agent data and wallet keys are stored in ~/.lobster/agents.json with mode 0600, overridable via the LOBSTER_CASH_WALLETS_DIR environment variable.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lobstercash | 231 | Give AI agents payment tools: a Solana wallet, virtual credit cards, and x402 protocol support for paying APIs. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Lobstercash is a concrete answer to the question of how an agent pays for things, which is still an unsolved problem in agent tooling. Instead of embedding secrets in prompts or hand-rolling wallet code, it routes payments through a CLI with a strict output contract: human-readable stdout, errors to stderr, and exit 0 for success and 1 for failure.

The human-control design is the part worth copying: setup, sends, and card requests all surface a consent URL that a person must approve, so the agent proposes and a human disposes. That guardrail pattern transfers to any high-stakes agent action, not just payments.

The x402 support is also notable: it lets an agent fetch an x402-protected URL and have payment handled automatically, which is a model for pay-per-call APIs that an agent can settle on its own.

## Usage

| You say | What happens |
|---|---|
| "Set up a payment wallet" | Runs lobstercash setup and opens a consent URL for human approval. |
| "Check my wallet balance" | Runs lobstercash crypto balance and returns the balances. |
| "Send 10 USDC to this address" | Runs lobstercash crypto send and signs the transfer. |
| "Give me a virtual card for this purchase" | Runs lobstercash cards request and generates a card request URL. |
| "Fetch this paid API for me" | Runs lobstercash crypto x402 fetch and handles payment automatically. |
| "Which agent is active right now?" | Runs lobstercash agents list and shows the active agent. |

## Verification

Confirm the skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/crossmint/lobstercash-cli-skills/main/skills/SKILL.md | head -12
```

After installing, read skills/SKILL.md first, since it contains the decision tree that routes each task to the correct reference file.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lobstercash | Pass | Warn | Warn |

The sample covers 1 of 1 indexed listings. Gen Agent Trust Hub passes, with Warn on both Socket and Snyk. Given the skill handles wallet keys and card credentials, review the storage and consent flow carefully before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 231 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-05-11. Counts drift over time.
- The README states MIT, but the tree has no LICENSE file and GitHub reports no license; confirm before redistributing.
- Wallet keys are stored locally in ~/.lobster/agents.json, so key handling depends on file permissions and host trust.
- The default server is https://www.lobster.cash, so payments route through Crossmint's hosted service rather than a self-hosted node.
- The skill is a thin layer over the CLI and does nothing useful without @crossmint/lobster-cli installed.

## Related

- [10x CLI Skills - Course Content for Agents](/hermes/skills/catalog/10x-cli-skills-setup)
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [Agent Skills for Vibe Coding CLI - Setup Guide](/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup)
- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run lobstercash setup first and let a human approve the consent URL before any transaction.
- Read skills/SKILL.md before anything else, since the decision tree routes each command to a reference file.
- Keep wallet keys in the default 0600 agents.json and do not commit them to version control.
- Use crypto tx create followed by crypto tx approve to separate transaction creation from signing.
- Prefer the x402 fetch flow for pay-per-call APIs so payment is handled in one step.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
