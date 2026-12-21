---
title: "DataForSEO Skill - SEO Data API for Claude Code Setup"
description: "nikhilbhansali/dataforseo-skill-claude: 0.2K combined installs across 1 listing; DataForSEO API integration for SEO data and analysis in Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nikhilbhansali-dataforseo-skill-claude-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "dataforseo", "serp analysis"]
---

# DataForSEO Skill - Setup Guide

**Source:** [nikhilbhansali/dataforseo-skill-claude](https://www.skills.sh/nikhilbhansali/dataforseo-skill-claude) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 70 stars, MIT license, `master` branch, last pushed 2026-01-27, one skill at `dataforseo/SKILL.md` with `references/` and `scripts/` (8 files).
**Category:** SEO / marketing data
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

DataForSEO Skill is nikhilbhansali's Claude Code skill for the DataForSEO API, offering complete SEO data integration: keyword research, SERP analysis, backlink audits, competitor analysis, rank tracking, technical SEO, content analysis, and Google Trends. The skill covers the SERP, Keywords Data, DataForSEO Labs, Backlinks, OnPage, Domain Analytics, Content Analysis, Business Data, Merchant, App Data, and AI Optimization APIs.

All results export to CSV in a timestamped output folder, and credentials are stored in a restricted local config file.

## Installation

The README documents a skills.sh install and a manual install. The canonical skills.sh listing form is `npx skills add nikhilbhansali/dataforseo-skill-claude`; the README itself writes it as:

```bash
npx skills.sh install nikhilbhansali/dataforseo-skill-claude
```

Manual install copies the folder and symlinks it into the Claude skills directory:

```bash
cp -r dataforseo ~/.agents/skills/
ln -sf ../../.agents/skills/dataforseo ~/.claude/skills/dataforseo
```

Then restart Claude Code and configure credentials, which are stored at `~/.dataforseo_config.json` with restricted permissions.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dataforseo | 178 | DataForSEO API integration for SEO data and analysis; outputs CSV. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

SEO work is a long tail of endpoint-specific details, from search volume and CPC to SERP position and backlink summaries. This skill collapses that into ready-to-call functions with a shared output convention, so an agent produces CSV files instead of ad hoc JSON dumps.

The function reference is the practical core: one function per use case, from `keywords_search_volume()` and `serp_google_organic()` to `backlinks_summary()` and `onpage_instant_pages()`, which makes the API surface navigable without reading the full DataForSEO docs.

## Usage

| You say | What happens |
|---|---|
| "Get search volume for these keywords" | keywords_search_volume returns volume, CPC, and competition. |
| "Show Google SERP results for this keyword" | serp_google_organic returns the organic results. |
| "Summarize this domain's backlink profile" | backlinks_summary returns the profile overview. |
| "Find our competitors' ranked keywords" | labs_ranked_keywords lists the keywords a site ranks for. |
| "Audit this page's technical SEO" | onpage_instant_pages runs the technical audit. |
| "Check our brand mentions" | content_search returns brand-mention data. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nikhilbhansali/dataforseo-skill-claude/master/dataforseo/SKILL.md | head -12
```

After installing, run the credential verification helper from the bundled `dataforseo_client` module to confirm the DataForSEO login works before the first query.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dataforseo | Pass | Pass | Warn |

The sample covers the single indexed listing, for 2 Pass and 1 Warn across the three scanners. The only flag is a Warn on Snyk; the Gen Agent Trust Hub and Socket both pass.

## Limitations

- Snapshot data, verified 2026-12-21: 178 combined installs across 1 indexed listing; 70 GitHub stars; MIT license; last pushed 2026-01-27. Counts drift over time.
- The repo has not been pushed since 2026-01-27, so the skill may lag current DataForSEO API changes.
- The README install command uses `npx skills.sh install` rather than the standard `npx skills add` form; use the canonical form if that command fails.
- Credentials are stored in a plain config file, so keep the permissions restricted and do not commit the file.
- The skill is a single listing, so there is no broader suite for related SEO workflows.

## Related

- [WhatsApp Cloud API - Messaging Integration Skill Setup](/hermes/skills/catalog/bellopushon-whatsapp-cloud-api-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the manual install path if the skills.sh command in the README does not resolve.
- Keep `~/.dataforseo_config.json` out of version control and check its permissions.
- Route every result through the to_csv helper so outputs land in a consistent, timestamped location.
- Review the bundled use_cases.md reference before writing a new workflow, since it has ready-to-use code recipes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
