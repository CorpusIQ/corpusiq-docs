---
title: "Jorge Rosal WordPress Skills - Review Suite Setup"
description: "jorgerosal/wordpress-skills: 1.7K combined installs across 18 listings; Claude and Codex skills for WordPress code review, triage and development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jorgerosal-wordpress-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "wordpress", "code review", "woocommerce", "gutenberg"]
---

# Jorge Rosal WordPress Skills - Setup Guide

**Source:** [jorgerosal/wordpress-skills](https://www.skills.sh/jorgerosal/wordpress-skills) via skills.sh - 1.7K combined installs across 18 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 124 stars, MIT license, `main` branch, last pushed 2026-06-07, canonical skills at `claude-skills/<name>/SKILL.md` with parallel `codex-skills/` wrappers and `commands/` slash commands (162 files).
**Category:** WordPress code review and development
**Quality Tier:** 🟢 Green. 18 of 18 sampled skills, 3 scanners each: 54 Pass, 0 Warn, 0 Fail.

Professional WordPress skills for Claude Code and Codex, built for AI-assisted code review, fast triage, onboarding and modern WordPress development. The eighteen domains span plugin architecture, security audits, ACF and content modeling, headless WPGraphQL, blocks, themes, WooCommerce, REST APIs, admin UI, migrations, accessibility, testing, release engineering, WP-CLI operations, Playground and PHPStan.

The repository layers Claude-oriented skills over a shared reference library, with parallel Codex wrappers that reuse the same domain references so review heuristics stay aligned. A GitHub Pages docs site doubles as a search-friendly guide surface, and the skills emit line-numbered, severity-based findings with fix guidance and cross-skill handoffs.

## Installation

The README installs via git and manual copies for Claude Code and Codex; it carries no `npx skills` line, so the skills.sh listing command is:

```bash
npx skills add jorgerosal/wordpress-skills
```

Claude Code, project install (recommended):

```bash
git submodule add https://github.com/jorgerosal/wordpress-skills.git .claude/plugins/wordpress-skills
git commit -m "Add WordPress Claude skills"
```

Claude Code, user account install:

```bash
git clone https://github.com/jorgerosal/wordpress-skills.git ~/.claude/plugins/wordpress-skills
```

Codex, all skills:

```bash
mkdir -p ~/.codex/skills
cp -r codex-skills/* ~/.codex/skills/
cp -r claude-skills ~/.codex/claude-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wp-security-review | 162 | Security review: XSS, SQL injection, CSRF, auth and escaping. |
| wp-acf-and-content-modeling | 114 | Review ACF field groups, CPTs, taxonomies and content modeling. |
| wp-woocommerce-dev | 106 | Review WooCommerce extensions for HPOS, gateways and templates. |
| wp-accessibility-review | 105 | Review keyboard, focus, ARIA and semantic accessibility. |
| wp-theme-development | 103 | Review theme.json, block themes and FSE patterns. |
| wp-site-audit-and-onboarding | 101 | Classify an inherited WordPress stack and route follow-up reviews. |
| wp-test-strategy | 95 | Plan unit, integration and E2E testing coverage. |
| wp-performance-review | 94 | Find query, caching, cron and asset-loading bottlenecks. |
| wp-migration-upgrade-review | 90 | Review migrations, dbDelta, backfills and rollback safety. |
| wp-admin-ui-development | 87 | Review admin screens, menus and Settings API usage. |
| wp-headless-and-wpgraphql | 85 | Review WPGraphQL schema, preview/auth and cache invalidation. |
| wp-rest-api-development | 84 | Review REST routes, permission callbacks and schemas. |
| wp-wpcli-and-ops | 81 | Review WP-CLI commands and operational runbooks. |
| wp-phpstan-review | 81 | Review PHPStan config, baselines and WordPress stubs. |
| wp-ci-cd-and-release-engineering | 81 | Review CI/CD pipelines, packaging and release flows. |
| wp-plugin-development | 81 | Review plugin architecture and WordPress.org readiness. |
| wp-block-development | 80 | Review block.json, render callbacks and the Interactivity API. |
| wp-playground-development | 78 | Review Playground Blueprints and reproducible demos. |

No indexed listings fall below the threshold; all 18 appear above.

## Why This Matters for Hermes Agents

WordPress review work is repetitive and detail-heavy, and the domain rules are easy to get subtly wrong: escaping and nonce checks, HPOS compatibility, block.json schema, theme.json structure, dbDelta idempotency. This suite encodes those rules into eighteen narrow skills so an agent reviews against the same checklist a senior WordPress engineer would use, then hands findings to the right follow-up review. The shared reference library plus thin Codex wrappers is a clean pattern for keeping two agent harnesses aligned without duplicating the content. For a builder, the slash-command layer (a full review command and a faster triage command per domain) is a good model for giving users both depth and speed.

## Usage

| You say | What happens |
|---|---|
| "Review this plugin for performance issues" | Matches wp-performance-review and reports query, caching and cron findings. |
| "Audit this theme for security problems" | Runs wp-security-review for XSS, SQL injection, CSRF and auth gaps. |
| "Onboard me to this WordPress repo" | Runs wp-site-audit-and-onboarding to classify the stack and route reviews. |
| "/wp-woo-review wp-content/plugins/my-woo-extension" | Runs the WooCommerce extension review for HPOS and gateway safety. |
| "Check this block.json setup" | Uses wp-block-development to validate the schema and render callbacks. |
| "Review these custom REST routes" | Uses wp-rest-api-development for permission callbacks and schema design. |

## Verification

Confirm a representative skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jorgerosal/wordpress-skills/main/claude-skills/wp-security-review/SKILL.md | head -12
```

After installing, open a WordPress project and run a namespaced command such as `/wordpress-skills:wp-perf-review` to confirm the plugin loaded.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wp-security-review | Pass | Pass | Pass |
| wp-acf-and-content-modeling | Pass | Pass | Pass |
| wp-woocommerce-dev | Pass | Pass | Pass |
| wp-accessibility-review | Pass | Pass | Pass |
| wp-theme-development | Pass | Pass | Pass |
| wp-site-audit-and-onboarding | Pass | Pass | Pass |
| wp-test-strategy | Pass | Pass | Pass |
| wp-performance-review | Pass | Pass | Pass |
| wp-migration-upgrade-review | Pass | Pass | Pass |
| wp-admin-ui-development | Pass | Pass | Pass |
| wp-headless-and-wpgraphql | Pass | Pass | Pass |
| wp-rest-api-development | Pass | Pass | Pass |
| wp-wpcli-and-ops | Pass | Pass | Pass |
| wp-phpstan-review | Pass | Pass | Pass |
| wp-ci-cd-and-release-engineering | Pass | Pass | Pass |
| wp-plugin-development | Pass | Pass | Pass |
| wp-block-development | Pass | Pass | Pass |
| wp-playground-development | Pass | Pass | Pass |

The sample covers 18 of 18 indexed listings. All eighteen carry Pass across all three scanners (54 Pass, 0 Warn, 0 Fail).

## Limitations

- Snapshot data, verified 2026-12-20: 1,708 combined installs across 18 indexed listings; 124 GitHub stars; MIT license; last pushed 2026-06-07. Counts drift over time.
- Last pushed 2026-06-07, older than most catalog entries.
- Three skills are marked in progress in the README: wp-wpcli-and-ops, wp-playground-development and wp-phpstan-review.
- Codex wrappers reuse the claude-skills reference library; commands are namespaced when installed as a plugin.
- These skills are not affiliated with or endorsed by WordPress or WooCommerce.

## Related

- [Automattic Agent Skills - WordPress Development Setup](/hermes/skills/catalog/automattic-agent-skills-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [WooCommerce Agent Skills - Store Development](/hermes/skills/catalog/woocommerce-agent-skills-setup)
- [WordPress Agent Skills - Audit and Optimize Setup](/hermes/skills/catalog/agent-skills-wordpress-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use Option 1 (submodule) for shared and client projects, Option 2 for solo use across projects.
- Start any inherited repo with wp-site-audit-and-onboarding to route the follow-up reviews.
- Plugin-installed commands are namespaced: `/wordpress-skills:wp-perf-review`.
- As a contributor, run `python3 scripts/validate_repo.py` before opening a PR.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
