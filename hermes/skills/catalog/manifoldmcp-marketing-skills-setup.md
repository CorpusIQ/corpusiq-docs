---
title: "Manifold Marketing Skills - Marketing Data MCP Setup"
description: "manifoldmcp/marketing-skills: 1.0K combined installs across 96 listings; marketing skills over a free hosted data MCP server."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/manifoldmcp-marketing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "marketing", "mcp", "seo", "social media"]
---

# Manifold Marketing Skills - Setup Guide

**Source:** [manifoldmcp/marketing-skills](https://www.skills.sh/manifoldmcp/marketing-skills) via skills.sh - 1.0K combined installs across 96 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-12-21, marketing skills under `skills/` plus per-channel plugins under `plugins/` (391 files).
**Category:** Marketing data, SEO, social and ad-library research via a hosted MCP server
**Quality Tier:** 🟡 Yellow. 20 of 96 sampled skills, 3 scanners each: 40 Pass, 20 Warn, 0 Fail.

Manifold is a free, hosted marketing-data MCP server that gives Claude, ChatGPT or any MCP client live data from Google search, AI answers, Search Console, Google Analytics, Google Maps, Reddit, TikTok, Instagram, YouTube, Facebook, LinkedIn, the ad libraries, the app stores, Amazon and company/people search. The server is hosted at mcp.manifoldmcp.com/mcp and is not open source; this repository holds the plugin manifests and the MIT-licensed marketing skills that run on it.

Each skill covers one area of marketing and carries dated, sourced findings a model would not know from training, plus how to read the live data without being fooled. The skills are flat (one per area) and call the Manifold MCP server for live numbers when the work needs them. A get-started skill writes a shared business context file that every other skill reads first.

## Installation

Install every skill with the skills CLI; then add the connector separately:

```bash
npx skills add manifoldmcp/marketing-skills
```

The skills CLI installs the skills in Claude Code, Codex, Cursor and other supported agents; it does not add the MCP connector. Add the server at https://mcp.manifoldmcp.com/mcp with the steps for your client. In Claude Code the plugin installs skills and connector together:

```text
/plugin marketplace add manifoldmcp/marketing-skills
/plugin install manifold@manifold
```

Then run /mcp to sign in. Signing in creates a workspace with free monthly credits.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| manifold-get-started | 24 | Writing the shared business context file every skill reads, then recommending the skills for your goal. |
| tiktok | 23 | Researching TikTok: search videos, find trends and hooks, read transcripts, audit accounts, plan growth. |
| instagram | 21 | Researching Instagram: search posts and reels, find viral hooks and trends, audit accounts, plan growth. |
| youtube | 19 | Researching YouTube: search videos and channels, get transcripts, find ideas, audit channels. |
| creators | 18 | Finding, vetting and briefing influencers, UGC creators and affiliates on TikTok, Instagram or YouTube. |
| growth-strategy | 17 | Picking channels and building a growth or go-to-market plan, launch plan, calendar and repurposing. |
| facebook | 17 | Researching Facebook pages and groups, auditing pages, mining comments and group threads. |
| competitor-intel | 17 | Competitor analysis, teardowns, ad and messaging side-by-sides, battlecards and monitoring. |
| paid-ads | 16 | Pulling competitor ads from ad libraries, PPC keywords, brand-bidding checks and ad briefs. |
| agency | 16 | Onboarding clients, running prospect audits, and writing client and weekly reports for an agency. |
| voice-of-customer | 15 | Mining pain points, objections and customer language from Reddit, reviews and social comments. |
| technical-seo | 15 | Technical SEO audit of crawl, indexing, redirects, traffic drops and migrations. |
| seo | 15 | Keyword research, rankings, Search Console data, quick wins and content briefs. |
| market-research | 15 | Market size, market maps, demand validation and entry into new markets. |
| linkedin | 15 | Researching LinkedIn posts, topic leaders, buyer posts, formats and hooks. |
| brand-monitoring | 15 | Tracking brand mentions, share of search and awareness across Reddit, social and the web. |

The remaining 80 indexed listings range from 8 to 14 installs.

## Why This Matters for Hermes Agents

Marketing questions are where agents fabricate hardest, because the answer changed after training. Manifold's skills are built explicitly against that: each one carries dated, sourced findings (what a 2025 or 2026 update rewarded, which benchmarks to distrust) and the traps in its own data, then calls the MCP server for live numbers instead of guessing.

For a Hermes builder the interesting part is the split between skills and data. The skills are plain MIT-licensed markdown with no code, no hooks and no installed packages; the heavy lifting is a hosted server reached over Streamable HTTP with OAuth. That is a clean, reviewable pattern for wiring a skill to a live data source, and the README documents exactly what each call sends and what the server keeps.

The get-started skill is also a small lesson in agent onboarding: it writes one shared context file (business, customers, competitors, positioning, goals) that every other skill reads first, so the whole library behaves like one coherent marketer rather than 96 disconnected prompts.

## Usage

| You say | What happens |
|---|---|
| "Does ChatGPT recommend us when people ask for a CRM?" | Routes to ai-search, which checks AI answers for naming and citations. |
| "Find TikTok creators in home fitness under 100k followers" | creators finds and vets creators, with fake-engagement signals and briefs. |
| "What is our main competitor running on Meta right now?" | paid-ads pulls the competitor's ads from the ad libraries. |
| "Heads of marketing at Series A fintechs, with verified emails" | outbound finds leads, enriches contacts and verifies emails. |
| "What do people on Reddit hate about project management tools?" | reddit mines pain points in buyers' words across subreddits. |
| "Where do we rank for our target keywords this week?" | seo pulls rankings and Search Console data, and flags quick wins. |

## Verification

Confirm a skill file exists on the `main` branch, and check the server endpoint:

```bash
curl -fsSL https://raw.githubusercontent.com/manifoldmcp/marketing-skills/main/skills/manifold-get-started/SKILL.md | head -12
```

After installing, run /manifold-get-started: it writes .agents/product-marketing.md from your site and only asks for the gaps. Sign in to the MCP server at https://mcp.manifoldmcp.com/mcp before work that needs live data.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| manifold-get-started | Pass | Pass | Warn |
| tiktok | Pass | Pass | Warn |
| instagram | Pass | Pass | Warn |
| youtube | Pass | Pass | Warn |
| creators | Pass | Pass | Warn |
| growth-strategy | Pass | Pass | Warn |
| facebook | Pass | Pass | Warn |
| competitor-intel | Pass | Pass | Warn |
| paid-ads | Pass | Pass | Warn |
| agency | Pass | Pass | Warn |
| voice-of-customer | Pass | Pass | Warn |
| technical-seo | Pass | Pass | Warn |
| seo | Pass | Pass | Warn |
| market-research | Pass | Pass | Warn |
| linkedin | Pass | Pass | Warn |
| brand-monitoring | Pass | Pass | Warn |
| x-twitter | Pass | Pass | Warn |
| reddit | Pass | Pass | Warn |
| outbound | Pass | Pass | Warn |
| local-seo | Pass | Pass | Warn |

The sample covers 20 of 96 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket, with a Snyk Warn on each. The plugin runs no code on your machine and holds no credentials; the risk surface is the hosted server, so review what each call sends before wiring an account.

## Limitations

- Snapshot data, verified 2026-12-22: 981 combined installs across 96 indexed listings; 5 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- The MCP server is hosted by Manifold and is not open source; only the plugin manifests and skills are MIT-licensed in this repository.
- The skills look things up; they do not post, comment, message, send email or buy anything.
- Tool calls cost Manifold credits (roughly 1.2 to 2.5 US cents each by plan); the skills state a price before running so the agent can cap spend.
- It reads public data and your own Search Console, Bing and Google Analytics; it does not connect ad accounts, CRM or inbox.

## Related

- [Revnu Plugin - Go-to-Market Agent Suite Setup](/hermes/skills/catalog/revnu-plugin-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Boring Marketing Skills - Marketing Operator Suite Setup](/hermes/skills/catalog/boring-marketing-skills-setup)
- [Creative Strategy Skills - Paid Social Ads Suite Setup](/hermes/skills/catalog/creative-strategy-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run /manifold-get-started before any channel skill; the shared context file keeps the whole library coherent.
- Give the agent a budget and it will cap every call; the skill states a price before the first paid one.
- Watch for skill-name collisions; if another plugin uses the same name, prefix with /manifold:seo.
- The one-job plugins (SEO, Reddit, AI Search, Influencers) carry get-started plus the connector, so with the main plugin installed Claude still makes one connection.
- Treat the docs at manifoldmcp.com/docs/tools as the cost source of truth; the skills point at it for what each call spends.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
