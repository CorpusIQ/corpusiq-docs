---
title: "Laravel Agent Skills - Official Laravel Collection"
description: "laravel/agent-skills: 1.4K combined installs across 3 listings; official Laravel skills for starter kits, Nightwatch and Laravel Cloud deploys."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/laravel-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "laravel", "laravel cloud", "nightwatch"]
---

# Laravel Agent Skills - Setup Guide

**Source:** [laravel/agent-skills](https://www.skills.sh/laravel/agent-skills) via skills.sh - 1.4K combined installs across 3 indexed listings; first seen December 7, 2026 (Dec 7 morning sweep)

**GitHub:** [laravel/agent-skills](https://github.com/laravel/agent-skills), 750 stars, no LICENSE file, branch main, last pushed 2026-12-01, not archived. Skills are grouped into three plugins - laravel, laravel-cloud and laravel-nightwatch - each with its own plugin.json plus .claude-plugin and .cursor-plugin marketplace files.

**Category:** Official Laravel agent skills - starter kit upgrades, Laravel Cloud deployments, and Nightwatch observability configuration.

**Quality Tier:** 🟡 Yellow - the sampled skills carry Warn verdicts but no Fail.

laravel/agent-skills is the official Laravel organization's collection of agent skills, distributed as Claude Code and Cursor plugins. It is a small, focused set: only 3 indexed listings on skills.sh, held across three plugins. The laravel plugin bundles the laravel-simplifier agent (which reviews recently modified PHP and Laravel code for clarity and applies PSR-12) plus the starter-kit-upgrade skill. The laravel-cloud plugin deploys and manages applications on Laravel Cloud through the cloud CLI, and the laravel-nightwatch plugin configures Nightwatch data collection, sampling, filtering and redaction.

The repository carries no LICENSE file, though the individual SKILL.md frontmatter fields declare a per-skill MIT license. It also ships a Nightwatch MCP server and an update workflow. Because the org ships it officially, the skills track the current Laravel toolchain (Laravel Cloud, Nightwatch, and the Laravel starter kits) rather than a third-party approximation.

## Installation

The README installs via the Claude Code plugin marketplace:

```bash
/plugin marketplace add laravel/agent-skills
/plugin install laravel@laravel
/plugin install laravel-cloud@laravel
/plugin install laravel-nightwatch@laravel
```

In Cursor, search for Laravel in the plugin marketplace panel and install the plugins you need. Individual skills can also be installed directly with the skills CLI:

```bash
npx skills add https://github.com/laravel/agent-skills/tree/main/laravel/skills/starter-kit-upgrade
npx skills add https://github.com/laravel/agent-skills/tree/main/laravel-nightwatch/skills/configure-nightwatch
npx skills add https://github.com/laravel/agent-skills/tree/main/laravel-cloud/skills/deploying-to-cloud
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| starter-kit-upgrade | 590 | Selectively pull upstream improvements from a Laravel starter kit into a project bootstrapped from one, one feature at a time on a dedicated branch. |
| configure-nightwatch | 474 | Configure Laravel Nightwatch data collection, sampling rates, filtering rules and redaction policies. |
| deploying-laravel-cloud | 364 | Deploy and manage applications on Laravel Cloud using the cloud CLI, covering environments, databases, caches, queues, domains and secrets. |

No indexed listings fall below the 100-install threshold; all 3 appear above.

## Why This Matters for Hermes Agents

These are the only skills in this sweep that ship from the Laravel organization itself, so they encode the framework's own conventions rather than a third-party reading of them. starter-kit-upgrade solves a genuinely hard problem: pulling a single upstream feature from a starter kit into a project the user has customized, without auto-merging their changes, by comparing user-now against upstream-now byte by byte on a dedicated branch. configure-nightwatch turns observability setup into explicit sampling, filtering and PII-redaction decisions. deploying-laravel-cloud routes every cloud operation through the cloud CLI instead of guessed dashboard or API workflows. For a builder working in the Laravel ecosystem, adopting the official plugins means your agent's guidance stays aligned with the tools the org actually maintains.

## Usage

| You say | What happens |
|---|---|
| "Sync the toast notification feature from my starter kit" | starter-kit-upgrade pulls that one feature onto a dedicated branch. |
| "Pull the 2FA autofocus fix from upstream" | starter-kit-upgrade applies the fix without touching customized files. |
| "Deploy my app to Laravel Cloud" | deploying-laravel-cloud runs the cloud CLI deployment workflow. |
| "Set up a database and cache for staging" | deploying-laravel-cloud provisions the resources via the cloud CLI. |
| "Configure Nightwatch sampling for production" | configure-nightwatch sets sampling rates and filtering rules. |
| "Set up PII redaction in Nightwatch" | configure-nightwatch applies redaction policies to event collection. |
| "Review my recent Laravel changes" | the laravel-simplifier agent refines the code for clarity and PSR-12. |

## Verification

```bash
# Review the starter-kit-upgrade contract before installing
curl -fsSL https://raw.githubusercontent.com/laravel/agent-skills/main/laravel/skills/starter-kit-upgrade/SKILL.md | head -n 12
# Review the Laravel Cloud deploy skill (directory is named deploying-to-cloud)
curl -fsSL https://raw.githubusercontent.com/laravel/agent-skills/main/laravel-cloud/skills/deploying-to-cloud/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| starter-kit-upgrade | Pass | Pass | Pass |
| configure-nightwatch | Pass | Pass | Pass |
| deploying-laravel-cloud | Pass | Pass | Warn |

All three listings carry a Pass on Gen Agent Trust Hub and Socket; deploying-laravel-cloud carries a single Snyk Warn. The repository carries no LICENSE file at the root.

## Limitations

- Snapshot data, verified December 7, 2026: 1,428 combined installs across 3 indexed listings; 750 GitHub stars; no LICENSE file; last pushed 2026-12-01. Counts drift over time.
- The repository has no root LICENSE file, even though individual SKILL.md frontmatter fields declare a per-skill MIT license.
- Only 3 listings are indexed; the repo also ships the laravel-simplifier agent and a Nightwatch MCP server that are not indexed as skills.
- The skills.sh index names the deploy skill deploying-laravel-cloud, while its directory and frontmatter name are deploying-to-cloud.
- Skills assume the current Laravel toolchain (Laravel Cloud, Nightwatch and the current starter kits); older setups may not match.

## Related

- [Superpowers Laravel - Laravel Skills for Claude Code Setup](/hermes/skills/catalog/superpowers-laravel-setup)
- [Laravel Claude Agents - Laravel Skills and Subagents Setup](/hermes/skills/catalog/laravel-claude-agents-setup)
- [Laravel Boost - Laravel AI Development Setup](/hermes/skills/catalog/laravel-boost-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install through the plugin marketplace rather than copying SKILL.md files, so plugin metadata and the Nightwatch MCP server come along.
- Use starter-kit-upgrade only for a single named feature at a time on a dedicated branch, never a full version bump.
- For Laravel Cloud, prefer the cloud CLI over dashboard or API workflows.
- Treat the per-skill MIT fields with caution: the repository root still lacks a LICENSE file, so clarify licensing before redistribution.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
