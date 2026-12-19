---
title: "Astro Agent Skills - Astro Patterns and Workflows Setup"
description: "incluud/astro-agent-skills: 3.9K combined installs across 6 listings; teach agents Astro patterns, components, content collections and migrations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/incluud-astro-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "astro", "web framework", "frontend"]
---

# Astro Agent Skills - Setup Guide

**Source:** [incluud/astro-agent-skills](https://www.skills.sh/incluud/astro-agent-skills) via skills.sh - 3.9K combined installs across 6 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 20 stars, MIT license, `main` branch, last pushed 2026-04-23, six skills at `skills/<name>/SKILL.md` (9 files).
**Category:** Web framework / Astro development guidance
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 17 Pass, 1 Warn, 0 Fail.

Astro Agent Skills is a curated collection of six skills from Incluud (incluud.dev) that gives AI assistants deep knowledge of Astro patterns, best practices, and workflows. It works with Codex, Cursor, Claude Code, and other agents that support the open skills ecosystem.

The suite spans the Astro surface: scaffolding components, pages, and layouts; typed content collections; integration and adapter setup; real-time documentation lookup; version migrations; and a best-practices umbrella that applies performance, accessibility, and maintainability defaults everywhere. The stated design philosophy is portability first (no hard dependency on a specific editor or MCP server), official sources over community workarounds, and semantic HTML with minimal client-side JavaScript.

## Installation

```bash
# Install all six skills
npx skills add incluud/astro-agent-skills

# Preview what is available
npx skills add incluud/astro-agent-skills --list

# Install one skill only
npx skills add incluud/astro-agent-skills --skill create-component
```

Target a specific agent:

```bash
npx skills add incluud/astro-agent-skills -a codex
npx skills add incluud/astro-agent-skills -a cursor
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| astro-best-practices | 842 | Apply performant, accessible and maintainable defaults when building or reviewing Astro projects. |
| create-component | 636 | Create Astro components, pages and layouts with accessible markup and minimal client-side JavaScript. |
| content-collection | 628 | Set up and evolve Astro content collections with typed schemas and reliable querying patterns. |
| docs-lookup | 623 | Look up official Astro documentation and answer version-sensitive Astro questions. |
| add-integration | 597 | Add and configure Astro integrations, adapters and UI framework tooling. |
| migrate | 546 | Plan and execute migrations to Astro or between Astro versions with minimal regressions. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Astro's value proposition (static-first output, islands architecture, minimal client JavaScript) is easy to lose when an agent reaches for generic React-era patterns. These skills pin the assistant to Astro's own conventions: semantic HTML, typed content collections, and official integrations instead of community workarounds. For a builder shipping an Astro site through an agent, docs-lookup is the standout, because it resolves version-sensitive API questions against official documentation rather than the model's possibly stale training data. The collection is deliberately portable: no hard dependency on a specific editor or MCP server, so the same six skills work in Codex, Cursor, Claude Code, or any SKILL.md-capable agent.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a new Astro page for my blog" | create-component generates the page with TypeScript props and accessible markup. |
| "Set up a typed content collection" | content-collection scaffolds Zod schemas and reliable querying patterns. |
| "Add Tailwind to this Astro project" | add-integration configures the integration with setup steps and common gotchas. |
| "Is this Astro API still current in v5?" | docs-lookup queries official Astro docs for a version-sensitive answer. |
| "Migrate my site from Next.js to Astro" | migrate plans and runs the migration with minimal regressions. |
| "Review this Astro code for accessibility" | astro-best-practices applies performance and accessibility defaults. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/incluud/astro-agent-skills/main/skills/create-component/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/incluud/astro-agent-skills/main/skills/astro-best-practices/SKILL.md | head -12
```

After installing, run `npx skills add incluud/astro-agent-skills --list` to confirm all six skills landed in your agent's skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| astro-best-practices | Pass | Pass | Pass |
| create-component | Pass | Pass | Pass |
| content-collection | Pass | Pass | Pass |
| docs-lookup | Pass | Pass | Pass |
| add-integration | Pass | Pass | Warn |
| migrate | Pass | Pass | Pass |

The sample covers all 6 indexed listings. Five skills pass all three scanners; add-integration carries a single Snyk Warn with Pass on the Gen Agent Trust Hub and Socket. There are no Fails, but the skills are instruction files only, so the real exposure is whatever the agent runs while following them.

## Limitations

- Snapshot data, verified 2026-12-18: 3,872 combined installs across 6 indexed listings; 20 GitHub stars; MIT license; last pushed 2026-04-23. Counts drift over time.
- The repo is framed around Claude Code and the open skills ecosystem; SKILL.md-capable agents like Hermes can read the skill layer, but agent-specific flags such as -a map to those runtimes.
- docs-lookup depends on live access to official Astro documentation, so its answers reflect whatever docs are currently reachable.
- The skills are pure instruction files with no bundled scripts; they guide the agent rather than execute anything themselves.
- The repository has not been pushed since 2026-04-23, so version-specific guidance may lag newer Astro releases.

## Related

- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Civitai Skills - Open Source Platform Dev Workflows](/hermes/skills/catalog/civitai-skills-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills you need with `--skill <name>` to keep the agent's context focused.
- Use `--list` before a full install so you can confirm the roster without touching your config.
- Prefer official Astro integrations and documented patterns; the suite is built around that rule.
- Point docs-lookup questions at a specific version when the answer could differ between majors.
- Re-run `npx skills add` later to pick up updates, then restart the agent so the new skill files load.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
