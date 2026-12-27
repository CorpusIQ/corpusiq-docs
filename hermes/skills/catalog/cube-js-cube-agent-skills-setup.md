---
title: "Cube Agent Skills - Semantic Layer Setup"
description: "cube-js/cube-agent-skills: 0.5K combined installs across 9 listings; official Cube skills to query, model and ship dashboards from your agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cube-js-cube-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "semantic layer", "analytics", "bi"]
---

# Cube Agent Skills - Setup Guide

**Source:** [cube-js/cube-agent-skills](https://www.skills.sh/cube-js/cube-agent-skills) via skills.sh - 0.5K combined installs across 9 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 6 stars, Apache-2.0 license, `main` branch, last pushed 2026-09-30, one skill per folder under `skills/` (SKILL.md), 74 files.
**Category:** Analytics and semantic layer operations (querying, modeling, dashboards, access, deployment)
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 26 Pass, 0 Warn, 1 Fail.

cube-js/cube-agent-skills is the official Cube plugin for Claude plus skills for Cursor, OpenAI Codex, GitHub Copilot, Gemini CLI and other Agent Skills compatible agents. Nine skills carry Cube's workflows so an agent can ask questions of a governed semantic layer, explore and build the model, create dashboards, administer access and ship deployments from the agent it already works in.

The skills use the Cube MCP server when it is connected and the Cube CLI for what MCP does not cover: administration, embedding and the deployment lifecycle. The MCP server is hosted by Cube and signed in with OAuth on first use, with access rules applied as the signed-in user.

## Installation

Install the skills, then optionally the Cube CLI for the skills that need it:

```bash
npx skills add cube-js/cube-agent-skills
curl -fsSL https://raw.githubusercontent.com/cube-js/cube/master/install-cli.sh | sh
cube login
```

Inside Claude Code, use `/plugin marketplace add cube-js/cube-agent-skills` then `/plugin install cube@cube`, and run `/mcp` to select `plugin:cube:cube` and sign in. For headless use, export `CUBE_API_URL` and `CUBE_API_KEY` instead of the interactive `cube login`. Every skill checks for the MCP tools or the CLI before doing anything and stops with instructions rather than guessing.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cube-explore-model | 61 | Search and inspect the semantic model: cubes, views, measures, dimensions, joins and impact analysis. |
| cube-run-query | 60 | Run semantic-layer queries and interpret the results against real data. |
| cube-build-model | 60 | Author and change cubes, views, measures and dimensions in YAML on a dev branch, then commit and build. |
| cube-explore-content | 54 | Browse workbooks, dashboards, reports and folders. |
| cube-embed | 53 | Embed sessions, tokens and embed tenants for embedded analytics (CLI). |
| cube-deploy | 53 | Manage deployments, environments, environment variables, build status and logs. |
| cube-configure-agent | 53 | Inspect and tune the in-product agent: agents, rules, certified queries and skills. |
| cube-build-content | 53 | Create and update workbooks, reports, dashboards and scheduled notifications. |
| cube-admin | 51 | Administer a Cube tenant: users, groups, access policies, tenant settings, SCIM and OIDC. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Analytics requests are where agents cause the most silent damage: a wrong metric or a hallucinated number can ship into a dashboard nobody double-checks. These skills tie every answer to the governed semantic layer, so a Hermes agent reads the model before changing it, verifies a measure against real data, and runs impact analysis before a rename. The workflow is the control, not the model.

The dev-branch pattern matters for builders: model edits land on a dev-mode branch, get committed and built, and only then deploy. The three-way naming is worth remembering too, because "Cube MCP server", "Cube agent skills" and "Agent Skills in Cube" are distinct surfaces that are easy to conflate.

## Usage

| You say | What happens |
|---|---|
| "What is our MoM revenue growth?" | Loads cube-run-query and pulls the numbers through the MCP tools or CLI. |
| "Add a churn measure to the model" | Loads cube-build-model and edits the YAML on a dev branch, then commits and builds. |
| "What dashboards do we have?" | Loads cube-explore-content and lists workbooks, dashboards and reports. |
| "Give this user access to the deployment" | Loads cube-admin and manages users, groups and access policies. |
| "Embed analytics in our app" | Loads cube-embed and creates embed sessions and tokens. |
| "Ship the model change" | Loads cube-deploy and checks build status, environments and logs. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cube-js/cube-agent-skills/main/skills/cube-run-query/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cube-js/cube-agent-skills/main/skills/cube-admin/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cube-explore-model | Pass | Pass | Pass |
| cube-run-query | Pass | Pass | Pass |
| cube-build-model | Pass | Pass | Pass |
| cube-explore-content | Pass | Pass | Pass |
| cube-embed | Pass | Pass | Pass |
| cube-deploy | Pass | Pass | Pass |
| cube-configure-agent | Pass | Pass | Pass |
| cube-build-content | Pass | Pass | Pass |
| cube-admin | Fail | Pass | Pass |

All 9 indexed listings are sampled, with 26 Pass, 0 Warn and 1 Fail across the three scanners. The single Fail cell is cube-admin (Gen Agent Trust Hub); Socket and Snyk read Pass throughout.

## Limitations

- Snapshot data, verified 2026-12-26: 498 combined installs across 9 indexed listings; 6 GitHub stars; Apache-2.0; last pushed 2026-09-30. Counts drift over time.
- The Cube MCP server is hosted and needs an OAuth sign-in the first time; cube-admin, cube-embed and most of cube-deploy require the Cube CLI.
- Every skill stops with instructions rather than guessing when the MCP tools or CLI are unavailable.
- The names "Cube MCP server", "Cube agent skills" and "Agent Skills in Cube" are three distinct surfaces.
- Three listings (cube-configure-agent, cube-deploy, cube-embed) ship no frontmatter description; their Use For cells are drawn from the README skills table.

## Related

- [Lightdash Skills - Agentic BI and Analytics Setup](/hermes/skills/catalog/lightdash-lightdash-setup)
- [Omni Agent Skills - Analytics Semantic Layer Setup](/hermes/skills/catalog/exploreomni-omni-agent-skills-setup)
- [dbt Agent Skills - Official dbt Labs Analytics Suite Setup](/hermes/skills/catalog/dbt-agent-skills-setup)
- [Wren AI Skills - Governed Text-to-SQL Setup](/hermes/skills/catalog/wrenai-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the model with cube-explore-model before editing it; use cube-run-query to verify a change against real data.
- Keep model edits on a dev branch and deploy only after the build passes.
- Name one skill directly when you know the target, for example "use cube-build-model to add a churn measure".
- Run cube-explore-content first when the request is about finding existing dashboards rather than building new ones.
- Sign the DCO (`git commit -s`) on contributions, as the main cube-js/cube repo requires.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
