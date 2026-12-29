---
title: "Superamped AI Marketing Skills - 18 Skill Suite Setup"
description: "superamped/ai-marketing-skills: 2.0K combined installs across 18 listings; SEO, copywriting, competitor research and ad campaign skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/superamped-ai-marketing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "copywriting", "competitor research", "ad campaigns"]
---

# Superamped AI Marketing Skills - Setup Guide

**Source:** [superamped/ai-marketing-skills](https://www.skills.sh/superamped/ai-marketing-skills) via skills.sh - 2.0K combined installs across 18 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 77 stars, MIT license, `main` branch, last pushed 2026-08-18, skills grouped in category folders (`skills/<category>/<skill>/SKILL.md`), 40 files.
**Category:** AI marketing (SEO, copywriting, competitor research, ad campaigns, conversion, content strategy)
**Quality Tier:** 🟠 Orange. 18 of 18 sampled skills, 3 scanners each: 39 Pass, 14 Warn, 1 Fail.

superamped/ai-marketing-skills is an open-source set of 18 AI marketing skills for Claude Code, Cursor, Codex, OpenCode and other compatible agents. The suite covers market research, SEO audits, copywriting, competitor analysis, ad campaigns, conversion auditing and content strategy, all run from the terminal.

The README positions these as skills rather than autonomous agents: focused instructions, workflows and quality checks a coding agent loads for a specific marketing job. Most skills work with ordinary agent capabilities plus internet access, and the repository ships a secret-free `.mcp.json` template plus optional Keywords Everywhere and Playwright integrations for live evidence.

## Installation

Install every skill with the Agent Skills CLI, then the Claude Code plugin variant:

```bash
npx skills add superamped/ai-marketing-skills
```

As a Claude Code plugin, register the marketplace and install by its plugin identifier:

```bash
/plugin marketplace add superamped/ai-marketing-skills
/plugin install ai-marketing-skills
```

For manual installation, clone the repository and copy the skill directories into your host's Agent Skills location:

```bash
git clone https://github.com/superamped/ai-marketing-skills.git
```

Codex and Agent Skills-compatible tools look in `.agents/skills/`; OpenCode accepts `.agents/skills/` or `.claude/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| competitor-discovery | 122 | Find, verify and rank direct, adjacent and tangential competitors from public web evidence. |
| influencer-discovery | 119 | Discover and score influencers across YouTube, X, blogs, newsletters, podcasts and Instagram. |
| conversion-audit | 116 | Run a scored 53-point conversion audit of a landing, sales, product or ad page. |
| competitor-site-analysis | 114 | Inspect a competitor website for positioning, pricing, social proof and hiring signals. |
| competitor-landscape | 113 | Synthesize two or more competitors into feature and pricing comparisons, SWOT and moat analysis. |
| keyword-research | 111 | Expand seed topics with Keywords Everywhere and cluster terms by search intent and priority. |
| competitor-content-analysis | 111 | Map what a competitor publishes, which content earns traffic and where the gaps are. |
| search-page-audit | 109 | Run a scored 38-point SEO, AI-search and E-E-A-T audit of a single URL. |
| community-discovery | 109 | Discover and score online communities across Reddit, Slack, Discord, Facebook and LinkedIn. |
| social-post-writer | 108 | Write platform-adapted social posts from a topic using nine practical templates. |
| competitor-keyword-analysis | 108 | Map a competitor's organic search footprint with ranking keywords and traffic estimates. |
| channel-discovery | 108 | Identify and score acquisition channels by audience fit, speed, cost and effort. |
| ad-creative | 107 | Turn ad concepts into HTML creative in five styles, with optional Playwright screenshots. |
| ad-campaign-analyzer | 106 | Grade running ads Red, Yellow or Green and recommend what to stop, hold or scale. |
| reply-writer | 105 | Draft native Reddit replies with subreddit tone calibration in three rotating formats. |
| ad-angles | 105 | Brainstorm ad concepts across problem, solution, comparison, proof and curiosity angles. |

The remaining 2 indexed listings range from 103 to 103 installs (content-repurposer and content-strategy).

## Why This Matters for Hermes Agents

Marketing work is easy to ask an agent for and easy to get wrong: invented metrics, generic copy, competitor sets built from nothing. This suite encodes each job as a small, task-scoped skill with a scored output, so a Hermes agent produces a 53-point conversion audit or a 38-point SEO audit instead of a vibes-based summary.

The suite is also disciplined about evidence. SEO figures are treated as estimates, and the README tells agents to report the source, market, retrieval date and missing values rather than invent metrics. Competitor and keyword research skills lean on live data from Keywords Everywhere and Playwright only when the keys are present, and stay useful without them.

For builders, the payoff is a repeatable go-to-market loop: discover competitors and communities, map their keywords and content, audit your own pages, write the copy, then grade the ads that run. One install covers the whole loop.

## Usage

| You say | What happens |
|---|---|
| "Find and classify our competitors" | Loads competitor-discovery and returns a ranked direct, adjacent and tangential competitor set with evidence. |
| "Audit this landing page for conversion" | Loads conversion-audit and returns a scored 53-point audit with prioritized fixes. |
| "Build a keyword map for our product" | Loads keyword-research and returns an intent-clustered keyword universe with priorities. |
| "Review this campaign export" | Loads ad-campaign-analyzer and returns Red, Yellow, Green grading with scaling recommendations. |
| "Audit this article for SEO and AI search" | Loads search-page-audit and returns a 38-point SEO, GEO and E-E-A-T report. |
| "Draft a native reply for this Reddit thread" | Loads reply-writer and returns a subreddit-toned reply in one of three formats. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/superamped/ai-marketing-skills/main/skills/research/competitor-discovery/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/superamped/ai-marketing-skills/main/skills/ads/ad-creative/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| competitor-discovery | Pass | Pass | Warn |
| influencer-discovery | Pass | Pass | Warn |
| conversion-audit | Pass | Pass | Warn |
| competitor-site-analysis | Pass | Pass | Warn |
| competitor-landscape | Pass | Pass | Warn |
| keyword-research | Pass | Pass | Warn |
| competitor-content-analysis | Pass | Pass | Warn |
| search-page-audit | Pass | Pass | Warn |
| community-discovery | Pass | Pass | Warn |
| social-post-writer | Pass | Pass | Pass |
| competitor-keyword-analysis | Pass | Pass | Warn |
| channel-discovery | Pass | Pass | Warn |
| ad-creative | Pass | Pass | Fail |
| ad-campaign-analyzer | Pass | Pass | Pass |
| reply-writer | Pass | Pass | Warn |
| ad-angles | Pass | Pass | Pass |
| content-repurposer | Pass | Pass | Warn |
| content-strategy | Pass | Pass | Warn |

All 18 indexed listings are sampled, with 39 Pass, 14 Warn and 1 Fail across the three scanners. The single Fail lands on ad-creative (Snyk). The repository ships a secret-free `.mcp.json` template and instructs users to supply API keys through environment variables rather than committing them.

## Limitations

- Snapshot data, verified 2026-12-29: 1,977 combined installs across 18 indexed listings; 77 GitHub stars; MIT; last pushed 2026-08-18. Counts drift over time.
- SEO figures are third-party estimates; the skills report source and retrieval date rather than guaranteed metrics.
- The Keywords Everywhere and Playwright integrations need their own keys or browser setup to surface live evidence.
- Two listings (content-repurposer and content-strategy) sit just below the table cutoff at 103 installs each.
- Install commands use the `superamped` casing; the skills.sh source and URL match it exactly.

## Related

- [Walter Skills - 12 SEO Content Skills for Claude Setup](/hermes/skills/catalog/walterwritesai-walter-skills-setup)
- [Marketing Skills - Conversion, Copy, SEO and Growth Setup](/hermes/skills/catalog/mysticaltech-marketingskills-setup)
- [AI Marketing Skills - Growth, SEO and Content Ops Setup](/hermes/skills/catalog/ericosiu-ai-marketing-skills-setup)
- [Suede Skills - SEO, AI Search and Code Review Setup](/hermes/skills/catalog/jasoncolapietro-suede-creator-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>` when you only need one job; a short skill list loads faster and routes more reliably.
- Ask for the result, not the skill name: the agent picks the right skill from its description and trigger phrases.
- Connect Keywords Everywhere only when you need live keyword volume and ranking data; the skills still work without it.
- Treat all SEO and traffic numbers as estimates and ask the agent to cite its source and retrieval date.
- Use search-page-audit on a draft before publishing, then conversion-audit on the live page after it ships.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
