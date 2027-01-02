---
title: "SuperSEO Skills - 11-Skill SEO Workflow Suite Setup"
description: "inhouseseo/superseo-skills: 2.2K combined installs across 11 listings; 11 Claude skills for SEO audits, linkbuilding, articles and E-E-A-T checks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/inhouseseo-superseo-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "content", "linkbuilding"]
---

# SuperSEO Skills - Setup Guide

**Source:** [inhouseseo/superseo-skills](https://www.skills.sh/inhouseseo/superseo-skills) via skills.sh - 2.2K combined installs across 11 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 458 stars, Apache-2.0 license, `main` branch, last pushed 2026-11-28, one skill per top-level folder (`skills/<skill>/SKILL.md` with a per-skill `references/` set and a `linkbuilding/references/tactics/` playbook library), 143 files.
**Category:** SEO research, page audits, content writing, link building and topic planning for Claude Code.
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 23 Pass, 9 Warn, 1 Fail.

SuperSEO Skills is an 11-skill Claude Code suite for the research-heavy half of SEO. Each skill takes one input (a URL, a keyword, or a page) and does the SERP research itself, so the agent does not need keyword tools, backlink tools or analytics exports. The methodology draws on Koray Tugberk, Kyle Roof and Lily Ray, and the writing skills carry a generation-time anti-AI-slop ruleset with banned vocabulary, phrases and structural patterns.

The suite is production-tested at InhouseSEO and splits cleanly into two halves: research skills that read the SERP and competitors (page-audit, keyword-deep-dive, semantic-gap-analysis), and production skills that turn that research into artifacts (content-brief, write-content, topic-cluster-planning, linkbuilding).

## Installation

Install all 11 skills as a Claude Code plugin, the recommended one-command path:

```bash
/plugin marketplace add inhouseseo/superseo-skills
/plugin install superseo@superseo-skills
```

Update later with `/plugin marketplace update superseo-skills`. For a manual install, clone the repository and copy or symlink the skill folders into `~/.claude/skills/`. The skills.sh listing command is `npx skills add inhouseseo/superseo-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| eeat-audit | 211 | Scores a page on Experience, Expertise, Authoritativeness and Trustworthiness, then lists exactly what to add to each dimension. |
| write-content | 210 | Writes a complete SEO article with the anti-AI-slop ruleset and voice rules, researching the SERP itself when needed. |
| page-audit | 204 | Fetches a URL, reads the top three competitors and produces a full seven-dimension SEO performance audit. |
| semantic-gap-analysis | 200 | Compares a page to the top-ranking competitors and lists the entities, subtopics and relationships to add. |
| keyword-deep-dive | 197 | Reads the top ten results and top three competitors, then produces a 90-day ranking plan with intent and SERP analysis. |
| linkbuilding | 196 | Classifies a site's authority phase from visible signals and recommends phase-appropriate tactics from the bundled playbook library. |
| content-brief | 195 | Googles a keyword, reads the top ten results, classifies intent and produces a writer-ready brief with structure and outline. |
| topic-cluster-planning | 194 | Plans a topic cluster with a hub topic, mapped spokes and an internal linking strategy. |
| featured-snippet-optimizer | 192 | Checks the current snippet format and rewrites the relevant section to match what Google wants. |
| expert-interview | 188 | Extracts first-party expertise from a subject-matter expert into a knowledge document of contrarian takes and examples. |
| improve-content | 184 | Rewrites an underperforming page using the full anti-AI-slop ruleset after SERP research. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

SEO work is research-bound and easy to do wrong: agents that skip the SERP, or write from a keyword list alone, produce content that reads machine-made and ranks poorly. This suite makes the research a first-class step that every skill owns, so a Hermes agent grounded in these skills checks what already ranks before it writes or recommends anything.

The anti-AI-slop ruleset is the differentiator for builders who ship content at volume. It bans the vocabulary, phrases and structural tics that mark generated text, which keeps output from tripping readers and reviewers the moment it is published.

The linkbuilding skill also removes the usual tool dependency: it classifies a site's authority phase from age and visible signals, then picks tactics from a bundled playbook, so an agent can recommend a defensible link plan without a paid backlink tool.

## Usage

| You say | What happens |
|---|---|
| "Audit this page for SEO" | Loads page-audit and returns a seven-dimension audit against the top three competitors. |
| "What is missing from this page to rank in the top 3?" | Loads semantic-gap-analysis and lists the entities and subtopics to add. |
| "Write me a ranking article for this keyword" | Loads write-content and produces an article with the anti-AI-slop ruleset applied. |
| "Plan a topic cluster around this hub" | Loads topic-cluster-planning and maps the spokes plus an internal linking plan. |
| "What link tactics fit a young site?" | Loads linkbuilding and recommends phase-appropriate tactics from the playbook library. |
| "Turn my expert's notes into a content asset" | Loads expert-interview and produces a knowledge document of contrarian takes and examples. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/inhouseseo/superseo-skills/main/skills/page-audit/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/inhouseseo/superseo-skills/main/skills/write-content/SKILL.md | head -8
```

After installing, confirm each skill folder appears under `~/.claude/skills/` and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| eeat-audit | Pass | Pass | Warn |
| write-content | Pass | Pass | Warn |
| page-audit | Pass | Pass | Fail |
| semantic-gap-analysis | Pass | Pass | Warn |
| keyword-deep-dive | Pass | Pass | Warn |
| linkbuilding | Pass | Pass | Warn |
| content-brief | Pass | Pass | Warn |
| topic-cluster-planning | Pass | Pass | Warn |
| featured-snippet-optimizer | Pass | Pass | Warn |
| expert-interview | Pass | Pass | Pass |
| improve-content | Pass | Pass | Warn |

All 11 indexed listings were sampled. One Snyk Fail lands on page-audit, nine skills carry a Socket Warn, and expert-interview passes all three scanners.

## Limitations

- Snapshot data, verified 2027-01-02: 2,171 combined installs across 11 indexed listings; 458 GitHub stars; Apache-2.0; last pushed 2026-11-28. Counts drift over time.
- The anti-AI-slop ruleset and the playbook library are opinionated toward the InhouseSEO methodology, which favors long-form informational content and may not suit every vertical.
- The linkbuilding skill classifies authority from visible signals rather than a backlink index, so it recommends phase-appropriate tactics rather than specific target sites.
- Install commands use the plugin marketplace path; the skills.sh source is the same repository under the lowercased name.

## Related

- [Claude SEO - 31-Skill Universal SEO Suite Setup](/hermes/skills/catalog/claude-seo-setup)
- [GEO SEO Claude - Generative Engine Optimisation](/hermes/skills/catalog/geo-seo-claude-setup)
- [SEO GEO Claude Skills - 20-Skill SEO & Generative](/hermes/skills/catalog/seo-geo-claude-skills-setup)
- [DataForSEO Toolkit - SEO Intelligence Skill for Agents](/hermes/skills/catalog/dataforseo-dataforseo-toolkit-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole suite once and let the agent pick the right skill by description; the 11 skills are small and route cleanly.
- Feed each skill exactly one input (a URL, a keyword, or a page) so the research step stays bounded.
- Pair page-audit with improve-content: audit first, then rewrite the page with the findings in hand.
- Keep the anti-AI-slop ruleset loaded for any SEO copy, not just the write-content skill output.
- Re-check the skills.sh security pages before wiring these skills into a pipeline that touches customer sites.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
