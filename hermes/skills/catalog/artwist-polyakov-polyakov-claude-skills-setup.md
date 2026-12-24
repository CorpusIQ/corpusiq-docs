---
title: "Polyakov Claude Skills - Yandex Marketing and SEO Setup"
description: "artwist-polyakov/polyakov-claude-skills: 1.9K combined installs across 23 listings; Yandex marketing, SEO, scraping and publishing skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/artwist-polyakov-polyakov-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "yandex", "seo", "web scraping", "russian market"]
---

# Polyakov Claude Skills - Setup Guide

**Source:** [artwist-polyakov/polyakov-claude-skills](https://www.skills.sh/artwist-polyakov/polyakov-claude-skills) via skills.sh - 1.9K combined installs across 23 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 249 stars, MIT license, `main` branch, last pushed 2026-12-23, plugin skills under `plugins/<name>/skills/<name>/SKILL.md` with a few top-level skill directories, 675 files.
**Category:** Yandex marketing and SEO toolchain / Russian-web research, scraping and publishing
**Quality Tier:** 🟠 Orange. 20 of 23 sampled skills, 3 scanners each: 41 Pass, 16 Warn, 3 Fail.

Polyakov Claude Skills (artwist-polyakov/polyakov-claude-skills) is a Russian-language skill set for AI agents (its README title translates to "a skill set for AI agents"). It is built around the Yandex ecosystem: Direct advertising, Metrika analytics, Webmaster site management, Search API and Wordstat demand analysis, plus SEO crawling, web scraping, Telegram parsing and X research.

Beyond the Yandex toolchain, the suite covers publishing (Telegraph, GitHub Pages, SourceCraft Sites), image generation via fal.ai, document contract filling, Reddit reading, genome analysis and cross-agent code review. Most skills ship as Claude Code plugins with shell or Python scripts and per-skill config files, and several are designed to compose with each other (for example crawl4ai-seo links to the Yandex search, Metrika and Webmaster skills).

## Installation

The README documents a Claude Code marketplace install and a manual copy; it carries no `npx skills add` line. The skills.sh listing command is `npx skills add artwist-polyakov/polyakov-claude-skills`.

Add the marketplace, then install individual plugins:

```bash
/plugin marketplace add artwist-polyakov/polyakov-claude-skills
/plugin install yandex-direct
/plugin install yandex-metrika
/plugin install crawl4ai-seo
```

For a manual install without the marketplace, copy a plugin's skill directory into the agent skills folder:

```bash
mkdir -p ~/.claude/skills
cp -r plugins/agent-deck/skills/agent-deck ~/.claude/skills/
```

A single plugin can also be tested with `claude --plugin-dir ./plugins/agent-deck`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ssh-remote-connection | 385 | Connect to remote servers over SSH; run commands, check logs, restart services and manage Docker containers. |
| yandex-wordstat | 362 | Analyze Yandex search demand via the Wordstat API; top queries, monthly dynamics and regional statistics. |
| yandex-webmaster | 208 | Manage sites via the Yandex Webmaster API: indexing, queries, sitemaps, recrawl, links and diagnostics. |
| yandex-metrika | 171 | Yandex Metrika analytics: traffic by source, conversions, segments and counter access control. |
| yandex-search-api | 107 | Search Yandex via the Cloud Search API v2 with smart snippets, sync and async modes and result caching. |
| yandex-direct | 70 | Manage Yandex Direct ads through the official API: stats, campaigns, ads, bids, retargeting and previews. |
| crawl4ai-seo | 57 | Crawl a site for SEO with Crawl4AI: on-page audit, internal links, navigation audit and competitor comparison. |
| scrapedo-web-scraper | 53 | Scrape pages through Scrape.do, bypassing blocks and CAPTCHA; auto-fires on WebFetch errors. |
| docx-contracts | 49 | Fill Word document templates such as contracts and forms with structured data using docxtpl. |
| fal-ai-image | 46 | Generate and edit images via fal.ai, with Google Nano Banana Pro and OpenAI GPT Image 2 model selection. |
| telegram-channel-parser | 44 | Parse public Telegram channels via the t.me/s/ preview; posts, metrics, digests and competitor analysis. |
| genome-analyzer | 42 | Analyze genetic data from VCF files; SNP lookup via GWAS Catalog and SNPedia with personalized reports. |
| reddit-skill | 39 | Read Reddit posts and comments without keys via the agent web tool, RSS and public JSON, plus an OAuth2 API. |
| codex-review | 38 | Cross-agent review workflow where Claude implements and Codex reviews, with an anti-recursion guard. |
| agent-deck | 38 | Manage AI agent sessions via the agent-deck CLI: launch sub-agents, check status and attach MCP servers. |
| telegraph-publisher | 33 | Publish and manage Telegraph pages with media, page-view statistics and auto-split for long articles. |

The remaining 7 indexed listings range from 3 to 26 installs.

## Why This Matters for Hermes Agents

Most agent tooling is built around the English-language web and Google-shaped marketing stacks. This suite is a practical map of the Russian web, where Yandex owns search, analytics, advertising and webmaster tools as a single integrated ecosystem.

The skills are deliberately composable: the SEO crawler references the Yandex search, Metrika and Webmaster skills, and the publishers mirror each other for Russian and global hosting. That composition pattern shows how to assemble a regional marketing agent from small, single-purpose skills instead of one monolith.

Several skills are shell-and-Python driven with cache-first data handling and explicit API key management, which keeps context windows small while pulling large analytics and SERP datasets to local files. The write-guard patterns (for example Reddit's dual confirmation and Telegraph's asset manifest) are worth copying for any agent that touches live external services.

## Usage

| You say | What happens |
|---|---|
| "Audit my site's SEO and internal links" | Loads crawl4ai-seo and runs a full inventory and linking audit against the site. |
| "Show me this month's Yandex Metrika traffic" | Loads yandex-metrika and pulls traffic by source, conversions and segments. |
| "Create a Yandex Direct campaign for this product" | Loads yandex-direct and drafts campaigns, ads and bids through the API. |
| "What are people searching for about this topic?" | Loads yandex-wordstat and returns top queries with monthly dynamics. |
| "Scrape this page that blocked my fetch" | Loads scrapedo-web-scraper and retrieves the content through Scrape.do. |
| "Parse this Telegram channel's posts into a digest" | Loads telegram-channel-parser and extracts posts, views and reactions. |
| "Publish this report to Telegraph" | Loads telegraph-publisher and creates the page with media and auto-split. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/artwist-polyakov/polyakov-claude-skills/main/plugins/yandex-direct/skills/yandex-direct/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/artwist-polyakov/polyakov-claude-skills/main/plugins/ssh-remote-connection/skills/ssh-remote-connection/SKILL.md | head -20
```

After installing, read a skill's config README (for example `plugins/yandex-direct/skills/yandex-direct/config/README.md`) for the API key setup it needs, then confirm the trigger wording in its SKILL.md before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ssh-remote-connection | Pass | Pass | Pass |
| yandex-wordstat | Pass | Pass | Pass |
| yandex-webmaster | Pass | Pass | Warn |
| yandex-metrika | Pass | Pass | Pass |
| yandex-search-api | Pass | Pass | Warn |
| yandex-direct | Pass | Pass | Fail |
| crawl4ai-seo | Pass | Pass | Warn |
| scrapedo-web-scraper | Pass | Warn | Warn |
| docx-contracts | Pass | Pass | Pass |
| fal-ai-image | Pass | Pass | Pass |
| telegram-channel-parser | Pass | Warn | Fail |
| genome-analyzer | Pass | Pass | Warn |
| reddit-skill | Pass | Warn | Warn |
| codex-review | Fail | Warn | Pass |
| agent-deck | Pass | Warn | Pass |
| telegraph-publisher | Pass | Warn | Pass |
| github-pages-publisher | Pass | Warn | Pass |
| x-research | Pass | Pass | Warn |
| sourcecraft-publisher | Pass | Warn | Pass |
| knowledge-compiler | Pass | Warn | Pass |

The sample covers 20 of 23 indexed listings. Every skill passes Gen Agent Trust Hub except codex-review, and the flags concentrate in Socket and Snyk, with 3 Fail (yandex-direct and telegram-channel-parser on Snyk, codex-review on the trust hub) and 16 Warn. Many skills reach live ad, analytics and publishing APIs with your keys, so review the config before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 1,850 combined installs across 23 indexed listings; 249 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- The README, triggers and several skill descriptions are written in Russian; non-Russian users will work from the English trigger lines where present.
- Three of the 23 indexed listings (perplexity-search, zoomkit, blogger-ads-skill) sit below the table cutoff and are summarized in the tail line, not the table.
- The repo tree spells one listing "genome-analizer" (with an i) while the index and security verdicts use "genome-analyzer".
- Most skills need per-service API keys (Yandex, fal.ai, Reddit, Telegram, Perplexity), configured in each skill's `.env` or config README.

## Related

- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Exa Agent Skills - Neural Search API Setup](/hermes/skills/catalog/exa-labs-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the Yandex skills you actually use instead of the whole 23-skill marketplace.
- Read each skill's config README before first use, since API keys differ per service.
- Compose crawl4ai-seo with the Yandex search, Metrika and Webmaster skills for a full regional SEO loop.
- Use the manual `cp -r` path when you want one plugin without registering the whole marketplace.
- Prefer cache-first skills for large datasets so repeated runs stay cheap and fast.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
