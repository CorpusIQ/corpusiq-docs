---
title: "UnifAPI Agents - Marketing Agent Skills Suite Setup"
description: "unifapi-agent/agents: 2.0K combined installs across 47 listings; read-only marketing agents for SEO, AI visibility, local SEO and KOL pricing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/unifapi-agent-agents-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "marketing", "seo", "competitive intelligence"]
---

# UnifAPI Agents - Setup Guide

**Source:** [unifapi-agent/agents](https://www.skills.sh/unifapi-agent/agents) via skills.sh - 2.0K combined installs across 47 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 640 stars, MIT license, `main` branch, last pushed 2026-09-05, skills nested as `skills/<agent>/<skill>/SKILL.md` across role, vertical and platform agent folders, 175 files.
**Category:** Marketing agents (SEO, AI visibility, local SEO, influencer and KOL pricing, social listening, competitive intelligence)
**Quality Tier:** 🟡 Yellow. 20 of 47 sampled skills, 3 scanners each: 37 Pass, 23 Warn, 0 Fail.

UnifAPI Agents is an open-source suite of read-only marketing agents for Claude, ChatGPT, Codex, OpenClaw, Hermes and any MCP client. Each agent is a folder of `SKILL.md` skills over UnifAPI's public-data APIs, connected once through an OAuth MCP server, so there is no API key to paste. The agents research and price from live public data and never post.

The suite spans nine role agents (SEO, AI visibility, local SEO, influencer marketing, content strategy, social listening, social selling, competitive intelligence, and lead and company research), six vertical agents (real estate, med spa, dental, law firm, restaurant, and home services marketing), and eight platform agents (X, LinkedIn, Reddit, TikTok, YouTube, Instagram, Hacker News and Threads). Forty-seven listings are indexed on skills.sh.

## Installation

Connect the public-data MCP server and add the marketing skills. Pick the path your client supports:

```bash
npx skills add unifapi-agent/agents
```

Claude-compatible plugin hosts install the skills and the MCP server together:

```bash
/plugin marketplace add unifapi-agent/agents
/plugin install unifapi@unifapi
```

The MCP server is a remote (streamable HTTP) endpoint at `https://mcp.unifapi.com` using OAuth; a browser sign-in runs on first connect. Codex ships a `.codex-plugin/plugin.json` with the same skills and server, or add the server to `~/.codex/config.toml` and run `codex mcp login unifapi`. Web connectors (Claude, ChatGPT, Perplexity, Grok) point a custom connector at `https://mcp.unifapi.com`. Step-by-step pages for every client live in the `connect/` folder.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unifapi | 60 | Connect the UnifAPI public-data MCP server, discover operations and call social, search, scrape and news APIs over OAuth. |
| kol-pricing | 55 | Price and rank X/Twitter KOLs for creator campaigns from public engagement, audience fit and risk. |
| ai-visibility-audit | 47 | Check whether a brand or domain is cited in AI answers such as AI Overviews, ChatGPT and AI search, and who outranks it. |
| keyword-research | 45 | Turn seed keywords into ranked opportunities, topic clusters and competitor gaps from live SERP and volume data. |
| restaurant-local-buzz | 44 | Audit a venue's local-pack rank, review themes and recent TikTok buzz for its cuisine and category. |
| reddit-community-research | 44 | Map the subreddits, recurring questions and exact language of a niche from public posts and comments. |
| llm-mention-tracking | 44 | Track how often a brand is mentioned across ChatGPT and AI search over a prompt set versus named competitors. |
| instagram | 44 | Read public Instagram profiles, posts, reels, engagement and comments through UnifAPI. |
| creator-shortlist | 44 | Find creators by niche, audience language, recent momentum and platform fit. |
| buying-signal-monitor | 44 | Watch public X and LinkedIn for buying intent and return warm leads anchored to the post that proves them. |

The remaining 37 indexed listings range from 39 to 43 installs.

## Why This Matters for Hermes Agents

Marketing research is a natural agent task, but it usually dies on data access: scraping social platforms is brittle, and per-platform keys add setup friction. This suite collapses that to one OAuth connection, so a Hermes agent gets deterministic read paths for X, Reddit, TikTok, YouTube, Instagram, LinkedIn, Hacker News and Threads behind a single `unifapi` skill.

The agents are built read-only on purpose. They research, price and brief; they never post, DM or upload. That boundary is worth copying in your own agent designs, because it keeps the blast radius of an autonomous marketing agent near zero while still doing real work.

For builders wiring up Hermes, the value is the reuse pattern: role agents own a domain, vertical agents recombine those skills per industry, and platform agents wrap one data source. It is a clean example of a skill suite that scales without duplicating instructions.

## Usage

| You say | What happens |
|---|---|
| "Audit example.com for AI visibility" | Loads ai-visibility-audit and reports whether the domain is cited in AI answers versus competitors. |
| "Research these Instagram creators for a campaign" | Loads instagram to pull public profiles and engagement, then kol-pricing and creator-shortlist for rates and fit. |
| "Who is beating me in the local map pack?" | Loads local-competitor-scan or local-pack-audit and maps the competing listings with their ratings and review counts. |
| "Find buying signals on X and LinkedIn" | Loads buying-signal-monitor and returns warm leads, each tied to the post that shows intent. |
| "Track our brand mentions in ChatGPT over time" | Loads llm-mention-tracking and reports share of voice against named competitors across a prompt set. |
| "Build me a keyword cluster for this niche" | Loads keyword-research and returns ranked opportunities and competitor gaps from live SERP data. |
| "What are patients asking about veneers?" | Loads patient-question-content and ranks the real questions into a content plan. |

## Verification

Confirm the two most-installed skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/unifapi-agent/agents/main/skills/unifapi/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/unifapi-agent/agents/main/skills/seo-agent/keyword-research/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unifapi | Pass | Pass | Warn |
| kol-pricing | Pass | Pass | Warn |
| ai-visibility-audit | Pass | Pass | Warn |
| keyword-research | Pass | Pass | Warn |
| restaurant-local-buzz | Pass | Pass | Warn |
| reddit-community-research | Pass | Warn | Warn |
| llm-mention-tracking | Pass | Pass | Warn |
| instagram | Pass | Pass | Warn |
| creator-shortlist | Pass | Warn | Warn |
| buying-signal-monitor | Pass | Warn | Warn |
| youtube | Pass | Pass | Warn |
| tiktok | Pass | Pass | Warn |
| threads | Pass | Pass | Warn |
| menu-demand-radar | Pass | Pass | Warn |
| local-competitor-scan | Pass | Pass | Warn |
| linkedin-account-research | Pass | Pass | Warn |
| hacker-news | Pass | Pass | Warn |
| dental-reputation-benchmark | Pass | Pass | Warn |
| competitor-profiling | Pass | Pass | Warn |
| x-twitter | Pass | Pass | Warn |

The sample covers 20 of 47 indexed listings, with 37 Pass, 23 Warn and 0 Fail across the three scanners. No sampled skill carries a Fail, but the Warn cells are concentrated in Snyk, and three skills (reddit-community-research, creator-shortlist, buying-signal-monitor) also warn on Socket. The other 27 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 2,008 combined installs across 47 indexed listings; 640 GitHub stars; MIT; last pushed 2026-09-05. Counts drift over time.
- Only 20 of the 47 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The skills are read-only by design; they research and price but cannot post, DM or upload on your behalf.
- Everything routes through the UnifAPI OAuth MCP server, so it needs a browser sign-in on first connect and new workspaces get trial credits.
- Install counts are small and flat (39 to 60 per skill), consistent with a young, single-publisher suite.

## Related

- [AI Marketing Skills - Growth, SEO and Content Ops Setup](/hermes/skills/catalog/ericosiu-ai-marketing-skills-setup)
- [Marketing Skills - Conversion, Copy, SEO and Growth Setup](/hermes/skills/catalog/mysticaltech-marketingskills-setup)
- [Claude Code Marketing Skills - SEO and Ads Suite Setup](/hermes/skills/catalog/claude-code-marketing-skills-setup)
- [Claude Marketing Skills - Marketer Agent Suite Setup](/hermes/skills/catalog/dgtldept-claude-marketing-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Connect the `unifapi` skill first; every platform agent routes its data reads through it.
- Add only the agents a job needs rather than all 47 listings, to keep the skill list short.
- Use the read-only boundary to your advantage: a marketing agent that cannot post is safe to run unattended.
- Re-check the skills.sh security pages before production use, since 27 listings were not sampled here.
- Paste the one-prompt installer and let the agent wire up the OAuth MCP server itself.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
