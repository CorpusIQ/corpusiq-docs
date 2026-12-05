---
title: "Convex Agent Skills - Backend Platform Setup"
description: "convex/agent-skills: 2,178,824 combined installs across 41 indexed listings, the official skill set for the Convex TypeScript backend platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/convex-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "backend", "convex", "typescript"]
---

# Convex Agent Skills - Setup Guide

**Source:** [convex/agent-skills](https://www.skills.sh/convex/agent-skills) via skills.sh - 2,178,824 combined installs across 41 indexed listings

**GitHub:** [convex/agent-skills](https://github.com/convex/agent-skills), 69 stars, Apache-2.0 license, branch main, last pushed 2026-12-04, not archived. 31 SKILL.md files under `skills/` in a 52-file tree.

**Category:** Backend Platform (BaaS)

**Quality Tier:** 🟠 Orange. 14 of 41 skills sampled: 39 Pass, 2 Warn, 1 Fail across the three scanners. Snyk returned a Fail on convex-auth and Warns on convex and convex-docs; Gen Agent Trust Hub and Socket returned Pass on all 14 sampled skills.

Convex Agent Skills is the official skill collection for Convex, a TypeScript-first backend platform where the database, server functions, scheduling, file storage, auth, and realtime sync are one type-safe system. The top-level `convex` skill is the entry point that routes to more specific skills, and focused skills cover auth setup, reusable components, schema migrations, performance audits, and launch readiness.

The publisher handle moved from get-convex to convex: skills.sh redirects the old URL, and the GitHub org is now convex.

The collection is credible because it is maintained under the Convex org, its `convex-docs` skill pins version-current documentation instead of relying on possibly-stale API memory, and the top-level skill routes to a served capability catalog that stays current without a skill update. The tree ships 31 SKILL.md files, and the README supports installing everything at once with `npx skills add convex/agent-skills --all`.

## Installation

```bash
# Add the skills you want (skills.sh form)
npx skills add convex/agent-skills

# Or install all skills
npx skills add convex/agent-skills --all
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| convex-create-component | 145,970 | Build reusable Convex components with isolated tables and app-facing APIs. |
| convex-quickstart | 144,273 | Quickstart workflow for standing up a new Convex app. |
| convex | 123,276 | Top-level entry point that routes to the more specific Convex skill. |
| convex-performance-audit | 94,263 | Investigate Convex performance problems and bottlenecks. |
| convex-setup-auth | 93,853 | Set up authentication for a Convex app. |
| convex-migration-helper | 93,834 | Plan and run Convex migrations safely. |
| convex-expert | 51,267 | Convex backend specialist for any code in a `convex/` directory. |
| convex-auth | 51,250 | Add Convex Auth sign-in (passkeys by default) to a new or existing app. |
| convex-authz | 51,202 | Audit and harden a Convex app's authorization. |
| convex-migrate | 51,178 | Migrate schema and backfill data using @convex-dev/migrations. |
| convex-reviewer | 51,159 | Review Convex functions for security, auth, validators, performance, and patterns. |
| convex-docs | 51,123 | Pull version-current Convex docs for the project's installed version. |

The remaining 29 indexed skills cover deploy guards, env vars, crons, testing, cost, billing, domains, backup, seed, monitoring, and launch readiness, down to single-purpose utilities such as convex-ship, mike-convex-thumbnail, and auth-setup.

## Why This Matters for Hermes Agents

For a Hermes agent this is the fastest path to a working Convex backend without leaving the skill system. `npx skills add convex/agent-skills` pulls in the top-level `convex` skill, which routes to the right specialist, so an agent building a full-stack app can stand up a database, server functions, auth, crons, and billing through one entry point. convex-auth and convex-authz pair to add sign-in and then audit authorization, convex-create-component and convex-migrate cover component boundaries and schema changes, and convex-docs keeps the agent pinned to the project's installed Convex version instead of writing stale API calls from memory. Because each skill is a plain SKILL.md with YAML frontmatter, a Hermes agent can read the contract before acting, and verification is cheap: curl the raw SKILL.md at the pinned branch to confirm what a skill actually instructs.

## Usage

Manual invocation follows the tool: `/skill-name` in Cursor, VS Code (GitHub Copilot), and Claude Code, `@skill-name` in Windsurf, and `$skill-name` in Codex (OpenAI).

| You say | What happens |
|---|---|
| "Set up authentication for my Convex app" | convex-setup-auth adds Convex Auth sign-in, passkeys by default, including auth.config.ts. |
| "Build a reusable component" | convex-create-component scaffolds an isolated component with its own tables and app-facing APIs. |
| "Audit who can access this data" | convex-authz scans for the four authorization shapes and applies requireIdentity/requireOwner. |
| "Migrate my schema and backfill" | convex-migrate runs the schema change and backfill with @convex-dev/migrations. |
| "Review my Convex functions before shipping" | convex-reviewer checks security, auth, validators, performance, and patterns. |

## Verification

```bash
# Install the skills you want
npx skills add convex/agent-skills

# Or install all skills
npx skills add convex/agent-skills --all

# Confirm the top-level skill landed and read its contract
curl -s https://raw.githubusercontent.com/convex/agent-skills/main/skills/convex/SKILL.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| convex-create-component | Pass | Pass | Pass |
| convex-quickstart | Pass | Pass | Pass |
| convex | Pass | Pass | Warn |
| convex-performance-audit | Pass | Pass | Pass |
| convex-setup-auth | Pass | Pass | Pass |
| convex-migration-helper | Pass | Pass | Pass |
| convex-expert | Pass | Pass | Pass |
| convex-auth | Pass | Pass | Fail |
| convex-authz | Pass | Pass | Pass |
| convex-migrate | Pass | Pass | Pass |
| convex-reviewer | Pass | Pass | Pass |
| convex-docs | Pass | Pass | Warn |
| convex-env | Pass | Pass | Pass |
| convex-deploy-guard | Pass | Pass | Pass |

Of the 42 sampled cells, 39 are Pass, 2 are Warn, and 1 is Fail, so review convex-auth (Snyk Fail), convex, and convex-docs (Snyk Warn) before enabling them.

## Limitations

- Snapshot data, verified 2026-12-04: 2,178,824 combined installs across 41 indexed listings; 69 GitHub stars; Apache-2.0 license; last pushed 2026-12-04. Counts drift over time.
- Convex-specific: the skills assume the Convex platform, not a generic SQL or Postgres backend.
- The tree ships 31 SKILL.md files under `skills/` but skills.sh indexes 41 listings, so some indexed skills are not present as standalone SKILL.md files in the current tree.
- One sampled skill carries a Fail verdict (convex-auth, via Snyk) and two carry Warns (convex and convex-docs, via Snyk), so vet those before production use.

## Related

- [Neon Agent Skills - Serverless Postgres Platform Setup](/hermes/skills/catalog/neon-agent-skills-setup) - the Postgres platform alternative to Convex.
- [Supabase Server Skill - Edge Function Auth Setup](/hermes/skills/catalog/supabase-server-skills-setup) - another backend platform with agent skills.
- [Appwrite Skills - Backend SDK Suite Setup](/hermes/skills/catalog/appwrite-skills-setup) - a backend-as-a-service suite with agent skills.
- [PlanetScale Database Skills - MySQL & Postgres Setup](/hermes/skills/catalog/planetscale-database-skills-setup) - managed MySQL and Postgres skill set.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the whole library first with `npx skills add convex/agent-skills --all`, then let the top-level `convex` skill route to the specialist for each task.
- Pair convex-auth with convex-authz: add sign-in, then audit the four authorization shapes before shipping.
- Keep convex-docs in the loop for any API call so the agent stays pinned to the installed Convex version instead of writing from memory.
- Vet convex-auth before enabling it in production; it carries the only Fail verdict in the sampled set.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
