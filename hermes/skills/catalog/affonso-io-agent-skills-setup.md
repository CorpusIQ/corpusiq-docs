---
title: "Affonso Agent Skills - Affiliate Program Suite Setup"
description: "affonso-io/agent-skills: 0.6K combined installs across 19 listings; affiliate program setup, payment provider integrations and management skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/affonso-io-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "affiliate marketing", "payments", "stripe"]
---

# Affonso Agent Skills - Setup Guide

**Source:** [affonso-io/agent-skills](https://www.skills.sh/affonso-io/agent-skills) via skills.sh - 0.6K combined installs across 19 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-10, skills under `skills/<name>/SKILL.md` with the manager suite under `skills/affiliate-manager/<name>/SKILL.md`, plus three MCP skills under `plugins/affonso/skills/`, 71 files.
**Category:** Affiliate program setup and management (payment provider integrations, fraud review, payout and partner operations)
**Quality Tier:** 🟠 Orange. 19 of 19 sampled skills, 3 scanners each: 48 Pass, 8 Warn, 1 Fail.

affonso-io/agent-skills is an open-source skill library for setting up and managing Affonso affiliate programs. It works with Claude Code, Cursor, Cline, OpenCode, Codex, Gemini CLI and 40+ other coding agents, and installs payment-provider integrations plus an AI affiliate manager suite.

The library covers the full affiliate lifecycle: auto-detecting the payment provider, installing tracking, reviewing fraud and payouts, and managing partner activation and profitability. A hosted MCP server at api.affonso.io/mcp provides read-only program data for the reporting skills.

## Installation

The README installs with the skills CLI, a Cursor plugin, or a Claude Code plugin:

```bash
# Install all skills
npx skills add affonso-io/agent-skills

# Install a specific skill
npx skills add affonso-io/agent-skills --skill affonso-setup

# List available skills
npx skills add affonso-io/agent-skills --list
```

```bash
# Claude Code plugin
/plugin marketplace add affonso-io/agent-skills
/plugin install affonso@affiliate-skills
/plugin install affiliate-skills@affiliate-skills
```

For the Cursor plugin, open Customize, search Affonso, install, then enter an Affonso API key and enable the Affonso MCP server. The key is stored as Cursor plugin configuration and is never committed to the repository. After installing the Claude Code plugin, open /mcp and authenticate the Affonso connection.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| affonso-cli | 43 | Manage affiliates, referrals, commissions, payouts and program settings from the terminal. |
| affonso-setup | 41 | Auto-detect the payment provider and set up Affonso tracking end-to-end. |
| polar-affiliate-integration | 40 | Wire Affonso tracking into Polar (Checkout API and Payment Links). |
| stripe-affiliate-integration | 39 | Wire Affonso tracking into Stripe (Checkout API, Payment Links, Buy Button, Pricing Tables). |
| dodo-affiliate-integration | 39 | Wire Affonso tracking into Dodo Payments (Checkout API and Payment Links). |
| embedded-affiliate-dashboard | 38 | Embed the white-label affiliate dashboard into a web app via iframe. |
| custom-affiliate-integration | 37 | Wire tracking into any provider through the Affonso REST API. |
| creem-affiliate-integration | 37 | Wire Affonso tracking into Creem (Checkout API and Payment Links). |
| paddle-affiliate-integration | 36 | Wire Affonso tracking into Paddle (Billing Checkout). |
| affiliate-profitability-manager | 25 | Evaluate commission, margin, LTV, CAC and payback decisions. |
| affiliate-performance-manager | 25 | Analyze partner performance and prioritize account actions. |
| affiliate-partner-qualification | 25 | Assess applicant fit, policy and risk. |
| affiliate-partner-activation | 25 | Activate new partners and re-engage dormant ones. |
| affiliate-fraud-review | 25 | Screen conversions and pending payouts for fraud risk. |
| affiliate-compliance-monitor | 25 | Monitor brand, traffic, coupon and disclosure compliance. |
| affiliate-campaign-manager | 25 | Plan campaigns, produce an execution kit and run a retrospective. |

The remaining 3 indexed listings range from 9 to 9 installs.

## Why This Matters for Hermes Agents

Affiliate programs fail on the edges: a partner whose payouts should have been reviewed, a provider integration that was never wired, a commission that quietly erodes margin. This library turns each of those into a small, task-scoped skill, so a Hermes agent can set up tracking, screen fraud, or model commission economics without hand-rolling the logic.

The safety default matters: the manager skills read program data and always require explicit approval before changing payouts, commissions, partner status, groups, or coupons. That is the right boundary for an agent that touches money-adjacent operations.

The setup entry point (affonso-setup) auto-detects the payment provider, so one prompt can bootstrap the whole integration across Stripe, Polar, Dodo, Creem, Paddle, or a custom backend. Builders can also install a single integration in isolation with the skills CLI.

## Usage

| You say | What happens |
|---|---|
| "Set up affiliate tracking in my project" | Loads affonso-setup, detects the provider, and wires the full setup. |
| "List my pending affiliates" | Loads affonso-cli and lists pending affiliates from the terminal. |
| "Review open payouts for fraud" | Loads affiliate-fraud-review and returns evidence-based screening. |
| "Which partners should I activate?" | Loads affiliate-partner-activation and produces an activation plan. |
| "Can we raise this commission?" | Loads affiliate-profitability-manager and models margin and payback. |
| "Add a referral dashboard to my app" | Loads embedded-affiliate-dashboard and provides framework examples. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/affonso-io/agent-skills/main/skills/affonso-setup/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/affonso-io/agent-skills/main/skills/affonso-cli/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and, if you use the Claude Code plugin, authenticate the Affonso MCP connection under /mcp.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| affonso-cli | Pass | Pass | Fail |
| affonso-setup | Pass | Pass | Pass |
| polar-affiliate-integration | Pass | Pass | Pass |
| stripe-affiliate-integration | Pass | Pass | Warn |
| dodo-affiliate-integration | Pass | Pass | Warn |
| embedded-affiliate-dashboard | Pass | Pass | Pass |
| custom-affiliate-integration | Pass | Pass | Pass |
| creem-affiliate-integration | Pass | Pass | Pass |
| paddle-affiliate-integration | Pass | Pass | Warn |
| affiliate-profitability-manager | Pass | Pass | Pass |
| affiliate-performance-manager | Pass | Pass | Pass |
| affiliate-partner-qualification | Pass | Pass | Warn |
| affiliate-partner-activation | Pass | Pass | Pass |
| affiliate-fraud-review | Pass | Pass | Warn |
| affiliate-compliance-monitor | Pass | Pass | Pass |
| affiliate-campaign-manager | Pass | Pass | Pass |
| program-report | Pass | Pass | Warn |
| payout-review | Pass | Pass | Warn |
| partner-review | Pass | Pass | Warn |

The sample covers all 19 indexed listings, with 48 Pass, 8 Warn and 1 Fail across the three scanners. The single Fail lands in affonso-cli (Snyk); Warn cells sit across the Stripe, Dodo and Paddle integrations and the partner-qualification, fraud-review, program-report, payout-review and partner-review skills.

## Limitations

- Snapshot data, verified 2026-12-24: 552 combined installs across 19 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-10. Counts drift over time.
- The reporting skills (program-report, payout-review, partner-review) live under plugins/affonso/skills and use the hosted Affonso MCP server rather than the local CLI.
- The hosted MCP connection needs an Affonso API key scoped to only the workflows you use.
- Manager skills require explicit approval before changing payouts, commissions, or partner status.
- The README spells install targets for the Claude Code and Cursor plugins in addition to the skills CLI.

## Related

- [Creator Marketing Skills - 34-Skill Program Setup](/hermes/skills/catalog/archive-dot-com-creator-marketing-skills-setup)
- [Jorge Alves Agent Skills - Security Setup Guide](/hermes/skills/catalog/jorgealves-agent-skills-setup)
- [iOS Performance Agent Skills - Review and Diagnose Setup](/hermes/skills/catalog/livsy90-ios-performance-agent-skills-setup)
- [MobileBuildMCP - iOS and macOS Build Suite Setup](/hermes/skills/catalog/mobilebuildmcp-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with affonso-setup; it detects the provider and wires the whole flow.
- Install one integration at a time with --skill to keep the skill list short.
- Give the manager skills read-only data and approve every write explicitly.
- Use a restricted Affonso API key scoped to the workflow, not an all-access key.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
