---
title: "Port Skills Registry - 65+ Cursor Agent Skills Setup"
description: "revitalb-port/skills-registry-demo: 8.6K combined installs across 71 listings; curated Cursor Agent Skills for Port organized by category."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/revitalb-port-skills-registry-demo-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "cursor", "code review", "testing", "dev workflow"]
---

# Port Skills Registry - Setup Guide

**Source:** [revitalb-port/skills-registry-demo](https://www.skills.sh/revitalb-port/skills-registry-demo) via skills.sh - 8.6K combined installs across 71 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-08-23, one skill per folder under `skills/<category>/<skill>/SKILL.md` (mirrored by `plugins/<toolkit>/skills/<name>` plugin dirs), 125 files.
**Category:** Cursor Agent Skills registry for engineering workflows (PRs, code review, testing, security, frontend, infrastructure)
**Quality Tier:** 🟡 Yellow. 20 of 71 sampled skills, 3 scanners each: 55 Pass, 5 Warn, 0 Fail.

revitalb-port/skills-registry-demo is a curated collection of Cursor Agent Skills organized to demonstrate Port's skills registry. The README counts 65+ production-ready skills organized by category, and skills.sh indexes 71 listings. The skills cover code quality, testing, frontend and UI, infrastructure, workflow, planning, documentation and Port-specific operations.

The base skills are sourced from the awesome-cursor-skills list by Spencer Pauly. Installation is documented as a manual copy into the Cursor skills directory rather than a skills CLI command.

## Installation

Install the skills.sh listing with the skills CLI:

```bash
npx skills add revitalb-port/skills-registry-demo
```

The README carries no `npx skills add` command; it documents manual install by copying a skill folder into the Cursor skills directory:

```bash
cp -r skills/workflow/incident-response ~/.cursor/skills/
cp -r skills/testing/writing-tests .cursor/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| creating-pr | 138 | Create a clean, review-ready pull request with a title, structured description, linked issues and reviewers. |
| babysitting-pr | 138 | Monitor a pull request for CI failures, review comments and merge conflicts, then fix them automatically. |
| auditing-performance | 138 | Audit and optimize performance: bundle size, rendering, database queries and Core Web Vitals. |
| fixing-broken-links | 136 | Crawl every link in a file or project, test each, and report or fix broken ones. |
| systematic-debugging | 133 | Structured debugging: reproduce, isolate, hypothesize, verify, with git bisect and binary search. |
| accessibility-auditing | 133 | Audit a page for accessibility issues using Cursor browser aria snapshots. |
| generating-images | 132 | Generate or edit images with the OpenAI Image API (gpt-image-2). |
| service-health-check | 131 | Query Port's service catalog for a health overview: scorecards, incidents, deployments and dependencies. |
| seo-auditing | 131 | Audit technical SEO: meta tags, structured data, Open Graph, sitemaps, robots.txt and performance. |
| adding-feature-flags | 131 | Add feature flags for gradual rollouts, A/B testing and kill switches. |
| prompt-engineering | 129 | Write effective LLM prompts: structure, few-shot examples, chain-of-thought and output parsing. |
| database-design | 129 | Design schemas: tables, relationships, indexes, constraints and ORM setup. |
| run-self-service | 128 | Execute Port self-service actions like provisioning infrastructure or triggering workflows. |
| converting-css-to-tailwind | 128 | Convert plain CSS to Tailwind utility classes, handling selectors, media queries and animations. |
| api-smoke-testing | 128 | Start the dev server, discover API routes, hit every endpoint and report errors. |
| tailing-build-output | 127 | Monitor a build process (webpack, turbo, docker) for warnings and errors as they stream. |

The remaining 55 indexed listings range from 105 to 126 installs.

## Why This Matters for Hermes Agents

Engineering workflows are the same everywhere: open a PR, keep it green, debug a failure, audit for accessibility and security, and ship. This catalog turns those recurring tasks into small, task-scoped skills a Hermes agent can pick per job instead of re-deriving the steps each time.

The skills are name-level and self-contained, so an agent can map a request like "keep my PR merge-ready" straight to babysitting-pr, or "is this page accessible" to accessibility-auditing, without a long instruction list. The Port-specific skills (service-health-check, run-self-service) tie the catalog into Port's service catalog and scorecards for teams that already run Port.

Because the base skills come from a well-known community list and the repo is a demo, builders should treat it as a starting point for a registry rather than a hardened production suite.

## Usage

| You say | What happens |
|---|---|
| "Open a pull request for this change" | Loads creating-pr and builds a review-ready PR with title, description, linked issues and reviewers. |
| "Keep my PR green while I work" | Loads babysitting-pr and watches CI failures, review comments and conflicts, fixing them automatically. |
| "Debug this failing test" | Loads systematic-debugging and runs reproduce-isolate-hypothesize-verify with git bisect. |
| "Audit this page for accessibility" | Loads accessibility-auditing and reports missing labels, tab order, contrast and ARIA misuse. |
| "Check the health of this service" | Loads service-health-check and pulls scorecards, incidents, deployments and dependencies from Port. |
| "Convert this CSS file to Tailwind" | Loads converting-css-to-tailwind and rewrites selectors and media queries as utility classes. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/revitalb-port/skills-registry-demo/main/skills/workflow/creating-pr/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/revitalb-port/skills-registry-demo/main/skills/port-specific/service-health-check/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| creating-pr | Pass | Pass | Pass |
| babysitting-pr | Pass | Warn | Warn |
| auditing-performance | Pass | Pass | Pass |
| fixing-broken-links | Pass | Pass | Warn |
| systematic-debugging | Pass | Pass | Pass |
| accessibility-auditing | Pass | Pass | Warn |
| generating-images | Pass | Pass | Pass |
| service-health-check | Pass | Pass | Pass |
| seo-auditing | Pass | Pass | Warn |
| adding-feature-flags | Pass | Pass | Pass |
| prompt-engineering | Pass | Pass | Pass |
| database-design | Pass | Pass | Pass |
| run-self-service | Pass | Pass | Pass |
| converting-css-to-tailwind | Pass | Pass | Pass |
| api-smoke-testing | Pass | Pass | Pass |
| tailing-build-output | Pass | Pass | Pass |
| responsive-testing | Pass | Pass | Pass |
| python-tdd-with-uv | Pass | Pass | Pass |
| auditing-security | Pass | Pass | Pass |
| triage-incident | Pass | Pass | Pass |

The sample covers 20 of 71 indexed listings with 55 Pass, 5 Warn and 0 Fail. The five Warn cells sit in babysitting-pr (Socket and Snyk), fixing-broken-links, accessibility-auditing and seo-auditing (Snyk). The other 51 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-02: 8,564 combined installs across 71 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-08-23. Counts drift over time.
- Only 20 of the 71 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- GitHub reports no LICENSE file while the README ends with a MIT license section; treat the license as the README's MIT claim pending a committed LICENSE file.
- generating-images needs OpenAI Image API access, and the Port-specific skills need a Port account with the service catalog.
- The README counts 65+ skills while skills.sh indexes 71 listings, so the exact catalog size differs by source.

## Related

- [Agents Inc Skills - Atomic Skills Marketplace Setup](/hermes/skills/catalog/agents-inc-skills-setup)
- [Claude Skills Marketplace - Community Agent Skills Setup](/hermes/skills/catalog/beshkenadze-claude-skills-marketplace-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [Agentic Awesome Skills (AAS) - 2,000+ Skill Catalog Setup](/hermes/skills/catalog/agentic-awesome-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time by copying its folder; a short skill list loads faster and routes more reliably.
- Ask for the outcome, not the skill name: the agent picks the right skill from its description.
- Pair babysitting-pr with creating-pr so a PR is both opened and kept merge-ready.
- Treat this as a registry demo: review each skill's SKILL.md before wiring it into production work.
- The Port-specific skills only make sense on a team already running Port's service catalog.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
