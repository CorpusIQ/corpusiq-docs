---
title: "Quarkus Skills - Agent Skills for Quarkus Apps Setup"
description: "quarkusio/skills: 0.5K combined installs across 3 listings; agent skills to develop, maintain and migrate Quarkus applications."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/quarkusio-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "quarkus", "java", "spring migration", "mcp"]
---

# Quarkus Skills - Setup Guide

**Source:** [quarkusio/skills](https://www.skills.sh/quarkusio/skills) via skills.sh - 0.5K combined installs across 3 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 37 stars, Apache-2.0 license, `main` branch, last pushed 2026-11-26, three skills under `skills/<name>/SKILL.md`, 1,470 files (mostly test fixtures and sample projects).
**Category:** Java application development, Quarkus maintenance and Spring Boot migration
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 7 Pass, 1 Warn, 1 Fail.

quarkusio/skills is the official agent-skills project for developing, maintaining and migrating Quarkus applications. It ships three skills: migrate-spring-to-quarkus for porting Spring Boot apps through a modular, gate-driven process, quarkus-update for checking and upgrading a project's Quarkus version, and scaffold-quarkus-mcp-server for bootstrapping a new Quarkus MCP server.

The repository is notable for its testing framework: the tests folder is a Java AI framework that runs a skill against a defined project and applies checks to the migrated result, using the SmallRye ACP client to drive an ACP agent from a registry. That makes the migration skill unusually well exercised before it reaches you.

## Installation

```bash
npx skills add quarkusio/skills
npx skills add quarkusio/skills --list
npx skills add quarkusio/skills --skill quarkus-update
npx skills add quarkusio/skills -a claude-code
```

The first line installs all three skills, the second lists what is available, the third installs one skill by name, and the fourth targets a specific agent. Inside Claude Code the plugin marketplace works too: `/plugin marketplace add quarkusio/skills` then `/plugin install quarkus-appdev@quarkus-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| migrate-spring-to-quarkus | 222 | Migrate Spring Boot applications to Quarkus with a modular, gate-driven approach and Spring compatibility extensions. |
| quarkus-update | 212 | Check whether a Quarkus project's build files are up to date and upgrade the Quarkus version with guidance. |
| scaffold-quarkus-mcp-server | 34 | Scaffold a complete Quarkus MCP server project with tools, resources and prompts, bootstrapped via code.quarkus.io. |

No indexed listings fall below the cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

Spring Boot to Quarkus migration is a multi-file, convention-heavy job: annotations, build files, configuration, frontend templates and tests all move at once. A generic agent tends to migrate piecemeal and leave the project in a state that compiles by luck. This skill turns the migration into ordered modules with prerequisite discovery, planning and a resumable state, so a Hermes agent can hand back a build that is actually verified.

The quarkus-update skill closes a smaller but real gap: knowing whether a project's build matches the latest Quarkus conventions before a manual upgrade. And the scaffold skill removes the boilerplate of a new MCP server, giving the agent a correct starting point with tools, resources, prompts and Java tests included.

For builders standardizing on Quarkus, having the official repository behind these skills means the guidance tracks upstream releases rather than a third-party snapshot.

## Usage

| You say | What happens |
|---|---|
| "Migrate this Spring Boot app to Quarkus" | Loads migrate-spring-to-quarkus and runs the gate-driven migration module by module. |
| "Is my Quarkus project up to date?" | Loads quarkus-update and compares the build against reference generated projects. |
| "Upgrade my Quarkus version" | Loads quarkus-update and applies the upgrade with guidance on what to change. |
| "Scaffold a new Quarkus MCP server" | Loads scaffold-quarkus-mcp-server and generates a project skeleton with tools, resources and prompts. |
| "Check my migration compiles" | Loads migrate-spring-to-quarkus and runs the compile-fix module to close the gap. |

## Verification

Confirm the two main skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/quarkusio/skills/main/skills/migrate-spring-to-quarkus/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/quarkusio/skills/main/skills/quarkus-update/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| migrate-spring-to-quarkus | Pass | Pass | Fail |
| quarkus-update | Pass | Pass | Warn |
| scaffold-quarkus-mcp-server | Pass | Pass | Pass |

The sample covers all 3 indexed listings, with 7 Pass, 1 Warn and 1 Fail across the three scanners. The single Fail cell lands in migrate-spring-to-quarkus on Snyk, and quarkus-update carries a Warn on Snyk; scaffold-quarkus-mcp-server is clean on all three.

## Limitations

- Snapshot data, verified 2026-12-24: 468 combined installs across 3 indexed listings; 37 GitHub stars; Apache-2.0; last pushed 2026-11-26. Counts drift over time.
- The migration skill is the most exercised but also the highest-risk surface; it rewrites build files and annotations, so run it with version control and review the diff.
- The scaffold skill bootstraps through code.quarkus.io, which needs network access to generate the project skeleton.
- Install counts are small relative to enterprise Java adoption, so the suite's install base is early.
- The repository is largely test fixtures and sample projects (1,470 files), so the actual skill surface is much smaller than the file count suggests.

## Related

- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [Agent Skills for Vibe Coding CLI - Setup Guide](/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup)
- [WordPress Agent Skills - Audit and Optimize Setup](/hermes/skills/catalog/agent-skills-wordpress-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the migration under version control and review each module's diff before accepting it.
- Use `--list` first to see the exact skill names, then install only what a job needs.
- Target a specific agent with `-a claude-code` when you do not want the interactive agent prompt.
- The migrate skill supports Spring compatibility extensions as an intermediate step when a full rewrite is not possible.
- Check quarkus-update before any manual upgrade so the comparison is against the latest reference projects.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
