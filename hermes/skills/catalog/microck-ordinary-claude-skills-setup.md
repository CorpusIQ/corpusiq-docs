---
title: "Ordinary Claude Skills - Aggregated Skill Library Setup"
description: "microck/ordinary-claude-skills: 2.5K combined installs across 96 listings; aggregated library of Claude skills across science, dev, business and web3."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/microck-ordinary-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "skill library", "claude skills", "aggregated skills"]
---

# Ordinary Claude Skills - Setup Guide

**Source:** [microck/ordinary-claude-skills](https://www.skills.sh/microck/ordinary-claude-skills) via skills.sh - 2.5K combined installs across 96 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 421 stars, NOASSERTION license, `main` branch, last pushed 2026-09-06, two skill trees at `skills_all/` (everything) and `skills_categorized/` (by category) plus a static docs site (6,291 files).
**Category:** Aggregated Claude skill library
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 50 Pass, 7 Warn, 3 Fail.

Ordinary Claude Skills is a large, self-described "non-curated" collection of Claude skills aggregated from Anthropic, ComposioHQ, K-Dense-AI and community authors, organized by category and mirrored in two directory trees. The install index lists 96 listings, from a 421-install Hormozi pitch writer down to a long tail of single-figure installs; the repo itself carries hundreds more skill folders than are indexed.

The notable subset is the science cluster: `claude-scientific-skills` bundles 128+ ready-to-use scientific skills spanning biology, chemistry, medicine, genomics and analysis, and many of its sub-skills (AlphaFold, ChEMBL, scanpy, PyTorch Lightning, etc.) are indexed as separate listings. Shopify, Web3, writing and Tauri skills round out the higher-install entries. The author is explicit that skills are not individually vetted, so treat each one as community code to review before use.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add microck/ordinary-claude-skills
```

The README's own workflow is clone-and-load: either browse the static site, or clone the repo and point your agent at the folders you want.

```bash
git clone https://github.com/Microck/ordinary-claude-skills.git
cd ordinary-claude-skills
```

For claude.ai, upload the specific skill folder via profile custom skills. For API or dev use, point an MCP filesystem server or your system prompt config at a skill directory under `skills_all/` or `skills_categorized/<category>/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| alex-hormozi-pitch | 421 | Create offers and pitches using Alex Hormozi's $100M Offers methodology, value equation and pricing psychology. |
| crypto-research | 200 | Cryptocurrency market research via specialized agents: price trends, news sentiment, technical indicators and project analysis. |
| novelweave-workflow | 106 | NovelWeave fiction-writing workflow with command usage, best practices and techniques for planning novel projects. |
| skill-navigator | 105 | Recommend the right skill for a task, create skill combinations and surface capabilities across the library. |
| dnd5e-srd | 92 | Retrieval-augmented access to the D&D 5e System Reference Document for rules, spells, combat and monsters. |
| moon-dev-trading-agents | 68 | Moon Dev's AI agents repo: 48+ specialized trading agents, multi-exchange support and LLM abstraction. |
| markitdown | 61 | Convert PDF, Office, image, audio and web content to Markdown optimized for LLM processing. |
| tauri | 52 | Tauri framework for cross-platform desktop and mobile apps with a Rust backend and web UI. |
| claude-scientific-skills | 50 | A 128+ skill scientific research suite across biology, chemistry, medicine, genomics and advanced analysis. |
| domain-name-brainstormer | 40 | Generate creative domain name ideas and check availability across multiple TLDs. |
| analyzing-financial-statements | 40 | Calculate key financial ratios and metrics from financial statement data for investment analysis. |
| blog-post-writer | 36 | Turn scattered ideas and talking points into polished blog posts in Nick Nisi's voice. |
| peer-review | 31 | Systematic peer review: methodology, statistics, design, reproducibility and reporting standards. |
| shopify-api | 29 | Shopify API integration guide covering GraphQL and REST Admin APIs, Storefront, OAuth and webhooks. |
| shopify-app-dev | 28 | Custom Shopify app development with the Shopify CLI, app extensions, Hydrogen and deployment. |
| software-crypto-web3 | 26 | Production-grade blockchain and Web3 development with Solidity, Rust (Solana) and CosmWasm. |

The remaining 80 indexed listings range from 10 to 24 installs.

## Why This Matters for Hermes Agents

A curated index over a big, uncurated repository is a useful discovery layer: the skills.sh install counts tell you which of the hundreds of folders actually get used. That lets a builder mine the long tail of scientific Python skills, Shopify guides and Web3 patterns without reading the whole tree.

The category-mirrored layout (`skills_all/` versus `skills_categorized/`) is a practical pattern: keep one flat copy of everything and one organized copy, so a skills directory can stay flat for the agent while humans browse by category.

For Hermes specifically, the value is the science cluster. A single install of `claude-scientific-skills` (or its indexed sub-skills) is a shortcut to vetted-looking scaffolding for bioinformatics, cheminformatics and single-cell work, with the caveat that the collection is explicitly not individually vetted.

## Usage

| You say | What happens |
|---|---|
| "Load the skill for analyzing financial statements" | The `analyzing-financial-statements` skill computes ratios and metrics from pasted statement data. |
| "Convert this PDF to Markdown" | `markitdown` extracts text from PDF, Office, image or audio input. |
| "Write a blog post from these bullet points" | `blog-post-writer` organizes the points into a cohesive post in Nick Nisi's voice. |
| "Recommend a skill for my Shopify app task" | `skill-navigator` (or `shopify` / `shopify-app-dev`) matches the task to the right skill. |
| "Check what a compound does in a protein context" | The scientific sub-skills (AlphaFold, ChEMBL, biopython) answer from their domain. |
| "Give me a domain name for my project" | `domain-name-brainstormer` proposes names and checks TLD availability. |

## Verification

Confirm the skill folders exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/microck/ordinary-claude-skills/main/skills_all/markitdown/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/microck/ordinary-claude-skills/main/skills_all/skill-navigator/SKILL.md | head -12
```

After loading a skill, ask your agent "can you use the [skill name] skill now?" and confirm it reports yes before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| alex-hormozi-pitch | Pass | Pass | Pass |
| crypto-research | Pass | Pass | Warn |
| novelweave-workflow | Pass | Pass | Pass |
| skill-navigator | Pass | Pass | Pass |
| dnd5e-srd | Pass | Pass | Pass |
| moon-dev-trading-agents | Fail | Warn | Warn |
| markitdown | Pass | Pass | Warn |
| tauri | Pass | Pass | Pass |
| claude-scientific-skills | Fail | Warn | Warn |
| domain-name-brainstormer | Pass | Pass | Pass |
| analyzing-financial-statements | Pass | Pass | Pass |
| blog-post-writer | Pass | Pass | Pass |
| peer-review | Pass | Pass | Pass |
| shopify-api | Pass | Pass | Pass |
| shopify-app-dev | Fail | Pass | Pass |
| software-crypto-web3 | Pass | Pass | Pass |
| exploratory-data-analysis | Pass | Pass | Warn |
| typescript-write | Pass | Pass | Pass |
| shopify | Pass | Pass | Pass |
| tooluniverse | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings, with 50 Pass, 7 Warn and 3 Fail. Three listings carry a Gen Agent Trust Hub Fail (`moon-dev-trading-agents`, `claude-scientific-skills`, `shopify-app-dev`), and two of those also carry Socket and Snyk Warns. The repo aggregates many third-party authors under its own roof, so review each skill's folder before use.

## Limitations

- Snapshot data, verified 2026-12-21: 2,482 combined installs across 96 indexed listings; 421 GitHub stars; NOASSERTION license; last pushed 2026-09-06. Counts drift over time.
- The author describes the collection as non-curated; skills are not individually vetted and may be broken or conflict with each other.
- GitHub reports NOASSERTION while the README advertises an MIT badge and notes individual skills keep their own licenses; verify licensing per skill folder.
- Two indexed listings carry names with spaces (`Backend Models Standards`, `Playwright Browser Automation`) rather than the usual hyphenated slug form.
- The install index outruns the tree in places; several indexed names resolve to the same underlying skill folder.
- `moon-dev-trading-agents` and `claude-scientific-skills` carry the heaviest Fail and Warn load in the sample; read them before production use.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Ecommerce Skill Catalog - Marketplace Scraper Skills](/hermes/skills/catalog/ecommerce-skill-catalog-setup)
- [Philtz JP Skills - Japanese Business Dev Suite Setup](/hermes/skills/catalog/philtzjp-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Browse the static site first; it indexes everything with search and categories instead of digging through folders.
- Map only the category or skill folder you need into an MCP filesystem server, not the whole tree.
- Ignore `node_modules` inside skill folders; you only need the source scripts and instructions.
- Do not load contradicting writing skills at once (for example creative writing and technical documentation) to avoid conflicting instructions.
- For claude.ai, upload the specific folder for the skill you want rather than the whole repository.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
