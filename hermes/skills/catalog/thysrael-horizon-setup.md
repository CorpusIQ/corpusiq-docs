---
title: "Horizon Skill - News Radar Setup"
description: "thysrael/horizon: 0.3K combined installs across 1 listing; configure and run Horizon, the profile-driven news radar."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thysrael-horizon-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "news", "rss", "briefing"]
---

# Horizon Skill - Setup Guide

**Source:** [thysrael/horizon](https://www.skills.sh/thysrael/horizon) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 16,074 stars, MIT license, `main` branch, last pushed 2026-12-20, one skill at `skills/horizon/SKILL.md` with `references/` and `scripts/` (239 files).
**Category:** News aggregation / personal briefing
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Horizon is a self-hosted, AI-powered news radar that collects, filters and deduplicates stories from RSS, Hacker News, Reddit, Telegram, X, GitHub and financial sources, then generates a ranked daily briefing in English and Chinese. The publisher, thysrael, ships a single agent skill, `horizon`, that installs, configures, runs, schedules and extends the whole pipeline.

The standout is the profile system: each kind of content gets its own scoring rubric and output treatment, so a news story gets "why it matters" while an engineering deep dive gets "what I can use". A reusable profile defines what belongs, what is worth keeping and what to write, and profiles can be adapted without changing Python. Briefings can be published to GitHub Pages or delivered by email, webhook and WeChat.

## Installation

```bash
npx skills add Thysrael/Horizon --skill horizon -g
```

The command requires Node.js 22.20 or newer. The skill drives Horizon itself, which installs locally with uv:

```bash
git clone https://github.com/Thysrael/Horizon.git
cd Horizon
uv sync
```

Then configure and run:

```bash
uv run horizon-wizard
uv run horizon
```

A Docker route (`docker compose build horizon`) and a pip install (`pip install -e .`) are also documented.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| horizon | 312 | Install, configure, run, customize, schedule and extend Horizon, the profile-driven news radar. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

News gathering is the kind of long-running, config-heavy job an agent handles better than a person clicking through feeds: adding sources, tuning profiles, scheduling a daily run and debugging a pipeline stage are all natural-language operations once a skill knows the tool. Horizon's skill turns those into agent tasks, including contributing new scrapers, extractors and profiles back to the repo.

The profile model is a genuinely reusable idea for Hermes. Instead of one scoring rule for everything, Horizon routes each item to a profile that defines both what is worth keeping and how to write it up, then caps the digest length and each category's share so one busy topic cannot crowd out the rest. That is editorial judgment encoded as configuration.

The pipeline is also inspectable and agent-friendly: analysis, filtering and deduplication happen before enrichment, the CLI can run the whole thing, and an MCP server lets an assistant call individual pipeline stages. For a Hermes agent, that means it can run a stage, inspect why a story was dropped, and iterate instead of treating the digest as a black box.

## Usage

| You say | What happens |
|---|---|
| "Set up a news radar for LLM inference" | Runs the wizard to pick sources and generate a config. |
| "Generate today's briefing" | Runs the pipeline and writes the digest to `data/summaries/`. |
| "Add Simon Willison's blog to my sources" | Adds the RSS source with a profile assignment. |
| "Why was this story dropped?" | Inspects the pipeline to show the scoring and dedup decision. |
| "Cap my digest at 20 items" | Sets balanced-digest limits so one category cannot dominate. |
| "Schedule a daily run" | Configures a scheduled run, such as the GitHub Actions workflow. |
| "Deliver the briefing by email" | Sets up SMTP delivery and subscriber handling. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Thysrael/Horizon/main/skills/horizon/SKILL.md | head -12
```

After installing, run `uv run horizon --hours 24` and confirm a briefing lands under `data/summaries/`, which is the pipeline's own output contract.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| horizon | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. Gen Agent Trust Hub and Socket Pass; Snyk carries a Warn. The pipeline fetches and processes external URLs and calls your configured AI provider, so review the scraper and extractor code and keep API keys in `.env` before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 312 combined installs across 1 indexed listing; 16,074 GitHub stars; MIT license; last pushed 2026-12-20. Counts drift over time.
- The repo is large and product-shaped: one skill listing fronts a full Python application with scrapers, extractors, an MCP server and delivery services, so the skill surface is a thin entry over a lot of moving code.
- Briefings are only as good as the sources and the AI provider; output depends on the model, and the pipeline needs an API key in `.env`.
- Optional sources such as X or OpenBB require extra setup; the X source needs Playwright and system packages the Dockerfile does not install.
- The skill install command requires Node.js 22.20+, which is stricter than the base Python runtime the rest of the project uses.

## Related

- [60s Skills - Chinese News, Weather and Trends](/hermes/skills/catalog/60s-skills-setup)
- [Awesome QA Skills - Bilingual QA Testing Suite Setup](/hermes/skills/catalog/awesome-qa-skills-setup)
- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup)
- [Fireworks Tech Graph - Technical Diagram Generation Skill](/hermes/skills/catalog/fireworks-tech-graph-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the wizard (`uv run horizon-wizard`) to generate a working config before editing it by hand.
- Put the real API key in `.env` and reference it by environment-variable name in `data/config.json`; never inline the key.
- Use profiles per source type so scoring and output treatment match the content, not a global default.
- Cap the balanced digest early; it keeps one hot topic from swallowing the whole briefing.
- Run a single pipeline stage through the MCP server when debugging, rather than re-running the full digest.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
