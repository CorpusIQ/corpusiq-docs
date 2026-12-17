---
title: "BoldSign eSignature Skills - Integration Code Setup"
description: "boldsign/boldsign-esignature-skills: 0.4K combined installs across 1 listing; eSignature integration guidance for .NET, Node, Python and PHP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/boldsign-boldsign-esignature-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "esignature", "boldsign", "document signing", "api integration"]
---

# BoldSign eSignature Skills - Setup Guide

**Source:** [boldsign/boldsign-esignature-skills](https://www.skills.sh/boldsign/boldsign-esignature-skills) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-15, skill at BoldSign/SKILL.md with references/stacks and references/workflows; the tree also carries a boldsign-contract-sending skill that is not indexed.
**Category:** eSignature and document signing integration
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

boldsign/boldsign-esignature-skills gives an agent stack-specific guidance and code scaffolding for integrating BoldSign eSignature into .NET, Node.js, Python and PHP applications. The indexed BoldSign skill covers sending documents for signature, embedded signing and sending flows, webhook handling with HMAC verification, template-based workflows, multi-signer and sequential signing, and multi-tenant SaaS patterns using Sender Identities.

The repo packages the BoldSign/ skill folder with a root SKILL.md entrypoint plus reference files for each stack and workflow, and ships tested starter recipes for Express, Flask, PHP and ASP.NET Core. A second skill, boldsign-contract-sending (sending documents through the BoldSign MCP server with per-signer confirmation and preview), lives in the tree but is not part of the indexed listing.

## Installation

The README documents a manual install rather than an npx skills line. Copy the skill folder into your agent's skills directory:

```bash
cp -R BoldSign /mnt/skills/user/boldsign-esignature/
```

Adjust the target path if your agent environment uses a different skills directory. The skills.sh listing command is:

```bash
npx skills add boldsign/boldsign-esignature-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| BoldSign | 419 | Integrate BoldSign eSignature: send documents for signature, embedded signing and sending, webhooks with HMAC verification, templates, Sender Identities for multi-tenant SaaS, and stack-specific code in Node.js, TypeScript, Python, .NET/C# or PHP. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Signing is contract-bound and compliance-heavy, and getting the integration wrong means silent failures in legal workflows. This skill keeps an agent on the vendor's intended path: it distinguishes sandbox from live, OAuth from Sender Identities, and webhooks from polling, and it warns against skipping HMAC verification.

For Hermes builders the value is breadth. One skill covers four language stacks plus embedded signing and multi-tenant patterns, so an agent can scaffold a correct integration without hunting through API documentation per language. The reference recipes give a runnable starting point to diff against, which shortens the gap between a generated snippet and a working endpoint.

## Usage

| You say | What happens |
|---|---|
| `Send a PDF for signature using BoldSign in .NET C#. Use API Key auth.` | Generates the .NET/C# send-document flow with API key authentication. |
| `Add a BoldSign webhook handler for ASP.NET Core.` | Produces a webhook handler with HMAC verification wiring. |
| `Generate an embedded signing link so signers can sign inside my app.` | Scaffolds the embedded signing flow for the chosen stack. |
| `Set up a 3-party NDA with sequential signing in C#.` | Builds a multi-signer, sequential-signing workflow from a template. |
| `Show me the Node.js flow for sending a document from a template.` | Generates the template-based send flow in Node.js. |
| `How do I set up Sender Identities for a multi-tenant SaaS app?` | Explains Sender Identities versus OAuth and the multi-tenant pattern. |

## Verification

Probe the SKILL.md before installing. The entrypoint at BoldSign/SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/boldsign/boldsign-esignature-skills/main/BoldSign/SKILL.md | head -20
```

The repo also ships a boldsign-contract-sending skill and starter recipes under recipes/ for Node.js, Python, PHP and .NET, so the integration guidance is backed by runnable reference apps.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| BoldSign | Pass | Pass | Fail |

The sample covers 1 of 1 indexed listings. The BoldSign skill carries Pass on the Gen Agent Trust Hub and Socket but Fail on Snyk, so review the Snyk finding before adopting the skill in a production pipeline.

## Limitations

- Snapshot data, verified 2026-12-16: 419 combined installs across 1 indexed listing; 1 GitHub star; MIT; last pushed 2026-12-15. Counts drift over time.
- Single-skill, single-maintainer repo with one star: the integration guidance is early-stage scaffolding rather than a mature library.
- The README has no npx skills line; manual folder copy is the documented path, and the skills.sh listing command is the only one-liner.
- The boldsign-contract-sending skill in the tree is not indexed, so its install count is not tracked here.
- Generated output is scaffolding: review it, wire it into your application, and test end to end; start in the Sandbox before switching to Live.
- Webhook-based status handling is preferred over polling, and HMAC verification should not be skipped.

## Related

- [K2F - Document Generation Skills Setup](/hermes/skills/catalog/k2f-setup)
- [Claude Office Skills Suite - Business Document Skills](/hermes/skills/catalog/claude-office-skills-suite-setup)
- [Apifox CLI Skills - API Design and Test Automation Setup](/hermes/skills/catalog/apifox-cli-skills-setup)
- [Dodo Payments Skills - Billing and Checkout](/hermes/skills/catalog/dodopayments-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start in the BoldSign Sandbox environment and only switch to Live after end-to-end testing.
- Prefer webhooks over polling for status updates, and always verify webhook HMAC signatures.
- Use the recipes/ starter apps (Express, Flask, PHP, ASP.NET Core) as a baseline for your own integration.
- For multi-tenant SaaS, use Sender Identities rather than OAuth when the signing context is per-tenant.
- Review the Snyk finding on the security page before adopting the skill in production.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
