---
title: "Credyt AI Tools - Usage-Based Billing Setup"
description: "credyt/ai-tools: 1,631 installs across 8 listings; pricing, billing, integration and verification skills for usage-based billing of AI products."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/credyt-ai-tools-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "billing", "pricing", "monetization"]
---

# Credyt AI Tools - Setup Guide

**Source:** [credyt/ai-tools](https://www.skills.sh/credyt/ai-tools) via skills.sh - 1.6K combined installs across 8 indexed listings; first seen 2026-12-06 (evening sweep).

**GitHub:** [credyt/ai-tools](https://github.com/credyt/ai-tools), 52 stars, no license declared, branch main, last pushed 2026-05-13, not archived. The four billing skills live in skills/ and claude-plugins/credyt/skills/, with a bundled skill-creator under .agents/skills/.

**Category:** Billing and Monetization Skills - pricing strategy, billing setup, code integration, end-to-end verification and skill authoring for Credyt, real-time usage-based billing for AI products.

**Quality Tier:** 🟠 Orange - the trust and Socket scanners pass every sampled skill, but pricing-strategy carries a Snyk Fail with Warn cells on six other rows, and the repo declares no license.

Credyt is real-time monetization infrastructure for AI products: wallets, credits, usage metering and a customer Billing Portal. These skills take an agent from pricing strategy through billing setup, code integration and end-to-end verification, plus a bundled skill-creator for authoring new skills. The same suite ships two ways: for any agent via skills.sh (npx skills add credyt/ai-tools), and as a Claude Code plugin that exposes /credyt: slash commands.

The four billing skills form a pipeline. pricing-strategy defines the billing model and produces a pricing summary with an MRR projection and a visual output. billing-setup configures products, assets and pricing in Credyt via MCP and verifies the full billing cycle automatically. billing-integration wires customer creation, usage event tracking, balance checks and billing portal links into application code. billing-verification tests one product end to end with a test customer and funded wallet.

## Installation

Connect the Credyt MCP server first, then add the skills.

```bash
# Get an API key at app.credyt.ai/api/sign-up, then connect the MCP server
npx add-mcp \
  https://mcp.credyt.ai \
  --header "Authorization: Bearer ***"

# Add the skills (any agent)
npx skills add credyt/ai-tools

# Or install a single skill
npx skills add credyt/ai-tools --skill billing-setup
```

Claude Code plugin (slash commands):

```text
/plugin marketplace add credyt/ai-tools
/plugin install credyt@credyt/ai-tools
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pricing-strategy | 386 | Guide a user through defining their pricing strategy for an AI product or SaaS. |
| billing-setup | 371 | Discover the billing model and configure products, assets and pricing in Credyt via MCP. |
| billing-integration | 358 | Wire Credyt into application code: customer creation, usage tracking, balance checks and billing portal links. |
| billing-verification | 337 | Test the full billing cycle end to end with a test customer, funded wallet and usage event. |
| skill-creator | 168 | Author a new skill or update an existing one with specialized knowledge, workflows or tool integrations. |
| setup | 4 | No counterpart in the current repo tree. |
| integrate | 4 | No counterpart in the current repo tree. |
| verify | 3 | No counterpart in the current repo tree. |

All 8 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Billing for an AI product is a hard integration: it spans pricing decisions, a payment provider, usage metering and a customer-facing portal, and every piece has to agree or money is counted wrong. This suite turns that into a scripted pipeline an agent can run. pricing-strategy forces the pricing model decision before any code is written, which is the decision most teams defer until it is expensive. billing-verification is the reliability anchor, because it runs a test customer through the whole cycle and confirms the fee charged matches the fee expected. For a Hermes agent doing product work, the payoff is repeatability: the same guided conversation produces a consistent pricing summary, a configured product catalog and a verified billing loop. The tradeoff is that this is Credyt-specific infrastructure, so it only pays off if you are adopting Credyt as the billing backend.

## Usage

| You say | What happens |
|---|---|
| "Set up billing for my product" | billing-setup discovers the billing model and configures products, assets and pricing in Credyt. |
| "Help me price my AI product" | pricing-strategy walks through billing model selection and returns a pricing summary with an MRR projection. |
| "Wire Credyt into our app" | billing-integration adds customer creation, usage tracking and billing portal links to the code. |
| "Prove billing actually works" | billing-verification runs a test customer end to end and confirms the fee charged. |
| "Create a new skill for this workflow" | skill-creator scaffolds a new skill with references and validation scripts. |
| "Add another billable activity" | billing-setup adds the product or price change and re-verifies the billing cycle. |

## Verification

```bash
# Confirm the skills landed in the agent skills directory
ls ~/.claude/skills/ | grep -E 'pricing-strategy|billing-setup|billing-integration|billing-verification'
# Read the pricing-strategy contract before install
curl -s https://raw.githubusercontent.com/credyt/ai-tools/main/skills/pricing-strategy/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-06) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pricing-strategy | Pass | Pass | Fail |
| billing-setup | Pass | Pass | Warn |
| billing-integration | Pass | Pass | Warn |
| billing-verification | Pass | Pass | Warn |
| skill-creator | Pass | Pass | Pass |
| setup | Pass | Pass | Warn |
| integrate | Pass | Pass | Warn |
| verify | Pass | Pass | Warn |

Of the 24 sampled cells, 17 are Pass, 6 are Warn, and 1 is Fail (pricing-strategy carries the single Snyk Fail).

## Limitations

- Snapshot data, verified 2026-12-06: 1,631 combined installs across 8 indexed listings; 52 GitHub stars; no license declared; last pushed 2026-05-13. Counts drift over time.
- The repository declares no license, so confirm usage terms with Credyt before commercial deployment.
- The setup, integrate and verify listings carry install counts but have no counterpart in the current repo tree.
- The billing skills need the Credyt MCP server connected first (npx add-mcp) and a Credyt account with an API key.
- This is Credyt-specific billing infrastructure, not a generic payments library.

## Related

- [ATXP CLI - Web Agent OAuth and Payments Setup](/hermes/skills/catalog/atxp-cli-setup)
- [WooCommerce Skills - Store Operations via REST API Setup](/hermes/skills/catalog/woocommerce-skill-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run pricing-strategy before touching Credyt; changing the billing model after code is wired in is more work.
- Let billing-setup run its automatic verification instead of calling billing-verification again for the same product.
- Treat billing-verification as the acceptance test: a green test customer means the money path works end to end.
- Connect the MCP server before installing skills; the billing skills fail without it.
- Prefer skills.sh (npx skills add credyt/ai-tools) for agent portability; use the Claude Code plugin only when you want /credyt: slash commands.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
