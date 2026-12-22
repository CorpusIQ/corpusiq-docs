---
title: "DataForSEO Toolkit - SEO Intelligence Skill for Agents"
description: "dataforseo/dataforseo-toolkit-skill: 0.1K combined installs across 1 listing; a DataForSEO API skill for keyword, SERP, backlink and on-page SEO data."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dataforseo-dataforseo-toolkit-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "keyword research", "serp", "backlinks"]
---

# DataForSEO Toolkit - Setup Guide

**Source:** [dataforseo/dataforseo-toolkit-skill](https://www.skills.sh/dataforseo/dataforseo-toolkit-skill) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 5 stars, no LICENSE file, `master` branch, last pushed 2026-03-26, a single SKILL.md at the repo root plus a `scripts/` package (client, serp, onpage, backlinks, labs, main) (10 files).
**Category:** SEO / keyword, SERP and backlink data
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

DataForSEO Toolkit is an OpenClaw-oriented skill that wraps the DataForSEO API into a small Python CLI. It is a single-purpose skill: when an agent needs real-world SEO data, it reaches for this instead of reasoning from memory.

The SKILL.md positions the skill for keyword research, SERP analysis, backlink insights and on-page SEO. The `scripts/` package splits the surface by domain: serp.py for search results, onpage.py for on-page factors, backlinks.py for referring domains, labs.py for DataForSEO Labs, and client.py for the API client, all driven from main.py.

Setup is minimal: install the requirements, then put DataForSEO credentials in a `.env` file at the project root.

## Installation

The repo's README was not fetched at snapshot time, so it carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add dataforseo/dataforseo-toolkit-skill
```

The SKILL.md documents the dependency and credential setup directly:

```bash
pip install -r scripts/requirements.txt
```

Then create a `.env` file at the project root with your credentials:

```text
DATAFORSEO_LOGIN=your_login
DATAFORSEO_PASSWORD=your_password
DATAFORSEO_DEFAULT_LOCATION = united states
DATAFORSEO_DEFAULT_LANGUAGE = english
```

Credentials come from https://app.dataforseo.com/api-access.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dataforseo-toolkit | 148 | Retrieve SEO data, keyword research, SERP results, backlink and on-page insights via the DataForSEO API. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

SEO work is one of the clearest cases where an agent must prefer external data over its own reasoning: search volume, keyword difficulty, cost-per-click and live SERP results cannot be derived from a model. This skill pins that boundary in its trigger and routes the request through one small CLI.

The skill is also a clean example of a minimal, focused skill: one SKILL.md, one small scripts package, a documented `.env` credential surface, and no broader ambitions. For a Hermes agent, the same scripts are callable directly, and the skill's command and parameter table doubles as API documentation.

The trade-off is age and packaging: the repo is small, has no LICENSE file, and its README was not retrievable at snapshot time, so treat the SKILL.md as the primary documentation.

## Usage

| You say | What happens |
|---|---|
| "What keywords does this domain rank for?" | Runs keywords_for_site against the target domain. |
| "Find related keywords for this term" | Runs related_keywords for the "searches related to" SERP element. |
| "Summarize backlinks for this site" | Runs backlinks_summary or backlinks for referring domain data. |
| "Get keyword metrics for a term" | Runs keyword_overview for volume, difficulty and CPC. |
| "What does this page's on-page SEO look like?" | Uses the onpage commands to evaluate page content and factors. |
| "Pull the SERP for this query" | Uses the serp commands for Google organic and news results. |

## Verification

Confirm the SKILL.md exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dataforseo/dataforseo-toolkit-skill/master/SKILL.md | head -12
```

The skill runs through `scripts/main.py`; confirm the command list after install:

```bash
python scripts/main.py --help
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dataforseo-toolkit | Pass | Pass | Pass |

The single indexed listing was sampled and passes all three scanners with no Warn or Fail results. The repo has no LICENSE file, so licensing is unclear even though the security verdicts are clean.

## Limitations

- Snapshot data, verified 2026-12-22: 148 combined installs across 1 indexed listing; 5 GitHub stars; no LICENSE file; last pushed 2026-03-26. Counts drift over time.
- The repo has no LICENSE file, so redistribution rights are unclear despite the clean security verdicts.
- The README was not fetched at snapshot time, so installation guidance is drawn from the SKILL.md alone.
- The repo uses a `master` branch rather than `main`; keep that in any raw URL.
- The skill requires DataForSEO credentials and has not been updated since March 2026, so API coverage may lag the current DataForSEO surface.

## Related

- [ara.so OpenClaw Config - Agent Operations Setup](/hermes/skills/catalog/adisinghstudent-ara-so-setup)
- [Agent Stuff - Agent Skill Toolkit for Builders](/hermes/skills/catalog/agent-stuff-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Alibaba Skill-Up - Skill Evaluation and Evolution](/hermes/skills/catalog/alibaba-skill-up-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep DataForSEO credentials in `.env` at the project root and never paste them into a prompt or command line.
- Prefer comma-separated keywords for multi-term lookups, for example "seo tools, keyword research".
- Use keywords_for_site for domain-level discovery and related_keywords for expansion from a seed term.
- Treat the SKILL.md as the source of truth since the README was not retrievable at snapshot time.
- Because the repo has no LICENSE file, avoid redistributing the skill content until you clarify rights with the author.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
