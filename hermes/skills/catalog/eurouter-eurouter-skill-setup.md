---
title: "EUrouter Integration Skill - EU/GDPR AI Gateway Setup"
description: "eurouter/eurouter-skill: 0.2K combined installs across 1 listing; OpenAI-compatible AI gateway skill for EU/GDPR compliance and EU data residency."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/eurouter-eurouter-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "ai gateway", "gdpr compliance"]
---

# EUrouter Integration Skill - Setup Guide

**Source:** [eurouter/eurouter-skill](https://www.skills.sh/eurouter/eurouter-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 31, 2026 (evening sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-02-20, one skill under `.claude/skills/eurouter-integration/SKILL.md` with six `references/` files; 8 files.
**Category:** AI gateway integration and EU/GDPR compliance
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

eurouter/eurouter-skill is a single-skill repository that guides developers through integrating EUrouter, an OpenAI-compatible AI gateway built for EU customers who need GDPR compliance. EUrouter routes requests to more than ten providers through one API and adds EU data residency, provider filtering and zero-data-retention controls on top of a drop-in OpenAI-compatible interface.

The skill covers the full integration surface: migrating from OpenAI or OpenRouter by changing only `base_url` and `api_key`, configuring GDPR fields such as `data_residency`, `eu_owned`, `data_collection` and `max_retention_days`, and working with chat completions, embeddings, streaming, tool calling and vision. Code examples ship in Python, Node.js and curl.

## Installation

```bash
npx skills add eurouter/eurouter-skill
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| eurouter-integration | 180 | Guide EUrouter integration: drop-in OpenAI and OpenRouter migration, EU data residency and GDPR configuration, model routing, streaming, tool calling, vision and embeddings. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

GDPR compliance and EU data residency are hard requirements for many European builders, and the OpenAI-compatible surface means an agent can switch a codebase to EUrouter without rewriting its API calls. A Hermes agent pointed at EUrouter gets a single gateway that routes to EU providers with data-residency and retention controls, instead of hand-rolling per-provider compliance.

For an agent writing the integration itself, the skill's references cover the parts that are easy to get wrong: routing rules as reusable compliance policies, provider preferences for data residency, and per-language code examples for the endpoints. The multi-model fallback guidance adds resilience for production workloads.

## Usage

| You say | What happens |
|---|---|
| "Help me integrate EUrouter into my Python app" | Walks through changing `base_url` and `api_key` with the Python example. |
| "Set up EUrouter with strict GDPR compliance" | Configures `data_residency`, `eu_owned`, `data_collection` and `max_retention_days`. |
| "Migrate my OpenAI calls to EUrouter" | Applies the drop-in migration, keeping the rest of the call unchanged. |
| "Route my requests to EU providers only" | Applies routing rules and provider preferences for EU residency. |
| "Show me EUrouter streaming with EU data residency" | Returns the streaming example with residency controls enabled. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/EUrouter/eurouter-skill/main/.claude/skills/eurouter-integration/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| eurouter-integration | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings, with 3 Pass and no Warn or Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-31: 180 combined installs across 1 indexed listing; 5 GitHub stars; no LICENSE file; last pushed 2026-02-20. Counts drift over time.
- The README declares MIT, but the tree carries no LICENSE file and GitHub reports no license; confirm the license before redistributing.
- The repository was last pushed 2026-02-20, so it may lag behind the current EUrouter API.
- The skill assumes an EUrouter account and API key; it does not provision either.
- The skill lives under `.claude/skills/`, so a non-Claude agent must point at that path explicitly.

## Related

- [9Router Skills - AI Gateway and Model Routing Setup](/hermes/skills/catalog/decolua-9router-setup)
- [OmniRoute Skills - Free AI Gateway Setup](/hermes/skills/catalog/funcodingdev-omniroute-setup)
- [New API Skills - AI Gateway Management Setup](/hermes/skills/catalog/quantumnous-skills-setup)
- [Privacy and Data Protection Skills - 282 Procedures](/hermes/skills/catalog/privacy-data-protection-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the drop-in migration: change only `base_url` and `api_key`, then layer compliance flags on after it works.
- Keep `data_residency` and `max_retention_days` explicit for any regulated workload.
- Define routing rules once as a reusable compliance policy instead of per-request.
- Pick the code example that matches your stack: curl, Python or Node.js.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
