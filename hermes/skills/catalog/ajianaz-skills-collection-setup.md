---
title: "Ajianaz Skills Collection - Flutter and Svelte Suite Setup"
description: "Setup guide for ajianaz/skills-collection: 1.9K combined installs across 21 listings; Flutter, Svelte, API, DevOps and QA workflow skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ajianaz-skills-collection-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "Flutter", "Svelte", "DevOps", "QA"]
---

# Ajianaz Skills Collection - Flutter and Svelte Suite Setup

**Source:** [ajianaz/skills-collection](https://www.skills.sh/ajianaz/skills-collection) via skills.sh - 1.9K combined installs across 21 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 5 stars, no standard license (NOASSERTION), `main` branch, last pushed 2025-12-06, repository archived. Skills live at `skills/<name>/SKILL.md`; the README installs them into `~/.factory/skills/` for Factory AI droids.

**Category:** Full-stack development (Flutter, Svelte, backend, DevOps, QA)

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 57 Pass, 2 Warn, 1 Fail.

ajianaz/skills-collection is a 21-listing set of modular skills that turn a general AI agent into a specialized developer across Flutter mobile, Svelte and SvelteKit frontends, backend systems, APIs, DevOps, QA and product planning. Each skill is a self-contained unit with a SKILL.md plus optional references, scripts and assets.

The repository is archived on GitHub (last pushed December 2025) and carries a NOASSERTION license field, with the README noting that individual skills may have their own licenses. Most skills are workflow engines that chain several sub-steps into one expert system rather than small single-purpose commands.

## Installation

Copy all skills, or a single skill, into the Factory droid skills directory:

```bash
cp -r skills/* ~/.factory/skills/
```

Pick individual skills:

```bash
cp -r skills/svelte-design ~/.factory/skills/
cp -r skills/security-auth ~/.factory/skills/
cp -r skills/api-builder ~/.factory/skills/
```

Manual setup: clone the repository and copy skill folders into your agent's skills directory, checking each skill's README for dependencies.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| flutter-ui-ux | 1,251 | Responsive, animated Flutter UI with custom widgets and themes. |
| api-builder | 46 | Designing REST and GraphQL APIs with docs and integration patterns. |
| flutter-enterprise | 43 | Feature-based clean architecture for enterprise Flutter apps. |
| mobile-devops | 35 | Mobile build automation and app store deployment. |
| security-auth | 34 | Authentication, authorization and security best practices. |
| svelte-ui-animator | 33 | Purposeful Svelte transitions and animation patterns. |
| qa-tester | 33 | Test strategy, automation and quality metrics. |
| task-planner | 32 | Structured task lists generated from specs and requirements. |
| svelte-design | 32 | Distinctive, production-grade Svelte and SvelteKit interfaces. |
| shadcn-svelte-management | 32 | Managing Svelte component libraries such as shadcn-svelte, Skeleton UI and Melt UI. |
| database-manager | 31 | Database schema design, optimization and governance. |
| docs-generator | 29 | Hierarchical AI-friendly docs such as AGENTS.md and agent.d files. |
| product-management | 28 | PRDs, feature analysis, user research and roadmaps. |
| performance-optimizer | 28 | Indexed listing with no matching directory in the current repository tree. |
| observability-monitor | 28 | Metrics, logging, distributed tracing and alerting. |
| browser | 28 | Chrome DevTools Protocol browser automation and scraping. |
| backend-dev | 28 | Backend workflow from API design through deployment. |
| svelte-ui-integration | 27 | SvelteKit load functions, form actions and progressive enhancement. |
| skill-builder | 27 | Indexed listing with no matching directory in the tree; the repository ships skill-creator instead. |
| devops-deployer | 27 | CI/CD pipelines, infrastructure as code and cloud deployment. |

The remaining indexed listing is template-skill (25 installs), a starting template for new skills.

## Why This Matters for Hermes Agents

A single install gives an agent a broad developer toolkit: Flutter and Svelte frontends, backend, APIs, DevOps and QA, so one skills directory covers most of a full-stack build. For builders who want a generalist agent to act like a specialist on demand, this collection is a shortcut to that coverage.

The strongest skill is flutter-ui-ux at 1,251 installs, which handles responsive Flutter interfaces, animations and theming. The rest form a long tail from 25 to 46 installs, so they are far less battle-tested than the head of the collection.

Two caveats matter. The repository is archived, so nothing is being fixed or updated. And the browser skill carries a failed Gen Agent Trust Hub verdict plus Socket and Snyk warnings, so it deserves extra scrutiny before it is allowed to drive a real browser session.

## Usage

| You say | What happens |
|---|---|
| "Build a Flutter screen with animations" | flutter-ui-ux produces responsive, themed Flutter UI. |
| "Design a REST API for user management" | api-builder designs endpoints and generates documentation. |
| "Create a landing page in SvelteKit" | svelte-design builds the interface and svelte-ui-animator adds motion. |
| "Write a PRD for this feature" | product-management structures requirements and user stories. |
| "Set up CI/CD for this app" | devops-deployer lays out pipelines and deployment. |
| "Scrape this page" | browser drives Chrome through the DevTools Protocol. |
| "Generate docs for this codebase" | docs-generator writes hierarchical AI-friendly docs. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls ~/.factory/skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/ajianaz/skills-collection/main/skills/flutter-ui-ux/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| flutter-ui-ux | Pass | Pass | Pass |
| api-builder | Pass | Pass | Pass |
| flutter-enterprise | Pass | Pass | Pass |
| mobile-devops | Pass | Pass | Pass |
| security-auth | Pass | Pass | Pass |
| svelte-ui-animator | Pass | Pass | Pass |
| qa-tester | Pass | Pass | Pass |
| task-planner | Pass | Pass | Pass |
| svelte-design | Pass | Pass | Pass |
| shadcn-svelte-management | Pass | Pass | Pass |
| database-manager | Pass | Pass | Pass |
| docs-generator | Pass | Pass | Pass |
| product-management | Pass | Pass | Pass |
| performance-optimizer | Pass | Pass | Pass |
| observability-monitor | Pass | Pass | Pass |
| browser | Fail | Warn | Warn |
| backend-dev | Pass | Pass | Pass |
| svelte-ui-integration | Pass | Pass | Pass |
| skill-builder | Pass | Pass | Pass |
| devops-deployer | Pass | Pass | Pass |

The sample covers 20 of 21 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,877 combined installs across 21 indexed listings; 5 GitHub stars; no standard license (NOASSERTION); last pushed 2025-12-06. Counts drift over time.
- The repository is archived, so skills are no longer maintained and known issues will not be fixed.
- License is NOASSERTION at the repository level; the README notes that individual skills may carry their own licenses, so check each skill directory before use.
- The browser skill is the one flagged skill: Gen Agent Trust Hub Fail with Socket and Snyk warnings. Treat it with caution before allowing it to automate a browser.
- The install index does not match the repository tree: performance-optimizer and skill-builder carry install counts but have no matching directories in the current tree, which instead ships skill-creator and sveltekit-data-optimizer (neither of which appears in the index).
- Most skills are untested beyond their author; install counts outside flutter-ui-ux sit between 25 and 46.

## Related

- [Flutter Agent Plugins - Official Flutter Skills Setup](/hermes/skills/catalog/flutter-agent-plugins-setup)
- [Svelte Skills - Svelte 5 and SvelteKit Setup](/hermes/skills/catalog/full-stack-skills-svelte-skills-setup)
- [Svelte AI Tools - Official Svelte and SvelteKit Setup](/hermes/skills/catalog/svelte-ai-tools-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy only the skills you need rather than all 21; each skill folder is independent.
- Verify the browser skill against the skills.sh security page before enabling it.
- Check each skill's directory for its own license before commercial use.
- Pair flutter-enterprise with flutter-ui-ux for architecture plus interface in one workflow.
- Because the repository is archived, pin the versions you install and review changes yourself.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
