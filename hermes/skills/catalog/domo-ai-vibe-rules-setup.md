---
title: "Domo AI Vibe Rules - Domo Custom App Skills Setup"
description: "stahura/domo-ai-vibe-rules: 9,039 combined installs across 87 indexed listings, Domo Custom App development rules and skills"
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/domo-ai-vibe-rules-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "domo", "business intelligence", "custom apps"]
---

# Domo AI Vibe Rules - Setup Guide

**Source:** [stahura/domo-ai-vibe-rules](https://www.skills.sh/stahura/domo-ai-vibe-rules) via skills.sh - 9,039 combined installs across 87 indexed listings

**GitHub:** [stahura/domo-ai-vibe-rules](https://github.com/stahura/domo-ai-vibe-rules), 25 stars, branch main, last pushed 2026-04-30, not archived. No license published.

**Category:** Business Intelligence - cursor/cc rules and skills for building Domo Custom Apps, embedding Domo content, and developing connectors.

**Quality Tier:** 🟡 Yellow. 12 of 87 skills sampled: 35 Pass, 1 Warn, 0 Fail across the three scanners. Gen Agent Trust Hub returned a Warn on jsapi-filters.

domo-ai-vibe-rules is an unofficial community repository of Domo agent skills and rules. It ships a library of markdown-only Agent Skills plus high-level guardrail rules for building Domo custom apps, embedding Domo content in external applications, and developing custom connectors. Skills follow the Agent Skills open standard, and the repository is tool-agnostic by design - made primarily for Claude Code but usable from Cursor and other AI coding tools.

Skills are organized into feature directories (custom-apps, app-studio, domo-everywhere, connectors, cli, themes, transformation, datagen, administration, documents) plus end-to-end demo runbooks under skills/(demo-skills)/. The rules/ folder holds always-on guardrails that are copied once, not installed by the skills CLI.

## Installation

```bash
# Add all skills from this repository (skills.sh form)
npx skills add stahura/domo-ai-vibe-rules

# Or the README form, which pins the skills subdirectory and installs globally
npx skills add https://github.com/stahura/domo-ai-vibe-rules/skills --all -g
```

The -g flag installs globally so skills are available in every project. The skills CLI only discovers a skill when its SKILL.md has valid YAML frontmatter (name and description keys). The rules/ files are not installed by the CLI - copy rules/core-custom-apps-rule.md and rules/custom-app-gotchas.md into the project rules folder once.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| migrate-lovable | 238 | Convert SSR-heavy Lovable/v0 apps into client-only Domo apps. |
| html-deck | 237 | Build HTML slide decks from source content and convert them to pixel-perfect PDF via Puppeteer. |
| domo-js | 230 | Use ryuu.js (domo.js) APIs for env, events, navigation, and data calls. |
| dataset-query | 230 | Query-first dataset access with @domoinc/query including filters, grouping, date grains, and performance constraints. |
| sql-query | 228 | Use SqlClient for raw SQL against mapped dataset aliases and parse columnar SQL responses safely. |
| migrate-googleai | 228 | Convert Google AI Studio-origin apps to a static Domo deployment contract. |
| jsapi-filters | 226 | Apply runtime filters to embedded Domo dashboards/cards from the host page via the JS API (MessagePort). |
| data-api | 226 | High-level entry skill for Domo data access; routes detailed query work to dataset-query. |
| toolkit | 225 | Toolkit client usage for AIClient, AppDBClient, WorkflowClient, and CodeEngineClient. |
| programmatic-filters | 225 | Control which data each viewer sees in an embedded Domo dashboard/card via server-side programmatic filters and dataset switching. |

The table lists the 10 highest-installed skills. The remaining 77 indexed skills span App Studio cards and variables, connectors, CLI workflows, themes, Magic ETL transformation, data generation, and workspace administration, plus demo runbooks under skills/(demo-skills)/ that sequence the atomic skills in order.

## Why This Matters for Hermes Agents

For a Hermes agent this is a reference layer for Domo platform work. The custom-apps skills cover the full Domo app lifecycle - ryuu.js environment calls, dataset and SQL querying, toolkit clients, publish, and the migrate-lovable/migrate-googleai runbooks that convert SSR-heavy or AI Studio-origin apps into Domo's client-only contract. The domo-everywhere skills split the embedding lane cleanly: jsapi-filters for client-side JS API filtering, programmatic-filters for server-side per-viewer filtering, and embed-portal for a full external-user portal. html-deck turns source content into print-safe PDF decks. Because every skill is a plain Markdown SKILL.md with YAML frontmatter, a Hermes agent can read the contract directly before acting, and the rules/ files add always-on guardrails the agent can copy once instead of re-deriving each session.

## Usage

| You say | What happens |
|---|---|
| "Build a new Domo custom app from scratch" | basic-custom-app-build sequences the other custom-app skills in order. |
| "Filter this embedded dashboard by viewer" | programmatic-filters issues server-side filters and dataset switching at embed time. |
| "Convert this Lovable app to Domo" | migrate-lovable rewrites the SSR-heavy app into a client-only Domo app. |
| "Query my dataset with SQL" | sql-query runs SqlClient raw SQL against mapped dataset aliases. |
| "Turn this document into a slide deck" | html-deck builds an HTML deck and converts it to PDF. |

## Verification

```bash
# Confirm a skill landed
ls ~/.claude/skills/domo-js/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/stahura/domo-ai-vibe-rules/main/skills/custom-apps/domo-js/SKILL.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| migrate-lovable | Pass | Pass | Pass |
| html-deck | Pass | Pass | Pass |
| domo-js | Pass | Pass | Pass |
| dataset-query | Pass | Pass | Pass |
| sql-query | Pass | Pass | Pass |
| migrate-googleai | Pass | Pass | Pass |
| jsapi-filters | Warn | Pass | Pass |
| data-api | Pass | Pass | Pass |
| toolkit | Pass | Pass | Pass |
| programmatic-filters | Pass | Pass | Pass |
| workflow | Pass | Pass | Pass |
| performance | Pass | Pass | Pass |

Of the 36 sampled cells, 35 are Pass, 1 is Warn, and 0 are Fail, so review jsapi-filters before enabling it.

## Limitations

- Snapshot data, verified 2026-12-04: 9,039 combined installs across 87 indexed listings; 25 GitHub stars; no license published; last pushed 2026-04-30. Counts drift over time.
- The repository mixes installable skills with non-installable rules. The skills CLI only discovers a skill with valid YAML frontmatter, and the rules/ files must be copied by hand.
- Skills are markdown-only reference guidance for the Domo platform, so they carry no runtime dependencies to audit, but they also do not execute any workflow on their own.
- One of the twelve sampled skills carries a Warn verdict (jsapi-filters on Gen Agent Trust Hub), so vet it before enabling it in a production workflow.

## Related

- [Looker - Business Intelligence Setup](/hermes/skills/catalog/looker-skills-setup) - the BI platform whose agent skills sit adjacent to Domo custom-app work.
- [Power BI - Agentic Development Setup](/hermes/skills/catalog/power-bi-agentic-dev-setup) - another BI platform with agent-facing development skills.
- [Metabase - Setup](/hermes/skills/catalog/metabase-skills-setup) - open-source analytics with agent skills for dashboard and query work.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the whole library with `npx skills add stahura/domo-ai-vibe-rules`, then start new app builds with basic-custom-app-build so the demo runbook sequences the atomic skills.
- Copy rules/core-custom-apps-rule.md and rules/custom-app-gotchas.md into the project rules folder once; the skills CLI does not install them.
- For embed work, pick jsapi-filters for client-side JS API filtering and programmatic-filters for server-side per-viewer filtering; they are not interchangeable.
- Fetch a raw SKILL.md at the pinned branch to confirm the YAML frontmatter before relying on a skill's contract.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
