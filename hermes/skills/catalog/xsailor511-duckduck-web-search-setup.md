---
title: "DuckDuck Web Search Skill - Agent Web Search Setup"
description: "xsailor511/duckduck-web-search: 0.2K combined installs across 1 listing; a Python skill for web, image, video and news search via DuckDuckGo."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xsailor511-duckduck-web-search-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "web search", "duckduckgo", "python"]
---

# DuckDuck Web Search Skill - Setup Guide

**Source:** [xsailor511/duckduck-web-search](https://www.skills.sh/xsailor511/duckduck-web-search) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-03-04, a single SKILL.md at the repo root alongside README.md, 2 files.
**Category:** Web search (text, image, video and news search via the DuckDuckGo engine)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

xsailor511/duckduck-web-search is a single-skill package that gives an agent web search through the DuckDuckGo engine using the duckduckgo-search (ddgs) Python package. It covers text, image, video and news search with filtering, plus a CLI for batch searches. The skill is installable into AI dev tools like Claude, Codex and OpenCode, and ships no LICENSE file.

The skill is a thin wrapper over the ddgs library: one SKILL.md documents every search method, its parameters, available regions, search operators, proxy configuration and error handling.

## Installation

Install the Python package the skill depends on:

```bash
pip install duckduckgo-search
```

The renamed distribution also works:

```bash
pip install ddgs
```

`npx skills add xsailor511/duckduck-web-search` is the skills.sh listing command; the README carries none. The skill itself is a single SKILL.md at the repo root to copy into the agent's skills directory. Python 3.9 or newer is required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| duckducksearch | 158 | Text, image, video and news search via the DuckDuckGo engine with filters, regions, proxies and CLI batch search. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A general web search skill lets an agent answer questions beyond its training cutoff without a paid search API. DuckDuckGo is free and keyless, and the duckduckgo-search package wraps text, image, video and news search with filtering and proxy support. For a Hermes agent this is a cheap fallback when no dedicated search provider is configured, or a fast way to pull current news and images. Because the skill is a single file, it is quick to review before installing.

## Usage

| You say | What happens |
|---|---|
| "Search the web for the latest on quantum chips" | Runs a text search through DDGS and returns filtered results. |
| "Find images of sunsets" | Runs an image search with size, color and license filters. |
| "Get today's tech news" | Runs a news search with a time filter. |
| "Find tutorial videos on this topic" | Runs a video search with resolution and duration options. |
| "Batch search from the terminal" | Runs the ddgs CLI with the query and max-results flags. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xsailor511/duckduck-web-search/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/xsailor511/duckduck-web-search/main/README.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| duckducksearch | Pass | Pass | Fail |

The single indexed listing is sampled, with 2 Pass, 0 Warn and 1 Fail across the three scanners. The Fail lands in Snyk; the Gen Agent Trust Hub and Socket scanners both passed.

## Limitations

- Snapshot data, verified 2026-12-26: 158 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-03-04. Counts drift over time.
- The repo has no LICENSE file, so treat the skill as unlicensed until the author adds one.
- One scanner (Snyk) reported a Fail while the other two passed.
- DuckDuckGo searches are rate-limited and can be slower than a dedicated search API.
- The skill needs Python 3.9+ and the duckduckgo-search (or ddgs) package installed.

## Related

- [Tavily Search - Official LLM-Optimized Web Search CLI](/hermes/skills/catalog/tavily-search-setup)
- [Brave Search Skills - Web Grounding for Agents](/hermes/skills/catalog/brave-search-skills-setup)
- [Exa Agent Skills - Neural Search API Setup](/hermes/skills/catalog/exa-labs-agent-skills-setup)
- [Open WebSearch Skills - Agent Web Search Setup](/hermes/skills/catalog/open-websearch-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install ddgs (the renamed package) to avoid name clashes with the older duckduckgo-search distribution.
- Use pip install -U duckduckgo_search for the latest version; the SKILL.md uses the underscored import name.
- Add a region or proxy flag when results come back geo-filtered.
- Keep queries short and add filters so the engine returns usable results instead of a wall of links.
- Review the single SKILL.md before installing, since the repo ships no license.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
