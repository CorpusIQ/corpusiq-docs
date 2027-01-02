---
title: "Bitrefill Agent Skills - Setup Guide"
description: "bitrefill/agents: 0.2K combined installs across 3 listings; browse, buy and manage gift cards, top-ups and eSIMs from AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bitrefill-agents-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "gift cards", "crypto payments", "esim"]
---

# Bitrefill Agent Skills - Setup Guide

**Source:** [bitrefill/agents](https://www.skills.sh/bitrefill/agents) via skills.sh - 0.2K combined installs across 3 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 34 stars, MIT license, `main` branch, last pushed 2026-12-29, a single `skills/bitrefill/SKILL.md` with `references/` (harnesses, touchpoints, wallets) and `scripts/`, 52 files.
**Category:** Gift cards, mobile top-ups and eSIMs (crypto and fiat payments across 180+ countries)
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 2 Warn, 1 Fail.

bitrefill/agents is a capability-aware Agent Skill for Bitrefill that lets AI agents browse, buy and manage gift cards, mobile top-ups and eSIMs. It probes the harness, picks a touchpoint (the Bitrefill eCommerce MCP, x402 REST, CLI, API or browse), then selects the wallet to pay with. Purchases are confirmed with the user unless autonomous buying is explicitly enabled.

The skill is Agent Skills specification compliant and works with Claude Code, Cursor, Codex and other hosts. The plugin bundles the eCommerce MCP at api.bitrefill.com, which authenticates over OAuth; no credentials are bundled.

## Installation

Via the skills CLI:

```bash
npx skills add bitrefill/agents
```

As a Claude Code plugin:

```bash
/plugin marketplace add bitrefill/agents
/plugin install bitrefill@bitrefill-skills
/reload-plugins
```

On Hermes Agent, run `hermes plugins install bitrefill --enable` then `hermes mcp login bitrefill`. Cursor and Grok Bot install from the plugin manifest, and OpenClaw uses `npx skills add bitrefill/agents -a openclaw -y` or the ClawHub registry. Guest checkout without an account runs `npx -y @bitrefill/cli@0.3.0`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bitrefill | 103 | Capability-aware routing: probe the harness, pick a touchpoint (MCP, x402, CLI, API, browse), then the wallet. |
| bitrefill-cli | 76 | The CLI touchpoint for guest checkout documented in the README; no separate SKILL.md in the current tree. |
| bitrefill-website | 59 | The web browse touchpoint documented in the README; no separate SKILL.md in the current tree. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Buying a gift card or top-up is a real money operation, so the failure modes matter: an agent that guesses a payment route, spends without confirmation, or leaks a guest invoice token. This skill encodes the routing and safeguards explicitly, quoting the total first and waiting for a yes before every order, including under unattended or automated modes.

For builders the value is the harness-specific guidance: the same skill adapts to Claude Code, Cursor, Grok Bot and Hermes with per-host rules for what to allow, when to confirm, and where credentials live. The wallet matrix lets an agent pay from an existing wallet MCP rather than asking the user to paste keys.

## Usage

| You say | What happens |
|---|---|
| "Buy a $25 Amazon gift card" | Quotes the total, waits for a yes, then buys through the connected Bitrefill account. |
| "Which gift cards are available?" | Searches products and checks regional availability and pricing. |
| "Top up this phone number" | Finds a matching mobile top-up and routes payment through the chosen wallet. |
| "Check my Bitrefill balance" | Reads the account balance through the MCP connector. |
| "Buy an eSIM for my trip" | Browses eSIMs for the destination and confirms before purchase. |
| "Track my order" | Lists invoices and order status for past purchases. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bitrefill/agents/main/skills/bitrefill/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and that the Bitrefill connector authenticates over OAuth before placing any order.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bitrefill | Pass | Pass | Fail |
| bitrefill-cli | Pass | Pass | Warn |
| bitrefill-website | Pass | Pass | Warn |

All three indexed listings were sampled, with 6 Pass, 2 Warn and 1 Fail across the three scanners. The single Fail cell lands in bitrefill (Snyk), and both the CLI and website listings carry Snyk Warn verdicts.

## Limitations

- Snapshot data, verified 2027-01-02: 238 combined installs across 3 indexed listings; 34 GitHub stars; MIT; last pushed 2026-12-29. Counts drift over time.
- The install index outruns the tree: bitrefill-cli and bitrefill-website carry install counts but have no matching skill directories in the current repository (only skills/bitrefill/ exists); their descriptions come from the README touchpoint references.
- Purchases require OAuth or a wallet; the skill never handles private keys or seed phrases directly.
- Tools and their instructions come from Bitrefill's server at runtime, not only from the installed commit.

## Related

- [Cryptorefills Agent Skills - Crypto Gift Cards and eSIMs](/hermes/skills/catalog/cryptorefills-agents-setup)
- [Bankr Skills - DeFi and Onchain Agent Toolkit](/hermes/skills/catalog/bankrbot-skills-setup)
- [Kukapay Crypto Skills - Blockchain Operations Setup](/hermes/skills/catalog/crypto-skills-setup)
- [Alchemy Skills - Blockchain API and MCP Setup](/hermes/skills/catalog/alchemy-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the connector allow-list tight: always-allow only read tools like search-products and get-balances.
- Quote the total and wait for a yes before every order; cron and unattended runs never buy.
- Sign in on the local machine with `mcp login`, never paste a key into chat.
- Treat guest-invoice history as private: the access token in it unlocks the purchased code.
- Review the Snyk Fail verdict on the bitrefill skill before relying on it in a shared environment.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
