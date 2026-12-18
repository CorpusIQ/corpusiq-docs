---
title: "KaloPilot Skill - TikTok Ecommerce Data Setup"
description: "sailtonight/kalopilot-skill: 1.1K combined installs across 1 listing; query TikTok Shop e-commerce data through the KaloPilot analytics agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sailtonight-kalopilot-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "tiktok shop", "ecommerce analytics"]
---

# KaloPilot Skill - Setup Guide

**Source:** [sailtonight/kalopilot-skill](https://www.skills.sh/sailtonight/kalopilot-skill) via skills.sh - 1.1K combined installs across 1 indexed listing; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 11 stars, MIT license, `main` branch, last pushed 2026-08-17, a single skill at the repo root SKILL.md with seven references/ files and a scripts/pilot.sh helper (11 files).
**Category:** TikTok Shop / e-commerce analytics
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

KaloPilot Skill is a single-listing skill that routes natural-language questions about TikTok Shop data to KaloPilot, an AI analytics agent with 20+ data tools. It covers products, shops, creators, videos, livestreams and categories across all TikTok Shop regions, including the US, UK, Indonesia, Thailand and Vietnam.

Ask a question and the skill forwards it to KaloPilot's agent, which returns rankings, sales trends, GMV and conversion data. The skill supports multi-turn conversations and saves your KaloData token on first use.

## Installation

```bash
npx skills add https://github.com/sailtonight/kalopilot-skill --skill kalopilot
```

The skill needs a KaloData account with API access. On first use it walks through the token setup and saves the token for you. To set it up by hand:

```bash
mkdir -p ~/.kalopilot
echo -n "your-token-here" > ~/.kalopilot/token
chmod 600 ~/.kalopilot/token
```

Find the token at kalodata.com/pilot: click Connect OpenClaw in the bottom-left of the sidebar and copy the string under Current Account Token.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kalopilot | 1,113 | Querying TikTok Shop e-commerce data across products, shops, creators, videos, livestreams and categories. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

TikTok Shop data is fragmented across rankings, sales trends, creator performance and livestream metrics, and pulling it together usually means hand-written API calls. KaloPilot collapses that into one natural-language interface, and this skill gives the agent the routing and token handling to use it.

For an agent that writes e-commerce copy, picks products or reports on a market, the skill turns a one-line question into structured answers and keeps context across follow-ups. The manual token path is also explicit, so a builder can wire the credential without pasting it into a prompt.

## Usage

| You say | What happens |
|---|---|
| "What are the top-selling products in the US this week?" | Queries KaloPilot for product rankings and sales trends in the US region. |
| "Which creators drive the most sales in Beauty?" | Returns creator performance, GMV and follower data for the Beauty category. |
| "Show me trending categories in Southeast Asia" | Returns category market size, growth trends and competition for the region. |
| "Which shops grew revenue fastest last month?" | Returns store rankings, revenue, product mix and growth metrics. |
| "What viral videos are converting for this product?" | Returns viral product video engagement and conversion analysis. |
| "How are competitor livestreams performing?" | Returns live sales, viewer metrics and product performance. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sailtonight/kalopilot-skill/main/SKILL.md | head -12
```

After installing, confirm the token file exists and is readable only by its owner (read the filename, never the value):

```bash
ls -l ~/.kalopilot/token
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kalopilot | Pass | Pass | Fail |

The sample covers 1 of 1 indexed listings. The skill carries Pass on the Gen Agent Trust Hub and Socket, and a single Fail on Snyk; review the Snyk page and the skill's scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-17: 1,113 combined installs across 1 indexed listing; 11 GitHub stars; MIT license; last pushed 2026-08-17. Counts drift over time.
- The skill is a thin routing layer over the KaloPilot service; it needs a KaloData account and API token to return any data.
- It is framed as a Claude skill, but any SKILL.md-capable agent can read the routing and reference files.
- TikTok Shop data availability depends on KaloPilot's regional coverage and your account entitlement.

## Related

- [Nexscope E-Commerce Skills - Shopify, Etsy, TikTok](/hermes/skills/catalog/nexscope-ecommerce-skills-setup)
- [TikTok Video Skills - Short-Form Video Suite Setup](/hermes/skills/catalog/tiktok-video-skills-setup)
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask follow-up questions; the skill keeps context across turns.
- Let the skill save the token on first use instead of configuring it by hand.
- If you set the token by hand, chmod 600 the file and never echo its value.
- Confirm your KaloData account has API access before relying on the skill.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
