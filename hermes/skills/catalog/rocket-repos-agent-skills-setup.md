---
title: "Rocket Repos Agent Skills - Amazon Associates Setup"
description: "rocket-repos/agent-skills: 0.2K combined installs across 1 listing; Amazon Associates guidance for commission optimization and link strategies."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rocket-repos-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "amazon associates", "affiliate marketing", "monetization"]
---

# Rocket Repos Agent Skills - Setup Guide

**Source:** [rocket-repos/agent-skills](https://www.skills.sh/rocket-repos/agent-skills) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-11-03, one skill at `amazon-associates/SKILL.md` alongside the README, 2 files.
**Category:** Amazon Associates affiliate marketing
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skill, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

rocket-repos/agent-skills is a small collection of skills for Claude Code and other AI agents, each providing domain-specific knowledge in a structured markdown format. The repository currently holds a single public skill, amazon-associates, for the Amazon Associates affiliate program.

The repository's `conformidade` plugin (marketplace `rocketcode`) moved to a private Rocket Code repository, so only the public skill remains here.

## Installation

The README documents no `npx skills add` line. It says to add the skill to `~/.claude/skills/` or reference it in a project's `.claude/skills/` folder. The skills.sh listing command is `npx skills add rocket-repos/agent-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| amazon-associates | 179 | Amazon Associates affiliate guidance: commission optimization, link strategies and compliance requirements. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This is a single-skill package: amazon-associates guidance for the Amazon Associates affiliate program. It packages commission optimization, link strategies and compliance requirements into one skill an agent loads when the work involves affiliate marketing, product reviews or Amazon affiliate content.

For a Hermes agent doing ecommerce or content work, the value is the compliance layer: Amazon Associates has specific disclosure and linking rules, and the skill keeps the agent on the right side of them instead of improvising. It is a small, low-activity package, so treat it as a reference rather than a maintained toolkit.

## Usage

| You say | What happens |
|---|---|
| "Set up my Amazon Associates affiliate links" | Loads amazon-associates and applies the link strategy and compliance rules. |
| "Optimize my affiliate commissions" | Loads amazon-associates and applies commission optimization guidance. |
| "Write a compliant product review with affiliate links" | Loads amazon-associates and keeps the disclosure and linking on the right side of the program rules. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rocket-repos/agent-skills/main/amazon-associates/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| amazon-associates | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listing, with 3 Pass and no Warn or Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-31: 179 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-11-03. Counts drift over time.
- The repository has no LICENSE file even though the README states MIT, so treat licensing as unclear until the owner adds one.
- A single skill (amazon-associates) with 0 stars; a very small, low-activity package.
- The README's `conformidade` plugin moved to a private Rocket Code repository, so only public skills remain here.

## Related

- [Affonso Agent Skills - Affiliate Program Suite Setup](/hermes/skills/catalog/affonso-io-agent-skills-setup)
- [Amazon Pro Skills - Amazon Seller Skill Suite Setup](/hermes/skills/catalog/jaygptpro-amazon-pro-skills-setup)
- [Nexscope E-Commerce Skills - Shopify, Etsy, TikTok](/hermes/skills/catalog/nexscope-ecommerce-skills-setup)
- [AFA DTC Skills - Ecommerce Operator Setup](/hermes/skills/catalog/afa-dtc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load amazon-associates before writing product reviews or affiliate content so links carry the right tags and disclosures.
- Treat licensing as unclear: the README says MIT but the repository has no LICENSE file.
- Copy the single SKILL.md into `~/.claude/skills/` since the README documents no skills CLI install.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
