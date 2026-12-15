---
title: "Stigg Skills - Pricing and Entitlements Setup"
description: "Setup guide for stiggio/skills: 1.8K combined installs across 14 listings; pricing, entitlements and credits monetization skills for Stigg."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/stiggio-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "pricing", "entitlements", "credits", "monetization"]
---

# Stigg Skills - Pricing and Entitlements Setup

**Source:** [stiggio/skills](https://www.skills.sh/stiggio/skills) via skills.sh - 1.8K combined installs across 14 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 2 stars, MIT license, `master` branch, last pushed 2026-11-01. Skills live at `skills/<name>/SKILL.md` with per-skill `references/` files, and the repo ships a Claude Code plugin via `.claude-plugin/`.

**Category:** Stigg pricing, entitlements and credits monetization

**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 34 Pass, 7 Warn, 1 Fail.

stiggio/skills is maintained by the Stigg team and packages the platform's pricing, packaging, entitlements and credits monetization surface as agent skills. The umbrella `stigg` skill routes every request to the right pillar, so a coding agent can pick the correct SDK, model a pricing catalog, gate features at runtime, and handle credits, webhooks and checkout without guessing at API shapes.

Each skill instructs the agent to search live docs before generating code, which keeps integrations from drifting from the actual API surface. The suite covers authentication, catalog modeling, runtime entitlements, subscriptions, credits, governance, widgets, webhooks and end-to-end recipes, with each skill scoped to one job.

## Installation

You need a Stigg account first (Stigg provisions a free sandbox environment automatically). The skills ship as a Claude Code plugin via Stigg's marketplace:

```
/plugin marketplace add stiggio/skills
/plugin install stigg@stigg-marketplace
```

For Claude Desktop, Claude.ai or any client that consumes the Agent Skills format directly:

```bash
npx skills add stiggio/skills --all
```

Once installed, the agent auto-discovers every skill and the umbrella `stigg` skill routes to the right pillar.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| stigg-entitlements | 140 | Gate feature access at runtime and report usage events. |
| stigg-credits | 139 | Define credit currencies, grants, consumption and auto-recharge. |
| stigg-pricing-modeling | 138 | Build the product catalog: features, plans, add-ons, charges and coupons. |
| stigg-recipes | 137 | Implement end-to-end workflows like freemium or AI-credits monetization. |
| stigg-api | 137 | Pick the right integration surface (REST, GraphQL or SDK) and authenticate. |
| stigg | 136 | Umbrella entry point that routes every Stigg task to the right pillar. |
| stigg-webhooks | 136 | Receive, verify and handle Stigg webhook events. |
| stigg-subscriptions | 136 | Provision, preview, update and cancel subscriptions. |
| stigg-pricing-expert | 136 | Pick the right monetization model and hand off to implementation. |
| stigg-widgets | 135 | Integrate drop-in paywall, portal, checkout and credit widgets. |
| stigg-mcp | 135 | Connect an AI client to the Stigg MCP server. |
| stigg-governance | 105 | Enforce per-entity usage limits and spend control. |
| stigg-sp | 85 | Provision a Stigg environment through Stripe Projects. |
| stigg-contracts | 74 | Manage contract-based (sales-led) agreements and invoices. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Monetization is the part of an AI-built product that is easiest to get subtly wrong, and this suite exists so a coding agent gets it right on the first try. The umbrella skill enforces a search-first rule and a decision tree, then routes to the pillar that matches the job, whether that is modeling a catalog, gating a feature at runtime, or wiring webhooks.

The split between advisory and implementation is the most useful design decision here: stigg-pricing-expert helps pick a monetization model, and stigg-pricing-modeling builds it once the model is chosen, so the agent does not skip the strategy step or, conversely, keep deliberating when it is time to build.

For builders, the MCP-first posture matters. Catalog work runs through the Stigg MCP rather than hand-written REST, and every skill searches live docs first, which is what keeps a pricing integration from going stale mid-conversation.

## Usage

| You say | What happens |
|---|---|
| "Gate this feature with Stigg" | stigg-entitlements wires hasAccess checks and usage reporting at runtime. |
| "Monetize with credits" | stigg-credits defines a credit currency, grants and consumption mapping. |
| "Create a plan with usage-based pricing" | stigg-pricing-modeling builds the feature, plan and pay-as-you-go charge. |
| "How should I charge for this" | stigg-pricing-expert asks value-metric questions and maps to a model. |
| "Set up Stigg MCP in Claude Code" | stigg-mcp connects the client to the Stigg MCP server. |
| "Implement freemium end to end" | stigg-recipes runs the composed workflow across the relevant pillars. |

## Verification

Confirm the skills landed, then probe the umbrella SKILL.md on the `master` branch (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/stiggio/skills/master/skills/stigg/SKILL.md
```

The repo's default branch is `master`, not `main`, so keep that branch in any raw URL.

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| stigg-entitlements | Pass | Pass | Pass |
| stigg-credits | Pass | Pass | Warn |
| stigg-pricing-modeling | Pass | Pass | Pass |
| stigg-recipes | Pass | Pass | Pass |
| stigg-api | Pass | Pass | Warn |
| stigg | Pass | Pass | Warn |
| stigg-webhooks | Pass | Pass | Pass |
| stigg-subscriptions | Pass | Pass | Warn |
| stigg-pricing-expert | Pass | Pass | Pass |
| stigg-widgets | Pass | Pass | Warn |
| stigg-mcp | Pass | Pass | Fail |
| stigg-governance | Pass | Pass | Warn |
| stigg-sp | Pass | Pass | Warn |
| stigg-contracts | Pass | Pass | Pass |

The sample covers 14 of 14 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,769 combined installs across 14 indexed listings; 2 GitHub stars; MIT; last pushed 2026-11-01. Counts drift over time.
- Snyk fails on stigg-mcp and warns on stigg-credits, stigg-api, stigg, stigg-subscriptions, stigg-widgets, stigg-governance and stigg-sp; the other six sampled skills are clean across all three scanners.
- The repo uses the `master` branch rather than `main`; keep that branch in any raw URL and in the Verification snippet.
- Most skills assume a Stigg account and server API key; the umbrella skill documents the account and key prerequisites.
- The skills are maintained by the Stigg team, but the repo itself is small (2 stars), so treat adoption as early-stage vendor-provided material.

## Related

- [Credyt AI Tools - Usage-Based Billing Setup](/hermes/skills/catalog/credyt-ai-tools-setup)
- [Dodo Payments Skills - Billing and Checkout](/hermes/skills/catalog/dodopayments-skills-setup)
- [Stripe Link CLI Skills - Agent Payments Setup](/hermes/skills/catalog/stripe-link-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always load the umbrella `stigg` skill first; it carries routing, the search-first rule and the account prerequisites.
- Use stigg-pricing-expert to pick the model, then stigg-pricing-modeling to build it; do not conflate the two.
- Enable auto-update for the stigg-marketplace so all skills move together when a new version releases.
- For catalog work, prefer the MCP path over hand-written REST calls.
- Keep the runtime gating in stigg-entitlements separate from subscription lifecycle work in stigg-subscriptions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
