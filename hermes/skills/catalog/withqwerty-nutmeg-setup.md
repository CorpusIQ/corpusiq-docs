---
title: "Nutmeg - Football Data Analytics Skills Setup"
description: "withqwerty/nutmeg: 2.2K combined installs across 24 listings; football data analytics toolkit covering Opta, StatsBomb, Wyscout and SportMonks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/withqwerty-nutmeg-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "football", "sports analytics", "data"]
---

# Nutmeg - Setup Guide

**Source:** [withqwerty/nutmeg](https://www.skills.sh/withqwerty/nutmeg) via skills.sh - 2.2K combined installs across 24 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 81 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-12-14, Claude Code plugin with `skills/<name>/SKILL.md`, a Python core, agents and hooks, 135 files.
**Category:** Football (soccer) data analytics
**Quality Tier:** 🟠 Orange. 20 of 24 sampled skills, 3 scanners each: 45 Pass, 9 Warn, 5 Fail.

withqwerty/nutmeg makes Claude (and any agent speaking the Agent Skills standard) an expert at football data analytics. It gives deep, verified knowledge of providers, libraries and conventions: Opta qualifier IDs, StatsBomb coordinate systems, event schemas, metric definitions and provider coverage, looked up from a live searchable index rather than guessed from training data.

The workflow is built around a router (`/nutmeg`) that dispatches to sub-skills for acquiring, wrangling, computing, analysing, brainstorming, storing, reviewing and healing football data. Provider facts come from the bundled football-docs MCP server, and cross-provider player, team and match IDs from the Reep Register. The repo also ships a research project flow with a claim ledger that ties every number to its evidence.

## Installation

Full install as a Claude Code plugin (skills, agents and the football-docs MCP server):

```text
/plugin marketplace add withqwerty/plugins
/plugin install nutmeg@withqwerty
```

Skills only, for any agent that supports the Agent Skills standard:

```bash
npx skills add withqwerty/nutmeg -g
npx add-mcp football-docs@0.17.14 -g
```

The skills-only install carries the 11 skills plus football-docs but not the three agents (pipeline builder, data reviewer, chart reviewer). Without football-docs, nutmeg says it cannot check provider facts and labels anything answered from memory as unverified. The optional reep MCP server for cross-provider IDs is documented in the README.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nutmeg-analyse | 236 | Explore and interpret football data with statistical rigour. |
| nutmeg-learn | 225 | Explain football analytics concepts (xG, PPDA, xT), learning paths and provider documentation. |
| nutmeg | 220 | Entry point that routes any football-data task to the right nutmeg skill and handles first-time setup. |
| nutmeg-compute | 220 | Calculate derived metrics like xG, PPDA, passing networks and expected threat. |
| nutmeg-acquire | 219 | Fetch, scrape or download open and licensed football data, plus API key management. |
| nutmeg-wrangle | 214 | Clean, filter, reshape, join and convert football data, including missing values and large datasets. |
| nutmeg-heal | 213 | Fix broken football data scrapers and pipelines; drafts upstream issues or PRs for dependency bugs. |
| nutmeg-review | 212 | Review data code and charts for correctness and conventions. |
| nutmeg-brainstorm | 208 | Research-backed visualisation ideation and chart design. |
| nutmeg-store | 206 | Store and publish football data: databases, file formats, cloud storage and sharing outputs. |
| nutmeg-research | 56 | Run analysis you will publish as a research project: question card, plan, claim ledger, explainer pages and teach-back. |
| nutmeg-providers | 2 | No counterpart directory in the current skills/ tree; provider facts come from the football-docs server. |
| nutmeg-init | 2 | No counterpart directory in the current skills/ tree; first-run profile setup is handled by /nutmeg. |
| nutmeg-credentials | 2 | No counterpart directory in the current skills/ tree. |
| wrangle | 1 | Same workflow as nutmeg-wrangle (skills/wrangle/), listed under a bare name. |
| store | 1 | Same workflow as nutmeg-store (skills/store/), listed under a bare name. |
| providers | 1 | No counterpart directory in the current skills/ tree. |
| learn | 1 | Same workflow as nutmeg-learn (skills/learn/), listed under a bare name. |
| init | 1 | No counterpart directory in the current skills/ tree. |
| heal | 1 | Same workflow as nutmeg-heal (skills/heal/), listed under a bare name. |
| credentials | 1 | No counterpart directory in the current skills/ tree. |
| compute | 1 | Same workflow as nutmeg-compute (skills/compute/), listed under a bare name. |
| analyse | 1 | Same workflow as nutmeg-analyse (skills/analyse/), listed under a bare name. |
| acquire | 1 | Same workflow as nutmeg-acquire (skills/acquire/), listed under a bare name. |

No indexed listings fall below the threshold; all 24 appear above.

## Why This Matters for Hermes Agents

Football data is full of specifics that a general model gets wrong: which Opta qualifier is xG, why StatsBomb coordinates are upside down, how to normalise a heatmap. nutmeg replaces that guesswork with a live index of real provider documentation, so the agent writes code adapted to the actual API instead of to a frozen memory of it.

The research flow is the standout for builders: a question card, a plan with reasons, and a claim ledger that ties every number to its evidence, with a teach-back before anything is published. That is a reusable pattern for any data work an agent should not be able to fudge.

## Usage

| You say | What happens |
|---|---|
| "Compare these two teams on xG" | Routes to the right nutmeg skill and grounds metrics in football-docs provider facts. |
| "Pull StatsBomb open data for this match" | Acquires and wrangles the event stream, transforming coordinates and joining datasets. |
| "Compute PPDA for this passing network" | Calculates the derived metric and names the exact variant it used. |
| "Why do my StatsBomb coordinates look upside down?" | Looks up the provider's coordinate system instead of guessing from memory. |
| "Run a publishable analysis of this player" | Opens a research project with a question card, plan and claim ledger before anything is published. |
| "This scraper broke again" | Diagnoses the failure and drafts an upstream issue or PR when the bug is in a dependency. |

## Verification

Confirm the entry skill and one sub-skill exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/withqwerty/nutmeg/main/skills/nutmeg/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/withqwerty/nutmeg/main/skills/analyse/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nutmeg-analyse | Pass | Pass | Fail |
| nutmeg-learn | Pass | Pass | Fail |
| nutmeg | Pass | Pass | Warn |
| nutmeg-compute | Pass | Pass | Warn |
| nutmeg-acquire | Pass | Pass | Fail |
| nutmeg-wrangle | Pass | Pass | Warn |
| nutmeg-heal | Pass | Pass | Warn |
| nutmeg-review | Pass | Pass | Fail |
| nutmeg-brainstorm | Pass | Pass | Fail |
| nutmeg-store | Pass | Pass | Warn |
| nutmeg-research | Pass | Pass | Warn |
| nutmeg-providers | Pass | Pass | Warn |
| nutmeg-init | Pass | Pass | Pass |
| nutmeg-credentials | Pass | Pass | Pass |
| wrangle | Pass | Pass | Pass |
| store | Pass | Pass | Pass |
| providers | Pass | Pass | Warn |
| learn | Pass | None | Pass |
| init | Pass | Pass | Pass |
| heal | Pass | Pass | Warn |

The sample covers 20 of 24 indexed listings. Five listings carry a Snyk Fail (nutmeg-analyse, nutmeg-learn, nutmeg-acquire, nutmeg-review, nutmeg-brainstorm) and nine carry a Warn; one Socket cell for learn is unparsed (None). The skills drive a Python core and the football-docs MCP server, so review network and dependency behavior before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 2,245 combined installs across 24 indexed listings; 81 GitHub stars; no LICENSE file; last pushed 2026-12-14. Counts drift over time.
- The README states MIT but the repository ships no LICENSE file; treat the repo root as unlicensed unless a file appears upstream.
- The install index carries duplicate bare-name listings (wrangle, store, learn, heal, compute, analyse, acquire) and three families with no tree counterpart (providers, init, credentials), so the 24 indexed listings map to 11 skill directories.
- Research projects need Python 3.10+ and the research hooks are off until enabled with `nutmeg config set --hooks on`.
- Provider coverage depends on the football-docs server and the Reep Register, which are maintained separately from this repo.

## Related

- [AGI Pro Trading Skills - 68 Quant and DeFi Skills](/hermes/skills/catalog/agiprolabs-trading-skills-setup)
- [Apple Skills - iOS and macOS Development Suite Setup](/hermes/skills/catalog/apple-skills-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Claude Code Marketing Skills - SEO and Ads Suite Setup](/hermes/skills/catalog/claude-code-marketing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/nutmeg` and describe what you want; it handles routing and first-time profile setup so you do not have to pick a sub-skill.
- Add football-docs alongside the skills, otherwise nutmeg will label every provider fact it answers from memory as unverified.
- Name the metric variant you use (for example ppda.statsbomb-hudl) and never compare values from different variants.
- Turn on the research hooks before publishable work so each analysis run hits a gate card and ledger check.
- Use nutmeg-research for anything you will publish or decide on, so every number carries an evidence trail.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
