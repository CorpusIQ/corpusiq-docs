---
title: "Depot Skills - Build and CI Agent Skills Setup"
description: "depot/skills: 1.6K combined installs across 4 listings; agent skills that teach correct Depot CLI, build, CI and runner usage."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/depot-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "ci", "docker", "depot"]
---

# Depot Skills - Setup Guide

**Source:** [depot/skills](https://www.skills.sh/depot/skills) via skills.sh - 1.6K combined installs across 4 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 3 stars, no LICENSE file, `main` branch, last pushed 2026-12-17, four skills as sub-directories under `skills/` each with a SKILL.md plus optional agents/ and assets/ folders, 31 files.
**Category:** Developer tools (Depot build platform: container builds, GitHub Actions runners, Depot CI, account and CLI setup)
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 8 Pass, 0 Warn, 4 Fail.

Depot publishes skills that teach AI coding agents how to use the Depot platform, so an agent generates correct Depot CLI commands, configurations and workflows instead of guessing at them. The four skills split the platform by surface: general setup and account tasks, container builds, GitHub Actions runners, and the Depot CI beta.

Each skill is a sub-directory under `skills/` with a required `SKILL.md` and optional `agents/` and `assets/` folders. The skills reference the Depot MCP server at `https://mcp.depot.dev/mcp` where MCP tools are available, and fall back to `depot` CLI commands where a shell is.

## Installation

Install all four skills with the skills CLI, or install the Depot plugin in Cursor:

```bash
npx skills add depot/skills
```

In Cursor chat, run `/add-plugin`, search for Depot Skills (or enter `depot/skills`), and install. A manual fallback copies each SKILL.md into `.cursor/rules/` as an `.mdc` file.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| depot-general | 480 | Depot setup and account tasks: CLI install, login, projects, depot.json, tokens, OIDC trust policies, usage and docs. |
| depot-ci | 467 | Depot CI runs of GitHub Actions workflow files: read, start, cancel, retry and debug runs, and migrate with depot ci migrate. |
| depot-container-builds | 343 | Depot container builds: depot build and bake, multi-platform images, caching, Depot Registry and Docker migration. |
| depot-github-runners | 318 | GitHub Actions jobs on Depot runners: labels, sizes, Ubuntu/Arm/Windows/macOS, caching, Tailscale and Dependabot. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Build and CI tooling has a long tail of exact flags, environment variables and failure modes that a general-purpose agent gets wrong without a reference. These skills encode that reference per surface, so an agent produces working `depot` commands and correct workflow files the first time.

The split matters for builders: an agent asked about builds loads the container-builds skill, one asked about runners loads the runners skill, and account or billing questions stay in the general skill. That keeps context focused instead of loading one giant reference.

The MCP-or-CLI fallback is also useful: where the Depot MCP server is connected the skills name specific tools, and where only a shell exists they give the equivalent `depot` commands.

## Usage

| You say | What happens |
|---|---|
| "Migrate my docker build to Depot" | Loads depot-container-builds and rewrites the build with depot build or bake plus caching. |
| "Why did this CI run fail?" | Loads depot-ci and pulls the run, job, log and failure diagnosis. |
| "Set up Depot runners for my repo" | Loads depot-github-runners and configures labels, sizes and caching. |
| "Sign in and create a project" | Loads depot-general and walks through depot login, project setup and depot.json. |
| "Cut my build times in half" | Loads depot-container-builds and applies builder size, autoscaling and cache settings. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/depot/skills/main/skills/depot-general/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/depot/skills/main/skills/depot-ci/SKILL.md | head -8
```

After installing, verify the skills are present in the agent's skills directory and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| depot-general | Pass | Pass | Fail |
| depot-ci | Pass | Pass | Fail |
| depot-container-builds | Pass | Pass | Fail |
| depot-github-runners | Pass | Pass | Fail |

The sample covers all 4 of 4 indexed listings, with 8 Pass and 4 Fail across the three scanners. Every Fail cell is a Snyk finding, one per skill; Gen Agent Trust Hub and Socket both pass on all four.

## Limitations

- Snapshot data, verified 2026-12-28: 1,608 combined installs across 4 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-12-17. Counts drift over time.
- The repository carries no LICENSE file, so treat the skills as source without an explicit reuse grant.
- Depot CI is a beta product; the depot-ci skill documents a surface that may change.
- Container and runner skills assume a Depot account and CLI; they are not standalone build tooling.

## Related

- [Docker Agent Skills - Container Workflow Suite](/hermes/skills/catalog/docker-agent-skills-setup)
- [CircleCI Public Skills - CI/CD Plugin Setup](/hermes/skills/catalog/circleci-public-skills-setup)
- [Namespace Agent Skills - Remote Devboxes Setup](/hermes/skills/catalog/namespacelabs-agent-skills-setup)
- [BuildBuddy Skills - Bazel Remote Build Setup](/hermes/skills/catalog/buildbuddy-io-buildbuddy-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skill for the surface you are working on, not all four at once.
- Let the skills pick the MCP tools when the Depot MCP server is connected, and the CLI commands otherwise.
- Run depot login before any build or CI task so the CLI has a session.
- Read the references under each skill (for example runs-and-debugging.md) only when a specific failure needs depth.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
