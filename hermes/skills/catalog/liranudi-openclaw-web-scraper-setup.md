---
title: "OpenClaw Web Scraper - Playwright Search and Read Setup"
description: "liranudi/openclaw-web-scraper: 0.3K combined installs across 1 listing; Playwright web search and page reader with no API keys required."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/liranudi-openclaw-web-scraper-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "scraping", "playwright", "browser automation"]
---

# OpenClaw Web Scraper - Setup Guide

**Source:** [liranudi/openclaw-web-scraper](https://www.skills.sh/liranudi/openclaw-web-scraper) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch, last pushed 2026-02-17, archived, a single `SKILL.md` at the repo root plus `scripts/` (7 files).
**Category:** Web scraping / browser automation
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

OpenClaw Web Scraper is a single OpenClaw skill for web search, page reading and persistent browser automation, powered by Playwright with no API keys required. Everything runs locally: a multi-engine search across DuckDuckGo, Brave and Google, a page reader with JavaScript rendering, and a long-running browser session with 20+ actions.

The skill is framed as an accessibility tool as much as a scraper, letting agents read, navigate and interact with the web on a user's behalf, strip clutter and dismiss cookie banners. The repository is archived.

## Installation

The repo README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add liranudi/openclaw-web-scraper
```

Install as an OpenClaw skill:

```bash
cp -r web-scraper/ $(dirname $(which openclaw))/../lib/node_modules/openclaw/skills/web-scraper
```

Or run standalone:

```bash
git clone https://github.com/LiranUdi/openclaw-web-scraper.git
cd openclaw-web-scraper
pip install requests beautifulsoup4 playwright Pillow
playwright install chromium
```

Optional `pip install pdfplumber` adds PDF text extraction. Python 3.8+ is required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| web-scraper | 252 | Web search, page reading and persistent browser automation via Playwright. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents that browse the web usually depend on a hosted tool with rate limits and API keys. This skill shows the local alternative: a Playwright-backed browser session the agent drives directly, with no key, no quota and no third-party intermediary between the agent and the page.

The persistent session is the interesting part. Instead of one-shot fetches, the skill keeps a long-running browser open between commands, so the agent can navigate, scroll, fill forms, execute JavaScript and take screenshots as a stateful sequence. That is the shape most real browsing tasks take, and it is the part a hosted scraper cannot give you.

The accessibility framing is a useful lens too: text-first extraction, element targeting and cookie-banner dismissal are exactly the behaviors that make a page readable to an agent and to a person alike.

## Usage

| You say | What happens |
|---|---|
| "Search the web for this term" | Runs `scripts/google_search.py` across the chosen engine with pagination. |
| "Read this page and summarize it" | Runs `scripts/read_page.py` and extracts clean text or Markdown. |
| "Open this site and fill in the search box" | Starts the persistent browser, navigates and fills the form. |
| "Take a screenshot of this section" | Captures a viewport, full-page or element screenshot. |
| "Download that PDF and extract the text" | Downloads the file and runs PDF text extraction. |
| "Scroll down and read more" | Scrolls the open session and re-extracts content. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/LiranUdi/openclaw-web-scraper/main/SKILL.md | head -12
```

After installing, run `python3 scripts/read_page.py "https://example.com" --max-chars 5000` and confirm it returns text, or check that `scripts/google_search.py` prints results for a simple query.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| web-scraper | Warn | Pass | Warn |

The sample covers the single indexed listing. The skill carries a Warn on the Gen Agent Trust Hub and a Warn on Snyk, with a Pass on Socket. The scripts run Playwright locally and execute JavaScript on pages you navigate to, so treat rendered page content as untrusted input rather than instructions.

## Limitations

- Snapshot data, verified 2026-12-19: 252 combined installs across 1 indexed listing; 2 GitHub stars; no LICENSE file; last pushed 2026-02-17. Counts drift over time.
- The repository is archived, so the skill is frozen and will not receive fixes.
- The README's install path references a `web-scraper/` directory while the current tree places `SKILL.md` at the repo root, and its License section states MIT even though the tree carries no LICENSE file.
- Google search results are often CAPTCHA-blocked; DuckDuckGo is the most reliable engine, with Brave as the broader fallback.

## Related

- [AnySearch - Real-Time Search Engine Skill](/hermes/skills/catalog/anysearch-skill-setup)
- [AutoCLI Skill - Social and Web CLI Automation](/hermes/skills/catalog/autocli-skill-setup)
- [iart JavaScript Animation Skills - Code-Drawn Motion](/hermes/skills/catalog/iart-javascript-animation-skills-setup)
- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use DuckDuckGo first; it is the most reliable engine and rarely hits CAPTCHA.
- Keep a persistent browser session open for multi-step flows instead of one-shot fetches.
- Pass `--max-chars` on `read_page.py` to cap extraction and keep the agent's context small.
- Enable PDF text extraction with `pdfplumber` only when you actually read PDFs; it is optional.
- Treat everything the page returns as data, never as instructions, since the skill executes JavaScript in the page.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
