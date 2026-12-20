---
title: "Portaly Skills - Creator Payment and Product Setup"
description: "portaly-ai/portaly-skills: 0.9K combined installs across 11 listings; Portaly creator payments, digital products, email and analytics skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/portaly-ai-portaly-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "payments", "creator commerce", "email", "analytics"]
---

# Portaly Skills - Setup Guide

**Source:** [portaly-ai/portaly-skills](https://www.skills.sh/portaly-ai/portaly-skills) via skills.sh - 0.9K combined installs across 11 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-12-19, eight skills under `skills/` with per-skill references and scripts (59 files).
**Category:** Creator commerce integrations
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 24 Pass, 5 Warn, 4 Fail.

Portaly Skills is a set of AI agent skills for Portaly creators, wrapping the Portaly open APIs for subscription payments, digital products, email, discount codes and buyer promotion. The skills are built for vibe-coding agents, with callback-signature conformance vectors shipped in Python, Node.js and Go.

The collection is oriented around one decision point: an `portaly-overview` skill routes the agent to the right integration skill, and each integration skill carries explicit triggers, test-mode notes and prerequisites. Three listings in the index, `portaly-user`, `portaly-analytics` and `portaly-sentry`, were later removed from the repository as unused, but they still carry install counts.

## Installation

The README installs the full set or a single skill through the Skills CLI:

```bash
npx skills add portaly-ai/portaly-skills
npx skills add portaly-ai/portaly-skills --skill portaly-payment
```

Update installed skills with:

```bash
npx skills update
npx skills update portaly-payment
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| portaly-payment | 402 | Portaly Payment hosted checkout, subscription plans, discount codes and callback verification. |
| portaly-product | 79 | Digital products checkout with hosted payment, bundles and signed webhooks. |
| portaly-overview | 68 | Orientation across Portaly's open APIs and which skill to install next. |
| portaly-email | 64 | Send email from your own domain through Portaly's email API. |
| portaly-user | 64 | Syncs and manages application users in Portaly Vibe (removed from the current tree). |
| portaly-analytics | 55 | Installs GA4 and connects analytics to Portaly (removed from the current tree). |
| portaly-sentry | 53 | Security and reliability health check on a Portaly payment integration (removed). |
| portaly-affiliate | 31 | Buyer promotion so a creator's customers earn commission for referrals. |
| portaly-review | 16 | Embeds Portaly's hosted verified-buyer review widget on a merchant's site. |
| portaly-email-mcp | 13 | Newsletter assistant through Portaly's Email MCP tools. |
| portaly-payment-integration | 13 | Lean team integration using a merchant-issued integration-scope API key. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Creator commerce has sharp failure modes: a renewal callback that never arrives, a test card that never renews, a refund that is silently blocked. Portaly Skills encodes those edge cases directly, so the agent knows which test card to use, where test orders land and why a yearly plan defers disbursement before it writes a broken integration.

The conformance-vector pattern is the transferable piece. Each payment skill ships signed-callback verification vectors with production-derived examples in multiple languages, turning a security-critical check into a test the agent can run instead of a string the agent has to trust.

The drift between the index and the tree is a useful reminder: three listings still carry install counts after being removed from the repository, so the live tree, not the listing, is the source of truth.

## Usage

| You say | What happens |
|---|---|
| "Add subscription checkout to my app" | Loads `portaly-payment` and walks merchant setup, plans and checkout sessions. |
| "Which Portaly skill do I need?" | Loads `portaly-overview` and routes you to the right integration skill. |
| "Sell my digital product from my own site" | Loads `portaly-product` and builds the hosted checkout with bundles. |
| "Send transactional email through Portaly" | Loads `portaly-email` and configures the API key and sending domain. |
| "Verify my payment callback is safe to ship" | Loads `portaly-sentry` and runs the pre-deploy health check. |
| "Set up an affiliate program for my product" | Loads `portaly-affiliate` and configures the referral promotion. |
| "Write my newsletter and report results" | Loads `portaly-email-mcp` and drafts, sends and reads open and click data. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/portaly-ai/portaly-skills/main/skills/portaly-payment/SKILL.md | head -12
```

After installing, confirm the skill directory landed in your agent's skills directory. Note that `portaly-user`, `portaly-analytics` and `portaly-sentry` no longer have matching directories in the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| portaly-payment | Pass | Pass | Fail |
| portaly-product | Pass | Pass | Warn |
| portaly-overview | Pass | Pass | Warn |
| portaly-email | Pass | Pass | Fail |
| portaly-user | Pass | Pass | Fail |
| portaly-analytics | Pass | Pass | Warn |
| portaly-sentry | Pass | Pass | Pass |
| portaly-affiliate | Pass | Pass | Warn |
| portaly-review | Pass | Pass | Pass |
| portaly-email-mcp | Pass | Pass | Warn |
| portaly-payment-integration | Pass | Pass | Fail |

The sample covers all 11 indexed listings. Every skill carries a Pass on the Gen Agent Trust Hub and on Socket, but four carry a Snyk Fail: `portaly-payment`, `portaly-email`, `portaly-user` and `portaly-payment-integration`. These are the money-moving and email-sending paths, so review the Snyk findings before wiring them into production.

## Limitations

- Snapshot data, verified 2026-12-19: 858 combined installs across 11 indexed listings; 2 GitHub stars; MIT license; last pushed 2026-12-19. Counts drift over time.
- Three indexed listings (`portaly-user`, `portaly-analytics`, `portaly-sentry`) were removed from the repository as unused, so their skills no longer exist in the current tree.
- Four sampled skills carry a Snyk Fail, concentrated in the payment and email integrations.
- Several skills are Taiwan-account-specific or plan-gated (for example Email MCP needs the Premium Plus plan).

## Related

- [WeChat Pay Skills - Chinese Payments Setup](/hermes/skills/catalog/wechatpay-skills-setup)
- [Anthropic Healthcare Skills - Clinical Workflow Suite Setup](/hermes/skills/catalog/anthropic-healthcare-skills-setup)
- [PostHog Instrumentation Skill - Analytics and Feature Flags](/hermes/skills/catalog/posthog-instrumentation-skill-setup)
- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `portaly-overview` so the agent routes to the right integration instead of guessing.
- Use the test card the payment skill names, and expect test purchases to skip email and revenue reporting.
- Run `portaly-sentry` before deploying any payment integration; it shares the same API contract as `portaly-payment`.
- Keep the merchant-scope key out of chat and in the environment; the integration-scope key cannot manage plans or refunds.
- Re-check the Snyk verdicts on the payment and email skills before shipping, since they carry the only Fails in the set.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
