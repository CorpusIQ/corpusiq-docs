---
title: "Directus Agent Skills - Official CMS Agent Setup"
description: "directus/agent-skills: 0.7K combined installs across 12 listings; official skills teaching agents Directus API, Flows, schema and hosting."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/directus-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "directus", "headless cms", "content modeling"]
---

# Directus Agent Skills - Setup Guide

**Source:** [directus/agent-skills](https://www.skills.sh/directus/agent-skills) via skills.sh - 0.7K combined installs across 12 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 8 stars, MIT license, `main` branch, last pushed 2026-10-29, 12 skills under `skills/<name>/SKILL.md` with per-skill references, behavior evals and a `.claude-plugin/` marketplace manifest (318 files).
**Category:** Headless CMS / Directus
**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 33 Pass, 3 Warn, 0 Fail.

Directus Agent Skills is the official Agent Skills bundle for Directus, verified against Directus 12.6.0. Each skill is a short router that loads only the reference an agent needs for the task, plus the traps it would otherwise get wrong. It covers the API and MCP server, Flows, Insights, access control, content modeling, Environment Sync, the SDK, visual editing, extensions, self-hosting and upgrades.

The skills work without MCP but are better with it: a Directus docs server bundles with the Claude Code plugin, and your own instance's MCP server is added per-project with a token for the user whose permissions the agent should have.

## Installation

Any agent, via the skills CLI:

```bash
npx skills@latest add directus/agent-skills
```

Add `--skill directus-sdk` to install a single skill. Claude Code plugin:

```bash
claude plugin marketplace add directus/agent-skills
claude plugin install directus@directus-agent-skills
```

Codex plugin:

```bash
codex plugin marketplace add directus/agent-skills
codex plugin add directus@directus-agent-skills
```

Or copy any folder under `skills/` into `.claude/skills/` or `.agents/skills/`. Enable your instance's MCP server in Directus under Settings, AI, Model Context Protocol (Directus 11.12+).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| directus | 75 | Call a running Directus instance over REST, GraphQL, WebSockets or the MCP server. |
| directus-sdk | 69 | Write JS/TS with @directus/sdk: client composition, auth modes, counts and headers. |
| directus-content-modeling | 68 | Design or change the data model: collections, fields, relations, page builders and indexes. |
| directus-access-control | 67 | Decide who can do what: roles, policies, permissions, item and field rules, and licensing. |
| directus-flows | 65 | Automate with Flows: triggers, the data chain, operations, utility flows and loops. |
| directus-extensions | 63 | Build, debug and publish custom extensions: interfaces, panels, hooks, endpoints and bundles. |
| directus-self-hosting | 60 | Deploy and run Directus: Docker Compose, Postgres and Redis, env vars, backups and scaling. |
| directus-environment-sync | 57 | Move schema and config between instances with Environment Sync and the d6s CLI. |
| directus-upgrade | 55 | Upgrade Directus across v9 to 12.x and fix what breaks in frontends, SDK and flows. |
| directus-content | 55 | Edit content as an editor would over MCP or the API: pages, blocks, translations and publishing. |
| directus-visual-editing | 52 | Wire a site to Live Preview, the Visual Editor and content versions. |
| directus-insights | 52 | Build Insights dashboards: panels, variables, layout and dashboard access. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

The router-plus-references layout is the design worth copying: each skill's `SKILL.md` stays short and defines scope, first checks and critical traps, while the depth lives in a per-skill `references/` folder loaded on demand. That keeps the agent's context small and lets it load exactly one reference for the task rather than a wall of CMS documentation.

The skills also encode negative routing, which is rare and valuable: every description states what the skill is not for, pointing the agent to the correct neighbor instead (for example, querying is `directus`, not `directus-content-modeling`). That explicit boundary discipline is what makes a 12-skill CMS suite usable instead of a jumble. The behavior-evals directory adds a live test harness that seeds a Docker container and checks whether the agent actually builds the right thing.

## Usage

| You say | What happens |
|---|---|
| "Model a blog with authors and tags" | directus-content-modeling designs collections, fields, relations and indexes. |
| "Why is this user getting a 403?" | directus-access-control loads roles, policies and permission rules to explain the denial. |
| "Add a flow that emails on new signup" | directus-flows wires the event trigger, data chain and mail operation. |
| "Call the API from Next.js" | directus-sdk composes the client, auth mode and headers for the framework. |
| "Move schema from dev to prod" | directus-environment-sync promotes via Environment Sync and the d6s CLI. |
| "Upgrade us from v11 to v12" | directus-upgrade picks the path, backs up and fixes what breaks. |
| "Build a sales dashboard" | directus-insights assembles panels, variables and layout, including over the API. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/directus/agent-skills/main/skills/directus/SKILL.md | head -12
```

After installing, confirm the plugin is present and the docs MCP server is connected:

```bash
claude plugin marketplace update directus/agent-skills
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| directus | Pass | Pass | Warn |
| directus-sdk | Pass | Pass | Pass |
| directus-content-modeling | Pass | Pass | Pass |
| directus-access-control | Pass | Pass | Pass |
| directus-flows | Pass | Pass | Warn |
| directus-extensions | Pass | Pass | Pass |
| directus-self-hosting | Pass | Pass | Pass |
| directus-environment-sync | Pass | Pass | Pass |
| directus-upgrade | Pass | Pass | Pass |
| directus-content | Pass | Pass | Warn |
| directus-visual-editing | Pass | Pass | Pass |
| directus-insights | Pass | Pass | Pass |

The sample covers all 12 indexed listings: 33 Pass, 3 Warn and no Fails. The three Warns are on `directus`, `directus-flows` and `directus-content` under Snyk; every listing passes the Gen Agent Trust Hub and Socket.

## Limitations

- Snapshot data, verified 2026-12-21: 738 combined installs across 12 indexed listings; 8 GitHub stars; MIT license; last pushed 2026-10-29. Counts drift over time.
- The skills target a running Directus instance; without one (or the docs MCP server) they can only guide, not act.
- MCP tool calls run as the token's user, so the agent inherits that user's permissions on the instance.
- The suite is verified against Directus 12.6.0; older versions may lack features the references assume (for example the `throw-error` Flow operation).
- The repo is a Changesets-managed release; installs pull from the repo, so there is no npm publish to pin.

## Related

- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep each `SKILL.md` short and put the depth in `references/`; the router pattern only works if the router stays lean.
- State what a skill is not for in its description, so the agent routes to the correct neighbor.
- Connect your instance's MCP server in Settings, AI, Model Context Protocol for the full experience.
- Use a token for a user with only the permissions the agent should have; tool calls run as that user.
- Add a trigger-eval case whenever you change a skill description, so the right skill still loads.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
