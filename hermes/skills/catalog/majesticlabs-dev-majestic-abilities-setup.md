---
title: "Majestic Abilities - Agent Skills Catalog Setup"
description: "majesticlabs-dev/majestic-abilities: 7.4K combined installs across 96 listings; a 178-skill agent capabilities catalog across 16 categories."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/majesticlabs-dev-majestic-abilities-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "engineering", "rails", "seo", "marketing"]
---

# Majestic Abilities - Setup Guide

**Source:** [majesticlabs-dev/majestic-abilities](https://www.skills.sh/majesticlabs-dev/majestic-abilities) via skills.sh - 7.4K combined installs across 96 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 52 stars, MIT license, `master` branch, last pushed 2026-12-17, skills at `plugins/<category>/skills/<name>/SKILL.md` with `references/`, `scripts/`, and `assets/` directories (884 files).
**Category:** Agent skills catalog / engineering, data, marketing, DevOps
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 52 Pass, 7 Warn, 1 Fail.

Majestic Abilities is a portable catalog of agent skills from Majestic Labs, organized into 16 capability categories: Cloudflare, Core, Data, DevOps, Engineer, Founder, Frontend, Marketing, Misc, Product, Rails, Reasoning, Sales, SEO, Video, and Writing. The README counts 178 catalog skills plus nine cookbooks and two repository-operating skills, all in the Agent Skills format. skills.sh indexes 96 of these listings with 7.4K combined installs.

Install routes vary by need. Each `plugins/<category>/` directory is an Agent Plugins package you can add as a native Claude Code or Codex plugin, the root `package.json` exposes the whole catalog as a Pi package, and the Vercel Skills CLI installs individual skills or categories. The highest-install listings (devils-advocate, slogan-generator, frontend-css-patterns) trace back to the earlier legacy layout; the current `master` tree namespaces skills under `plugins/<category>/skills/<name>/SKILL.md`.

## Installation

The README carries several `npx skills add` routes. List the catalog, then install one skill or the complete set:

```bash
npx skills add majesticlabs-dev/majestic-marketplace --list
npx skills add majesticlabs-dev/majestic-marketplace --skill code-review --agent claude-code --yes
npx skills add majesticlabs-dev/majestic-marketplace --skill '*' --agent claude-code codex pi cursor --yes
```

Category plugins install from the same repo as a marketplace:

```text
/plugin marketplace add majesticlabs-dev/majestic-marketplace
/plugin install majestic-rails@majestic-abilities
```

The README names the repo `majesticlabs-dev/majestic-marketplace`; skills.sh lists the same repository as `majesticlabs-dev/majestic-abilities`. Native plugins keep skill descriptions namespaced by category, so installing only the categories you use reduces the description load per session.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| devils-advocate | 295 | Challenge a preferred approach before commitment: assumptions, opportunity costs, uncertainty, and alternatives. |
| slogan-generator | 262 | Generate and score marketing slogans and taglines for naming campaigns or branding. |
| frontend-css-patterns | 184 | Framework-agnostic CSS patterns for typography, color, motion, and spatial composition. |
| stimulus-coder | 180 | Stimulus controllers. |
| hotwire-coder | 175 | Hotwire features with Turbo Drive, Turbo Frames, and Turbo Streams. |
| frontend-design | 164 | Design or restyle frontend interfaces, including visual direction, interaction states, and accessibility. |
| google-ads-strategy | 146 | Build Google Ads campaign structures with keyword research, ad copy, audience targeting, and budget allocation. |
| viral-content | 130 | Create viral content frameworks with platform-specific patterns and posting schedules. |
| python-debugger | 104 | Debug Python errors and exceptions, analyzing tracebacks and identifying root causes and fixes. |
| tailwind-styling | 91 | Generate responsive, performant Tailwind CSS styles for React components and design systems. |
| market-research | 91 | Synthesize sourced market, audience, competitor, and customer-language evidence for a business decision. |
| etl-patterns | 86 | Production ETL patterns orchestrator routing to core reliability and incremental load strategies. |
| add-config-field | 83 | Add a new field to the .agents.yml config schema, updating templates, version, and migration. |
| data-validation | 82 | Design executable data contracts across records, DataFrames, warehouse models, and pipeline boundaries. |
| content-writer | 81 | Draft source-grounded general articles, blog posts, and guides. |
| fluff-detector | 80 | Detect human-oriented content in LLM artifacts, flagging attribution, personas, and marketing language. |
| csv-wrangler | 80 | Handle messy CSVs with encoding detection, delimiter inference, and malformed row recovery. |

The remaining 79 indexed listings range from 53 to 79 installs.

## Why This Matters for Hermes Agents

A 178-skill catalog is a lot of surface to load into a session, and the Majestic design accounts for that: category plugins namespace their skills so an agent only sees the descriptions for the categories it actually uses. Builders wiring Hermes into Rails, Cloudflare, SEO, or data pipelines can pull one focused category instead of a monolithic bundle.

The catalog's reasoning and engineering skills are the strongest general-purpose additions. devils-advocate forces a pre-commit challenge of assumptions and opportunity costs, multi-agent-architecture and engineering-workflow encode a repeatable scoped-work loop, and data-validation turns schema contracts into executable checks. The SEO category covers technical audits, OG image generation, schema, and AI-search visibility, which map directly onto agentic search work.

There is a real index-versus-tree mismatch to plan around: skills.sh indexes 96 listings, but several top names (slogan-generator, google-ads-strategy, viral-content, python-debugger) no longer exist as directories in the current `master` tree and only survive on the `legacy-marketplace` branch. Confirm any specific skill against the current tree before scripting an install.

## Usage

| You say | What happens |
|---|---|
| "Install the Rails category as a Claude Code plugin" | Adds the majestic-rails plugin, namespacing its 35 skills so they only load when invoked. |
| "List what skills are available" | Runs `npx skills add majesticlabs-dev/majestic-marketplace --list` to print the exact inventory. |
| "Review my frontend before commit" | Loads frontend-design or frontend-css-patterns to critique visual direction, interaction states, and accessibility. |
| "Challenge this architecture decision" | Runs devils-advocate to interrogate assumptions, opportunity costs, and alternatives before you commit. |
| "Add a field to my agent config schema" | Loads add-config-field to update the .agents.yml schema, init templates, version, and migration. |
| "Debug this Python traceback" | Loads python-debugger to reproduce the error and identify the root cause and fix. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/majesticlabs-dev/majestic-abilities/master/plugins/reasoning/skills/devils-advocate/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/majesticlabs-dev/majestic-abilities/master/plugins/frontend/skills/frontend-design/SKILL.md | head -12
```

Note that several high-install listings (slogan-generator, google-ads-strategy, viral-content) live only on the `legacy-marketplace` branch, not under `master/plugins/`, so probe the branch that matches the skill you want.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| devils-advocate | Pass | Pass | Warn |
| slogan-generator | Pass | Pass | Pass |
| frontend-css-patterns | Pass | Pass | Pass |
| stimulus-coder | Pass | Pass | Pass |
| hotwire-coder | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| google-ads-strategy | Pass | Pass | Warn |
| viral-content | Pass | Pass | Warn |
| python-debugger | Pass | Pass | Warn |
| tailwind-styling | Pass | Pass | Pass |
| market-research | Pass | Pass | Warn |
| etl-patterns | Pass | Pass | Pass |
| add-config-field | Pass | Pass | Pass |
| data-validation | Pass | Pass | Pass |
| content-writer | Pass | Pass | Warn |
| fluff-detector | Pass | Pass | Pass |
| csv-wrangler | Pass | Pass | Pass |
| skill-linter | Pass | Pass | Warn |
| cloud-init-coder | Fail | Pass | Pass |
| anomaly-detector | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. One listing, cloud-init-coder, carries a Fail on the Gen Agent Trust Hub; seven carry a Warn on Snyk (devils-advocate, google-ads-strategy, viral-content, python-debugger, market-research, content-writer, skill-linter). The rest pass all three scanners.

## Limitations

- Snapshot data, verified 2026-12-18: 7,413 combined installs across 96 indexed listings; 52 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- The install index outruns the tree: slogan-generator, google-ads-strategy, viral-content, python-debugger, and several others carry install counts but have no matching directories in the current `master` tree; they survive only on the `legacy-marketplace` branch.
- Some skills require explicit invocation (12 of them set `disable-model-invocation: true` or the Codex equivalent), so they will not auto-trigger from a prompt.
- Installing the full catalog pulls 178 skill descriptions into a session; prefer a single category plugin or the Skills CLI to keep the description budget small.
- Skills named in the install index do not always match directory names (for example the listing csv-wrangler maps to the directory csv-wrangling on `master`).

## Related

- [Claude Marketing Skills - Marketer Agent Suite Setup](/hermes/skills/catalog/dgtldept-claude-marketing-setup)
- [Claude Swift Engineering Skills - Swift and TCA Setup](/hermes/skills/catalog/johnrogers-claude-swift-engineering-setup)
- [MPSTATS Skills - Marketplace Analytics and Photo Editing](/hermes/skills/catalog/mpstats-io-claude-code-skills-setup)
- [Claude Code Django - Django and HTMX Setup](/hermes/skills/catalog/waldencui-claude-code-django-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx skills add majesticlabs-dev/majestic-marketplace --list` first to confirm the current skill inventory before scripting installs.
- Install one category plugin at a time and use `/majestic-rails:dhh-rails-style` style namespaced invocation to keep descriptions out of unrelated sessions.
- Add `--global` to any `npx skills add` command for a user-level install, or omit `--agent` to choose interactively.
- When a listing name does not match a directory, grep the `master` and `legacy-marketplace` trees before fetching its SKILL.md.
- The `majestic-skill-finder` skill (installed from `tools/majestic-skill-finder`) recommends which skills to install for a given task, and can target `.agents/skills` or `.claude/skills`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
