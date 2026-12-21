---
title: "WoS Skills - Web of Science Research Setup"
description: "cookjohn/wos-skills: 0.5K combined installs across 6 listings; search, browse, export and download Web of Science papers via Chrome DevTools MCP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cookjohn-wos-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "academic research", "web of science", "citation", "scraping"]
---

# WoS Skills - Setup Guide

**Source:** [cookjohn/wos-skills](https://www.skills.sh/cookjohn/wos-skills) via skills.sh - 0.5K combined installs across 6 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 142 stars, no LICENSE file, `main` branch, last pushed 2026-03-13, skills under `skills/<name>/SKILL.md` with a `wos-researcher` orchestrator agent (23 files).
**Category:** Academic research / Web of Science via Chrome DevTools MCP
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 14 Pass, 4 Warn, 0 Fail.

WoS Skills lets Claude interact with Web of Science through Chrome DevTools MCP: search papers, extract metadata, navigate results, export citations, download PDFs and push to Zotero, all from the Claude Code CLI. A `wos-researcher` agent orchestrates the six skills into multi-step workflows like search to detail to Zotero to PDF.

The skills are API-first, using the WoS internal search API for structured JSON instead of scraping the DOM, with a DOM fallback and support for edition filtering (SCI, SSCI, CPCI), sort control, impact factor extraction and Chinese keyword translation. The README is bilingual English and Chinese.

## Installation

The README installs in four steps. First add the Chrome DevTools MCP server (the README's command runs `claude mcp add chrome-devtools` pointing at the `chrome-devtools-mcp@latest` npm package). Then install the skills:

```bash
git clone https://github.com/cookjohn/wos-skills.git
cd wos-skills
cp -r skills/ agents/ .claude/
```

Or add them to an existing project:

```bash
git clone https://github.com/cookjohn/wos-skills.git /tmp/wos-skills
cp -r /tmp/wos-skills/skills/ your-project/.claude/skills/
cp -r /tmp/wos-skills/agents/ your-project/.claude/agents/
```

Then optionally add the anti-detection Chrome arguments to `.claude.json`, and log in to Web of Science in Chrome with an institutional account before using the skills. The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add cookjohn/wos-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wos-search | 132 | Search Web of Science by topic, author, title, DOI or advanced query with edition filtering and sort. |
| wos-download | 97 | Download PDF full text for a paper via publisher links. |
| wos-paper-detail | 68 | Full record metadata for a paper by WoS ID: abstract, JIF, keywords, citations. |
| wos-export | 58 | Export records to Zotero, RIS, BibTeX or Excel. |
| wos-parse-results | 55 | Parse search results from the API response or DOM (internal skill). |
| wos-navigate-pages | 55 | Paginate through search results via API or URL. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Literature search is a classic agent task that breaks when it relies on fragile page scraping. WoS Skills sidestep that by calling the Web of Science internal search API directly, getting structured JSON in one tool call, with DOM scraping only as a fallback. That API-first design is the pattern a Hermes builder wants for any authenticated web source.

The suite is composed, not monolithic: the orchestrator chains search, detail, export and download, while individual skills handle one step each. The Zotero integration uses deterministic session IDs so re-pushing the same records does not create duplicates, a small correctness detail that matters in a multi-step research loop.

The tradeoff is institutional access: the skills need an active Web of Science session, so they are useful only where the researcher already has login rights. For a builder wiring academic agents, that is a deployment constraint to state up front.

## Usage

| You say | What happens |
|---|---|
| "Search SSCI for value co-creation, sorted by citations" | wos-search queries the API with edition and sort filters and returns structured results. |
| "Get the full record for this paper" | wos-paper-detail returns abstract, impact factor, keywords and citations. |
| "Export these results to Zotero" | wos-export pushes records via the Connector API with deduplication. |
| "Download the PDF for this paper" | wos-download follows publisher links to fetch full text. |
| "Go to page 3 of these results" | wos-navigate-pages paginates via the API. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cookjohn/wos-skills/main/skills/wos-search/SKILL.md | head -12
```

After installing, confirm the skill folders and the `wos-researcher` agent are present under `.claude/skills/` and `.claude/agents/`, then log in to Web of Science in Chrome and run a search to confirm the session works.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wos-search | Pass | Warn | Warn |
| wos-download | Pass | Pass | Warn |
| wos-paper-detail | Pass | Pass | Warn |
| wos-export | Pass | Pass | Pass |
| wos-parse-results | Pass | Pass | Pass |
| wos-navigate-pages | Pass | Pass | Pass |

The sample covers 6 of 6 indexed listings: 14 Pass, 4 Warn and 0 Fail across three scanners. The Warn cells sit on Socket (wos-search) and Snyk (wos-search, wos-download, wos-paper-detail); the export skill runs a Zotero push script, so review that before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 465 combined installs across 6 indexed listings; 142 GitHub stars; no LICENSE file; last pushed 2026-03-13. Counts drift over time.
- The repo has no LICENSE file, so treat it as all-rights-reserved until the author clarifies terms.
- The skills require an active Web of Science institutional login in Chrome; without one they can only be installed, not run.
- The anti-detection Chrome arguments are recommended to avoid bot detection; the repo is not updated frequently (last pushed 2026-03-13).
- The repo mirrors the skills under both `skills/` and `.claude/skills/`; install from the `skills/` directory per the README.

## Related

- [CNKI Skills - Academic Search, Download & Zotero Setup](/hermes/skills/catalog/cookjohn-cnki-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the Chrome DevTools MCP server before the skills; the skills drive the browser through it.
- Use the `wos-researcher` agent for multi-step workflows so search, detail, export and download compose in one run.
- Add the anti-detection Chrome arguments to `.claude.json` before the first run to avoid bot detection.
- Prefer the API path (the default) over DOM scraping; the internal API returns structured JSON in one call.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
