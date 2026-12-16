---
title: "WordPress Performance Skill - Core Web Vitals Setup"
description: "bartekmis/wordpress-performance-best-practices: 0.8K combined installs across 1 listing; WordPress performance rules for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bartekmis-wordpress-performance-best-practices-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "wordpress", "performance", "core web vitals"]
---

# WordPress Performance Skill - Setup Guide

**Source:** [bartekmis/wordpress-performance-best-practices](https://www.skills.sh/bartekmis/wordpress-performance-best-practices) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 13 stars, MIT license, `main` branch, last pushed 2026-04-19, skill at the repo root (`SKILL.md`, `AGENTS.md`, `metadata.json`) with a `rules/` directory of performance rules.
**Category:** WordPress performance and coding standards
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

`bartekmis/wordpress-performance-best-practices` is a single skill that encodes WordPress performance rules for AI agents. Created by Bartek Mis at WOW - Wielka Optymalizacja WordPressa, it compiles rules grounded in the WordPress VIP Coding Standards, WordPress Coding Standards and 10up Engineering Best Practices.

The rules are organized into eight sections (database, caching, assets, theme, plugin, media, API and advanced patterns), each marked with an impact level. A build script compiles them into a single AGENTS.md for context inclusion.

## Installation

The README installs the skill in Claude Code with:

```bash
npx add-skill bartekmis/wordpress-performance-best-practices
```

Note the command is `npx add-skill` (not `npx skills add`). Once installed, the rules are applied automatically when the agent works on WordPress code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wordpress-performance-best-practices | 773 | Review WordPress code against performance rules across database, caching, assets, theme, plugin, media, API and advanced sections. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

WordPress performance failures are mostly repeatable, well-documented mistakes: unindexed meta queries, missing prepared statements, scripts enqueued site-wide, images served without responsive sizing. A skill that encodes these rules means an agent flags them at review time instead of after a slow page ships.

Because the rules carry an impact level (CRITICAL down to LOW), an agent can prioritize the fixes that matter and skip cosmetic ones. The compiled AGENTS.md gives a single context-friendly bundle of every rule, which suits agents that pay per token.

For builders, the repo is also a clean example of a rules-as-markdown workflow: individual rule files feed a build step that regenerates a single compiled file, so adding a rule does not break existing ones.

## Usage

| You say | What happens |
|---|---|
| "Review this theme for performance issues" | The skill checks theme templates against rules on loop optimization, hook placement and template parts. |
| "Check my database queries" | The skill applies the db- rules: prepared statements, meta query indexing, limit results and WP_Query usage. |
| "Is this plugin loading assets correctly?" | The skill applies plugin and asset rules for conditional loading, proper enqueue and defer/async. |
| "Audit media handling on this site" | The skill checks image sizes, lazy loading and responsive images. |
| "Add object caching to this plugin" | The skill applies the cache- rules on object cache and transient use. |
| "Review my REST API endpoints" | The skill applies the api- rules on REST optimization, admin-ajax and nonce validation. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/bartekmis/wordpress-performance-best-practices/main/SKILL.md | head -20
```

The repo root also carries AGENTS.md (the compiled rule bundle), metadata.json and the rules/ directory. For AI agents the README says to include AGENTS.md in context or use SKILL.md for agent-framework integration.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wordpress-performance-best-practices | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-16: 773 combined installs across 1 indexed listing; 13 GitHub stars; MIT license; last pushed 2026-04-19. Counts drift over time.
- Single skill only; the rules target WordPress performance specifically, not general PHP or plugin architecture review.
- Last pushed 2026-04-19, so the rule set has not been refreshed for several months.
- The skill is opinionated, encoding the author's preferred performance standards rather than a neutral reference.
- Install is documented only for Claude Code via `npx add-skill`; the README shows no whole-suite or other-agent install command.

## Related

- [WordPress Agent Skills - Official WP Development Setup](/hermes/skills/catalog/wordpress-agent-skills-setup)
- [WordPress Agent Skills - Audit and Optimize Setup](/hermes/skills/catalog/agent-skills-wordpress-setup)
- [Automattic Agent Skills - WordPress Development Setup](/hermes/skills/catalog/automattic-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Include the compiled AGENTS.md in context for a single, token-efficient bundle of every rule.
- Use the impact levels to triage: fix CRITICAL rules first, skip LOW ones on tight deadlines.
- Follow the contributing format (rule file, prefix, bad and good examples) if you add your own rules.
- Rebuild with `npm install` and `npm run build` under `build/` after editing rules so AGENTS.md stays current.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
