---
title: "Paddle Agent Skills - Billing Integration Suite Setup"
description: "paddlehq/paddle-agent-skills: 1.6K combined installs across 14 listings; step-by-step guidance for common Paddle Billing integration tasks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/paddlehq-paddle-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "billing", "payments", "saas", "paddle"]
---

# Paddle Agent Skills - Setup Guide

**Source:** [paddlehq/paddle-agent-skills](https://www.skills.sh/paddlehq/paddle-agent-skills) via skills.sh - 1.6K combined installs across 14 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 10 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-21, 14 skills at `skills/<name>/SKILL.md` mirrored into `providers/{claude,codex,cursor}/plugin/skills/` (87 files).
**Category:** Billing / payments integration
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 33 Pass, 6 Warn, 3 Fail.

Paddle is a developer-first merchant of record, and this repo is its official agent-skills collection for sellers integrating Paddle Billing into their products. Each skill carries step-by-step guidance for one common integration task, so an agentic coding tool gains the instructions to wire up checkout, webhooks, subscriptions, catalog setup and usage-based billing.

The skills are written for Paddle Billing only, not Paddle Classic. The same skills are mirrored into provider plugin folders for Claude Code, Codex and Cursor, and the plugins wire up three MCP servers (docs, sandbox and live) that the skills call at runtime.

## Installation

As a Claude Code plugin:

```text
/plugin marketplace add PaddleHQ/paddle-agent-skills
/plugin install paddle@paddle-agent-skills
```

As a Codex plugin:

```sh
codex plugin marketplace add PaddleHQ/paddle-agent-skills
```

As a Gemini CLI extension:

```sh
gemini extensions install PaddleHQ/paddle-agent-skills
```

The skills also work in any agentic tool that supports the agent-skills format via the skills CLI:

```sh
pnpm dlx skills add https://developer.paddle.com/
```

The skills.sh listing command is `npx skills add paddlehq/paddle-agent-skills`; the README instead points the skills CLI at `https://developer.paddle.com/`. The sandbox MCP server needs a Paddle sandbox API key, set with `/plugin configure paddle@paddle-agent-skills` in Claude Code or exported as `PADDLE_SANDBOX_API_KEY` for Codex and Gemini.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| paddle-checkout-web | 164 | Add a Paddle Checkout (overlay or inline) to a Next.js app with event handling and customer pre-fill. |
| paddle-webhooks | 163 | Receive and verify Paddle webhooks in a Next.js Route Handler with idempotency and retry handling. |
| paddle-sandbox-testing | 161 | Exercise the integration end-to-end in the Paddle sandbox with test cards and the webhook simulator. |
| paddle-catalog-setup | 156 | Create the Paddle products and prices the other skills depend on. |
| paddle-subscription-sync | 154 | Mirror Paddle subscription and customer state into your database via webhooks. |
| paddle-customer-portal | 146 | Mint customer portal sessions so users self-serve subscriptions, payment methods and invoices. |
| paddle-pricing-pages | 145 | Render country-localized prices with Paddle.PricePreview() and billing frequency toggles. |
| paddle-subscription-cancel | 142 | Build a cancel-at-end-of-period flow with ownership checks and webhook reconciliation. |
| paddle-subscription-update | 139 | Upgrade, downgrade or change subscription items with proration handling. |
| paddle-billing-history | 139 | Show authenticated customers their past Paddle transactions with invoice download links. |
| paddle-onboarding | 46 | Check account onboarding status against the go-live checklist and fix gaps the API allows. |
| paddle-usage-based-billing | 42 | Add usage-based billing to a Next.js app with meters, allowances and usage events. |
| paddle-migrate-lemon-squeezy | 32 | Move a Lemon Squeezy integration to Paddle: audit, map catalog and webhooks, rebuild license keys. |
| paddle-usage-based-billing-ui | 7 | Show customers live usage balances with @paddle/usage-billing-react components. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Billing integrations are high-stakes and fiddly: webhook signature verification, idempotency, proration and sandbox-to-live parity are exactly the details an agent gets wrong without guidance. Paddle ships those as loadable skills, so the agent follows a vetted path instead of improvising against an SDK reference.

The provider-mirroring design is worth noting: one source of truth under `skills/`, synced into Claude Code, Codex and Cursor plugin folders by a script, so the same skill content stays consistent across tools. The three-MCP layout (docs, sandbox, live) also shows a clean separation of read-only docs from keyed sandbox and OAuth-gated live access, which keeps destructive live changes behind an explicit prompt.

## Usage

| You say | What happens |
|---|---|
| "Verify a Paddle webhook in Next.js" | Loads paddle-webhooks with Route Handler, idempotency and retry guidance. |
| "Add a checkout to my Next.js app" | paddle-checkout-web adds an overlay or inline checkout with event handling. |
| "Create the products and prices" | paddle-catalog-setup sets up the catalog the other skills depend on. |
| "Test my integration in sandbox" | paddle-sandbox-testing walks test cards, the webhook simulator and local tunnels. |
| "Move off Lemon Squeezy" | paddle-migrate-lemon-squeezy audits the codebase and maps catalog, webhooks and subscribers. |

## Verification

Confirm a skill file exists on the `main` branch before installing. Note the repo directories drop the paddle- prefix used by the listings:

```bash
curl -fsSL https://raw.githubusercontent.com/PaddleHQ/paddle-agent-skills/main/skills/checkout-web/SKILL.md | head -20
```

After installing, run `/plugin configure paddle@paddle-agent-skills` (Claude Code) to store the sandbox key, then ask the agent to verify a webhook in sandbox.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| paddle-checkout-web | Pass | Pass | Fail |
| paddle-webhooks | Pass | Pass | Warn |
| paddle-sandbox-testing | Pass | Pass | Warn |
| paddle-catalog-setup | Pass | Pass | Pass |
| paddle-subscription-sync | Pass | Pass | Warn |
| paddle-customer-portal | Pass | Pass | Pass |
| paddle-pricing-pages | Pass | Pass | Pass |
| paddle-subscription-cancel | Pass | Pass | Warn |
| paddle-subscription-update | Pass | Pass | Warn |
| paddle-billing-history | Pass | Pass | Pass |
| paddle-onboarding | Pass | Pass | Fail |
| paddle-usage-based-billing | Pass | Pass | Warn |
| paddle-migrate-lemon-squeezy | Pass | Pass | Fail |
| paddle-usage-based-billing-ui | Pass | Pass | Pass |

The sample covers all 14 indexed listings. Every skill carries a Pass on the Gen Agent Trust Hub and Socket, and the splits sit in Snyk: 6 Warn and 3 Fail (paddle-checkout-web, paddle-onboarding, paddle-migrate-lemon-squeezy). Review the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 1,636 combined installs across 14 indexed listings; 10 GitHub stars; Apache-2.0 license; last pushed 2026-12-21. Counts drift over time.
- The skills.sh listing names carry a paddle- prefix (paddle-checkout-web), but the repo's skill directories drop it (skills/checkout-web/SKILL.md).
- The skills target Paddle Billing only; they do not cover Paddle Classic.
- The sandbox MCP server needs a sandbox API key, and the live server authorizes with OAuth, so setup differs per tool.
- Three skills carry a Snyk Fail; the MCP servers send requests to Paddle hosts, so review the scripts and the security pages before production use.

## Related

- [Credyt AI Tools - Usage-Based Billing Setup](/hermes/skills/catalog/credyt-ai-tools-setup)
- [AAHL Skills - Smart Home & TTS Setup](/hermes/skills/catalog/aahl-skills-setup)
- [WordPress Agent Skills - Audit and Optimize Setup](/hermes/skills/catalog/agent-skills-wordpress-setup)
- [steipete/clawdis - 14 OpenClaw Skills](/hermes/skills/catalog/clawdis-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Default to sandbox; the skills only reach live when you explicitly opt in, so set up the sandbox key first.
- Be explicit about the environment in prompts, for example "create a product in sandbox" versus "in live".
- Use the Paddle CLI (`paddle login --environment sandbox --api-key ...`) when the MCP servers are not connected but the CLI is installed and logged in.
- Mirror the README's provider layout if you vendor these skills; the sync script keeps all three plugin folders identical.
- Run the webhook simulator check from sandbox-testing before shipping any webhook change.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
