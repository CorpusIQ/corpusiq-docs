---
title: "Distribb - SEO Backlinks and Content Sprint Setup"
description: "bomx/distribb-skill: 0.5K combined installs across 2 listings; SEO content, backlink network and 90-day sprint skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bomx-distribb-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "backlinks", "content marketing"]
---

# Distribb - Setup Guide

**Source:** [bomx/distribb-skill](https://www.skills.sh/bomx/distribb-skill) via skills.sh - 0.5K combined installs across 2 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 213 stars, no LICENSE file, `main` branch, last pushed 2026-10-11, SKILL.md at the repo root plus `90-day-seo-sprint/SKILL.md`, with per-topic command files under `commands/`.
**Category:** SEO automation for AI agents (content, backlinks, GSC audit)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 3 Warn, 0 Fail.

`bomx/distribb-skill` is an SEO automation skill for AI agents. Distribb provides the infrastructure: real keyword data, backlinks from real businesses, a Google Search Console audit, CMS publishing, a content calendar, social repurposing and direct posting, Google Business Profile management, Microworkers campaign management, and analytics. The repo description names Hermes among the supported clients, alongside OpenClaw, Claude, and Codex.

A sub-skill, 90-day-seo-sprint, wraps the platform in a founder-built 13-week playbook that runs from pre-launch SEO through core pages, a content engine, and a backlink starter stack.

## Installation

The README documents install through the skills CLI:

```bash
npx skills add Bomx/distribb-skill
```

Then set the API key. The skill uses `curl` and `jq`; no further install is required:

```bash
export DISTRIBB_API_KEY=your_key_here
```

Slash commands live in `commands/`. If they are not auto-registered by your installer, run `/distribb-setup` or copy `commands/*.md` into your project's `.claude/commands/` folder. The README install command uses the casing `Bomx/distribb-skill`; the skills.sh listing normalizes it to `bomx/distribb-skill`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| distribb | 515 | SEO automation for AI agents: keyword data, backlink exchange, GSC audit, CMS publishing, content calendar, social repurposing and posting, GBP management, and Microworkers campaigns. |
| 90-day-seo-sprint | 9 | Run the Distribb 90-Day SEO Sprint, a 13-week playbook from pre-launch SEO to a backlink starter stack. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

The skill's core loop is audit-first SEO: connect the website and Search Console, run a nine-analysis GSC audit, plan topic clusters, then write and publish with one or two backlink-exchange links per article. For an agent, that means a repeatable, data-grounded path instead of ad-hoc keyword guessing.

The API is plain HTTP with `curl` and `jq`, so no SDK install stands between an agent and the endpoints. Distribb's own tools run behind a preview-then-confirm gate, and the README instructs agents to surface a 402 `byo_keys_required` message verbatim rather than retry. For builders, the repo is also a reference for shipping a large command surface as small per-topic Markdown files.

## Usage

| You say | What happens |
|---|---|
| "/gsc-audit example.com" | Runs nine analyses from Search Console and a live crawl, ending in a prioritized action plan. |
| "/keyword-research crm software" | Returns keyword ideas with volume and difficulty. |
| "/write-article best crm" | Researches, writes, links, backlinks, and publishes one article to the connected CMS. |
| "/optimize" | Rewrites pages stuck on page 2+ using Search Console data. |
| "/backlinks" | Checks credits and targets and explains the backlink exchange. |
| "/gov-backlinks" | Registers the business in free government directories for .gov profile backlinks. |
| "Where do I even start with SEO?" | 90-day-seo-sprint opens the tracker spreadsheet and walks through the 13-week phases. |

## Verification

Probe the skills before installing. Both SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/bomx/distribb-skill/main/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/bomx/distribb-skill/main/90-day-seo-sprint/SKILL.md | head -12
```

The root SKILL.md and the 90-day-seo-sprint sub-skill both live on the `main` branch. Command files sit under `commands/` and playbooks under `references/`. Confirm a command exists before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| distribb | Pass | Warn | Warn |
| 90-day-seo-sprint | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. distribb carries a Socket Warn and a Snyk Warn; 90-day-seo-sprint carries a Snyk Warn.

## Limitations

- Snapshot data, verified 2026-12-16: 524 combined installs across 2 indexed listings; 213 GitHub stars; no LICENSE file; last pushed 2026-10-11. Counts drift over time.
- The repo has no LICENSE file, so treat it as source-available rather than under a stated open-source license.
- The skill needs a Distribb API key and a paid plan for keyword data; the free Agentic plan is deprecated and legacy accounts hit HTTP 402 `byo_keys_required` without their own DataForSEO or Ahrefs keys.
- Command files may not auto-register in every installer; `/distribb-setup` or manual copying into `.claude/commands/` may be required.
- The tree ships `__pycache__/` artifacts and optional Python helpers; treat the helpers as conveniences, not the primary interface.

## Related

- [AI Marketing Skills - Growth, SEO and Content Ops Setup](/hermes/skills/catalog/ericosiu-ai-marketing-skills-setup)
- [SEO Skills - Search Console, Audit and AI Visibility Setup](/hermes/skills/catalog/iannuttall-seo-skills-setup)
- [SEO Audit Skill - Beginner and Technical Reports Setup](/hermes/skills/catalog/jeffli1993-seo-audit-skill-setup)
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run /gsc-audit before writing anything; the README's proper process is audit first, publish second.
- Set DISTRIBB_API_KEY before the first run and keep the key out of logs and prompts.
- If slash commands do not appear after install, run /distribb-setup or copy commands/*.md into .claude/commands/.
- Use the optional distribb_cli.py helper for scripting, but the API works with curl and jq alone.
- Surface any 402 byo_keys_required message to the user verbatim and do not retry until keys are saved.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
