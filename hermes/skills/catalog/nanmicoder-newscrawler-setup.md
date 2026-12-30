---
title: "NewsCrawler - Multi-Platform News Extraction Setup"
description: "nanmicoder/newscrawler: 0.5K combined installs across 2 listings; a news extraction skill for 12 platforms that returns clean JSON and Markdown."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nanmicoder-newscrawler-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "news extraction", "web scraping", "content crawling", "markdown"]
---

# NewsCrawler - Setup Guide

**Source:** [nanmicoder/newscrawler](https://www.skills.sh/nanmicoder/newscrawler) via skills.sh - 0.5K combined installs across 2 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 651 stars, GPL-3.0 license, `main` branch, last pushed 2026-08-08, skill under `.claude/skills/news-extractor/SKILL.md` with scripts and crawler adapters, 195 files.
**Category:** News and content extraction (12 platform crawlers, structured JSON and Markdown output)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 2 Pass, 3 Warn, 1 Fail.

NewsCrawler is a multi-platform news and content crawler suite by NanmiCoder. Its primary product is the news-extractor Agent Skill, which packages the crawling code for 12 platforms (WeChat, Toutiao, Netease, Sohu, Tencent, BBC, CNN, Twitter/X, Lenny's Newsletter, Naver, Detik and Quora) into a self-contained directory that returns a unified NewsItem as JSON or Markdown.

The 2 indexed listings are news-extractor and china-news-crawler. The suite's measured value is context economy: on a real Detik article the structured JSON took 97.11% fewer tokens than the rendered browser DOM, leaving model context for reasoning rather than page chrome.

## Installation

The README recommends installing with `npx skills`:

```bash
npx skills add NanmiCoder/NewsCrawler --skill news-extractor -g
```

Target a specific agent with `-a codex` or `-a claude-code -y`. The first run executes `uv sync` in the skill directory to install Python dependencies; no Docker, MCP or Web UI is required for the skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| news-extractor | 415 | Extract article content from 12 news and content platforms into unified JSON or Markdown, without a browser session. |
| china-news-crawler | 118 | No counterpart SKILL.md in the current tree; the repository's news_crawler package covers the Chinese platforms (WeChat, Toutiao, Netease, Sohu, Tencent). |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Handing an agent a raw link usually forces it to open a browser, load the full DOM, and reason its way to the article body through scripts, navigation and ads. news-extractor replaces that with a URL-to-platform match, a code extraction of the body, and a unified NewsItem with title, metadata, ordered contents and media.

For Hermes agents the win is context economy: the suite measured a 59,788-token DOM against 1,730 tokens of structured JSON on the same article, so the agent spends model context on summarising, comparing and judging rather than page chrome. The platform rules live in tested adapters, so an agent does not re-learn each site's structure on every run.

## Usage

| You say | What happens |
|---|---|
| "Extract this article and summarise it" | Loads news-extractor, matches the platform, and returns the body as JSON or Markdown for summarising. |
| "Grab this WeChat article" | Loads news-extractor and runs the wechat adapter to extract the article body. |
| "List the platforms this supports" | Runs `uv run scripts/extract_news.py --list-platforms` and prints the 12 supported platforms. |
| "Give me this story as Markdown" | Loads news-extractor and returns the article in Markdown for reading or knowledge-base write. |
| "Fetch this Toutiao piece as JSON" | Loads news-extractor and returns the structured NewsItem with contents, images and videos. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/NanmiCoder/NewsCrawler/main/.claude/skills/news-extractor/SKILL.md | head -8
```

After installing, confirm the skill is present and run `uv run scripts/extract_news.py --list-platforms` in the skill directory to see the supported platforms.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| news-extractor | Pass | Warn | Warn |
| china-news-crawler | Fail | Pass | Warn |

The sample covers 2 of 2 indexed listings, with 2 Pass, 3 Warn and 1 Fail across the three scanners. The Fail cell lands in china-news-crawler (Gen Agent Trust Hub); news-extractor carries Socket and Snyk warnings.

## Limitations

- Snapshot data, verified 2026-12-29: 533 combined installs across 2 indexed listings; 651 GitHub stars; GPL-3.0; last pushed 2026-08-08. Counts drift over time.
- china-news-crawler carries 118 installs but has no SKILL.md in the current tree; the news_crawler package covers the Chinese platforms.
- Site structures, login strategies and anti-crawling rules change, so adapters can break; the README asks for reproducible samples when reporting failures.
- The GPL-3.0 license applies to the code; extracted content remains under the copyright of the original sites and their owners.

## Related

- [AI Daily Digest - Tech News Digest Skill Setup](/hermes/skills/catalog/vigorx777-ai-daily-digest-setup)
- [HasData Agent Skills - Web Data API Skills Setup](/hermes/skills/catalog/hasdata-agent-skills-setup)
- [Webshare Proxy Skills - Proxy and Scraping Suite Setup](/hermes/skills/catalog/webshare-proxy-skills-setup)
- [News Aggregator Skill - Multi-Source News Digest](/hermes/skills/catalog/news-aggregator-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Respect robots.txt, terms of service and copyright, and throttle request rates to avoid burdening target sites.
- Keep login cookies in local config, never in the repository.
- Use Markdown for reading and summarising, JSON for retrieval, indexing and workflow orchestration.
- When a platform breaks, check the URL shape, network access and cookie requirements before reporting a bug.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
