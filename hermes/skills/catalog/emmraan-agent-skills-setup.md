---
title: "Agent Skills Collection - 181 Engineering Skills Setup"
description: "emmraan/agent-skills: 3,066 combined installs across 93 indexed listings. Engineering, frontend, animation, testing and design skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/emmraan-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "frontend", "backend", "testing"]
---

# Agent Skills Collection - 181 Engineering Skills Setup

**Source:** [emmraan/agent-skills](https://www.skills.sh/emmraan/agent-skills) via skills.sh - 3,066 combined installs across 93 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [emmraan/agent-skills](https://github.com/emmraan/agent-skills), 1 star, MIT license, branch main, last pushed 2026-11-08, not archived. The 181 SKILL.md files sit under `skills/` grouped into 12 category folders (frontend-ui, backend-apis, animation-webgl, agent-meta, devops-cloud, marketing-growth, languages, databases-data, testing-quality, design-ux, ai-ml, creative-web-design).

**Category:** Engineering - frontend, backend, animation, testing and design agent skills

**Quality Tier:** 🟡 Yellow. 10 of 93 skills sampled: 28 Pass, 2 Warn, 0 Fail verdicts across the three scanners. Snyk returned the two Warns (frontend-craft and threejs-webgl); the Gen Agent Trust Hub and Socket passed all ten.

emmraan/agent-skills is a collection of 181 SKILL.md capability modules for AI agents, indexed on skills.sh as 93 skills across version control, security, monitoring, frontend engineering and more. It is organised into 12 category folders under `skills/`, and every SKILL.md follows the agentskills.io spec: a frontmatter `name` matching its folder, a `description` under 1,024 characters, and a body under 500 lines.

The credibility mechanism is loop engineering: the lifecycle skills run as loops with a deterministic exit condition, an iteration budget and maker/checker verification, so a task stops on evidence rather than the agent feeling done. The entry point is the `loop-orchestrator` skill, which scales from trivial fixes to a full DEFINE, PLAN, BUILD, VERIFY, REVIEW, SHIP lifecycle with every quality gate. All skills stay portable as plain SKILL.md with no tool-specific files, so they run in any skills-capable agent.

## Installation

```bash
# Install the whole collection
npx skills add https://github.com/Emmraan/agent-skills

# Or a whole category folder
npx skills add https://github.com/Emmraan/agent-skills/tree/main/skills/frontend-ui

# Or a single skill
npx skills add https://github.com/Emmraan/agent-skills --skill frontend-core
```

The README lists install commands for every category in SKILLS_CATEGORIES.md and ships a SKILLS_INSTALLATION_GUIDE.md with an auto-install master prompt plus a manual project-type guide.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ui-ux | 56 | End-to-end UI/UX design and experience architecture |
| backend-craft | 56 | Intent-first production backend implementation (Next.js, Express, Fastify, NestJS, Hono) |
| requirements-analysis | 44 | Stakeholder analysis, elicitation, modelling, prioritisation, traceability |
| frontend-core | 42 | Frontend architecture, component modelling, state, styling, API integration |
| testing | 41 | Test strategy, unit, integration, contract, E2E, performance and security testing |
| api-design | 41 | API lifecycle from resource modelling through auth, versioning and governance |
| frontend-performance | 40 | Core Web Vitals, bundle analysis, rendering efficiency and profiling |
| frontend-craft | 39 | Intent-first high-craft UI that reads human, not AI-generated |
| threejs-webgl | 38 | Three.js performance optimisation and best practices |
| test-master | 37 | Test files, mocking strategies, coverage analysis and test architecture |
| react-spring-physics | 37 | React Spring physics animation |
| motion | 37 | Motion library animation |
| microinteractions | 37 | Microinteraction design |
| gsap-scrolltrigger | 37 | GSAP ScrollTrigger scroll animation |

The table lists the top 14 of 93 indexed skills by installs; the remaining 79 skills ship alongside them.

## Why This Matters for Hermes Agents

A Hermes agent gains 181 portable SKILL.md modules that cover the full build lifecycle, from requirements-analysis and api-design through frontend-core, backend-craft, testing and performance, so a task finds a matching capability instead of an ad hoc prompt. It fits the frontend, backend and testing lanes, and the loop-orchestrator entry point lets Hermes scale from a trivial fix to a full DEFINE, PLAN, BUILD, VERIFY, REVIEW, SHIP cycle with quality gates. It removes the guess over when a task is finished: the lifecycle skills run as loops with a deterministic exit condition, an iteration budget and maker/checker verification, so work stops on evidence. The verifiable property that keeps answers grounded is the agentskills.io spec, since every SKILL.md carries a name matching its folder and a bounded description, so Hermes can trust the metadata it reads. Because the skills are plain SKILL.md with no tool-specific files, they port into any skills-capable agent.

## Usage

| You say | What happens |
|---|---|
| "Design the UI for a new dashboard" | Hermes loads ui-ux for the full product design workflow |
| "Build a production backend" | Hermes loads backend-craft for intent-first, framework-agnostic implementation |
| "Write tests for this API" | Hermes loads testing for strategy, unit, integration and E2E tests |
| "Make this Three.js scene run faster" | Hermes loads threejs-webgl for rendering and shader optimisation |
| "Run a full build lifecycle" | loop-orchestrator dispatches DEFINE, PLAN, BUILD, VERIFY, REVIEW, SHIP with gates |

## Verification

```bash
npx skills add https://github.com/Emmraan/agent-skills
npx skills add https://github.com/Emmraan/agent-skills --skill frontend-core
curl -s https://raw.githubusercontent.com/Emmraan/agent-skills/main/skills/frontend-ui/frontend-core/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ui-ux | Pass | Pass | Pass |
| backend-craft | Pass | Pass | Pass |
| requirements-analysis | Pass | Pass | Pass |
| frontend-core | Pass | Pass | Pass |
| testing | Pass | Pass | Pass |
| api-design | Pass | Pass | Pass |
| frontend-performance | Pass | Pass | Pass |
| frontend-craft | Pass | Pass | Warn |
| threejs-webgl | Pass | Pass | Warn |
| test-master | Pass | Pass | Pass |

Across the ten sampled skills, 28 cells are Pass and 2 Warn, both on Snyk (frontend-craft and threejs-webgl); the Gen Agent Trust Hub and Socket passed all ten.

## Limitations

- Snapshot data, verified 2026-12-04: 3,066 combined installs (3.1K) across 93 indexed listings; 1 GitHub star; MIT license; last pushed 2026-11-08. Counts drift over time.
- The 93 indexed listings cover only part of the 181 SKILL.md files in the tree, so many skills are discoverable only by browsing the repository.
- Some skills are curated third-party content (for example create-website, high-perf-browser and the addyosmani engineering-workflow set), so provenance varies by skill.
- The install uses the full GitHub URL rather than a short owner/repo slug, and category installs use a `tree/main` path.

## Related

- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup) - another multi-lane engineering skill set
- [Addy Osmani - Production-Grade Agent Skills for Hermes](/hermes/skills/catalog/addyosmani-agent-skills-setup) - the curated engineering-workflow skills this repo borrows from
- [UI Craft - Design Engineering System Setup](/hermes/skills/catalog/ui-craft-setup) - the design-engineering side of the same craft
- [Skills Catalog](/hermes/skills/catalog)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a whole category with the `tree/main` path (for example `skills/frontend-ui`) rather than pulling skills one by one.
- Read SKILLS_INSTALLATION_GUIDE.md first for the auto-install master prompt and the manual project-type guide.
- Start with loop-orchestrator; it scales from trivial fixes to the full lifecycle and is the documented entry point.
- Skills follow the agentskills.io spec, so verify the frontmatter name matches the folder before relying on a skill.
- Keep category installs scoped to the lanes you use (frontend-ui, backend-apis, testing-quality) to avoid loading 181 skills at once.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
