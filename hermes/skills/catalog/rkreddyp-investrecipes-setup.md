---
title: "InvestRecipes - Industry Research Agent Skills Setup"
description: "rkreddyp/investrecipes: 1.3K combined installs across 5 listings; agent skills for industry research, news scraping and Slack or Twitter posting."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rkreddyp-investrecipes-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "industry research", "web scraping", "social posting"]
---

# InvestRecipes - Setup Guide

**Source:** [rkreddyp/investrecipes](https://www.skills.sh/rkreddyp/investrecipes) via skills.sh - 1.3K combined installs across 5 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch, last pushed 2025-11-23, skills under `.claude/skills/<name>/SKILL.md` plus `.claude/agents/` subagent definitions and a checked-in `node_modules`, 668 files.
**Category:** Business and industry research, news scraping, and Slack/Twitter posting
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 8 Pass, 4 Warn, 3 Fail.

rkreddyp/investrecipes is a small set of agent skills for scraping and distributing business news. The skills work together with Playwright-based subagents: industry-research analyzes sectors and companies, business-news-research-coordinator fans out to news scraper agents, webpage-screenshotter captures pages, and twitter-poster and slack-poster push the finished digests to their channels.

The repository has no README and no install documentation; its `.claude/CLAUDE.md` describes the agent and skill workflow rather than installation. The tree also ships committed `outputs/` and `node_modules/`, so it is a working project checkout more than a clean skill package.

## Installation

The repository carries no README and no install command, so the skills.sh listing command is the entry point:

```bash
npx skills add rkreddyp/investrecipes
```

Skills live under `.claude/skills/<name>/SKILL.md`. The bundled agents are referenced with an `@` prefix inside Claude Code (for example `@business_news_scraper.md`), and most scraping work runs through Playwright MCP, so install browser binaries before the first run.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| industry-research | 663 | Research industry trends, key companies and market dynamics across consumer, tech, healthcare and finance. |
| webpage-screenshotter | 176 | Take high-resolution full-page screenshots of any URL with Playwright. |
| business-news-research-coordinator | 174 | Orchestrate five news scraper agents in parallel to gather headlines from 15 business news sites. |
| twitter-poster | 165 | Post business news and reports to Twitter/X with threads and media attachments. |
| slack-poster | 154 | Post topic-analyzed business news to Slack channels in threaded messages. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

This suite is a worked example of a multi-agent news pipeline: a coordinator delegates scraping to parallel subagents, a screenshotter captures pages for visual review, and two poster skills distribute the digest. For a Hermes agent that already has browser access, the same pattern maps cleanly onto its own tools.

The coordinator and poster skills are the reusable parts. industry-research encodes concrete sector frameworks rather than a generic "research this company" prompt, and business-news-research-coordinator shows how to split a scraping job across parallel delegates and aggregate the results.

The tradeoffs are real: the repository has no LICENSE file, and the poster skills write to live external services. Review both before pointing an agent at this suite in production.

## Usage

| You say | What happens |
|---|---|
| "Research the EV charging industry for me" | Loads industry-research and works through sector and company analysis. |
| "Screenshot this page full-length" | Loads webpage-screenshotter and captures a full-page PNG. |
| "Gather today's business headlines" | Loads business-news-research-coordinator and fans out to scraper agents. |
| "Post this report to X as a thread" | Loads twitter-poster and formats the digest with media. |
| "Send this digest to the Slack channel" | Loads slack-poster and posts grouped, threaded messages. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rkreddyp/investrecipes/main/.claude/skills/industry_research/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/rkreddyp/investrecipes/main/.claude/skills/webpage-screenshotter/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read its SKILL.md frontmatter for trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| industry-research | Pass | Pass | Warn |
| webpage-screenshotter | Fail | Warn | Pass |
| business-news-research-coordinator | Pass | Pass | Warn |
| twitter-poster | Fail | Warn | Fail |
| slack-poster | Pass | Pass | Pass |

The sample covers all 5 indexed listings, with 8 Pass, 4 Warn and 3 Fail across the three scanners. The three Fail cells land in webpage-screenshotter (Gen Agent Trust Hub) and twitter-poster (Gen Agent Trust Hub and Snyk). The repository also carries no LICENSE file, so confirm licensing before reuse.

## Limitations

- Snapshot data, verified 2027-01-01: 1,332 combined installs across 5 indexed listings; 2 GitHub stars; no LICENSE file; last pushed 2025-11-23. Counts drift over time.
- Listing names use hyphens while the on-disk directories use underscores (industry-research maps to `industry_research`), and business-news-research-coordinator maps to the `business_news_research` directory.
- The repository has no README and no LICENSE file, and it commits `node_modules/` and scraped `outputs/`, so treat it as a working checkout rather than a trimmed package.
- twitter-poster and slack-poster write to live external services; review the messages they will send before running them unattended.
- The poster and scraper skills assume Playwright browser automation and its credentials are already configured.

## Related

- [Linkup Agent Skills - Web Search and Research Setup](/hermes/skills/catalog/linkupplatform-skills-setup)
- [Dexter - Autonomous Financial Research Agent Setup](/hermes/skills/catalog/virattt-dexter-setup)
- [YouTube Research Skills - TubeLab Suite Setup](/hermes/skills/catalog/tubelabhq-youtube-research-skills-setup)
- [Research Units Pipeline Skills - Evidence-First Setup](/hermes/skills/catalog/willoscar-research-units-pipeline-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install browser binaries for Playwright before the first scraping run, or the coordinator and screenshotter will stall.
- Use industry-research and business-news-research-coordinator for gathering, then hand the digest to slack-poster or twitter-poster for distribution.
- Review the committed `outputs/` tree to see the exact report shapes the pipeline produces before wiring it into your own workflow.
- Keep the poster skills on a short leash: they post to live channels, so approve the text first.
- Confirm the licensing situation with the repository owner before redistributing anything from this checkout.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
