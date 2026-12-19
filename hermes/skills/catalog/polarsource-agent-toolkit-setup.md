---
title: "Polar Agent Toolkit - Billing and Payments Skills Setup"
description: "polarsource/agent-toolkit: 0.9K combined installs across 6 listings; Polar payment skills for checkouts, billing config and migrations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/polarsource-agent-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "billing", "payments", "monetization", "stripe"]
---

# Polar Agent Toolkit - Setup Guide

**Source:** [polarsource/agent-toolkit](https://www.skills.sh/polarsource/agent-toolkit) via skills.sh - 0.9K combined installs across 6 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 10 stars, MIT license, `main` branch, last pushed 2026-12-08, six skills at `skills/<name>/SKILL.md` with `references/` subdirectories, plus Claude, Cursor and OpenAI plugin manifests and MCP config (39 files).
**Category:** Payments / billing infrastructure agent plugin
**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 12 Pass, 2 Warn, 4 Fail.

Polar Agent Toolkit is Polar's plugin for AI coding agents. It connects an agent to Polar, the open-source payment infrastructure platform, so it can set up products, checkouts, customer portals and webhooks, test them against the Polar sandbox, and migrate from Stripe Billing, Paddle or Lemon Squeezy.

The skills follow the Agent Skills format, so they work in agents that do not support plugins. The suite also ships two OAuth MCP servers (`polar` and `polar-sandbox`) and install paths for Claude Code, ChatGPT, Codex, Cursor, Gemini CLI and Antigravity, with the Polar CLI as the quickest setup.

## Installation

The quickest path is the Polar CLI, which detects Claude Code, Codex and Cursor and sets each up with the plugin, MCP server and skills:

```bash
npm install -g @polar-sh/cli
polar agent setup
```

For Claude Code:

```text
/plugin install polar --marketplace polarsource/agent-toolkit
```

For Gemini CLI:

```bash
gemini extensions install https://github.com/polarsource/agent-toolkit
```

For other agents, install the skills directly:

```bash
npx skills add https://github.com/polarsource/agent-toolkit
```

Then connect the MCP server by following the Polar MCP guide for your client.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| polar-integration | 301 | Add Polar billing to a TypeScript/JavaScript app with `@polar-sh/sdk`: Checkout, Customer Portal and Webhooks endpoints across many frameworks. |
| polar-testing | 222 | Test a Polar integration against the sandbox: test cards, local webhooks with the Polar CLI, mocks and CI. |
| setup-polar | 169 | Interactive onboarding wizard: connects the MCP server, creates an organization and a first product, then hands off. |
| polar-migration | 130 | Guide a migration to Polar from Stripe Billing, Paddle or Lemon Squeezy, including running both systems during transition. |
| polar-config | 17 | Manage the billing catalog as code with `polar.config.ts` or `polar.config.json` and `polar config validate/draft/publish`. |
| polar-config-ci | 14 | Set up CI for a billing config: comment changes on pull requests and draft or publish on merge. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Billing integration is one of the highest-friction areas for an agent because it spans code, configuration and a live third-party service. Polar's toolkit splits that into six skills: an onboarding wizard, integration code, catalog-as-code, CI, testing and migration. A Hermes agent can pick the one stage it is on instead of reading the whole Polar docs.

Two ideas generalize beyond Polar. The catalog-as-code pattern in polar-config, where products, prices and meters live in a version-controlled config validated and published with a CLI, makes billing changes reviewable. And polar-testing's sandbox-first discipline, test cards, local webhook listening and fixtures before touching real money, is the right default for any agent that will ever run payment code.

## Usage

| You say | What happens |
|---|---|
| "Add Polar checkout to my Next.js app" | polar-integration adds Checkout, Customer Portal and Webhooks endpoints with `@polar-sh/sdk`. |
| "Set up Polar from scratch" | setup-polar connects the MCP server, creates an organization and a first product. |
| "Test my checkout without real payments" | polar-testing uses the sandbox, Stripe test cards and local webhooks. |
| "Migrate us from Stripe Billing" | polar-migration plans the move, maps products and prices, and runs both systems during transition. |
| "Make our pricing live in code" | polar-config validates, drafts and publishes the billing config. |
| "Show me what this PR changes in billing" | polar-config-ci comments the config diff on the pull request. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/polarsource/agent-toolkit/main/skills/setup-polar/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/polarsource/agent-toolkit/main/skills/polar-integration/SKILL.md | head -8
```

After installing, run `polar agent setup --status` to confirm the plugin, MCP server and skills are configured.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| polar-integration | Pass | Pass | Fail |
| polar-testing | Pass | Pass | Fail |
| setup-polar | Pass | Pass | Fail |
| polar-migration | Pass | Pass | Warn |
| polar-config | Pass | Pass | Fail |
| polar-config-ci | Pass | Pass | Warn |

The sample covers all 6 indexed listings. All six carry Pass on the Gen Agent Trust Hub and Socket, but four carry a Snyk Fail (polar-integration, polar-testing, setup-polar, polar-config) and two carry a Snyk Warn. The plugin itself ships only instructions and MCP config and runs no scripts or hooks, but the skills run Polar CLI and npm installs, and the MCP servers read and change data in the Polar organization you authorize.

## Limitations

- Snapshot data, verified 2026-12-18: 853 combined installs across 6 indexed listings; 10 GitHub stars; MIT license; last pushed 2026-12-08. Counts drift over time.
- The MCP servers are OAuth-gated and read and change live Polar data within the permissions you grant.
- The Polar CLI installed by setup-polar and polar-testing sends one anonymous telemetry event per command; opt out with `POLAR_CLI_TELEMETRY_OPTOUT=1`.
- Four of six skills carry a Snyk Fail; review the dependency graphs before production use.
- polar-migration may read your existing Stripe, Paddle or Lemon Squeezy billing data with your own keys.

## Related

- [AvdLee Swift Testing Skill - XCTest Migration Setup](/hermes/skills/catalog/avdlee-swift-testing-agent-skill-setup)
- [Awesome Android Agent Skills - Compose and Kotlin Setup](/hermes/skills/catalog/awesome-android-agent-skills-setup)
- [NextStage Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/nextstage-brasil-skills-setup)
- [ara.so OpenClaw Config - Agent Operations Setup](/hermes/skills/catalog/adisinghstudent-ara-so-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `polar agent setup --status` to confirm what is configured before relying on the skills.
- Start against `polar-sandbox`, not the live server, and use Stripe test cards for checkouts.
- Keep the billing catalog in `polar.config.ts` so product and price changes are reviewable in pull requests.
- Run `polar webhook listen` and `polar webhook trigger` from polar-testing to validate webhook handling locally.
- Opt out of CLI telemetry with `POLAR_CLI_TELEMETRY_OPTOUT=1` if you want zero events.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
