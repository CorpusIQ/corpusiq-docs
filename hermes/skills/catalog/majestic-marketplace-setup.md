---
title: "Majestic Marketplace - Archived Plugin Collection Setup"
description: "majesticlabs-dev/majestic-marketplace: 7,331 combined installs across 96 indexed listings, an archived multi-plugin Claude Code marketplace."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/majestic-marketplace-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "claude plugin", "rails", "marketplace"]
---

# Majestic Marketplace - Setup Guide

**Source:** [majesticlabs-dev/majestic-marketplace](https://www.skills.sh/majesticlabs-dev/majestic-marketplace) via skills.sh - 7,331 combined installs across 96 indexed listings.

**GitHub:** [majesticlabs-dev/majestic-marketplace](https://github.com/majesticlabs-dev/majestic-marketplace), 50 stars, branch master, last pushed 2026-09-10, archived. Skills live under `plugins/<name>/skills/<skill>/SKILL.md` in a 523-file tree; the README states a Polyform NonCommercial 1.0.0 license.

**Category:** Marketplace - an archived multi-plugin Claude Code marketplace.

**Quality Tier:** 🟡 Yellow. 12 of 96 skills sampled across 3 scanners: 31 Pass, 5 Warn, 0 Fail. Warns came from Gen Agent Trust Hub on frontend-design and from Snyk on google-ads-strategy, viral-content, python-debugger, and market-research.

majestic-marketplace is an archived Claude Code marketplace organized around a "plan, work, assess, reflect" workflow, with plugins that span Rails, React, Python, DevOps, data engineering, marketing, and sales. skills.sh indexes 96 of its skills with 7,331 combined installs. The repository is no longer maintained, and its own README recommends Majestic Abilities as the successor, so this guide documents a snapshot rather than a project you would start new work on.

The collection is split into named plugins (majestic-engineer, majestic-rails, majestic-react, majestic-python, majestic-devops, and more), each bundling agents, commands, and skills. Skills live under each plugin's `skills/<name>/SKILL.md` rather than a flat directory, and the repo also ships an installer, output-style presets, shell settings, and a Ruby-based converter that exports plugins to OpenCode and Codex.

## Installation

```bash
# Run the interactive installer
curl -fsSL https://raw.githubusercontent.com/majesticlabs-dev/majestic-marketplace/master/install.sh | bash

# Claude Code: add the marketplace, then install a plugin
/plugin marketplace add https://github.com/majesticlabs-dev/majestic-marketplace.git
/plugin install majestic-engineer

# Export plugins to Codex or OpenCode (requires Ruby)
./scripts/install-codex.sh --all
./scripts/install-opencode.sh --all
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| devils-advocate | 294 | Forces adversarial reasoning before committing to decisions, to avoid premature commitment bias. |
| slogan-generator | 262 | Generate marketing slogans and taglines. |
| frontend-css-patterns | 183 | Framework-agnostic CSS patterns for typography, color, motion, and spatial composition. |
| stimulus-coder | 179 | Create or refactor Stimulus controllers with Hotwire conventions and targets/values usage. |
| hotwire-coder | 174 | Implement Hotwire features with Turbo Drive, Turbo Frames, and Turbo Streams. |
| frontend-design | 163 | Distinctive, production-grade frontend interfaces with framework guidance for Tailwind, React, Vue, and Rails. |
| google-ads-strategy | 146 | Google Ads campaign strategy guidance. |
| viral-content | 130 | Guidance for creating content designed to spread. |
| python-debugger | 103 | Debug Python errors by analyzing tracebacks, reproducing issues, and identifying root causes. |
| market-research | 91 | Market research guidance. |
| tailwind-styling | 90 | Responsive, performant Tailwind CSS styles for React components and design systems. |
| etl-patterns | 85 | Production ETL patterns, routing to core reliability patterns and incremental load strategies. |

These are the 12 skills skills.sh sampled for security, which are also the highest-installed. The remaining 84 indexed skills cover Rails, React, Python, DevOps, data engineering, and workflow roles across the plugin set.

## Why This Matters for Hermes Agents

For a Hermes agent this is a large, archived capability catalog more useful for reference than for fresh adoption. The skills are plain SKILL.md files with YAML frontmatter, so the agent can read any contract directly, and the install paths map cleanly: a skill such as devils-advocate lives at `plugins/majestic-tools/skills/devils-advocate/SKILL.md`. The workflow skills (blueprint, build-task, code-review, quality-gate, reflect) encode a plan-then-work-then-assess-then-reflect loop that an agent can borrow even without installing the whole marketplace. The strongest individual pieces are the framework-specific coders - stimulus-coder, hotwire-coder, frontend-design - which pair with Rails and Hotwire work. The main caveats are structural rather than functional: the repo is archived, the license is Polyform NonCommercial 1.0.0 (personal use only without written permission), and the OpenCode/Codex export path runs a Ruby converter rather than a plain file copy.

## Usage

| You say | What happens |
|---|---|
| "Pressure-test this architectural decision" | devils-advocate forces adversarial reasoning before the choice is committed. |
| "Add a Stimulus controller" | stimulus-coder applies Hotwire conventions and targets/values patterns. |
| "Debug this Python traceback" | python-debugger analyzes the traceback, reproduces the issue, and proposes a fix. |
| "Build an ETL pipeline" | etl-patterns routes to core reliability and incremental load strategies. |

## Verification

```bash
# Confirm a sampled skill landed (paths live under plugins/*/skills/)
ls plugins/majestic-tools/skills/devils-advocate/SKILL.md

# Fetch a raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/majesticlabs-dev/majestic-marketplace/master/plugins/majestic-tools/skills/devils-advocate/SKILL.md | head -n 5

# List installed plugins
/plugin list
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| devils-advocate | Pass | Pass | Pass |
| slogan-generator | Pass | Pass | Pass |
| frontend-css-patterns | Pass | Pass | Pass |
| stimulus-coder | Pass | Pass | Pass |
| hotwire-coder | Pass | Pass | Pass |
| frontend-design | Warn | Pass | Pass |
| google-ads-strategy | Pass | Pass | Warn |
| viral-content | Pass | Pass | Warn |
| python-debugger | Pass | Pass | Warn |
| market-research | Pass | Pass | Warn |
| tailwind-styling | Pass | Pass | Pass |
| etl-patterns | Pass | Pass | Pass |

Of the 36 sampled cells, 31 are Pass, 5 are Warn, and 0 are Fail, so review frontend-design, google-ads-strategy, viral-content, python-debugger, and market-research before enabling them.

## Limitations

- Snapshot data, verified 2026-12-04: 7,331 combined installs across 96 indexed listings; 50 GitHub stars; last pushed 2026-09-10. Counts drift over time.
- The marketplace is archived, and the README points users to Majestic Abilities as the successor.
- The license is Polyform NonCommercial 1.0.0: personal, non-commercial use only; commercial use requires written permission.
- Skills live under `plugins/<name>/skills/<skill>/SKILL.md` rather than a flat directory, and the OpenCode/Codex export path requires Ruby.
- Five of the twelve sampled skills carry a Warn verdict, so vet those before production use.

## Related

- [Open Agent Hub Setup](/hermes/skills/catalog/open-agent-hub-setup) - another indexed multi-skill hub for comparison.
- [Superpowers Setup](/hermes/skills/catalog/superpowers-setup) - a methodology referenced by this marketplace.
- [Awesome Claude Code Toolkit Setup](/hermes/skills/catalog/awesome-claude-code-toolkit-setup) - a broader Claude Code skill index.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Prefer the successor Majestic Abilities for new work; this repository is archived.
- Check the license before commercial use: Polyform NonCommercial permits personal use only without written permission.
- Expect the OpenCode/Codex export to run a Ruby converter, not a plain file copy, so keep a Ruby toolchain available.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
