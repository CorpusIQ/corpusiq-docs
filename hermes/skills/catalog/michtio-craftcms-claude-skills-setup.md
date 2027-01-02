---
title: "Craft CMS Claude Skills - Craft 5 Development Setup"
description: "michtio/craftcms-claude-skills: 1.0K combined installs across 16 listings; skills, agents and templates for Craft CMS 5 development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/michtio-craftcms-claude-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "craft cms", "php", "twig", "hosting"]
---

# Craft CMS Claude Skills - Setup Guide

**Source:** [michtio/craftcms-claude-skills](https://www.skills.sh/michtio/craftcms-claude-skills) via skills.sh - 1.0K combined installs across 16 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 93 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-15, skills under `skills/<name>/SKILL.md` with reference files and a per-skill version script, 577 files.
**Category:** Craft CMS 5 development (plugin and module PHP, content modeling, Twig front-end, hosting and deployment)
**Quality Tier:** 🟠 Orange. 16 of 16 sampled skills, 3 scanners each: 34 Pass, 5 Warn, 9 Fail.

michtio/craftcms-claude-skills is a production-oriented Claude Code skill set for Craft CMS 5, covering both plugin/module development (extending Craft) and site development (content modeling, Twig templates, front-end architecture). Beyond 16 skills and 150 reference files, it ships 8 subagents (planner, feature builder, code reviewer, debugger and gate writer) and a project template that scaffolds CLAUDE.md plus .claude/rules/ files.

The skills detect the project's Craft version through a read-only shell script and load automatically based on the task. A .ai/skills-profile.json extension point lets a team answer setup questions in advance and route a build slice through outside builders under the same gates as the built-in feature builder.

## Installation

Install as a Claude Code plugin (recommended), or via the Vercel skills CLI:

```bash
/plugin marketplace add michtio/craftcms-claude-skills
/plugin install craftcms-claude-skills@craftcms-claude-skills
```

```bash
npx skills add michtio/craftcms-claude-skills --all
```

To work on the repository itself, clone it and link the working copy:

```bash
git clone https://github.com/michtio/craftcms-claude-skills.git
cd craftcms-claude-skills && bash install.sh
```

Then open Claude Code in a Craft project and say "Set up Claude for this Craft project" to have craft-project-setup detect the project type and generate a tailored CLAUDE.md.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| craftcms | 114 | Craft CMS 5 plugin and module development in PHP: elements, services, controllers, migrations, events, GraphQL. |
| craft-content-modeling | 105 | Content architecture: sections, entry types, fields, Matrix, relations and eager loading. |
| ddev | 98 | DDEV local development environment for Craft projects: services, Xdebug, sharing, troubleshooting. |
| craft-php-guidelines | 98 | Craft CMS 5 PHP coding standards: PHPDoc, naming, class organization, ECS and PHPStan. |
| craft-site | 91 | Front-end Twig development: atomic design, components, Vite buildchain and auth flows. |
| craft-project-setup | 73 | Scaffold CLAUDE.md and .claude/rules/ files tailored to plugin, site, module or monorepo projects. |
| craft-garnish | 69 | Garnish, the control panel JavaScript UI toolkit for custom field types and CP assets. |
| craft-plugins | 62 | Index and router for 25 plugin-specific reference files (SEOMatic, Blitz, Formie, CKEditor and more). |
| servd | 61 | Servd managed hosting: push-to-deploy, asset storage, static caching and the queue runner. |
| craft-twig-guidelines | 55 | Twig coding standards: variable naming, null handling, whitespace control and include isolation. |
| craft-cloud | 52 | Craft Cloud serverless hosting: deploy pipeline, edge transforms, static caching and MySQL 8/Postgres 15. |
| craft-pest | 50 | Testing Craft plugins and modules with Pest and the markhuot/craft-pest-core harness. |
| craft-plugin-release | 46 | Releasing Craft plugins: tagging, Packagist propagation, GitHub releases and history rewrites. |
| craft-fortrabbit | 9 | fortrabbit managed PHP hosting with a Craft software template and git push-to-deploy. |
| craft-mcp | 4 | Craft 5.12+ MCP servers, OAuth server and personal access tokens for connecting AI clients. |
| craft-gated-build | 3 | Gated build with outside builders listed in .ai/skills-profile.json under lock and review checks. |

No indexed listings fall below the threshold; all 16 appear above.

## Why This Matters for Hermes Agents

Craft CMS is version-sensitive: an answer that is correct for Craft 5.9 can be wrong for 5.12, and the difference is often a deprecation or a moved API. This suite's skills read the project's composer.lock and vendor tree to answer against the installed version, which is the kind of grounding a general model answer lacks.

For a Hermes agent maintaining a Craft site or plugin, the reference density is the point: craftcms alone carries 31 reference files, craft-plugins indexes 25 third-party plugins by name, and craft-site covers the Twig atomic-design patterns that make front-end work repeatable. The subagents (code reviewer, debugger, feature builder) encode a build-verify workflow that writes gate tests before the implementation, which keeps an agent's changes provable rather than plausible.

## Usage

| You say | What happens |
|---|---|
| "Set up Claude for this Craft project" | craft-project-setup detects the project type and scaffolds CLAUDE.md and .claude/rules/. |
| "Add a field to this section" | craft-content-modeling applies the field-handle and project config workflow. |
| "Write a Twig component for this" | craft-site and craft-twig-guidelines apply the atomic-design and whitespace conventions. |
| "Build a plugin service" | craftcms and craft-php-guidelines guide the PHP, PHPDoc and ECS conventions. |
| "Deploy this to Servd" | servd configures asset storage, static caching and the queue runner. |
| "Release my plugin" | craft-plugin-release walks tagging, Packagist verification and the GitHub release. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/michtio/craftcms-claude-skills/main/skills/craftcms/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/michtio/craftcms-claude-skills/main/skills/craft-content-modeling/SKILL.md | head -8
```

After installing, open a Craft project and confirm the session-start hook reports the detected Craft version.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| craftcms | Pass | Pass | Fail |
| craft-content-modeling | Warn | Pass | Warn |
| ddev | Pass | Pass | Fail |
| craft-php-guidelines | Pass | Pass | Pass |
| craft-site | Pass | Pass | Warn |
| craft-project-setup | Pass | Pass | Fail |
| craft-garnish | Pass | Pass | Pass |
| craft-plugins | Pass | Pass | Fail |
| servd | Pass | Pass | Fail |
| craft-twig-guidelines | Pass | Pass | Pass |
| craft-cloud | Pass | Pass | Fail |
| craft-pest | Pass | Pass | Warn |
| craft-plugin-release | Pass | Pass | Fail |
| craft-fortrabbit | Pass | Pass | Fail |
| craft-mcp | Pass | Pass | Fail |
| craft-gated-build | Pass | Pass | Warn |

The sample covers all 16 indexed listings, with 34 Pass, 5 Warn and 9 Fail across the three scanners. The nine Fail cells are all Snyk findings, concentrated on the hosting and deployment skills (ddev, servd, craft-cloud, craft-fortrabbit, craft-mcp and others). The Gen Agent Trust Hub returns a single Warn for craft-content-modeling.

## Limitations

- Snapshot data, verified 2027-01-02: 990 combined installs across 16 indexed listings; 93 GitHub stars; Apache-2.0; last pushed 2026-12-15. Counts drift over time.
- Nine Snyk Fail cells fall across most of the hosting and release skills, so review those findings on skills.sh before trusting the corresponding guidance in production.
- The plugin install route ships skills only when updated by hand or with auto-update enabled; the npx route installs skills but no hooks.
- Craft version support is bounded to 5.0 through 5.12.x; the 1.4.x branch is a frozen snapshot targeting Craft 5.9.
- The install.sh symlink route is for working on the repository, not for normal use, and requires uninstalling the plugin first.

## Related

- [Drupal Claude Skills - Drupal Development Setup](/hermes/skills/catalog/drupal-claude-skills-setup)
- [WordPress Agent Skills - Official WP Development Setup](/hermes/skills/catalog/wordpress-agent-skills-setup)
- [Automattic Agent Skills - WordPress Development Setup](/hermes/skills/catalog/automattic-agent-skills-setup)
- [Drupal AI - Drupal 11 Toolkit Setup](/hermes/skills/catalog/drupal-ai-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the plugin route and enable auto-update so the session-start notice surfaces new releases and version changes.
- Let craft-project-setup hide skills and MCP servers for unrelated work so they stop costing tokens each step.
- Read the plugin reference file first when a task names a third-party plugin; craft-plugins routes by name.
- Keep craft-pest loaded for any test work so the Pest isolation and database-safety guards apply.
- Treat the Snyk Fail cells as a prompt to read the hosting skill's own limitations before running its commands.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
