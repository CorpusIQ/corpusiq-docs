---
title: "SE Ranking SEO Skills - 32 SEO Workflow Skills Setup"
description: "seranking/seo-skills: 3,250 installs across 32 listings; 32 Claude SEO skills that turn SE Ranking MCP data into audits, briefs and AI-search reports."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/seo-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "ai search", "keyword research", "backlinks"]
---

# SE Ranking SEO Skills - Setup Guide

**Source:** [seranking/seo-skills](https://www.skills.sh/seranking/seo-skills) via skills.sh - 3.2K combined installs across 32 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [seranking/seo-skills](https://github.com/seranking/seo-skills), 224 stars, MIT license, branch main, last pushed 2026-11-25, not archived. 33 SKILL.md files in a 360-file tree. Under skills/<name>/, one folder per SEO task, with shared references and scripts.

**Category:** SEO and Search Intelligence Skills - technical audits, keyword clusters, backlink gaps, local SEO, and AI search share of voice.

**Quality Tier:** 🟠 Orange - the 20 sampled skills carry 19 Snyk Warn cells plus one Gen Agent Trust Hub Fail on seo-drift.

SE Ranking, a commercial SEO platform, open-sourced its Claude skill set: 32 skills that each take live keyword, backlink, SERP and AI-search data from the SE Ranking MCP server and turn it into one finished deliverable - a content brief, a technical audit, a backlink gap list, an AI search share-of-voice report, a 90-day plan. The skills share one contract: name the task, pull the data in a fixed order, write the file. Nothing is answered from model memory.

The suite is organised by deliverable rather than by API endpoint. Research skills (keyword cluster, niche, competitor gap) produce lists; on-page skills (page, content brief, content audit, schema) produce rewrite or publish decisions; technical skills (sitemap, hreflang, images, subdomain, drift) produce fix lists; AI-search skills measure what ChatGPT, Perplexity and Google AI Overview cite. Two optional extensions reach outside SE Ranking - Firecrawl for raw HTML and site crawling, Google APIs for Search Console, PageSpeed and CrUX - and the six agency and social workflows additionally need the Planable MCP server.

## Installation

```bash
# Claude Code: add the marketplace, then install the plugin
/plugin marketplace add seranking/seo-skills
/plugin install seo-skills@seranking

# Any other agent: copy the skill folders into your skills directory
git clone https://github.com/seranking/seo-skills
cp -r seo-skills/skills/* ~/.claude/skills/

# seo-google and the optional extensions need the clone plus the installer
cd seo-skills && bash install.sh --no-extensions
```

The SE Ranking remote MCP server is bundled in the plugin `mcp.json` and auto-detects on install; run `/mcp` in the first session and sign in through OAuth, with no API token to manage. On older Claude Code builds register it by hand: `claude mcp add --transport http se-ranking https://api.seranking.com/mcp`. Marketplace and plugin installs cover 31 of the 32 skills: `seo-google` ships Python scripts and needs the clone and `install.sh`, and so do the Firecrawl and Google extensions. The Planable MCP server is a separate dependency for the six agency and social workflow skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| seo-technical-audit | 116 | Crawl-level technical audit: indexability, canonicals, redirects, Core Web Vitals inputs and a prioritised fix list. |
| seo-keyword-cluster | 116 | Cluster a keyword set by intent and SERP overlap, with a page-to-cluster map and content priority order. |
| seo-competitor-gap-analysis | 114 | Keywords competitors rank for and the target does not, filtered by intent, volume and difficulty. |
| seo-geo | 111 | Generative engine optimisation audit: how the domain reads to AI answer engines and what to restructure. |
| seo-backlink-gap | 109 | Referring domains that link to several competitors but not to the target, with authority and an outreach angle per row. |
| seo-ai-search-share-of-voice | 108 | Share of voice across ChatGPT, Perplexity, Gemini and AI Overview, with the topic clusters each brand owns. |
| seo-schema | 107 | Structured data generation and validation for the page types that earn rich results. |
| seo-page | 107 | URL-level intelligence: rankings, traffic, on-page structure and the changes worth making. |
| seo-local | 106 | Local SEO review of a location or service area, including Google Business Profile visibility inputs. |
| seo-content-brief | 106 | Writer-ready brief from domain and topic: SERP analysis, gaps, related questions, internal link sources. |
| seo-content-audit | 105 | E-E-A-T and citation-readiness audit of an existing article with a publish, fix or kill verdict. |

The remaining 21 indexed listings range from 90 to 104 installs.

## Why This Matters for Hermes Agents

Most agent SEO work fails at the seam between data and deliverable: the agent can fetch rankings but cannot decide what the number means for the page. These skills close that seam. Each one is a SKILL.md that states which SE Ranking endpoints to call, in what order, what to compute, and which file to write, so a Hermes agent can run a brief or an audit as a repeatable procedure rather than an improvised prompt. The share-of-voice and GEO skills are the useful edge: they measure how AI answer engines read a domain, which is the surface most SEO tooling still ignores. The pattern also transfers - every skill documents its API calls explicitly, so an agent wired to a different SEO data provider can swap the source and keep the method.

## Usage

| You say | What happens |
|---|---|
| "Run a technical audit of example.com" | seo-technical-audit crawls the site, groups issues by severity and writes a fix list with the affected URLs. |
| "Build a content brief for "warehouse inventory software"" | seo-content-brief pulls SERP, gaps, questions and internal links, then writes the brief. |
| "Which competitors outrank us on AI search?" | seo-ai-search-share-of-voice samples prompts and reports the brands each engine cites. |
| "Find backlink prospects we are missing" | seo-backlink-gap returns referring domains that link to competitors but not to the target, with outreach angles. |
| "Audit this article before we publish" | seo-content-audit scores E-E-A-T and citation readiness and returns a publish or fix verdict. |
| "Give me a 90-day SEO plan" | seo-plan sequences the specialist outputs into a quarter-by-quarter roadmap. |

## Verification

```bash
# Confirm the skill folder landed
ls ~/.claude/skills/seo-technical-audit/SKILL.md
# Read the contract before installing
curl -s https://raw.githubusercontent.com/seranking/seo-skills/main/skills/seo-technical-audit/SKILL.md | head -n 5
# Check the bundled MCP declaration
curl -s https://raw.githubusercontent.com/seranking/seo-skills/main/mcp.json
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| seo-technical-audit | Pass | Pass | Warn |
| seo-keyword-cluster | Pass | Pass | Warn |
| seo-competitor-gap-analysis | Pass | Pass | Warn |
| seo-geo | Pass | Pass | Warn |
| seo-backlink-gap | Pass | Pass | Warn |
| seo-ai-search-share-of-voice | Pass | Pass | Warn |
| seo-schema | Pass | Pass | Warn |
| seo-page | Pass | Pass | Warn |
| seo-local | Pass | Pass | Warn |
| seo-content-brief | Pass | Pass | Warn |
| seo-content-audit | Pass | Pass | Warn |
| seo-keyword-niche | Pass | Pass | Warn |
| seo-backlinks-profile | Pass | Pass | Warn |
| seo-plan | Pass | Pass | Warn |
| seo-sitemap | Pass | Pass | Warn |
| seo-subdomain | Pass | Pass | Warn |
| seo-images | Pass | Pass | Warn |
| seo-drift | Fail | Pass | Warn |
| seo-api | Pass | Pass | Warn |
| seo-sxo | Pass | Pass | Warn |

Of the 60 sampled cells, 39 are Pass, 20 are Warn, and 1 is Fail; the Fail cell sits on seo-drift.

## Limitations

- Snapshot data, verified 2026-12-05: 3,250 combined installs across 32 indexed listings; 224 GitHub stars; MIT; last pushed 2026-11-25. Counts drift over time.
- Every data-bearing skill needs the SE Ranking MCP server and a paid SE Ranking account; the README points to a 14-day trial carrying 100K API credits.
- The plugin MCP tools are not read-only: they can create and delete projects, keywords, audits, brands and disavow entries inside your account, and a deletion cannot be undone from the agent.
- Four extensions are separate dependencies: Firecrawl for seo-firecrawl, the Google APIs extension for seo-google, and Planable for the six agency and social-campaign skills.
- Only 20 of the 32 listings were security-sampled at this snapshot, so the remaining 12 have no verdict recorded here.

## Related

- [Claude SEO - 31-Skill Universal SEO Suite Setup](/hermes/skills/catalog/claude-seo-setup)
- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/claude-seo-ai-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the plugin rather than copying folders when you use Claude Code: the bundled mcp.json registers the SE Ranking server for you.
- Trigger skills by name (`seo-content-brief`, `seo-drift`) when you want a predictable deliverable; describe the task when you want the suite to route.
- Run `seo-drift` with subcommands `baseline` first, then `compare` after a deployment: that pair catches SEO regressions a build check misses.
- Keep destructive actions manual. The project, audit and brand tools write real state in your SE Ranking account.
- For a non-SE-Ranking data source, read the skill s API-call section and swap the endpoints; the procedure is provider-agnostic by design.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
